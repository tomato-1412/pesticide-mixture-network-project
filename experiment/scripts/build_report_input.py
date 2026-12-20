"""Create the single, source-linked report input package from curated project files."""

from __future__ import annotations

import csv
import hashlib
import json
from mixture_rules import co_toxicity_class
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "experiment/report_input"
OUT.mkdir(exist_ok=True)


def read(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, fields, records):
    with (OUT / path).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


FIELDS = ("finding_id", "question_id", "axis", "priority", "evidence_type", "model",
          "endpoint", "value", "unit", "comparator", "uncertainty", "source_id",
          "source_location", "source_path", "interpretation_scope", "figure_id", "table_id")


def finding(fid, question, axis, priority, kind, model, endpoint, value, unit, comparator,
            uncertainty, source_id, location, path, scope, figure="NA", table="NA"):
    return dict(zip(FIELDS, (fid, question, axis, priority, kind, model, endpoint, str(value),
        unit, comparator, uncertainty, source_id, location, path, scope, figure, table)))


def main():
    pairs = read("experiment/analysis/pair_network_summary.csv")
    bmd = {r["group"]: r for r in read("data/literature/hirano_2023_bmd10.csv")}
    khan = read("data/literature/khan_2013_ratio_ci.csv")
    factors = read("experiment/analysis/pbo_co_toxicity_recalculation.csv")
    psychiatric = read("experiment/analysis/psychiatric_search_screen.csv")
    assert len(pairs) == 9 and sum(int(r["cases"]) for r in pairs) == 29
    assert len(khan) == 4 and len(factors) == 4 and len(psychiatric) == 5
    results = [
        finding("F01A", "selection", "both", "core", "original_analysis", "class workbook", "two-ingredient cases", 29, "cases", "111 total cases", "listing frequency only", "WORKBOOK", "active sheet", "data/source/class_pesticide_ingredients.xlsx", "selection, not exposure", "FIG_H", "TAB_PAIR"),
        finding("F01B", "selection", "B", "core", "original_analysis", "class workbook", "PBO co-listed cases", sum(int(r["cases"]) for r in pairs if r["contains_pbo"] == "true"), "of 29 cases", "four of nine normalized pairs", "listing frequency only", "WORKBOOK", "pair screen", "experiment/analysis/pair_network_summary.csv", "PBO connects four partners", "FIG_H", "TAB_PAIR"),
        finding("F02A", "database_link", "A", "core", "original_analysis", "PubChem/ChEMBL/UniProt/Reactome", "qualified identity-to-pathway map", 5, "selected chemical entries", "seven protein annotations and 21 Reactome mapping rows", "annotation, not exposure response", "DB_LINK", "saved cross-database joins", "experiment/analysis/cross_database_link_map.csv", "separate exact molecular joins from class target context", "NA", "TAB_DB"),
        finding("F02B", "database_link", "A", "supporting", "original_analysis", "Reactome", "NaV and GABA-A shared pathway IDs", 0, "IDs", "SCN1A/SCN8A versus GABRA1/GABRB3", "pathway annotations only; cardiac rapid depolarisation remains cardiac", "REACTOME", "gene-by-pathway matrix", "experiment/analysis/reactome_gene_pathway_matrix.csv", "no measured common mixture pathway", "FIG_E", "NA"),
        finding("F03A", "mixture_effect", "A", "core", "published_observation", "mouse Neuro-2a", "24 h viability CI", "<1 at most plotted effect levels", "unitless", "1:1 nominal-molar mixtures versus component reference", "exact CI points unavailable in accessible text", "10.1016/j.tox.2023.153687", "Fig. 5C-D", "data/literature/hirano_2023_ci_classification.csv", "both selected A pairs; separate from BMD10", "NA", "NA"),
        finding("F03B", "mixture_effect", "A", "core", "published_observation", "mouse Neuro-2a", "permethrin + fipronil BMD10", bmd["Permethrin + Fipronil"]["bmd10_uM"], "µM", "fipronil alone 0.47 µM", "0.31-0.90 BMDL10-BMDU10; overlaps fipronil interval", "10.1016/j.tox.2023.153687", "Table 2", "data/literature/hirano_2023_bmd10.csv", "dose estimate, not CI", "FIG_A", "NA"),
        finding("F03C", "mixture_effect", "A", "core", "published_observation", "mouse Neuro-2a", "deltamethrin + fipronil BMD10", bmd["Deltamethrin + Fipronil"]["bmd10_uM"], "µM", "fipronil alone 0.47 µM", "0.29-0.96 BMDL10-BMDU10; overlaps fipronil interval", "10.1016/j.tox.2023.153687", "Table 2", "data/literature/hirano_2023_bmd10.csv", "dose estimate, not CI", "FIG_A", "NA"),
    ]
    for i, row in enumerate(khan, 1):
        results.append(finding(f"F03K{i}", "mixture_effect", "A", "core", "published_observation",
            "housefly " + row["strain"], "48 h mortality CI", row["combination_index"], "unitless",
            row["mixture_order"] + " " + row["active_ingredient_ratio"],
            "ratio order is first:second named component; source interaction category: " + row["interaction_category"],
            "10.1371/journal.pone.0060929", row["source_location"], "data/literature/khan_2013_ratio_ci.csv",
            "1:6.79 and 1:4.84 are deltamethrin-heavy when ordered fipronil:deltamethrin", "FIG_F", "NA"))
    results += [
        finding("F04A", "neural_bridge", "A", "core", "published_observation", "mouse hippocampal slices", "sEPSC frequency", "4.81", "fold control", "5 µM permethrin alone versus control", "not EPSP; no fipronil", "10.1038/s42003-025-09037-0", "Fig. 8a-b", "data/database/selected_outcome_evidence.csv", "component neural-function evidence", "NA", "NA"),
        finding("F04B", "neural_bridge", "A", "supporting", "published_observation", "mouse hippocampal slices", "peak sodium current", "control -316.2; permethrin-treated -583.6", "pA as printed", "5 µM permethrin versus untreated control", "larger current magnitude under treatment; source calls it density but prints pA; no conversion", "10.1038/s42003-025-09037-0", "Fig. 7i", "data/database/selected_outcome_evidence.csv", "component-only; not pair seizure", "NA", "NA"),
        finding("F04C", "human_context", "A", "core", "published_observation", "human self-poisoning", "acute seizure phenotype", "2 of 7", "patients with seizures", "seven prospective fipronil-only self-poisoning patients", "two had non-sustained generalized seizures; not routine paired exposure or a population risk", "10.1081/clt-200041784", "case-series abstract", "data/literature/verified_references.csv", "clinical context, not pair diagnosis", "NA", "NA"),
    ]
    for i, row in enumerate(factors, 1):
        results.append(finding(f"F05N{i}", "mixture_effect", "B", "core", "original_analysis", "Aedes aegypti",
            row["endpoint"] + " at " + row["time"], row["recomputed_factor"], "co-toxicity factor",
            row["pbo_dose"] + "; mixture " + row["mixture_mean_percent"] + "% versus simple sum " + row["simple_sum_percent"] + "%",
            "screening rule, not p-value; printed 10 µg/1 h value -115 disagrees with -68.3 recalculation",
            "10.3390/insects12020154", "Tables 1-2 PBO rows", "experiment/input/pyrethrins_pbo_primary_endpoints.csv",
            co_toxicity_class(row["recomputed_factor"]) + "; F > 20 synergistic; F < -20 antagonistic; -20 <= F <= 20 additive; screening, not significance; separate from LD50", "FIG_F", "TAB_NORRIS"))
    results += [
        finding("F05L", "mixture_effect", "B", "core", "published_observation", "Aedes aegypti", "24 h mortality LD50", "1.53 to 0.30", "ng pyrethrins/mg insect", "pyrethrins alone versus pyrethrins + 2 µg PBO", "reported intervals 1.0-3.3 and 0.19-0.44", "10.3390/insects12020154", "Table 3", "data/literature/norris_bloomquist_2021_original.pdf", "separate dose-response design", "NA", "NA"),
        finding("F05G", "mixture_effect", "B", "core", "published_observation", "Hyalella azteca", "synergistic LC50 component", "1.4-1.6", "fold decrease", "4-15 µg/L PBO with pyrethrins", "below 4 µg/L no enhancement; PBO direct toxicity is separate", "10.1002/etc.3373", "abstract", "data/database/selected_outcome_evidence.csv", "waterborne amphipod model; distinguish interaction from PBO direct toxicity", "NA", "NA"),
        finding("F06K", "neural_bridge", "B", "core", "published_observation", "rat cerebral synaptosomes", "total ATPase inhibition", "~85 versus 40-50", "% inhibition", "100 µM pyrethrin + 400 µM PBO versus 100 µM pyrethrin alone", "Results says 40%; abstract says 50%; PBO-alone effect complicates additivity", "10.1016/S0045-6535(99)00264-7", "Results p.303 Fig. 1-3 and abstract", "data/literature/kakko_2000_atpase_extract.csv", "paired mammalian neural tissue, not formal additivity test", "FIG_G", "NA"),
        finding("F06R", "neural_bridge", "B", "supporting", "published_observation", "SH-SY5Y/zebrafish and HT-22", "ROS/MAPK/mitochondrial response", "reported", "qualitative", "pyrethrins or Pyrethrin II alone", "NEW13/14 abstracts; no PBO or inherited-mutation result", "NEW13;NEW14", "source_location fields", "data/database/selected_outcome_evidence.csv", "component-only pathway context", "NA", "NA"),
        finding("F07P", "human_context", "B", "core", "published_observation", "US poison-center reports", "EPA product-group comparison", "NA", "NA", "pyrethrins+PBO versus pyrethrins-only", "product-group denominators conflict; no verified pooled ratio", "EPA_2004", "Tables 1-6", "experiment/analysis/epa_reconciliation.md", "source-labelled subgroup/symptom context only", "FIG_C", "TAB_EPA"),
        finding("F07I", "individual_difference", "B", "core", "original_analysis", "US poison-center reports", "moderate-or-worse outcome by population", "25.3 versus 15.2; 13.5 versus 13.0; 5.93 versus 4.56", "% with versus without PBO", "occupational adults/older children; nonoccupational adults/older children; children under six", "unadjusted product-group comparison; inconsistent pooled denominators", "EPA_2004", "Tables 1-5 subgroup calculations", "experiment/analysis/epa_subgroup_analysis.csv", "population and exposure setting differ; not individual susceptibility or causal mixture effect", "FIG_C", "TAB_EPA"),
        finding("F07M", "psychiatric_context", "both", "supporting", "published_observation", "6455 US adults", "depressive symptoms association", "1.28", "weighted odds ratio", "top versus bottom urinary 3-PBA tertile", "95% CI 1.00-1.63; nonspecific pyrethroid metabolite, observational", "PMID:35904735", "psychiatric evidence audit", "experiment/analysis/psychiatric_evidence_audit.md", "not selected-pair causation or individual susceptibility measurement", "NA", "NA"),
        finding("F07G", "psychiatric_context", "A", "supporting", "mechanistic_context", "human genetic samples", "GABRA1/GABRB3 psychiatric association", "reported", "qualitative", "inherited genetic variation", "no chemical exposure; not induced mutation", "PMID:14706423;PMID:24755890", "psychiatric evidence audit", "experiment/analysis/psychiatric_evidence_audit.md", "reason to examine behavioral endpoints, not mixture diagnosis", "FIG_E", "NA"),
    ]
    for row in results:
        if row["finding_id"] in {"F03B", "F03C"}:
            row["comparator"] = "fipronil alone BMD10 0.47 uM; BMDL10 0.35; BMDU10 3.10; full five-condition table in source"
        if row["finding_id"] == "F05G":
            row["uncertainty"] += "; direct PBO toxicity contributes additional mixture toxicity up to 3.2-fold; do not add or multiply the fold values"
        if row["finding_id"] == "F06R":
            row["interpretation_scope"] += "; NEW13 ATP/mitochondrial changes; NEW14 ROS and JNK/p38, partial NAC reversal and JNK-inhibitor attenuation; no PBO coexposure"
    write("findings.csv", FIELDS, results)

    figures = [
        ("FIG_H", "experiment/figures/figure_h_class_pair_frequency.png", "F01A;F01B", "Workbook pair frequency; 29 two-ingredient cases; PBO in 15", "Listing frequency is not exposure or risk", "experiment/scripts/build_final_findings.py", "supporting"),
        ("FIG_A", "experiment/figures/figure_a_bmd10.png", "F03B;F03C", "Hirano Neuro-2a 24 h BMD10 and reported intervals", "BMD10 is not the CI measure", "experiment/scripts/build_report_figures.py", "supporting"),
        ("FIG_B", "experiment/figures/figure_b_mosquito_endpoints.png", "F05N1;F05N2", "Norris 2 µg PBO 1 h knockdown and 24 h mortality means with SE", "Fixed-dose screen and LD50 design are separate", "experiment/scripts/build_report_figures.py", "core"),
        ("FIG_E", "experiment/figures/figure_e_gene_pathway.png", "F02B;F07G", "GO neural-process annotations connected to the A-pair question", "Dashed links are hypotheses, not measured pair pathway changes", "experiment/scripts/build_report_figures.py", "core"),
        ("FIG_F", "experiment/figures/figure_f_interaction_conditions.png", "F03K1;F03K2;F03K3;F03K4;F05N1;F05N2;F05N3;F05N4", "Khan CI and Norris factors vary by ratio, strain, dose and time", "Panels use different scales; Norris -115 printed value conflicts with recalculation", "experiment/scripts/build_report_figures.py", "core"),
        ("FIG_G", "experiment/figures/figure_g_rat_atpase.png", "F06K", "Kakko rat synaptosome ATPase inhibition across stated doses", "Reported ranges and 40/50 text conflict are not confidence intervals", "experiment/scripts/build_report_figures.py", "core"),
        ("FIG_C", "experiment/figures/figure_c_human_product_outcomes.png", "F07P", "EPA source-labelled subgroup and symptom comparisons", "Product-group denominator conflict prevents pooled rate", "experiment/scripts/build_report_figures.py", "optional"),
        ("FIG_D", "experiment/figures/figure_d_evidence_to_decision.png", "F03A;F05N2;F06K", "Measured effects and separate health context", "Conceptual recap, not another experiment", "experiment/scripts/build_report_figures.py", "optional"),
    ]
    figure_fields = ("figure_id", "path", "finding_ids", "caption_facts", "caption_limit", "generator", "priority", "raw_url")
    raw_root = "https://raw.githubusercontent.com/tomato-1412/pesticide-mixture-network-project/main/"
    write("figure_index.csv", figure_fields,
          [dict(zip(figure_fields, (*r, raw_root + r[1]))) for r in figures])

    tables = [
        ("TAB_PAIR", "experiment/analysis/pair_network_summary.csv", "ingredient_1;ingredient_2;cases", "F01A;F01B", "optional"),
        ("TAB_DB", "experiment/analysis/cross_database_link_map.csv", "ingredient;pubchem_cid;molecule_chembl_id;activity_id;assay_chembl_id;target_or_gene", "F02A", "supporting"),
        ("TAB_PATHWAY", "experiment/analysis/report_gene_pathway_table.csv", "Module;Gene / UniProt protein name / accession;Verified pathway or assay;Interpretation for report", "F02A;F02B", "supporting"),
        ("TAB_KHAN", "data/literature/khan_2013_ratio_ci.csv", "strain;mixture_order;active_ingredient_ratio;combination_index;interaction_category", "F03K1;F03K2;F03K3;F03K4", "core"),
        ("TAB_NORRIS", "experiment/analysis/pbo_co_toxicity_recalculation.csv", "pbo_dose;time;endpoint;recomputed_factor;interaction_category;mixture_minus_simple_sum_percentage_points", "F05N1;F05N2;F05N3;F05N4", "supporting"),
        ("TAB_EPA", "experiment/analysis/epa_subgroup_analysis.csv", "population;with_pbo_moderate_percent;without_pbo_moderate_percent", "F07P;F07I", "core"),
    ]
    table_fields = ("table_id", "path", "columns", "finding_ids", "priority")
    write("table_index.csv", table_fields, [dict(zip(table_fields, r)) for r in tables])

    source_paths = sorted({r["source_path"] for r in results} | {r[1] for r in figures} |
                          {r[1] for r in tables} | {"data/literature/verified_references.csv", "data/literature/institutional_references.csv",
                          "experiment/report_input/REVISION_NOTES.md", "experiment/report_input/report_layout.json",
                          "data/database/focus_assay_audit.csv",
                          "data/database/selected_chemical_crosswalk.csv", "data/database/reactome_selected_gene_pathways.csv"})
    def sha(p):
        content = (ROOT / p).read_bytes()
        if Path(p).suffix.lower() in {".csv", ".md", ".json", ".py"}:
            content = content.replace(b"\r\n", b"\n")
        return hashlib.sha256(content).hexdigest()
    manifest = {
        "schema_version": "1.0", "entrypoint": "experiment/report_input/manifest.json",
        "findings": "experiment/report_input/findings.csv",
        "figures": "experiment/report_input/figure_index.csv",
        "tables": "experiment/report_input/table_index.csv",
        "references": "data/literature/verified_references.csv",
        "institutional_references": "data/literature/institutional_references.csv",
        "revision_notes": "experiment/report_input/REVISION_NOTES.md",
        "layout": "experiment/report_input/report_layout.json",
        "required_question_ids": ["selection", "database_link", "mixture_effect", "neural_bridge", "human_context", "individual_difference"],
        "priority_finding_ids": [r["finding_id"] for r in results if r["priority"] == "core"],
        "required_figure_ids": ["FIG_B", "FIG_E", "FIG_F", "FIG_G"],
        "source_sha256": {p: sha(p) for p in source_paths},
        "note": "Indexes point to curated sources; Solar authors prose. The layout fixes four figures and two tables in one order; other prepared displays are research inputs only."
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Built report input: {len(results)} findings, {len(figures)} figures, {len(tables)} table options")


if __name__ == "__main__":
    main()
