"""Create source-bound figures for the insecticide mixture report."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import numpy as np


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "experiment" / "figures"
OUT.mkdir(exist_ok=True)

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})


def load_csv(relative_path: str) -> list[dict[str, str]]:
    with (ROOT / relative_path).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def bmd_figure() -> None:
    rows = load_csv("data/literature/hirano_2023_bmd10.csv")
    names = [row["group"].replace(" + ", " + ") for row in rows]
    estimate = np.array([float(row["bmd10_uM"]) for row in rows])
    lower = np.array([float(row["bmdl10_uM"]) for row in rows])
    upper = np.array([float(row["bmdu10_uM"]) for row in rows])
    y = np.arange(len(rows))
    colors = ["#4c78a8"] * 3 + ["#e45756"] * 2

    fig, ax = plt.subplots(figsize=(8.0, 3.9), layout="constrained")
    for index in range(len(rows)):
        ax.errorbar(
            estimate[index], y[index],
            xerr=[[estimate[index] - lower[index]], [upper[index] - estimate[index]]],
            fmt="o", color=colors[index], ecolor=colors[index],
            capsize=4, markersize=7, linewidth=1.8,
        )
    ax.set_yticks(y, names)
    ax.invert_yaxis()
    ax.set_xscale("log")
    ax.set_xlim(0.2, 35)
    ax.set_xlabel("Reported BMD10 (µM; log scale)")
    ax.set_title("Mouse Neuro-2a viability after 24 h", loc="left", weight="bold")
    ax.grid(axis="x", alpha=0.22)
    fig.savefig(OUT / "figure_a_bmd10.png", dpi=300, facecolor="white")
    plt.close(fig)


def pbo_endpoint_figure() -> None:
    rows = [row for row in load_csv("experiment/input/pyrethrins_pbo_primary_endpoints.csv") if row["pbo_dose"] == "2 ug per insect"]
    assert len(rows) == 2
    rows.sort(key=lambda row: 0 if row["endpoint"] == "knockdown" else 1)
    labels = ["Pyrethrins", "PBO", "Mixture"]
    fields = [("pyrethrins_mean", "pyrethrins_se"), ("pbo_mean", "pbo_se"), ("mixture_mean", "mixture_se")]
    colors = ["#4c78a8", "#72b7b2", "#e45756"]

    fig, axes = plt.subplots(1, 2, figsize=(8.5, 4.0), sharey=True, layout="constrained")
    for ax, row in zip(axes, rows):
        means = [float(row[m]) for m, _ in fields]
        errors = [float(row[e]) for _, e in fields]
        ax.bar(labels, means, yerr=errors, color=colors, capsize=4, width=0.7)
        ax.set_ylim(0, 60)
        ax.set_title(f"{row['endpoint'].capitalize()} at {row['endpoint_time']}", weight="bold")
        ax.grid(axis="y", alpha=0.2)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Affected mosquitoes (%) ± reported SE")
    fig.suptitle("Pyrethrins + 2 µg PBO per mosquito", weight="bold")
    fig.savefig(OUT / "figure_b_mosquito_endpoints.png", dpi=300, facecolor="white")
    plt.close(fig)


def human_product_outcome_figure() -> None:
    """Keep the two EPA denominators separate in adjacent panels."""
    rows = load_csv("data/literature/epa_pyrethrins_pbo_product_outcomes.csv")
    by_name = {row["measure"]: row for row in rows}

    def percentages(row: dict[str, str]) -> tuple[float, float]:
        return (
            100 * int(row["pyrethrins_pbo_count"]) / int(row["pyrethrins_pbo_denominator"]),
            100 * int(row["pyrethrins_only_count"]) / int(row["pyrethrins_only_denominator"]),
        )

    colors = ["#c44e52", "#4c78a8"]
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.7), gridspec_kw={"width_ratios": [0.9, 2.1]}, layout="constrained")

    aggregate = by_name["Moderate or worse outcome"]
    values = percentages(aggregate)
    bars = axes[0].bar(["Pyrethrins\n+ PBO", "Pyrethrins\nonly"], values, color=colors, width=0.65)
    axes[0].set_title("Overall moderate-or-worse\noutcome", weight="bold", fontsize=10)
    axes[0].set_ylim(0, 14)
    axes[0].set_ylabel("Cases (%)")
    for bar, count, denom in zip(bars, [479, 760], [4532, 7175]):
        axes[0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.35,
                     f"{bar.get_height():.1f}%\n({count}/{denom})", ha="center", va="bottom", fontsize=8)

    selected = ["Dyspnea", "Cough or choking", "Skin irritation or pain", "Rash"]
    y = np.arange(len(selected))
    paired = [percentages(by_name[name]) for name in selected]
    bars1 = axes[1].barh(y - 0.18, [x[0] for x in paired], height=0.34, color=colors[0], label="Pyrethrins + PBO (n=479)")
    bars2 = axes[1].barh(y + 0.18, [x[1] for x in paired], height=0.34, color=colors[1], label="Pyrethrins only (n=760)")
    axes[1].set_yticks(y, selected)
    axes[1].invert_yaxis()
    axes[1].set_xlim(0, 34)
    axes[1].set_xlabel("Within moderate-or-worse cases (%)")
    axes[1].set_title("Selected symptoms within that subset", weight="bold", fontsize=10)
    axes[1].legend(frameon=False, fontsize=8, loc="lower right")
    for bars in (bars1, bars2):
        for bar in bars:
            axes[1].text(bar.get_width() + 0.4, bar.get_y() + bar.get_height() / 2,
                         f"{bar.get_width():.1f}", va="center", fontsize=7.5)
    for ax in axes:
        ax.grid(axis="y" if ax is axes[0] else "x", alpha=0.16)
        ax.set_axisbelow(True)
    fig.suptitle("Human reports for pyrethrins products with vs without PBO", weight="bold", fontsize=12)
    fig.savefig(OUT / "figure_c_human_product_outcomes.png", dpi=300, facecolor="white")
    plt.close(fig)


def evidence_chain_figure() -> None:
    """Portrait-friendly comparison with a visible inference boundary."""
    fig, ax = plt.subplots(figsize=(6.2, 5.1), layout="constrained")
    ax.set_xlim(0, 6.2)
    ax.set_ylim(0, 5.1)
    ax.axis("off")
    columns = [
        (1.55, "A  Deltamethrin/Permethrin + Fipronil", [
            "SELECTED\nTwo 1:1 neural-cell pairs",
            "MEASURED\nNeuro-2a viability CI < 1",
            "HEALTH POSSIBILITY\nSeizure-like toxicity\n(fipronil cases)",
            "DECISION\nTest pair neural function",
        ]),
        (4.65, "B  Pyrethrins + PBO", [
            "SELECTED\nEight class product cases",
            "MEASURED\n24-h death ↑; 1-h knockdown ↓",
            "HEALTH POSSIBILITY\nRespiratory / skin symptoms\n(EPA product reports)",
            "DECISION\nCompare actual 1:4 formulation",
        ]),
    ]
    fills = ["#e7eef5", "#dcebd9", "#fff0d8", "#e8e4f0"]
    stages = [3.76, 2.78, 1.80, 0.82]
    for center, heading, cells in columns:
        ax.text(center, 4.68, heading, ha="center", va="center", weight="bold", fontsize=10.2)
        for index, (y, content) in enumerate(zip(stages, cells)):
            box = FancyBboxPatch((center - 1.32, y), 2.64, 0.68,
                                 boxstyle="round,pad=0.015,rounding_size=0.07",
                                 facecolor=fills[index], edgecolor="#57606a", linewidth=1)
            ax.add_patch(box)
            ax.text(center, y + 0.34, content, ha="center", va="center", fontsize=9.6)
            if index < 3:
                arrow = FancyArrowPatch((center, y - 0.03), (center, stages[index + 1] + 0.71),
                                        arrowstyle="-|>", mutation_scale=13, linewidth=1.5,
                                        linestyle="--" if index == 1 else "-",
                                        color="#a35f17" if index == 1 else "#495057")
                ax.add_patch(arrow)
                if index == 1:
                    ax.text(center + 0.50, y - 0.17, "inferred", ha="left", va="center",
                            fontsize=7.7, color="#a35f17")
    ax.text(3.1, 0.27, "Orange dashed steps mark a supported health possibility.",
            ha="center", va="center", fontsize=9, color="#4d4d4d")
    fig.savefig(OUT / "figure_d_evidence_to_decision.png", dpi=300, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    bmd_figure()
    pbo_endpoint_figure()
    human_product_outcome_figure()
    evidence_chain_figure()
    print("Created four source-bound figures in experiment/figures/")
