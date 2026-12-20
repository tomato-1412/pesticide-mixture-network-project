"""Summarize candidate coverage and protein-process overlap from retained data."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ANALYSIS = ROOT / "experiment/analysis"


def read(path: str) -> list[dict[str, str]]:
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write(name: str, header: tuple[str, ...], rows: list[tuple]) -> None:
    with (ANALYSIS / name).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)


def candidate_screen() -> None:
    pairs = read("experiment/analysis/class_pair_screen_normalized.csv")
    rows = []
    for pair in pairs:
        ingredients = {pair["ingredient_1"], pair["ingredient_2"]}
        selected_b = ingredients == {"Piperonyl butoxide (PBO)", "Pyrethrins"}
        rows.append((
            "class_workbook", pair["ingredient_1"], pair["ingredient_2"],
            pair["co_listed_cases"], pair["case_ids"],
            "Norris 2021; Giddings 2016; Kakko 2000" if selected_b else "not assessed in focused literature set",
            "pyrethrins-only neural cell/embryo data; paired rat synaptosome ATPase" if selected_b else "not assessed in focused literature set",
            "retain for neural and efficacy possibility analysis" if selected_b else "not ranked for toxicity",
        ))
    for pyrethroid in ("Deltamethrin", "Permethrin"):
        rows.append((
            "literature_candidate", pyrethroid, "Fipronil", "0", "absent from class workbook",
            "Hirano 2023 Neuro-2a 1:1; Khan 2013 housefly ratio test" if pyrethroid == "Deltamethrin" else "Hirano 2023 Neuro-2a 1:1",
            "component neural physiology; fipronil-only human acute seizures",
            "retain for combined neural-effect possibility analysis",
        ))
    assert len(rows) == 11 and sum(row[0] == "class_workbook" for row in rows) == 9
    write("candidate_evidence_screen.csv", (
        "candidate_origin", "ingredient_1", "ingredient_2", "class_co_listed_cases",
        "class_case_ids", "direct_binary_evidence_in_retained_corpus",
        "neural_health_bridge_in_retained_corpus", "analysis_disposition",
    ), rows)


def go_overlap() -> None:
    annotations = read("data/database/quickgo_selected_biological_processes.csv")
    by_term = defaultdict(list)
    for item in annotations:
        by_term[item["go_id"]].append(item)
    modules = {"SCN1A": "NaV", "SCN8A": "NaV", "GABRA1": "GABA-A",
               "GABRB3": "GABA-A", "CES1": "esterase", "CES2": "esterase",
               "CYP3A4": "oxidation"}
    rows = []
    for go_id, items in sorted(by_term.items()):
        genes = sorted({item["gene_symbol"] for item in items})
        if len(genes) < 2:
            continue
        groups = sorted({modules[gene] for gene in genes})
        codes = sorted({item["evidence_code"] for item in items})
        rows.append((go_id, items[0]["go_name"], ";".join(genes), ";".join(groups),
                     len(genes), ";".join(codes),
                     "broad ion-transport annotation; not a measured pair pathway"
                     if len(groups) > 1 and "NaV" in groups and "GABA-A" in groups
                     else "within-module or metabolism overlap; annotation only"))
    write("go_shared_processes.csv", (
        "go_id", "go_name", "genes", "modules", "distinct_gene_count",
        "annotation_evidence_codes", "interpretation",
    ), rows)
    reactome = read("data/database/reactome_selected_gene_pathways.csv")
    ids = {row["reactome_stable_id"] for row in reactome}
    print(f"GO: {len(annotations)} annotations, {len(by_term)} terms, "
          f"{len(rows)} shared terms; Reactome: {len(reactome)} rows, {len(ids)} IDs")
    print("GO evidence codes:", dict(Counter(x["evidence_code"] for x in annotations)))


if __name__ == "__main__":
    candidate_screen()
    go_overlap()
