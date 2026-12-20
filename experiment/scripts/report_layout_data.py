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
            return (("Ingredient 1", "Ingredient 2", "Cases", "Share", "Selection basis"), *(
                (r["ingredient_1"].replace(" (PBO)", ""), r["ingredient_2"], r["cases"], r["share_of_29_percent"] + "%", "Workbook co-listing")
                for r in rows
            ))
        case "TAB_DB":
            return (("Chemical", "CAS", "PubChem", "ChEMBL", "Activity / assay", "Result", "System", "Evidence type"), *(
                (r["ingredient"], r["cas"], r["pubchem_cid"], r["molecule_chembl_id"],
                 f'{r["activity_id"] or "none"} / {r["assay_chembl_id"] or "none"}',
                 "33 nM IC50" if r["activity_id"] == "12563718" else ("501.2 nM screen" if r["activity_id"] == "5066653" else "not reported"),
                 {"recombinant_human_GABA-A_EBOB_binding": "human GABA-A binding",
                  "human_CYP3A4_inhibitors_and_substrates_screen": "CYP3A4 screen"}.get(r["assay_system"], r["assay_system"] or "not reported"),
                 "exact identity" if r["identity_join"] == "exact_inchikey" else "extract/class context")
                for r in rows
            ))
        case "TAB_PATHWAY":
            go = {}
            for row in read_rows("data/database/quickgo_selected_biological_processes.csv"):
                go.setdefault(row["gene_symbol"], []).append(f'{row["go_id"]} {row["go_name"]}')
            pathways = read_rows("data/database/reactome_selected_gene_pathways.csv")
            functions = {}
            for row in read_rows("experiment/analysis/report_gene_pathway_table.csv"):
                for protein in row["Gene / UniProt protein name / accession"].split("; "):
                    gene = protein.split(" /")[0].strip()
                    functions[gene] = protein
            chemicals = {"SCN1A": "deltamethrin; permethrin", "SCN8A": "deltamethrin; permethrin",
                         "GABRA1": "fipronil", "GABRB3": "fipronil", "CES1": "pyrethrin-class context",
                         "CES2": "pyrethrin-class context", "CYP3A4": "piperonyl butoxide"}
            grouped = {}
            for row in pathways:
                item = grouped.setdefault(row["gene_symbol"], {"gene": row["gene_symbol"], "uniprot": row["uniprot_accession"], "paths": [], "go": []})
                item["paths"].append(f'{row["reactome_stable_id"]} {row["pathway_name"]}')
            for gene, values in go.items():
                grouped.setdefault(gene, {"gene": gene, "uniprot": "", "paths": [], "go": []})["go"] = values
            return (("Protein", "UniProt", "Function", "Related chemical(s)", "Representative Reactome pathways", "Representative GO processes"), *(
                (item["gene"], item["uniprot"], functions.get(item["gene"], "Protein annotation"), chemicals[item["gene"]],
                 "; ".join(dict.fromkeys(item["paths"][:2])), "; ".join(dict.fromkeys(item["go"][:2])))
                for item in sorted(grouped.values(), key=lambda x: x["gene"])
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
