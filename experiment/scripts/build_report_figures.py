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
        (0.3, 2.9, 3.6, 1.0, "NaV module: SCN1A / SCN8A\nGO:0001508 action potential\nPyrethroid class context", "#e7eef5"),
        (4.6, 2.9, 3.6, 1.0, "GABA-A module: GABRA1 / GABRB3\nGO:0051932 GABAergic transmission\nFipronil binding: activity 12563718", "#e7eef5"),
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
    ax.text(4.25, 4.25, "GO process annotations → neural-function hypothesis", ha="center", weight="bold", fontsize=11)
    ax.text(4.25, 0.05, "All four genes share broad GO:0006811 ion transport; no pair-induced pathway response was measured.",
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
            "RESEARCH PRIORITY\nTest pair neural function",
        ]),
        (4.65, "B  Pyrethrins + PBO", [
            "SELECTED\nEight class product cases",
            "MEASURED\n24-h death ↑; 1-h knockdown ↓",
            "SEPARATE NEURAL EVIDENCE\nRat ATPase inhibition ↑\nPyrethrins-only neural injury",
            "RESEARCH PRIORITY\nTest pair neural effects",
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


def interaction_conditions_figure() -> None:
    """Show ratio and endpoint dependence without merging unlike interaction scores."""
    khan = load_csv("data/literature/khan_2013_ratio_ci.csv")
    norris = load_csv("experiment/input/pyrethrins_pbo_primary_endpoints.csv")
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.3), layout="constrained")
    labels = [f"{r['strain'].replace('_', ' ')}\n{r['mixture_order'].replace(' + ', ':')} {r['active_ingredient_ratio']}"
              for r in khan]
    values = [float(r["combination_index"]) for r in khan]
    axes[0].barh(range(4), values, color=["#c44e52" if v > 1 else "#4c78a8" for v in values])
    axes[0].axvline(1, color="#333333", lw=1)
    axes[0].set_yticks(range(4), labels, fontsize=8)
    axes[0].invert_yaxis()
    axes[0].set_xlim(0, 4.4)
    axes[0].set_xlabel("Housefly mortality CI (1 = additive)")
    axes[0].set_title("Deltamethrin + fipronil: ratio changes CI", fontsize=10)
    for i, value in enumerate(values):
        axes[0].text(value + 0.06, i, f"{value:.2f}", va="center", fontsize=8)
    labels = [f"{r['pbo_dose'].split()[0]} µg / {r['endpoint_time']} {r['endpoint']}"
              for r in norris]
    factors = [float(r["recomputed_co_toxicity_factor"]) for r in norris]
    axes[1].barh(range(4), factors,
                 color=["#c44e52" if v > 20 else "#4c78a8" if v < -20 else "#b5a46c"
                        for v in factors])
    axes[1].axvspan(-20, 20, color="#b5a46c", alpha=0.13)
    axes[1].axvline(0, color="#333333", lw=1)
    axes[1].set_yticks(range(4), labels, fontsize=8)
    axes[1].invert_yaxis()
    axes[1].set_xlim(-100, 95)
    axes[1].set_xlabel("Mosquito co-toxicity factor (±20 screening band)")
    axes[1].set_title("Pyrethrins + PBO: time and dose change factor", fontsize=10)
    for i, value in enumerate(factors):
        axes[1].text(value + (3 if value >= 0 else -3), i, f"{value:+.1f}",
                     ha="left" if value >= 0 else "right", va="center", fontsize=8)
    for ax in axes:
        ax.grid(axis="x", alpha=0.2)
        ax.set_axisbelow(True)
    fig.suptitle("Interaction direction depends on the tested condition", weight="bold")
    fig.savefig(OUT / "figure_f_interaction_conditions.png", dpi=300, facecolor="white")
    plt.close(fig)


def mammalian_neural_figure() -> None:
    """Plot only source-reported approximate total-ATPase results for the B pair."""
    rows = load_csv("data/literature/kakko_2000_atpase_extract.csv")
    labels = [f"{r['group']}\n{r['pyrethrin_uM']} µM pyrethrin; {r['pbo_uM']} µM PBO"
              for r in rows]
    fig, ax = plt.subplots(figsize=(8.1, 4.6), layout="constrained")
    for i, row in enumerate(rows):
        low = float(row["total_atpase_inhibition_percent_low"])
        high = float(row["total_atpase_inhibition_percent_high"])
        color = {"pyrethrin plus PBO": "#c44e52", "pyrethrin alone": "#4c78a8",
                 "PBO alone": "#72b7b2"}[row["group"]]
        if high > low:
            ax.plot([low, high], [i, i], color=color, linewidth=7, solid_capstyle="round")
            ax.plot([low, high], [i, i], "o", color=color, markersize=5)
        else:
            ax.plot(low, i, "o", color=color, markersize=9)
    ax.set_yticks(range(len(rows)), labels, fontsize=8.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Reported approximate total ATPase inhibition (%)")
    ax.set_title("Rat cerebral synaptosomes: pyrethrin + PBO neural membrane response",
                 loc="left", weight="bold", fontsize=10)
    ax.grid(axis="x", alpha=0.2)
    fig.savefig(OUT / "figure_g_rat_atpase.png", dpi=300, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    bmd_figure()
    pbo_endpoint_figure()
    human_product_outcome_figure()
    evidence_chain_figure()
    gene_pathway_figure()
    interaction_conditions_figure()
    mammalian_neural_figure()
    print("Created seven source-bound figures in experiment/figures/")
