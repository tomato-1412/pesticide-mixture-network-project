"""Check the stated co-toxicity factors against extracted primary-study means."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "experiment" / "input" / "pyrethrins_pbo_primary_endpoints.csv"

with SOURCE.open(encoding="utf-8", newline="") as handle:
    rows = list(csv.DictReader(handle))

assert len(rows) == 4
for row in rows:
    a = float(row["pyrethrins_mean"])
    b = float(row["pbo_mean"])
    mixture = float(row["mixture_mean"])
    expected = a + b
    calculated = 100 * (mixture - expected) / expected
    assert abs(expected - float(row["expected_simple_sum"])) < 0.01
    assert abs(calculated - float(row["recomputed_co_toxicity_factor"])) < 0.12
    published = float(row["reported_co_toxicity_factor"])
    print(f'{row["pbo_dose"]}, {row["endpoint"]}: published {published:g}; recalculated {calculated:.1f}')
    if abs(calculated - published) > 0.5:
        print("  FLAG: published factor disagrees with published means and formula")
