"""Build source-linked final comparison tables from retained local extracts."""

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, fields, rows):
    with (ROOT / path).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def number_range(value):
    values = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", value)]
    assert 1 <= len(values) <= 2, value
    return min(values), max(values)


def main():
    outcomes = read("data/database/selected_outcome_evidence.csv")
    assert {x["evidence_id"] for x in outcomes} == {f"NEW{i:02}" for i in range(1, 15)}
    numeric = []

    def add(study, evidence, chemical, species, endpoint, comparator, dose, unit, time, value,
            value_unit, location, doi, role, note="", low="NA", high="NA", interval="NA", n="NA"):
        if n == "NA" and re.fullmatch(r"\d+/\d+", str(value)):
            n = str(value).split("/")[1]
        numeric.append(dict(study_id=study, evidence_id=evidence, chemical_or_pair=chemical,
            species=species, endpoint=endpoint, comparator=comparator, dose=dose, dose_unit=unit,
            time=time, value=value, value_unit=value_unit, n=n, interval_low=low,
            interval_high=high, interval_type=interval, source_location=location, DOI=doi,
            evidence_role=role, missing_or_unit_note=note))

    bmd = read("data/literature/hirano_2023_bmd10.csv")
    for row in bmd:
        add("Hirano_2023", "HIRANO_BMD", row["group"], "mouse Neuro-2a", "BMD10 viability",
            "10% viability change from baseline", "NA", "NA", "24 h", row["bmd10_uM"], "µM", "Table 2",
            "10.1016/j.tox.2023.153687", "direct mixture" if "+" in row["group"] else "single component",
            "BMD10 is a dose estimate, not a combination index; sample n unavailable in extract",
            low=row["bmdl10_uM"], high=row["bmdu10_uM"], interval="BMDL10-BMDU10")
    for row in read("experiment/input/pyrethrins_pbo_primary_endpoints.csv"):
        for group, col in (("pyrethrins", "pyrethrins_mean"), ("PBO", "pbo_mean"),
                           ("pyrethrins + PBO", "mixture_mean")):
            add("Norris_2021", "NORRIS_" + row["endpoint_time"].replace(" ", "") + "_" + row["pbo_dose"].split()[0],
                group, row["organism"], row["endpoint"], "other component and simple sum",
                row["pbo_dose"].split()[0] if group != "pyrethrins" else "0",
                "µg PBO/insect", row["endpoint_time"], row[col],
                "%", row["source_location"], "10.3390/insects12020154", "direct mixture" if "+" in group else "single component",
                "Mean; SE in source input; no sample n supplied")
    for group, pbo_dose, value, low, high in (("pyrethrins", "0", "1.53", "1.0", "3.3"),
                                              ("pyrethrins + PBO", "2", "0.30", "0.19", "0.44")):
        add("Norris_2021", "NORRIS_LD50", group, "Aedes aegypti", "24 h mortality LD50",
            "dose-response group comparison", pbo_dose, "µg PBO/insect", "24 h", value,
            "ng pyrethrins/mg insect", "Table 3", "10.3390/insects12020154",
            "direct mixture" if pbo_dose != "0" else "single component",
            "Separate dose-response experiment; not the fixed-dose co-toxicity screen",
            low=low, high=high, interval="reported confidence limits")
    for row in read("data/literature/khan_2013_ratio_ci.csv"):
        add("Khan_2013", "KHAN_CI", row["mixture_order"], "housefly " + row["strain"],
            "48 h mortality combination index", "CI=1 reference", row["active_ingredient_ratio"],
            "first:second component ratio", "48 h", row["combination_index"], "unitless",
            row["source_location"], "10.1371/journal.pone.0060929", "direct mixture",
            "Ratio order follows the mixture_order field; do not compare CI scales across papers")
    new_metrics = {
        "NEW01": [("peak sodium current", "permethrin", "5", "µM permethrin", "NA", "-583.6", "pA", "Mouse slice; source calls it density but prints pA; verify Fig. 7i before conversion"),
                  ("peak sodium current", "control", "0", "µM permethrin", "NA", "-316.2", "pA", "Mouse slice control; same printed-unit ambiguity"),
                  ("excitatory postsynaptic current frequency ratio", "permethrin/control", "NA", "NA", "NA", "4.81", "fold", "Source summary; inspect original figure for uncertainty")],
        "NEW05": [("LC50 decrease due to synergy", "pyrethrins + PBO/additive reference", "4–15", "µg/L PBO", "96 h", "1.4–1.6", "fold", "Range in abstract; PBO direct toxicity separate")],
        "NEW06": [("louse-free", "combined product", "NA", "NA", "post treatment", "10/40", "persons", "Assessed denominator 40"),
                  ("treatment-related adverse event", "combined product", "NA", "NA", "NA", "4/44", "persons", "Assigned denominator 44")],
        "NEW07": [("remission", "combined product", "0.165/1.65", "% pyrethrins/% PBO", "NA", "27/34", "persons", "Resistant scabies population"),
                  ("local burning", "combined product", "0.165/1.65", "% pyrethrins/% PBO", "NA", "5/34", "persons", "No component-only arms")],
        "NEW09": [("louse-free", "combined product", "NA", "NA", "day 7", "14/31", "persons", "Second application on day 7"),
                  ("louse-free", "combined product", "NA", "NA", "day 14", "29/31", "persons", "Two-application regimen")],
        "NEW13": [("neural injury and ROS/ATP changes", "pyrethrins/control", "NA", "NA", "NA", "NA", "NA", "Qualitative abstract; exact figure values not checked; no PBO")],
        "NEW14": [("ROS/MAPK and apoptosis with rescue", "pyrethrin II/control", "10 or 40", "µg/mL", "24 h", "NA", "NA", "Qualitative abstract; exact figure values not checked; no PBO")],
    }
    for row in outcomes:
        for endpoint, comparator, dose, unit, time, value, value_unit, note in new_metrics.get(row["evidence_id"], []):
            add(row["doi"].split("/")[-1], row["evidence_id"], row["pair_match"],
                "mouse brain slices" if row["evidence_id"] == "NEW01" else row["model_or_population"], endpoint, comparator, dose, unit, time, value,
                value_unit, row["source_location"], row["doi"], row["evidence_role"], note)
    write("data/database/outcome_numeric_evidence.csv", list(numeric[0]), numeric)

    pairs = read("experiment/analysis/class_pair_screen_normalized.csv")
    total = sum(int(x["co_listed_cases"]) for x in pairs)
    assert len(pairs) == 9 and total == 29
    network = []
    for x in pairs:
        pbo = "PBO" in x["ingredient_1"] or "PBO" in x["ingredient_2"]
        network.append(dict(ingredient_1=x["ingredient_1"], ingredient_2=x["ingredient_2"],
            cases=x["co_listed_cases"], share_of_29_percent=round(100*int(x["co_listed_cases"])/total, 1),
            contains_pbo=str(pbo).lower(), pbo_partner=(x["ingredient_2"] if "PBO" in x["ingredient_1"] else x["ingredient_1"]) if pbo else "NA",
            case_ids=x["case_ids"], interpretation="workbook listing frequency; not population exposure"))
    assert sum(int(x["cases"]) for x in network if x["contains_pbo"] == "true") == 15
    write("experiment/analysis/pair_network_summary.csv", list(network[0]), network)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "Malgun Gothic"
    labels = [x["ingredient_1"].replace("Piperonyl butoxide (PBO)", "PBO") + " + " + x["ingredient_2"].replace("Piperonyl butoxide (PBO)", "PBO") for x in reversed(network)]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(labels, [int(x["cases"]) for x in reversed(network)], color=["#c66a39" if x["contains_pbo"] == "true" else "#487a8c" for x in reversed(network)])
    ax.set(xlabel="Workbook cases (n = 29)", title="Two-ingredient combinations in the class workbook")
    fig.tight_layout()
    fig.savefig(ROOT / "experiment/figures/figure_h_class_pair_frequency.png", dpi=180)
    plt.close(fig)

    ratios = []
    for x in read("data/source/selected_class_cases.csv"):
        if x["selected_role"] != "exact_pyrethrins_pbo_pair":
            continue
        pylo, pyhi = number_range(x["concentration_1_percent"])
        plo, phi = number_range(x["concentration_2_percent"])
        ratios.append(dict(case_id=x["case_id"], pyrethrins_percent=x["concentration_1_percent"],
            pbo_percent=x["concentration_2_percent"], pbo_to_pyrethrins_min=round(plo/pyhi, 3),
            pbo_to_pyrethrins_max=round(phi/pylo, 3),
            ratio_status="fixed" if pylo == pyhi and plo == phi else "possible bounds from printed ranges",
            note="Percentage ratio is a mass ratio only if both percentages use the same mass basis"))
    write("experiment/analysis/pyrethrins_pbo_product_ratios.csv", list(ratios[0]), ratios)

    pathways = read("data/database/reactome_selected_gene_pathways.csv")
    genes = sorted({x["gene_symbol"] for x in pathways})
    ids = sorted({x["reactome_stable_id"] for x in pathways})
    by_gene = defaultdict(set)
    for x in pathways:
        by_gene[x["gene_symbol"]].add(x["reactome_stable_id"])
    matrix = [dict(reactome_stable_id=pid, pathway_name=next(x["pathway_name"] for x in pathways if x["reactome_stable_id"] == pid),
        **{g: int(pid in by_gene[g]) for g in genes}) for pid in ids]
    assert len(ids) == 13 and len(pathways) == 21
    assert not ((by_gene["SCN1A"] | by_gene["SCN8A"]) & (by_gene["GABRA1"] | by_gene["GABRB3"]))
    write("experiment/analysis/reactome_gene_pathway_matrix.csv", list(matrix[0]), matrix)

    from mixture_rules import co_toxicity_class
    factors = read("experiment/analysis/pbo_co_toxicity_recalculation.csv")
    for row in factors:
        row["interaction_category"] = co_toxicity_class(row["recomputed_factor"])
    for x in factors:
        x["mixture_minus_simple_sum_percentage_points"] = round(float(x["mixture_mean_percent"]) - float(x["simple_sum_percent"]), 1)
    write("experiment/analysis/pbo_co_toxicity_recalculation.csv", list(factors[0]), factors)
    findings = [
        ("F01", "PBO occurs in 15/29 two-ingredient workbook cases and 4/9 normalized pairs; pyrethrins+PBO in 8/29", "pair_network_summary.csv", "class workbook frequency", "selection rationale", "not population exposure", "class_pair_screen_normalized.csv"),
        ("F02", "Eight pyrethrins+PBO product ratios differ; fixed PBO/pyrethrins ratios span 1.75 to 4.2", "pyrethrins_pbo_product_ratios.csv", "listed concentrations", "test formulation-specific ratios", "range rows give bounds; mass interpretation requires common basis", "selected_class_cases.csv"),
        ("F03", "Permethrin+fipronil BMD10 0.41 µM and deltamethrin+fipronil 0.38 µM versus fipronil 0.47 µM", "Hirano 2023 Table 2; 12.8% and 19.1% lower point estimates", "mouse Neuro-2a 24 h viability", "read alongside separate CI finding", "BMD intervals overlap; percentages are not significance or CI", "Hirano_2023"),
        ("F04", "NaV and GABA-A genes have no direct shared Reactome ID; CES1/CES2/CYP3A4 share metabolism IDs", "reactome_gene_pathway_matrix.csv", "human protein annotation", "mechanism context", "not measured mixture pathway; cardiac phase 0 stays cardiac", "reactome_selected_gene_pathways.csv"),
        ("F05", "At 2 µg PBO the 1 h knockdown factor is -81.3 while 24 h mortality factor is +71.2", "pbo_co_toxicity_recalculation.csv", "mosquito simple-sum screening rule", "test both times", "not p values or human toxicity", "Norris_2021"),
        ("F06", "At 10 µg PBO the 1 h factor is -68.3 and 24 h factor +8.3", "pbo_co_toxicity_recalculation.csv", "mosquito simple-sum screening rule", "dose changes classification", "printed -115 differs from recomputation", "Norris_2021"),
        ("F07", "Permethrin-only neural currents and seizures; deltamethrin and fipronil alone show different network directions", "NEW01;NEW02;NEW03", "component-only neural function", "pair electrophysiology follow-up", "not pair-induced seizure", "NEW01;NEW02;NEW03"),
        ("F08", "Rat paired ATPase result and pyrethrins-only ROS/MAPK studies suggest distinct neural endpoints", "Kakko 2000;NEW13;NEW14", "rat mixture versus component-only cells", "paired neural ATPase and oxidative tests", "component response is not PBO-pair mechanism or inherited mutation", "Kakko_2000;NEW13;NEW14"),
        ("F09", "Exact-ingredient human product observations have study-specific efficacy and local adverse events", "NEW06;NEW07;NEW09;NEW10;NEW11;NEW12", "different products and indications", "human context", "no component-only arms; do not rank across studies", "NEW06;NEW07;NEW09;NEW10;NEW11;NEW12"),
    ]
    fields = ("claim_id", "result", "calculation/source", "evidence_scope", "implication", "decisive_limit", "source_ids")
    write("experiment/analysis/integrated_research_findings.csv", fields,
          [dict(zip(fields, row)) for row in findings])
    priority = read("experiment/analysis/mixture_health_priority.csv")
    assert {row["axis"] for row in priority} == {"A", "B"}
    for row in priority:
        if row["axis"] == "A":
            row["human_evidence"] = "Fipronil-only poisoning cases include seizures; NEW01 permethrin-only neural currents and seizure susceptibility; NEW02/03 individual component EEG/network responses differ; NEW04/08 are coformulation and shared-setting context without paired neural outcomes"
            row["what_it_supports"] = "A testable acute neural-effect possibility from mixture cell toxicity plus component functional evidence; test each A pair separately"
            if "10.1038/s42003-025-09037-0" not in row["source_urls"]:
                row["source_urls"] += " | https://doi.org/10.1038/s42003-025-09037-0 | https://doi.org/10.1016/j.neuro.2015.03.013"
        else:
            row["human_evidence"] = "NEW06/07/09/10/11/12 give study-specific exact-ingredient product outcomes without component-only arms; NEW13 natural pyrethrins and NEW14 Pyrethrin II give component-only neural injury and ROS-MAPK context; EPA surveillance remains secondary"
            row["what_it_supports"] = "A paired neural-effect possibility from rat ATPase and separate component pathways; compare pair and single-agent neural endpoints at matched doses"
            if "10.1016/j.envres.2024.119267" not in row["source_urls"]:
                row["source_urls"] += " | https://doi.org/10.1016/j.envres.2024.119267 | https://doi.org/10.1016/j.neuro.2026.103518"
    write("experiment/analysis/mixture_health_priority.csv", list(priority[0]), priority)
    print(f"Built {len(numeric)} numeric evidence rows; {len(network)} pairs; {len(ratios)} product ratios; {len(matrix)} pathways")


if __name__ == "__main__":
    main()
