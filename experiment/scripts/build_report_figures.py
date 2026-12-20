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
    """Show stratified rates and balanced symptoms, flagging source-label conflict."""
    groups = load_csv("experiment/analysis/epa_subgroup_analysis.csv")
    symptoms = {r["symptom"]: r for r in load_csv("data/literature/epa_2004_table6_symptoms.csv")}
    colors = ["#c44e52", "#4c78a8"]
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 4.8), gridspec_kw={"width_ratios": [1.15, 1]}, layout="constrained")
    labels = ["Occupational", "Nonoccupational\n(age 6+)", "Under age 6"]
    x = np.arange(len(groups))
    axes[0].bar(x - 0.18, [float(r["with_pbo_moderate_percent"]) for r in groups],
                width=0.35, color=colors[0], label="With PBO")
    axes[0].bar(x + 0.18, [float(r["without_pbo_moderate_percent"]) for r in groups],
                width=0.35, color=colors[1], label="Without PBO")
    axes[0].set_xticks(x, labels)
    axes[0].set_ylim(0, 29)
    axes[0].set_ylabel("Moderate-or-worse cases (%)")
    axes[0].set_title("EPA Tables 3–5: subgroup rates", weight="bold", fontsize=10)
    axes[0].legend(frameon=False, fontsize=8)

    chosen = ["Dyspnea", "Dermal irritation or pain", "Cough or choking",
              "Throat irritation", "Eye irritation or pain", "Corneal abrasion"]
    ratios = [float(symptoms[name]["reported_ratio"]) for name in chosen]
    y = np.arange(len(chosen))
    axes[1].barh(y, ratios, color=[colors[0] if r >= 1 else colors[1] for r in ratios])
    axes[1].axvline(1, color="#444444", linewidth=1)
    axes[1].set_yticks(y, chosen)
    axes[1].invert_yaxis()
    axes[1].set_xlim(0, 2.2)
    axes[1].set_xlabel("Table 6 source-reported conditional ratio")
    axes[1].set_title("Selected symptoms: both directions", weight="bold", fontsize=10)
    for i, value in enumerate(ratios):
        axes[1].text(value + 0.04, i, f"{value:.2f}", va="center", fontsize=8)
    for ax in axes:
        ax.grid(axis="y" if ax is axes[0] else "x", alpha=0.16)
        ax.set_axisbelow(True)
    fig.suptitle("EPA 1993–1998: Tables 1–5 conflict with Table 6 group totals", weight="bold", fontsize=11)
    fig.savefig(OUT / "figure_c_human_product_outcomes.png", dpi=300, facecolor="white")
    plt.close(fig)


def gene_pathway_figure() -> None:
    """Display the two pathway modules and the inference boundary."""
    fig, ax = plt.subplots(figsize=(8.5, 4.5), layout="constrained")
    ax.set_xlim(0, 8.5)
    ax.set_ylim(0, 4.5)
    ax.axis("off")
    boxes = [
        (0.3, 2.9, 3.6, 1.0, "NaV module: SCN1A / SCN8A\nPyrethroid class context\nReactome 5576892*", "#e7eef5"),
        (4.6, 2.9, 3.6, 1.0, "GABA-A module: GABRA1 / GABRB3\nFipronil binding: activity 12563718\nReactome 977443", "#e7eef5"),
        (0.3, 1.25, 3.6, 0.9, "Observed binary result\nNeuro-2a 24-h viability CI < 1", "#dcebd9"),
        (4.6, 1.25, 3.6, 0.9, "Separate human phenotype\nFipronil-only agitation / seizures", "#fff0d8"),
        (2.4, 0.35, 3.7, 0.7, "Testable pair endpoint: acute neural function", "#e8e4f0"),
    ]
    for x, y, w, h, label, fill in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03",
                                    facecolor=fill, edgecolor="#59636e", linewidth=1))
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=9)
    for start, end in [((2.1, 2.9), (2.1, 2.18)), ((6.4, 2.9), (6.4, 2.18)),
                       ((2.1, 1.25), (3.7, 1.07)), ((6.4, 1.25), (4.8, 1.07))]:
        ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=13,
                                     linewidth=1.3, linestyle="--", color="#a35f17"))
    ax.text(4.25, 4.25, "Separate protein pathways → inferred convergence", ha="center", weight="bold", fontsize=11)
    ax.text(4.25, 0.05, "* Reactome 5576892 is a cardiac depolarisation event; neuronal NaV role is from UniProt.",
            ha="center", va="bottom", fontsize=7.4)
    fig.savefig(OUT / "figure_e_gene_pathway.png", dpi=300, facecolor="white")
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
            "HEALTH ENDPOINT\nRespiratory / skin symptoms\n(EPA totals conflict)",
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
    gene_pathway_figure()
    print("Created five source-bound figures in experiment/figures/")
