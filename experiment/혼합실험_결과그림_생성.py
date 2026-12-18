"""Recreate the candidate selection table and Symington endpoint figure from committed data."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "experiment" / "output"
OUT.mkdir(exist_ok=True)

with (DATA / "Symington_두조합_측정값.csv").open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 4

fig, axes = plt.subplots(2, 2, figsize=(11.7, 7.8), layout="constrained")
for ax, row in zip(axes.flat, rows):
    pred, obs = float(row["expected_mean"]), float(row["observed_mean"])
    pse, ose = float(row["expected_se"]), float(row["observed_se"])
    ax.bar([0, 1], [pred, obs], color=["#3b6ca8", "#dd8240"], width=0.55)
    ax.errorbar([0, 1], [pred, obs], yerr=[pse, ose], fmt="none", ecolor="#182536", capsize=5, linewidth=1.5)
    ax.set_xticks([0, 1], ["Expected sum", "Observed mix"])
    ax.set_ylim(0, max(pred+pse,obs+ose)*1.35)
    ax.set_ylabel(row["unit"])
    ax.set_title(row["pair"].replace(" + ", " +\n") + " | " + row["endpoint"], fontsize=11)
    ax.text(0.03, 0.96, f'{row["ratio"]}; n={row["n_preparations"]}\nAuthor: {row["author_classification"]}\n{row["expected_vs_observed"]}',
            transform=ax.transAxes, va="top", fontsize=8.7,
            bbox={"facecolor":"white","alpha":0.9,"edgecolor":"#dae1ea","boxstyle":"round,pad=0.4"})
fig.suptitle("Binary pyrethroid mixtures in rat-brain synaptosomes\nSymington et al. 2011, Tables 1–2", fontsize=15, weight="bold")
fig.savefig(OUT / "두조합_예측값과_관측값_비교.png", dpi=220)
fig.savefig(OUT / "두조합_예측값과_관측값_비교.pdf", metadata={"CreationDate": None, "ModDate": None})
plt.close(fig)

with (DATA / "9개_후보조합_선정근거.csv").open(encoding="utf-8-sig", newline="") as f:
    candidates = list(csv.DictReader(f))
assert len(candidates) == 9
assert sum(r["focus_pair"] == "yes" for r in candidates) == 2
assert all(r["raw_pair_case_ids"] == "none" for r in candidates if r["focus_pair"] == "yes")
with (OUT / "9개_후보조합_선정결과.md").open("w", encoding="utf-8") as f:
    f.write("| Candidate pair | Focus? | Original case IDs for exact pair | Evidence and selection reason | Source |\n|---|---|---|---|---|\n")
    for r in candidates:
        f.write(f'| {r["pair"]} | {r["focus_pair"]} | {r["raw_pair_case_ids"]} | {r["reason"]} | {r["source"]} |\n')
print("Verified 4 endpoints and 9 candidate rows; wrote figure and selection summary.")
