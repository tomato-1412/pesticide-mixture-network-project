"""Verify cited journal metadata and PubMed links from Crossref and NCBI."""

import csv
import html
import re
from datetime import date
from pathlib import Path

import requests


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/literature/verified_references.csv"
REFERENCES = (
    ("10.1016/j.tox.2023.153687", "38040083"),
    ("10.3390/insects12020154", "33670293"),
    ("10.1371/journal.pone.0060929", "23613758"),
    ("10.1016/S0045-6535(99)00264-7", "10665420"),
    ("10.1016/j.fct.2009.03.015", "19306908"),
    ("10.1081/clt-200041784", "15641641"),
    ("10.1016/s0006-3223(03)00689-9", "14706423"),
    ("10.1038/npp.2014.92", "24755890"),
    ("10.1007/s11356-022-22203-9", "35904735"),
    ("10.1542/peds.2010-0133", "21300677"),
)
CROSSREF = "https://api.crossref.org/works/{}"
PUBMED_SUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
OUTCOME_EVIDENCE = ROOT / "data/database/selected_outcome_evidence.csv"


def reference_pairs() -> list[tuple[str, str]]:
    """Include later curated outcome studies so a refresh cannot drop them."""
    pairs = list(REFERENCES)
    seen = {doi.casefold() for doi, _ in pairs}
    if OUTCOME_EVIDENCE.is_file():
        with OUTCOME_EVIDENCE.open(encoding="utf-8-sig", newline="") as file:
            for row in csv.DictReader(file):
                doi, pmid = row["doi"].strip(), row["pmid"].strip()
                if doi and pmid and doi.casefold() not in seen:
                    pairs.append((doi, pmid))
                    seen.add(doi.casefold())
    return pairs


def clean_title(value: str) -> str:
    value = re.sub(r"<[^>]+>", "", value)
    return re.sub(r"\s+", " ", html.unescape(value)).strip()


def verify_pubmed_doi(pmid: str, doi: str) -> dict:
    response = requests.get(
        PUBMED_SUMMARY,
        params={"db": "pubmed", "id": pmid, "retmode": "json"},
        timeout=30,
    )
    response.raise_for_status()
    result = response.json()["result"]
    record = result.get(pmid)
    if not record or record.get("error"):
        raise ValueError(f"PubMed record not found for PMID {pmid}")
    linked_dois = {
        item["value"].casefold()
        for item in record.get("articleids", [])
        if item.get("idtype") == "doi"
    }
    if doi.casefold() not in linked_dois:
        raise ValueError(f"DOI {doi} does not match PubMed record {pmid}")
    return record


def publication_year(item: dict) -> str:
    for key in ("published-print", "issued", "published"):
        parts = item.get(key, {}).get("date-parts", [])
        if parts and parts[0]:
            return str(parts[0][0])
    return ""


def main() -> None:
    rows = []
    for doi, pmid in reference_pairs():
        url = CROSSREF.format(doi)
        response = requests.get(
            url,
            timeout=30,
            headers={"Accept": "application/json"},
        )
        response.raise_for_status()
        item = response.json()["message"]
        pubmed_record = verify_pubmed_doi(pmid, doi)
        pubmed_url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
        crossref_authors = [
            " ".join(
                part
                for part in (author.get("given", "").strip(), author.get("family", "").strip())
                if part
            )
            for author in item.get("author", [])
        ]
        pubmed_authors = [author["name"] for author in pubmed_record.get("authors", [])]
        # Some older Crossref records list only the first author. PubMed
        # supplies the complete published author list in abbreviated form.
        authors = "; ".join(
            pubmed_authors if len(pubmed_authors) > len(crossref_authors)
            else crossref_authors
        )
        title = clean_title(item.get("title", [""])[0])
        journal = html.unescape(item.get("container-title", [""])[0])
        if doi.casefold() == "10.1001/archpedi.1988.02150070082031":
            journal = pubmed_record.get("fulljournalname", journal)
        pages = item.get("page", item.get("article-number", ""))
        pubmed_pages = pubmed_record.get("pages", "")
        if not pages or ("-" in pubmed_pages and "-" not in pages):
            pages = pubmed_pages
        rows.append(
            (
                doi,
                pmid,
                authors,
                title,
                journal,
                item.get("volume", ""),
                item.get("issue", ""),
                pages,
                publication_year(item),
                f"Crossref: {url}; PubMed: {pubmed_url}",
                date.today().isoformat(),
            )
        )
        print(f"Verified DOI {doi} against PMID {pmid}")

    with OUTPUT.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
            (
                "doi",
                "pmid",
                "authors_full",
                "title",
                "journal",
                "volume",
                "issue",
                "pages_or_article",
                "publication_year",
                "metadata_source",
                "accessed_date",
            )
        )
        writer.writerows(rows)
    print(f"Saved {len(rows)} verified journal references to {OUTPUT}")


if __name__ == "__main__":
    main()
