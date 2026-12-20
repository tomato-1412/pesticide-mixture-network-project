"""Fetch the five pivotal journal citations from Crossref by exact DOI."""

import csv
from pathlib import Path

import requests


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/literature/verified_references.csv"
DOIS = (
    "10.1016/j.tox.2023.153687",
    "10.3390/insects12020154",
    "10.1371/journal.pone.0060929",
    "10.1016/S0045-6535(99)00264-7",
    "10.1016/j.fct.2009.03.015",
)


def main() -> None:
    with OUTPUT.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("doi", "authors_family", "title", "journal", "volume", "pages_or_article",
                         "publication_year", "metadata_source", "accessed_date"))
        for doi in DOIS:
            url = "https://api.crossref.org/works/" + doi
            response = requests.get(url, timeout=30, headers={"Accept": "application/json"})
            response.raise_for_status()
            item = response.json()["message"]
            year = item.get("published", {}).get("date-parts", [[None]])[0][0]
            writer.writerow((doi, ";".join(a.get("family", "") for a in item.get("author", [])),
                             item.get("title", [""])[0], item.get("container-title", [""])[0],
                             item.get("volume", ""), item.get("page", item.get("article-number", "")),
                             year, url, "2026-12-20"))
            print(doi, item.get("title", [""])[0])


if __name__ == "__main__":
    main()
