"""Run bounded Europe PMC title/abstract searches for psychiatric endpoints."""

import csv
from datetime import date
from pathlib import Path

import requests


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "experiment/analysis/psychiatric_search_screen.csv"
URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
QUERIES = {
    "A_exact_ingredients": '(TITLE_ABS:(deltamethrin OR permethrin) AND TITLE_ABS:fipronil) AND TITLE_ABS:(anxiety OR depression OR psychiatric)',
    "B_exact_ingredients": 'TITLE_ABS:pyrethrins AND TITLE_ABS:"piperonyl butoxide" AND TITLE_ABS:(anxiety OR depression OR psychiatric)',
    "GABRA1_mood_context": 'EXT_ID:14706423',
    "GABRB3_panic_context": 'EXT_ID:24755890',
    "pyrethroid_depressive_context": 'EXT_ID:35904735',
}
INTERPRETATION = {
    "A_exact_ingredients": "screen_returned_records_for_actual_human_psychiatric_endpoint",
    "B_exact_ingredients": "screen_returned_records_for_actual_human_psychiatric_endpoint",
    "GABRA1_mood_context": "human_inherited_haplotype_association_not_chemical_exposure",
    "GABRB3_panic_context": "human_inherited_variant_association_not_chemical_exposure",
    "pyrethroid_depressive_context": "observational_class_metabolite_not_selected_pair",
}


def main() -> None:
    with OUTPUT.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("query_label", "query", "reported_hits", "returned_records", "first_pmids",
                         "endpoint", "accessed_date", "request_url", "interpretation"))
        for label, query in QUERIES.items():
            response = requests.get(URL, params={"query": query, "format": "json", "pageSize": 25}, timeout=30)
            response.raise_for_status()
            payload = response.json()
            records = payload.get("resultList", {}).get("result", [])
            writer.writerow((label, query, payload["hitCount"], len(records),
                             ";".join(str(item.get("id", "")) for item in records[:5]),
                             "anxiety OR depression OR psychiatric", date.today().isoformat(), response.url,
                             INTERPRETATION[label]))
            print(label, payload["hitCount"], len(records))


if __name__ == "__main__":
    main()
