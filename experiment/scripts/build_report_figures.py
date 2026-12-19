"""Create the two source-bound report figures from retained CSV data."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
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


if __name__ == "__main__":
    bmd_figure()
    pbo_endpoint_figure()
    print("Created experiment/figures/figure_a_bmd10.png and experiment/figures/figure_b_mosquito_endpoints.png")
