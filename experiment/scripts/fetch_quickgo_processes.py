"""Retrieve all human biological-process annotations for seven selected proteins."""

from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

import requests


ROOT = Path(__file__).resolve().parents[2]
TARGETS = ROOT / "data/database/selected_target_context.csv"
OUTPUT = ROOT / "data/database/quickgo_selected_biological_processes.csv"
ENDPOINT = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
FIELDS = (
    "gene_symbol", "uniprot_accession", "go_id", "go_name", "go_aspect",
    "qualifier", "evidence_code", "eco_id", "reference", "assigned_by",
    "annotation_date", "source_url", "accessed_date",
)


def main() -> None:
    with TARGETS.open(encoding="utf-8-sig", newline="") as handle:
        targets = list(csv.DictReader(handle))
    rows = []
    session = requests.Session()
    for target in targets:
        accession = target["uniprot_accession"]
        params = {
            "geneProductId": f"UniProtKB:{accession}", "taxonId": "9606",
            "aspect": "biological_process", "includeFields": "goName",
            "limit": 100, "page": 1,
        }
        response = session.get(ENDPOINT, params=params,
                               headers={"Accept": "application/json"}, timeout=30)
        response.raise_for_status()
        payload = response.json()
        assert payload["pageInfo"]["total"] == 1, (accession, payload["pageInfo"])
        assert payload["numberOfHits"] == len(payload["results"]), accession
        for item in payload["results"]:
            assert item["taxonId"] == 9606 and item["goAspect"] == "biological_process"
            assert item["geneProductId"] == f"UniProtKB:{accession}"
            rows.append((
                target["gene_symbol"], accession, item["goId"], item["goName"],
                item["goAspect"], item.get("qualifier", ""),
                item.get("goEvidence", ""), item.get("evidenceCode", ""),
                item.get("reference", ""), item.get("assignedBy", ""),
                item.get("date", ""), response.url, date.today().isoformat(),
            ))
        print(f"{target['gene_symbol']}: {payload['numberOfHits']} / {len(payload['results'])}")
    assert len(rows) == len({(row[1], row[2], row[6], row[8]) for row in rows})
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(FIELDS)
        writer.writerows(rows)
    print(f"Saved {len(rows)} annotations to {OUTPUT}")


if __name__ == "__main__":
    main()
