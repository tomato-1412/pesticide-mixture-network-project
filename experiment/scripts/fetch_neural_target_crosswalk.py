"""Fetch a bounded compound -> human protein/pathway crosswalk for literature audit.

Run from repository root: python experiment/scripts/fetch_neural_target_crosswalk.py
The script records DB annotations. Chemical-to-protein effects must be established
separately from primary experiments; this crosswalk does not assert causation.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import requests


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "database" / "neural_target_crosswalk.json"
COMPOUNDS = (
    "deltamethrin",
    "permethrin",
    "fipronil",
    "imidacloprid",
    "fenvalerate",
    "haloperidol",
)
PROTEINS = {
    "SCN1A": "P35498",
    "SCN2A": "Q99250",
    "SCN8A": "Q9UQD0",
    "GABRA1": "P14867",
    "SLC6A3": "Q01959",
    "DRD2": "P14416",
}


def retrieve(session: requests.Session, url: str) -> dict | list:
    response = session.get(url, timeout=25)
    response.raise_for_status()
    return response.json()


def main() -> None:
    session = requests.Session()
    session.headers["User-Agent"] = "pesticide-mixture-course-project/1.0"
    result = {
        "accessed_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Targeted names and human reviewed protein accessions; not exhaustive. Name lookup does not resolve formulation stereochemistry.",
        "compounds": [],
        "proteins": [],
        "failures": [],
    }

    for name in COMPOUNDS:
        url = (
            "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/"
            f"{name}/property/InChIKey,IUPACName/JSON"
        )
        try:
            properties = retrieve(session, url)["PropertyTable"]["Properties"]
            result["compounds"].append(
                {"name": name, "source": "PubChem PUG REST", "url": url, "returned_count": len(properties), "properties": properties}
            )
        except (requests.RequestException, KeyError, ValueError) as error:
            result["failures"].append({"url": url, "error": str(error)})

    for gene, accession in PROTEINS.items():
        uniprot_url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
        reactome_url = (
            "https://reactome.org/ContentService/data/mapping/UniProt/"
            f"{accession}/pathways"
        )
        record = {"queried_gene": gene, "queried_accession": accession}
        try:
            data = retrieve(session, uniprot_url)
            actual_gene = data["genes"][0]["geneName"]["value"]
            taxon = data["organism"]["taxonId"]
            if actual_gene != gene or taxon != 9606:
                raise ValueError(f"Unexpected UniProt match: {actual_gene}, taxon {taxon}")
            record["uniprot"] = {
                "url": uniprot_url,
                "accession": data["primaryAccession"],
                "gene": actual_gene,
                "taxon_id": taxon,
                "entry_type": data["entryType"],
                "function_comments": [
                    text["value"]
                    for comment in data.get("comments", [])
                    if comment.get("commentType") == "FUNCTION"
                    for text in comment.get("texts", [])
                ],
                "disease_annotations": [
                    {
                        "name": comment["disease"].get("diseaseId"),
                        "accession": comment["disease"].get("diseaseAccession"),
                    }
                    for comment in data.get("comments", [])
                    if comment.get("commentType") == "DISEASE" and comment.get("disease")
                ],
            }
        except (requests.RequestException, KeyError, ValueError) as error:
            result["failures"].append({"url": uniprot_url, "error": str(error)})
        try:
            pathways = retrieve(session, reactome_url)
            human = [p for p in pathways if p.get("speciesName") == "Homo sapiens"]
            record["reactome"] = {
                "url": reactome_url,
                "returned_count": len(pathways),
                "human_count": len(human),
                "human_pathways": [
                    {"st_id": p["stId"], "name": p["displayName"]} for p in human
                ],
            }
        except (requests.RequestException, KeyError, ValueError) as error:
            result["failures"].append({"url": reactome_url, "error": str(error)})
        result["proteins"].append(record)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {OUT}: {len(result['compounds'])} compounds, {len(result['proteins'])} proteins, {len(result['failures'])} failures")


if __name__ == "__main__":
    main()
