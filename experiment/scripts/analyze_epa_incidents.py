"""Reconcile EPA 2004 Tables 1-6 without silently repairing their group labels."""

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/literature/epa_2004_subgroup_extract.csv"
OUTPUT = ROOT / "experiment/analysis/epa_subgroup_analysis.csv"


def main() -> None:
    with SOURCE.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == 3
    with OUTPUT.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("population", "with_pbo_determined", "without_pbo_determined",
                         "with_pbo_moderate_percent", "without_pbo_moderate_percent",
                         "reported_rate_ratio_recomputed", "approx_with_pbo_moderate_count",
                         "approx_without_pbo_moderate_count", "source_tables"))
        for row in rows:
            with_rate = float(row["with_pbo_moderate_percent"])
            without_rate = float(row["without_pbo_moderate_percent"])
            with_denom = int(row["with_pbo_outcome_determined"])
            without_denom = int(row["without_pbo_outcome_determined"])
            writer.writerow((row["population"], with_denom, without_denom,
                             with_rate, without_rate, f"{with_rate/without_rate:.3f}",
                             f"{with_denom*with_rate/100:.1f}",
                             f"{without_denom*without_rate/100:.1f}", row["source_tables"]))

    with_denom_total = sum(int(r["with_pbo_outcome_determined"]) for r in rows)
    without_denom_total = sum(int(r["without_pbo_outcome_determined"]) for r in rows)
    with_approx_total = sum(int(r["with_pbo_outcome_determined"]) *
                            float(r["with_pbo_moderate_percent"]) / 100 for r in rows)
    without_approx_total = sum(int(r["without_pbo_outcome_determined"]) *
                               float(r["without_pbo_moderate_percent"]) / 100 for r in rows)
    print(f"Tables 1-5: with PBO n={with_denom_total}, approx moderate={with_approx_total:.1f}; "
          f"without PBO n={without_denom_total}, approx moderate={without_approx_total:.1f}")
    print("Table 6 narrative: with PBO n=4532, moderate=479; "
          "without PBO n=7175, moderate=760")
    assert (with_denom_total, without_denom_total) == (7105, 4489)
    assert (with_denom_total, without_denom_total) != (4532, 7175)


if __name__ == "__main__":
    main()
