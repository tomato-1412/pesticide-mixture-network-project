"""Check the stated co-toxicity factors against extracted primary-study means."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "experiment" / "input" / "pyrethrins_pbo_primary_endpoints.csv"
OUTPUT = ROOT / "experiment" / "analysis" / "pbo_co_toxicity_recalculation.csv"

with SOURCE.open(encoding="utf-8", newline="") as handle:
    rows = list(csv.DictReader(handle))

assert len(rows) == 4
derived = []
for row in rows:
    a = float(row["pyrethrins_mean"])
    b = float(row["pbo_mean"])
    mixture = float(row["mixture_mean"])
    expected = a + b
    calculated = 100 * (mixture - expected) / expected
    assert abs(expected - float(row["expected_simple_sum"])) < 0.01
    assert abs(calculated - float(row["recomputed_co_toxicity_factor"])) < 0.12
    published = float(row["reported_co_toxicity_factor"])
    derived.append((row["pbo_dose"], row["endpoint_time"], row["endpoint"],
                    a, b, mixture, f"{expected:.1f}", f"{published:.1f}",
                    f"{calculated:.1f}", "discrepancy" if abs(calculated-published) > 0.5 else "rounding agreement"))
    print(f'{row["pbo_dose"]}, {row["endpoint"]}: published {published:g}; recalculated {calculated:.1f}')
    if abs(calculated - published) > 0.5:
        print("  FLAG: published factor disagrees with published means and formula")

with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
    writer = csv.writer(handle)
    writer.writerow(("pbo_dose", "time", "endpoint", "pyrethrins_mean_percent", "pbo_mean_percent",
                     "mixture_mean_percent", "simple_sum_percent", "paper_factor", "recomputed_factor",
                     "comparison"))
    writer.writerows(derived)
