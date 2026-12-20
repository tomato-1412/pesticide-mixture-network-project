"""Read the fixed report layout and project its editable tables from sources."""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LAYOUT_PATH = ROOT / "experiment/report_input/report_layout.json"


def load_layout():
    return json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))


def read_rows(relative_path):
    with (ROOT / relative_path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def table_rows(block):
    rows = read_rows(block["source"])
    match block["id"]:
        case "TAB_PAIR":
            return (("Ingredient 1", "Ingredient 2", "Cases", "Share of 29", "Interpretation"), *(
                (r["ingredient_1"], r["ingredient_2"], r["cases"], r["share_of_29_percent"] + "%", r["interpretation"])
                for r in rows
            ))
        case "TAB_DB":
            return (("Chemical", "CAS", "PubChem CID", "ChEMBL", "Activity / assay", "Measured value / unit", "Assay / species", "Link scope"), *(
                (r["ingredient"], r["cas"], r["pubchem_cid"], r["molecule_chembl_id"],
                 f'{r["activity_id"] or "—"} / {r["assay_chembl_id"] or "—"}',
                 "33 nM IC50" if r["activity_id"] == "12563718" else ("501.2 nM screen" if r["activity_id"] == "5066653" else "not reported"),
                 r["assay_system"] or "not reported", r["allowed_conclusion"])
                for r in rows
            ))
        case "TAB_PATHWAY":
            go = {}
            for row in read_rows("data/database/quickgo_selected_biological_processes.csv"):
                go.setdefault(row["gene_symbol"], []).append(f'{row["go_id"]} {row["go_name"]}')
            pathways = read_rows("data/database/reactome_selected_gene_pathways.csv")
            return (("Gene", "UniProt", "Protein function", "Reactome pathway ID", "GO ID / process", "Chemical/context and scope"), *(
                (r["gene_symbol"], r["uniprot_accession"], "UniProt protein annotation", r["reactome_stable_id"],
                 "; ".join(go.get(r["gene_symbol"], [])[:3]),
                 "database annotation; no measured pair-specific effect") for r in pathways
            ))
        case "TAB_KHAN":
            return (
                ("Strain", "Ordered ingredient ratio", "CI", "Interpretation"),
                *(
                    (
                        row["strain"].replace("_", " ").capitalize(),
                        f'{row["mixture_order"]}: {row["active_ingredient_ratio"]}',
                        row["combination_index"],
                        row["interaction_category"].capitalize(),
                    )
                    for row in rows
                ),
            )
        case "TAB_EPA":
            return (
                ("Population", "With PBO (n, %)", "Without PBO (n, %)"),
                *(
                    (
                        row["population"],
                        f'{row["with_pbo_determined"]}, {row["with_pbo_moderate_percent"]}%',
                        f'{row["without_pbo_determined"]}, {row["without_pbo_moderate_percent"]}%',
                    )
                    for row in rows
                ),
            )
        case _:
            raise ValueError(f'Unknown table ID: {block["id"]}')
