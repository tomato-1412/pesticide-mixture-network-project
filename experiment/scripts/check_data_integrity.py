"""Check local data extracts and cross-file links without changing source files."""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"


def rows(relative_path: str) -> list[dict[str, str]]:
    with (DATA / relative_path).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        result = list(reader)
        assert reader.fieldnames and all(None not in item for item in result), relative_path
        return result


def check() -> None:
    book = load_workbook(
        DATA / "source/class_pesticide_ingredients.xlsx", read_only=True, data_only=True
    )
    source = {str(row[0]): row for row in list(book.active.values)[1:]}
    assert len(source) == 111 and len(set(source)) == 111
    selected = rows("source/selected_class_cases.csv")
    assert len(selected) == 27 and len({row["case_id"] for row in selected}) == 27
    columns = (
        ("ingredient_1", 1), ("cas_1", 2), ("concentration_1_percent", 3),
        ("ingredient_2", 4), ("cas_2", 5), ("concentration_2_percent", 6),
    )
    for item in selected:
        original = source[item["case_id"]]
        for field, position in columns:
            expected = "" if original[position] is None else str(original[position]).strip()
            assert item[field].strip() == expected, (item["case_id"], field)
    assert Counter(item["selected_role"] for item in selected) == {
        "axis_a_ingredient_present_separately": 19,
        "exact_pyrethrins_pbo_pair": 8,
    }

    chemicals = rows("database/selected_chemical_crosswalk.csv")
    assays = rows("database/focus_assay_audit.csv")
    targets = rows("database/selected_target_context.csv")
    pathways = rows("database/reactome_selected_gene_pathways.csv")
    outcomes = rows("database/selected_outcome_evidence.csv")
    go_processes = rows("database/quickgo_selected_biological_processes.csv")
    ledger = rows("claim_ledger.csv")
    references = rows("literature/verified_references.csv")
    assert (len(chemicals), len(assays), len(targets), len(pathways)) == (5, 6, 7, 21)
    assert len({item["pubchem_cid"] for item in chemicals}) == 5
    assert len({item["activity_id"] for item in assays}) == 6
    assert len({item["gene_symbol"] for item in targets}) == 7
    target_accessions = {item["uniprot_accession"] for item in targets}
    assert {item["uniprot_accession"] for item in pathways} == target_accessions
    path_counts = Counter(item["uniprot_accession"] for item in pathways)
    for item in targets:
        assert int(item["reactome_human_pathways"]) == path_counts[item["uniprot_accession"]]
        assert int(item["uniprot_disease_comment_count"]) >= 0
    assert len({item["evidence_id"] for item in outcomes}) == len(outcomes)
    assert {item["evidence_id"] for item in outcomes} == {f"NEW{i:02}" for i in range(1, 15)}
    claim_ids = {item["claim_id"] for item in ledger}
    assert len(claim_ids) == len(ledger)
    for item in ledger:
        assert item["source_url"], item["claim_id"]
        for source in item["source_url"].split("; "):
            if source.startswith("data/"):
                assert (ROOT / source).is_file(), (item["claim_id"], source)
    doi_to_pmid = {item["doi"].casefold(): item["pmid"] for item in references}
    assert len(doi_to_pmid) == len(references)
    for item in outcomes:
        assert item["evidence_id"] in claim_ids
        assert doi_to_pmid[item["doi"].casefold()] == item["pmid"]
        assert item["source_url"].startswith("https://")
        assert item["source_location"]
    assert len(references) == 24
    assert all(
        item["authors_full"] and item["title"] and item["journal"]
        and item["pages_or_article"] and item["publication_year"]
        for item in references
    )

    ci = rows("literature/hirano_2023_ci_classification.csv")
    assert len(ci) == 2 and all(item["exact_ci_points_available_in_text"] == "no" for item in ci)
    bmd = rows("literature/hirano_2023_bmd10.csv")
    assert len(bmd) == 5
    for item in bmd:
        assert (float(item["bmdl10_uM"]) <= float(item["bmd10_uM"])
                <= float(item["bmdu10_uM"]))
    khan = rows("literature/khan_2013_ratio_ci.csv")
    assert len(khan) == 4
    assert sorted(float(item["combination_index"]) for item in khan) == [0.38, 0.39, 1.11, 3.88]
    kakko = rows("literature/kakko_2000_atpase_extract.csv")
    assert len(kakko) == 6
    assert len(go_processes) == 158
    assert {item["uniprot_accession"] for item in go_processes} == target_accessions
    assert len({item["go_id"] for item in go_processes}) == 68
    assert all(item["go_aspect"] == "biological_process" for item in go_processes)
    candidates = rows("../experiment/analysis/candidate_evidence_screen.csv")
    assert len(candidates) == 11
    assert sum(item["candidate_origin"] == "class_workbook" for item in candidates) == 9
    shared_go = rows("../experiment/analysis/go_shared_processes.csv")
    assert len(shared_go) == 16
    numeric = rows("database/outcome_numeric_evidence.csv")
    assert len(numeric) >= 35
    assert {"NEW13", "NEW14"} <= {item["evidence_id"] for item in numeric}
    assert len({(item["evidence_id"], item["chemical_or_pair"], item["species"], item["endpoint"], item["comparator"], item["dose"], item["time"], item["source_location"]) for item in numeric}) == len(numeric)
    for item in numeric:
        assert item["DOI"] and item["source_location"]
        if item["value"] != "NA":
            assert item["value_unit"] != "NA", item
        else:
            assert item["missing_or_unit_note"], item
    for item in numeric:
        if item["study_id"] == "Norris_2021" and item["chemical_or_pair"] == "pyrethrins":
            assert item["dose"] == "0" and item["dose_unit"] == "µg PBO/insect"
    current_control = next(item for item in numeric if item["evidence_id"] == "NEW01" and item["comparator"] == "control")
    assert current_control["dose"] == "0" and current_control["species"] == "mouse brain slices"
    network = rows("../experiment/analysis/pair_network_summary.csv")
    assert len(network) == 9 and sum(int(x["cases"]) for x in network) == 29
    assert sum(int(x["cases"]) for x in network if x["contains_pbo"] == "true") == 15
    ratios = rows("../experiment/analysis/pyrethrins_pbo_product_ratios.csv")
    assert len(ratios) == 8
    matrix = rows("../experiment/analysis/reactome_gene_pathway_matrix.csv")
    assert len(matrix) == 13
    findings = rows("../experiment/analysis/integrated_research_findings.csv")
    assert len({x["claim_id"] for x in findings}) == len(findings) >= 9
    subgroups = rows("literature/epa_2004_subgroup_extract.csv")
    symptoms = rows("literature/epa_2004_table6_symptoms.csv")
    assert len(subgroups) == 3 and len(symptoms) == 20
    assert sum(int(item["with_pbo_outcome_determined"]) for item in subgroups) == 7105
    assert sum(int(item["without_pbo_outcome_determined"]) for item in subgroups) == 4489
    for item in symptoms:
        assert abs(int(item["with_pbo_count"]) / 479
                   - float(item["with_pbo_reported_fraction"])) < 0.0001
        assert abs(int(item["without_pbo_count"]) / 760
                   - float(item["without_pbo_reported_fraction"])) < 0.0001
        calculated_ratio = (int(item["with_pbo_count"]) / 479) / (
            int(item["without_pbo_count"]) / 760
        )
        assert abs(calculated_ratio - float(item["reported_ratio"])) < 0.015
        assert "conflict" in item["denominator_note"].lower()
        assert item["ratio_definition"] == "ratio_of_symptom_fractions_not_conventional_odds_ratio"

    for file in (
        "literature/norris_bloomquist_2021_original.pdf",
        "literature/epa_2004_pbo_incident_review.pdf",
    ):
        assert (DATA / file).stat().st_size > 10_000
    print(
        "Data integrity passed: 111 source cases, 27 selected cases, "
        f"{len(outcomes)} outcome records, {len(ledger)} claims, "
        f"{len(references)} references, 21 pathway rows."
    )


if __name__ == "__main__":
    check()
