"""Generate Symington 2011 (Fig. 1) and Pyrethrins + PBO divergence (Fig. 2) charts."""
from __future__ import annotations

import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "experiment" / "input"
OUT = ROOT / "experiment" / "output"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#4a5568",
    "axes.linewidth": 0.8,
})


def build_symington_figure() -> None:
    with (DATA / "symington_pair_endpoints.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 4

    fig, axes = plt.subplots(2, 2, figsize=(10.5, 6.6), layout="constrained")
    for ax, row in zip(axes.flat, rows):
        pred, obs = float(row["expected_mean"]), float(row["observed_mean"])
        pse, ose = float(row["expected_se"]), float(row["observed_se"])
        is_sig = "p<0.05" in row["expected_vs_observed"]
        obs_color = "#c0392b" if is_sig else "#dd8240"
        bars = ax.bar([0, 1], [pred, obs], color=["#2b5c8f", obs_color], width=0.52, zorder=3)
        ax.errorbar([0, 1], [pred, obs], yerr=[pse, ose], fmt="none",
                    ecolor="#1a202c", capsize=5, linewidth=1.4, zorder=4)
        ax.set_xticks([0, 1], ["Expected sum\n(additive)", "Observed\nmixture"], fontsize=9)
        ymax = max(pred + pse, obs + ose) * 1.42
        ax.set_ylim(0, ymax)
        ax.grid(axis="y", color="#e2e8f0", linewidth=0.7, zorder=0)
        ax.set_ylabel(row["unit"], fontsize=9)
        ax.set_title(f"{row['pair']}\n{row['endpoint']} (ratio {row['ratio']}, n={row['n_preparations']})",
                     fontsize=10, fontweight="bold", color="#0e2a47")
        for bar, val, se in zip(bars, [pred, obs], [pse, ose]):
            ax.text(bar.get_x() + bar.get_width() / 2, val + se + ymax * 0.025,
                    f"{val:.1f}±{se:.1f}", ha="center", va="bottom", fontsize=8.2, color="#1a202c")
        badge = "Less-than-additive (p<0.05)" if is_sig else "Author: additive (no sig. departure)"
        badge_bg = "#fde8e8" if is_sig else "#edf2f7"
        badge_ec = "#c0392b" if is_sig else "#a0aec0"
        ax.text(0.5, 0.96, badge, transform=ax.transAxes, ha="center", va="top",
                fontsize=8.2, fontweight="bold" if is_sig else "normal",
                color="#7f1d1d" if is_sig else "#2d3748",
                bbox={"facecolor": badge_bg, "edgecolor": badge_ec, "boxstyle": "round,pad=0.3"})

    fig.suptitle("Symington et al. 2011: Binary pyrethroid mixtures in rat-brain synaptosomes\n"
                 "(Mean ± SE; n = preparations, 8 replicates each)",
                 fontsize=12.5, fontweight="bold", color="#0e2a47")
    fig.savefig(OUT / "mixture_response_comparison.png", dpi=220)
    fig.savefig(OUT / "mixture_response_comparison.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


def build_pyrethrins_pbo_figure() -> None:
    with (DATA / "pyrethrins_pbo_primary_endpoints.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 4

    labels = [
        f"{r['pbo_dose'].replace(' per insect', '')}\n{r['endpoint']} ({r['endpoint_time']})"
        for r in rows
    ]
    a_vals = [float(r["pyrethrins_mean"]) for r in rows]
    b_vals = [float(r["pbo_mean"]) for r in rows]
    exp_vals = [float(r["expected_simple_sum"]) for r in rows]
    mix_vals = [float(r["mixture_mean"]) for r in rows]
    mix_se = [float(r["mixture_se"]) for r in rows]
    pub_cf = [float(r["reported_co_toxicity_factor"]) for r in rows]
    calc_cf = [float(r["recomputed_co_toxicity_factor"]) for r in rows]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.7), layout="constrained",
                                   gridspec_kw={"width_ratios": [1.3, 1.0]})

    x = np.arange(len(labels))
    w = 0.25
    ax1.bar(x - w, a_vals, w, label="Pyrethrins alone", color="#718096", zorder=3)
    ax1.bar(x, b_vals, w, label="PBO alone", color="#a0aec0", zorder=3)
    ax1.bar(x + w, mix_vals, w, yerr=mix_se, capsize=3,
            label="Pyrethrins + PBO mix (±SE)", color="#2b5c8f", zorder=3)
    ax1.scatter(x + w, exp_vals, color="#c0392b", marker="_", s=260, linewidths=2.6,
                zorder=5, label="Expected simple sum (A+B)")
    ax1.set_xticks(x, labels, fontsize=8.3)
    ax1.set_ylabel("Response (%)", fontsize=9.5)
    ax1.set_ylim(0, 102)
    ax1.grid(axis="y", color="#e2e8f0", linewidth=0.7, zorder=0)
    ax1.set_title("A. Observed vs. expected response (Aedes aegypti)", fontsize=10.5, fontweight="bold", color="#0e2a47")
    ax1.legend(fontsize=7.8, frameon=True, facecolor="white", edgecolor="#cbd5e0", loc="upper left")

    # Panel B: co-toxicity factor (published vs recalculated)
    y = np.arange(len(labels))
    h = 0.34
    ax2.axvspan(-20, 20, color="#edf2f7", alpha=0.9, zorder=0, label="Additive band (−20 to +20)")
    ax2.axvline(0, color="#4a5568", linewidth=0.8, zorder=1)
    ax2.barh(y + h / 2, calc_cf, h, label="Recalculated factor", color="#2b6cb0", zorder=3)
    ax2.barh(y - h / 2, pub_cf, h, label="Printed factor (paper)", color="#dd6b20", zorder=3)
    for i, (rc, pc) in enumerate(zip(calc_cf, pub_cf)):
        ax2.text(rc + (3 if rc >= 0 else -3), y[i] + h / 2, f"{rc:+.1f}",
                 va="center", ha="left" if rc >= 0 else "right", fontsize=7.6, color="#1a365d")
        if abs(rc - pc) > 1:
            ax2.text(pc - 3, y[i] - h / 2, f"{pc:+.0f}*",
                     va="center", ha="right", fontsize=7.6, fontweight="bold", color="#9c4221")
        else:
            ax2.text(pc + (3 if pc >= 0 else -3), y[i] - h / 2, f"{pc:+.1f}",
                     va="center", ha="left" if pc >= 0 else "right", fontsize=7.6, color="#7b341e")
    ax2.set_yticks(y, [l.replace("\n", " | ") for l in labels], fontsize=8.0)
    ax2.set_xlim(-148, 105)
    ax2.set_xlabel("Co-toxicity factor = 100 × (Mix − Exp) / Exp", fontsize=8.8)
    ax2.set_title("B. Endpoint divergence & arithmetic audit", fontsize=10.5, fontweight="bold", color="#0e2a47")
    ax2.legend(fontsize=7.5, frameon=True, facecolor="white", edgecolor="#cbd5e0", loc="upper left")
    ax2.text(0.99, 0.02, "*Printed −115 disagrees with\nmeans (recalc: −68.3)",
             transform=ax2.transAxes, ha="right", va="bottom", fontsize=7.2, color="#9c4221",
             bbox={"facecolor": "#fffaf0", "edgecolor": "#dd6b20", "boxstyle": "round,pad=0.25"})

    fig.suptitle("Pyrethrins + PBO (Norris & Bloomquist 2021): Opposite directions by endpoint",
                 fontsize=12.5, fontweight="bold", color="#0e2a47")
    fig.savefig(OUT / "pyrethrins_pbo_divergence.png", dpi=220)
    plt.close(fig)


def build_screening_summary() -> None:
    with (DATA / "candidate_pair_screening.csv").open(encoding="utf-8-sig", newline="") as f:
        candidates = list(csv.DictReader(f))
    assert len(candidates) == 9
    assert sum(r["focus_pair"] == "yes" for r in candidates) == 2
    assert all(r["raw_pair_case_ids"] == "none" for r in candidates if r["focus_pair"] == "yes")
    with (OUT / "candidate_pair_screening_summary.md").open("w", encoding="utf-8") as f:
        f.write("# Historical nine-pair screening table\n\n")
        f.write("Preserved for traceability. For the final expanded multi-axis evidence comparison, see `neural_candidate_evidence_summary.md`.\n\n")
        f.write("| Candidate pair | Historical focus? | Original case IDs | Screening note | Source |\n|---|---|---|---|---|\n")
        for r in candidates:
            f.write(f'| {r["pair"]} | {r["focus_pair"]} | {r["raw_pair_case_ids"]} | {r["reason"]} | {r["source"]} |\n')


def main() -> None:
    build_symington_figure()
    build_pyrethrins_pbo_figure()
    build_screening_summary()
    print("Generated Symington Fig. 1, Pyrethrins+PBO Fig. 2, and legacy screening summary.")


if __name__ == "__main__":
    main()
