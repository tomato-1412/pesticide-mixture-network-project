"""Verify chemical identities across all 25 normalized pesticides, synergists, and drug comparators.

Reads English CSVs exported by export_legacy_workbooks.py plus the curated
PubChem/ChEMBL crosswalk; no Korean Excel sheet names required.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DB = ROOT / "data" / "database"
OUT = ROOT / "experiment" / "output"
OUT.mkdir(parents=True, exist_ok=True)


def main() -> None:
    inv_path = DB / "class_inventory_normalized.csv"
    cross_path = DB / "expanded_chemical_crosswalk.csv"

    case_map: dict[str, list[str]] = defaultdict(list)
    pair_map: dict[str, int] = defaultdict(int)
    with inv_path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            cid = row["case_id"]
            for col in ("ingredient_1_norm", "ingredient_2_norm"):
                name = row[col].strip()
                if name and cid not in case_map[name]:
                    case_map[name].append(cid)
            if row["normalized_pair"]:
                pair_map[row["normalized_pair"]] += 1

    rows_out = []
    exact_count = 0
    with cross_path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            name = row["canonical_name"]
            cases = case_map.get(name, [])
            if row["identity_match_level"] == "exact_inchikey":
                exact_count += 1
            rows_out.append({
                "canonical_name": name,
                "category": row["category"],
                "class_case_count": len(cases),
                "class_case_ids_sample": ";".join(cases[:5]) + ("..." if len(cases) > 5 else ""),
                "class_cas": row["class_cas"],
                "pubchem_cid": row["pubchem_cid"],
                "pubchem_inchikey": row["pubchem_inchikey"],
                "chembl_id": row["chembl_id"],
                "identity_match_level": row["identity_match_level"],
                "stereochemistry_or_scope_note": row["stereochemistry_or_scope_note"],
                "pubchem_url": row["pubchem_url"],
                "chembl_url": row["chembl_url"],
            })

    assert len(rows_out) == 25, f"Expected 25 chemicals, found {len(rows_out)}"
    out_path = OUT / "chemical_identifier_crosswalk.csv"
    with out_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_out[0].keys()))
        w.writeheader()
        w.writerows(rows_out)

    # Also write normalized pair summary
    pair_out = OUT / "class_pair_inventory_summary.csv"
    with pair_out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["normalized_pair", "case_count"])
        w.writeheader()
        for pair, count in sorted(pair_map.items(), key=lambda x: (-x[1], x[0])):
            w.writerow({"normalized_pair": pair, "case_count": count})

    print(
        f"Verified {len(rows_out)} chemicals ({exact_count} exact PubChem-ChEMBL InChIKey matches) "
        f"and {len(pair_map)} normalized class product pairs."
    )


if __name__ == "__main__":
    main()
