"""Fetch the full small Reactome pathway mapping for the seven retained human proteins."""

import csv
from datetime import date
from pathlib import Path

import requests


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/database/reactome_selected_gene_pathways.csv"
GENES = {
    "SCN1A": "P35498", "SCN8A": "Q9UQD0", "GABRA1": "P14867",
    "GABRB3": "P28472", "CES1": "P23141", "CES2": "O00748",
    "CYP3A4": "P08684",
}
BASE = "https://reactome.org/ContentService/data/mapping/UniProt/{}/pathways"


def main() -> None:
    rows = []
    for gene, accession in GENES.items():
        url = BASE.format(accession)
        response = requests.get(url, timeout=30, headers={"Accept": "application/json"})
        response.raise_for_status()
        paths = response.json()
        for item in paths:
            if not item["stId"].startswith("R-HSA-"):
                raise ValueError(f"Unexpected non-human pathway for {gene}: {item['stId']}")
            rows.append((gene, accession, item["stId"], item["displayName"],
                         url, date.today().isoformat(), "protein_to_pathway_mapping_not_chemical_effect"))
        print(f"{gene}: {len(paths)} returned pathways")
    with OUTPUT.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("gene_symbol", "uniprot_accession", "reactome_stable_id",
                         "pathway_name", "request_url", "accessed_date", "inference_limit"))
        writer.writerows(rows)
    print(f"Saved {len(rows)} mappings to {OUTPUT}")


if __name__ == "__main__":
    main()
