"""Build unified chemical-target-pathway-outcome network and generate Figures 3-6.

Uses committed offline CSVs only; computes graph metrics via NetworkX and outputs:
  - experiment/output/network_edges.csv
  - experiment/output/network_summary.json
  - experiment/output/mixture_mechanism_network.png       (Fig. 3)
  - experiment/output/chembl_human_bioactivity_profile.png (Fig. 4)
  - experiment/output/candidate_evidence_matrix.png       (Fig. 5)
  - experiment/output/individual_susceptibility_exposure.png (Fig. 6)
"""
from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DB = ROOT / "data" / "database"
INP = ROOT / "experiment" / "input"
OUT = ROOT / "experiment" / "output"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#4a5568",
    "axes.linewidth": 0.8,
})


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def build_network_edges() -> tuple[list[dict[str, str]], dict]:
    edges: list[dict[str, str]] = []

    def add(src: str, src_t: str, dst: str, dst_t: str, rel: str, ev: str, src_ref: str) -> None:
        edges.append({
            "source": src,
            "source_type": src_t,
            "target": dst,
            "target_type": dst_t,
            "relation": rel,
            "evidence_level": ev,
            "source_ref": src_ref,
        })

    # 1. Chemical -> Target/Enzyme from ChEMBL verified human bioactivities
    bio_rows = load_csv(DB / "chembl_cross_class_bioactivity.csv")
    seen_chem_target: set[tuple[str, str]] = set()
    for r in bio_rows:
        chem = r["chemical"].replace("Piperonyl butoxide (PBO)", "PBO")
        tgt = r["target_label"]
        if (chem, tgt) in seen_chem_target:
            continue
        seen_chem_target.add((chem, tgt))
        tgt_type = "enzyme" if tgt.startswith("CYP") or tgt.startswith("CES") else "target"
        add(
            chem, "chemical", tgt, tgt_type,
            f"{r['standard_type']}={r['standard_value_nM']} nM (p={r['pchembl_value']})",
            "chembl_human_bioactivity", r["chembl_id"],
        )

    # 2. Well-established pyrethroid & drug literature/curated links (labeled explicitly!)
    lit_edges = [
        ("Deltamethrin", "NaV_brain", "gating_prolongation", "literature_pd", "PMID 17294162; OECD AOP 442"),
        ("Permethrin", "NaV_brain", "gating_prolongation", "chembl_curated_moa", "CHEMBL1525; Cao 2011"),
        ("Lambda-cyhalothrin", "NaV_brain", "gating_prolongation", "literature_pd", "OECD AOP 442; Symington 2011"),
        ("Fenvalerate", "NaV_brain", "gating_prolongation", "literature_pd", "Mandhane & Chopde 1997"),
        ("Deltamethrin", "CACNA1B", "channel_lead", "literature_pd", "UniProt Q02294; PMID 17294162"),
        ("Deltamethrin", "SLC6A3", "dev_expression_shift", "literature_pd", "Richardson 2015; Pitzer 2021"),
        ("Methamphetamine", "SLC6A3", "substrate_reversal", "literature_pd", "Monoamine pharmacology"),
        ("Deltamethrin", "CES1", "primary_hydrolysis_98pct", "literature_metabolism", "Hedges 2019 (PMID 29779438)"),
        ("Permethrin", "CES1", "primary_hydrolysis_90-99pct", "literature_metabolism", "Hedges 2019 (PMID 29779438)"),
        ("Deltamethrin", "CYP2C19", "oxidative_metabolism", "literature_metabolism", "Hedges 2019 (PMID 29779438)"),
        ("Permethrin", "CYP2C19", "oxidative_metabolism", "literature_metabolism", "Hedges 2019 (PMID 29779438)"),
        ("Deltamethrin", "CYP2B6", "oxidative_metabolism", "literature_metabolism", "Hedges 2019 (PMID 29779438)"),
        ("Permethrin", "CYP2B6", "oxidative_metabolism", "literature_metabolism", "Hedges 2019 (PMID 29779438)"),
        ("Deltamethrin", "CYP3A4", "minor_oxidation", "literature_metabolism", "Hedges 2019 (PMID 29779438)"),
        ("Permethrin", "CYP3A4", "minor_oxidation", "literature_metabolism", "Hedges 2019 (PMID 29779438)"),
        ("Cocaine", "CES1", "ester_hydrolysis", "literature_metabolism", "UniProt P23141; PK literature"),
        ("Cocaine", "CYP3A4", "oxidative_metabolism", "literature_metabolism", "PK literature"),
        ("Methamphetamine", "CYP2D6", "oxidative_metabolism", "literature_metabolism", "PK literature"),
        ("Methamphetamine", "CYP2B6", "oxidative_metabolism", "literature_metabolism", "PK literature"),
        ("PBO", "CYP3A4", "mechanism_based_inhibition", "chembl_curated_moa", "CHEMBL1201131; EPA PBO RED"),
    ]
    for chem, tgt, rel, ev, ref in lit_edges:
        tgt_type = "enzyme" if tgt.startswith("CYP") or tgt.startswith("CES") else "target"
        if (chem, tgt) not in seen_chem_target:
            seen_chem_target.add((chem, tgt))
            add(chem, "chemical", tgt, tgt_type, rel, ev, ref)

    # 3. Target/Enzyme -> Pathway / Key Event (Reactome / OECD AOP / Hirano 2023)
    tp_edges = [
        ("NaV_brain", "target", "Action Potential / AOP 442", "pathway", "mediates_depolarization", "database_annotation", "UniProt SCN1A/2A/8A; OECD AOP 442"),
        ("CACNA1B", "target", "Presynaptic Ca2+ & Glutamate", "pathway", "vesicle_release_context", "database_annotation", "UniProt Q02294; R-RNO-112308"),
        ("GABA_A_channel", "target", "Inhibitory GABA Signaling", "pathway", "fast_inhibition", "database_annotation", "Reactome R-HSA-977443"),
        ("GABA_A_a1b3g2", "target", "Inhibitory GABA Signaling", "pathway", "fast_inhibition", "database_annotation", "Reactome R-HSA-977443"),
        ("SLC6A3", "target", "Dopamine Signaling", "pathway", "synaptic_clearance", "database_annotation", "Reactome R-HSA-379401"),
        ("DRD2", "target", "Dopamine Signaling", "pathway", "receptor_signaling", "database_annotation", "Reactome R-HSA-9654054"),
        ("HTR2A", "target", "Serotonin & GPCR Signaling", "pathway", "receptor_signaling", "database_annotation", "UniProt P28223"),
        ("ADRA2A", "target", "Serotonin & GPCR Signaling", "pathway", "adrenergic_modulation", "database_annotation", "UniProt P08913"),
        ("OPRM1", "target", "Opioid & Reward Circuit", "pathway", "gpcr_inhibition", "database_annotation", "UniProt P35372"),
        ("TAAR1", "target", "Dopamine Signaling", "pathway", "monoamine_modulation", "database_annotation", "ChEMBL CHEMBL5857"),
        ("CES1", "enzyme", "Xenobiotic Clearance (PK)", "pathway", "ester_hydrolysis", "database_annotation", "UniProt P23141; Hedges 2019"),
        ("CYP2C19", "enzyme", "Xenobiotic Clearance (PK)", "pathway", "phase1_oxidation", "database_annotation", "UniProt P33261; Hedges 2019"),
        ("CYP2B6", "enzyme", "Xenobiotic Clearance (PK)", "pathway", "phase1_oxidation", "database_annotation", "UniProt P20813; Hedges 2019"),
        ("CYP3A4", "enzyme", "Xenobiotic Clearance (PK)", "pathway", "phase1_oxidation", "database_annotation", "UniProt P08684; Reactome"),
        ("CYP2D6", "enzyme", "Xenobiotic Clearance (PK)", "pathway", "phase1_oxidation", "database_annotation", "UniProt P10635; Reactome"),
        ("CYP1A2", "enzyme", "Xenobiotic Clearance (PK)", "pathway", "phase1_oxidation", "database_annotation", "UniProt P05177; Reactome"),
    ]
    for s, st, d, dt, rel, ev, ref in tp_edges:
        add(s, st, d, dt, rel, ev, ref)

    # 4. Pathway -> Adverse Outcome / Disease Context (explicitly tagged as context, not direct human proof)
    po_edges = [
        ("Action Potential / AOP 442", "Seizure / Cognitive Context", "genetic_or_aop_context", "OECD AOP 442; SCN1A/8A DI-*"),
        ("Action Potential / AOP 442", "Mitochondrial/Autophagy KEs", "literature_pd", "Hirano 2021/2023 (Neuro-2a)"),
        ("Inhibitory GABA Signaling", "Seizure / Cognitive Context", "genetic_disease_context", "GABRA1 DI-00299/DI-03086"),
        ("Inhibitory GABA Signaling", "Mitochondrial/Autophagy KEs", "literature_pd", "Hirano 2023 (abstract)"),
        ("Presynaptic Ca2+ & Glutamate", "Seizure / Cognitive Context", "database_annotation", "Symington 2011 context"),
        ("Dopamine Signaling", "Motor EPS / Catalepsy Risk", "genetic_or_animal_context", "Mandhane 1997; Richardson 2015"),
        ("Dopamine Signaling", "Psychiatric / ADHD Context", "genetic_disease_context", "SLC6A3/DRD2; Pitzer 2021"),
        ("Serotonin & GPCR Signaling", "Psychiatric / ADHD Context", "database_annotation", "Antipsychotic pharmacology"),
        ("Opioid & Reward Circuit", "Psychiatric / ADHD Context", "database_annotation", "Mesolimbic reward axis"),
        ("Xenobiotic Clearance (PK)", "Elevated Internal Dose (PK)", "literature_metabolism", "Hedges 2019; EPA PBO RED"),
        ("Elevated Internal Dose (PK)", "Motor EPS / Catalepsy Risk", "database_annotation", "CYP2D6/3A4 phenoconversion"),
        ("Elevated Internal Dose (PK)", "Seizure / Cognitive Context", "database_annotation", "Prolonged NaV/CNS exposure"),
    ]
    for s, d, ev, ref in po_edges:
        add(s, "pathway", d, "outcome", "contributes_or_context", ev, ref)

    # Save edges CSV
    edge_path = OUT / "network_edges.csv"
    with edge_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(edges[0].keys()))
        w.writeheader()
        w.writerows(edges)

    # Build NetworkX graph & summary metrics
    G = nx.DiGraph()
    for e in edges:
        G.add_node(e["source"], node_type=e["source_type"])
        G.add_node(e["target"], node_type=e["target_type"])
        G.add_edge(e["source"], e["target"], evidence_level=e["evidence_level"], relation=e["relation"])

    # Compute top hub nodes (total degree) among targets & enzymes
    target_hubs = sorted(
        [(n, G.degree(n), G.nodes[n]["node_type"]) for n in G.nodes if G.nodes[n]["node_type"] in {"target", "enzyme"}],
        key=lambda x: (-x[1], x[0]),
    )
    ev_counts = Counter(e["evidence_level"] for e in edges)
    node_type_counts = Counter(nx.get_node_attributes(G, "node_type").values())

    summary = {
        "total_nodes": G.number_of_nodes(),
        "total_edges": G.number_of_edges(),
        "node_counts_by_type": dict(node_type_counts),
        "edge_counts_by_evidence": dict(ev_counts),
        "top_shared_hubs": [
            {"node": n, "degree": deg, "type": t} for n, deg, t in target_hubs[:8]
        ],
    }
    (OUT / "network_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return edges, summary


def plot_fig3_network(edges: list[dict[str, str]]) -> None:
    """Crisp 4-layer Chemical -> Target/Enzyme -> Pathway -> Outcome diagram."""
    chems_order = [
        ("Deltamethrin", "#1e4e8c"),
        ("Permethrin", "#1e4e8c"),
        ("Lambda-cyhalothrin", "#1e4e8c"),
        ("Fenvalerate", "#2b6cb0"),
        ("PBO", "#b7791f"),
        ("Fipronil", "#2f855a"),
        ("Haloperidol", "#6b46c1"),
        ("Chlorpromazine", "#6b46c1"),
        ("Risperidone", "#6b46c1"),
        ("Clozapine", "#6b46c1"),
        ("Cocaine", "#c05621"),
        ("Methamphetamine", "#c05621"),
        ("Morphine", "#c05621"),
    ]
    targets_order = [
        ("NaV_brain", "#2b5c8f"),
        ("CACNA1B", "#2b5c8f"),
        ("GABA_A_channel", "#2f855a"),
        ("SLC6A3", "#6b46c1"),
        ("DRD2", "#6b46c1"),
        ("HTR2A", "#6b46c1"),
        ("ADRA2A", "#6b46c1"),
        ("OPRM1", "#c05621"),
        ("CES1", "#b7791f"),
        ("CYP2C19", "#b7791f"),
        ("CYP2B6", "#b7791f"),
        ("CYP3A4", "#b7791f"),
        ("CYP2D6", "#b7791f"),
    ]
    pathways_order = [
        ("Action Potential / AOP 442", "#2b5c8f"),
        ("Presynaptic Ca2+ & Glutamate", "#2b5c8f"),
        ("Inhibitory GABA Signaling", "#2f855a"),
        ("Dopamine Signaling", "#6b46c1"),
        ("Serotonin & GPCR Signaling", "#6b46c1"),
        ("Opioid & Reward Circuit", "#c05621"),
        ("Xenobiotic Clearance (PK)", "#b7791f"),
    ]
    outcomes_order = [
        ("Seizure / Cognitive Context", "#9b2c2c"),
        ("Mitochondrial/Autophagy KEs", "#9b2c2c"),
        ("Motor EPS / Catalepsy Risk", "#553c9a"),
        ("Psychiatric / ADHD Context", "#553c9a"),
        ("Elevated Internal Dose (PK)", "#975a16"),
    ]

    # Map GABA_A_a1b3g2 -> GABA_A_channel for clean visual display
    def map_node(n: str) -> str:
        return "GABA_A_channel" if n == "GABA_A_a1b3g2" else n

    pos: dict[str, tuple[float, float]] = {}
    node_colors: dict[str, str] = {}

    def layout_col(items: list[tuple[str, str]], x: float, y_top: float = 0.89, y_bot: float = 0.06) -> None:
        ys = np.linspace(y_top, y_bot, len(items))
        for (name, col), y in zip(items, ys):
            pos[name] = (x, float(y))
            node_colors[name] = col

    layout_col(chems_order, 0.09)
    layout_col(targets_order, 0.36)
    layout_col(pathways_order, 0.65, 0.85, 0.10)
    layout_col(outcomes_order, 0.91, 0.81, 0.14)

    fig, ax = plt.subplots(figsize=(12.2, 7.2), layout="constrained")
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0.0, 1.06)
    ax.axis("off")

    # Column headers
    headers = [
        (0.09, "1. Chemicals\n(Class / Ext / Drugs)"),
        (0.36, "2. Human Targets &\nMetabolic Enzymes"),
        (0.65, "3. Reactome / AOP\nPathways"),
        (0.91, "4. Phenotypes &\nSusceptibility Context"),
    ]
    for x, label in headers:
        ax.text(x, 1.035, label, ha="center", va="top", fontsize=9.2, fontweight="bold", color="#0e2a47")

    drawn: set[tuple[str, str]] = set()
    for e in edges:
        u, v = map_node(e["source"]), map_node(e["target"])
        if u not in pos or v not in pos or (u, v) in drawn:
            continue
        drawn.add((u, v))
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        ev = e["evidence_level"]
        if ev in {"chembl_human_bioactivity", "chembl_curated_moa"}:
            ls, lw, alpha, col = "-", 1.35, 0.65, "#2c5282"
        elif ev in {"literature_pd", "literature_metabolism"}:
            ls, lw, alpha, col = "-", 1.15, 0.52, "#b7791f"
        else:
            ls, lw, alpha, col = "--", 0.95, 0.45, "#718096"
        ax.annotate(
            "", xy=(x2 - 0.055, y2), xytext=(x1 + 0.055, y1),
            arrowprops={"arrowstyle": "-", "color": col, "lw": lw, "ls": ls, "alpha": alpha,
                        "shrinkA": 0, "shrinkB": 0},
            zorder=1,
        )

    # Draw node boxes
    widths = {0.09: 0.135, 0.36: 0.125, 0.65: 0.175, 0.91: 0.155}
    for name, (x, y) in pos.items():
        w = widths[x]
        h = 0.044 if x in (0.09, 0.36) else 0.062
        box = mpatches.FancyBboxPatch(
            (x - w / 2, y - h / 2), w, h,
            boxstyle="round,pad=0.005,rounding_size=0.008",
            facecolor=node_colors[name], edgecolor="white", linewidth=1.0, zorder=3,
        )
        ax.add_patch(box)
        disp = name.replace("_", " ").replace("GABA A channel", "GABA-A receptor").replace("NaV brain", "NaV (brain)")
        ax.text(x, y, disp, ha="center", va="center", color="white",
                fontsize=7.3 if x in (0.09, 0.36) else 7.4, fontweight="bold", zorder=4)

    # Legend strip at bottom
    legend_handles = [
        mpatches.Patch(color="#1e4e8c", label="Class pyrethroid"),
        mpatches.Patch(color="#b7791f", label="PBO / CYP & CES enzymes"),
        mpatches.Patch(color="#2f855a", label="External: Fipronil / GABA-A"),
        mpatches.Patch(color="#6b46c1", label="Antipsychotics / monoamine"),
        mpatches.Patch(color="#c05621", label="Narcotics / stimulants"),
        mpatches.Patch(color="#9b2c2c", label="Context outcome (not human causation)"),
    ]
    line_handles = [
        plt.Line2D([0], [0], color="#2c5282", lw=1.4, ls="-", label="ChEMBL human bioactivity / MoA"),
        plt.Line2D([0], [0], color="#b7791f", lw=1.2, ls="-", label="Literature PD / PK metabolism"),
        plt.Line2D([0], [0], color="#718096", lw=1.0, ls="--", label="DB annotation / genetic context"),
    ]
    ax.legend(handles=legend_handles + line_handles, loc="lower center",
              bbox_to_anchor=(0.5, -0.015), ncol=5, fontsize=7.2, frameon=True,
              facecolor="#f8fafc", edgecolor="#cbd5e0")

    fig.suptitle("Multi-Layer Mixture Network: Pesticides, Psychotropics, Metabolic Bottlenecks & Context Outcomes",
                 fontsize=12.5, fontweight="bold", color="#0e2a47")
    fig.savefig(OUT / "mixture_mechanism_network.png", dpi=220)
    plt.close(fig)


def plot_fig4_chembl_profile() -> None:
    """Two-panel figure: A) cross-class pChEMBL heatmap; B) 95 audited human-target records."""
    bio_rows = load_csv(DB / "chembl_cross_class_bioactivity.csv")
    chem_order = [
        "Deltamethrin", "Permethrin", "PBO", "Fipronil", "Imidacloprid",
        "Haloperidol", "Chlorpromazine", "Risperidone", "Clozapine",
        "Cocaine", "Methamphetamine", "Morphine",
    ]
    tgt_order = [
        "NaV_brain", "GABA_A_channel", "nAChR_a4b2", "ADRA2A", "CNR1",
        "DRD2", "HTR2A", "SLC6A3", "OPRM1", "CYP3A4", "CYP2D6", "CYP2C19", "CYP1A2",
    ]
    mat = np.full((len(chem_order), len(tgt_order)), np.nan)
    for r in bio_rows:
        c = r["chemical"].replace("Piperonyl butoxide (PBO)", "PBO")
        t = r["target_label"]
        if c in chem_order and t in tgt_order:
            i, j = chem_order.index(c), tgt_order.index(t)
            val = float(r["pchembl_value"])
            if np.isnan(mat[i, j]) or val > mat[i, j]:
                mat[i, j] = val

    # Panel B data: 95 audited records
    rev_rows = load_csv(DB / "chembl_human_activities_reviewed.csv")
    ings = ["Permethrin", "Deltamethrin", "d-Phenothrin"]
    statuses = ["screening_signal", "inconclusive", "above_top_conc", "inactive"]
    status_labels = {
        "screening_signal": "Screening signal\n(needs follow-up)",
        "inconclusive": "Inconclusive",
        "above_top_conc": "> Top conc.\n(not active)",
        "inactive": "Inactive / neg.",
    }
    status_colors = {
        "screening_signal": "#2b6cb0",
        "inconclusive": "#dd6b20",
        "above_top_conc": "#a0aec0",
        "inactive": "#cbd5e0",
    }
    counts = {s: [sum(1 for r in rev_rows if r["ingredient"] == ing and r["review_status"] == s) for ing in ings] for s in statuses}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.1), layout="constrained",
                                   gridspec_kw={"width_ratios": [1.85, 1.0]})
    fig.get_layout_engine().set(w_pad=0.18, wspace=0.06)

    tgt_labels = {
        "NaV_brain": "NaV\n(brain)",
        "GABA_A_channel": "GABA-A\nchannel",
        "nAChR_a4b2": "nAChR\nα4β2",
    }
    cmap = matplotlib.colormaps["YlGnBu"].copy()
    cmap.set_bad(color="#f1f5f9")
    im = ax1.imshow(mat, cmap=cmap, vmin=4.0, vmax=10.0, aspect="auto")
    ax1.set_xticks(range(len(tgt_order)), [tgt_labels.get(t, t) for t in tgt_order], fontsize=7.8, rotation=35, ha="right")
    ax1.set_yticks(range(len(chem_order)), chem_order, fontsize=8.4)
    for i in range(len(chem_order)):
        for j in range(len(tgt_order)):
            if not np.isnan(mat[i, j]):
                txt_col = "white" if mat[i, j] >= 7.2 else "#1a202c"
                ax1.text(j, i, f"{mat[i, j]:.1f}", ha="center", va="center", fontsize=6.9, color=txt_col, fontweight="bold")
    # Divider lines separating chemical groups and target roles
    ax1.axhline(4.5, color="#1a202c", lw=1.0, ls="--", alpha=0.6)
    ax1.axhline(8.5, color="#1a202c", lw=1.0, ls="--", alpha=0.6)
    ax1.axvline(8.5, color="#b7791f", lw=1.2, ls="--", alpha=0.8)
    cbar = fig.colorbar(im, ax=ax1, shrink=0.85, pad=0.02)
    cbar.set_label("Best human pChEMBL (−log10 M)", fontsize=8.2)
    ax1.set_title("A. Cross-class human target & CYP overlap (ChEMBL)", fontsize=10.2, fontweight="bold", color="#0e2a47")

    # Panel B stacked bars
    x = np.arange(len(ings))
    bottom = np.zeros(len(ings))
    for s in statuses:
        vals = np.array(counts[s])
        ax2.bar(x, vals, bottom=bottom, width=0.58, label=status_labels[s], color=status_colors[s], edgecolor="white", lw=0.6, zorder=3)
        for xi, v, b in zip(x, vals, bottom):
            if v >= 4:
                ax2.text(xi, b + v / 2, str(v), ha="center", va="center", fontsize=8.0,
                         color="white" if s == "screening_signal" else "#1a202c", fontweight="bold")
        bottom += vals
    for xi, tot in enumerate(bottom):
        ax2.text(xi, tot + 1.5, f"n={int(tot)}", ha="center", va="bottom", fontsize=8.2, fontweight="bold", color="#0e2a47")
    ax2.set_xticks(x, ings, fontsize=9.0)
    ax2.set_ylabel("Audited ChEMBL human records", fontsize=9.0)
    ax2.set_ylim(0, max(bottom) * 1.18)
    ax2.grid(axis="y", color="#e2e8f0", linewidth=0.7, zorder=0)
    ax2.set_title("B. Audit of 95 human records (3 pyrethroids)", fontsize=10.2, fontweight="bold", color="#0e2a47")
    ax2.legend(fontsize=7.4, loc="upper right", frameon=True, facecolor="white", edgecolor="#cbd5e0")

    fig.suptitle("ChEMBL Human-Target Bioactivity Profile: Pesticides, PBO, Antipsychotics & Narcotics",
                 fontsize=12.4, fontweight="bold", color="#0e2a47")
    fig.savefig(OUT / "chembl_human_bioactivity_profile.png", dpi=220)
    plt.close(fig)


def plot_fig5_evidence_matrix() -> None:
    """Compact visual comparison matrix across all 10 study-level binary mixture rows."""
    rows = load_csv(INP / "neural_candidate_evidence.csv")

    def classify_dir(r: dict[str, str]) -> tuple[str, str]:
        obs = (r["observed_result"] + " " + r["additivity_assessment"]).lower()
        if "ci<1" in obs or "synergistic by combination" in obs:
            return "Synergistic\n(CI<1, abstract)", "#c0392b"
        if "5.1x synergism" in obs:
            return "Mixed: 24h syn.\n/ 1h antag.", "#d97706"
        if "potentiation" in obs:
            return "Potentiated\n(no sum p-val)", "#dd6b20"
        if "less than additive" in obs:
            return "Additive (Ca2+)\n/ <Add. (Glu*)", "#2b6cb0"
        if "functional antagonism" in obs:
            return "Functional\nantagonism", "#3182ce"
        if "attenuated catalepsy" in obs:
            return "Attenuated\ndrug effect", "#6b46c1"
        if "authors classified both endpoints additive" in obs:
            return "Additive\n(no sig. dep.)", "#718096"
        return "Unverified\nadditivity", "#a0aec0"

    fig, ax = plt.subplots(figsize=(11.8, 5.4), layout="constrained")
    ax.set_xlim(0, 6.4)
    ax.set_ylim(-0.6, len(rows) + 0.7)
    ax.axis("off")

    cols = [
        (0.0, 1.85, "Mixture Pair & Study"),
        (1.85, 0.90, "Source\nLevel"),
        (2.75, 0.72, "Class\nPair?"),
        (3.47, 1.38, "Model / System"),
        (4.85, 1.55, "Reported Direction"),
    ]
    for cx, cw, label in cols:
        rect = mpatches.Rectangle((cx, len(rows) - 0.15), cw - 0.03, 0.75, facecolor="#0e2a47", edgecolor="white")
        ax.add_patch(rect)
        ax.text(cx + (cw - 0.03) / 2, len(rows) + 0.22, label, ha="center", va="center",
                color="white", fontsize=8.4, fontweight="bold")

    for idx, r in enumerate(reversed(rows)):
        y = idx * 0.96
        bg = "#f8fafc" if idx % 2 == 0 else "#ffffff"
        # Pair & study
        ax.add_patch(mpatches.Rectangle((0.0, y), 1.82, 0.88, facecolor=bg, edgecolor="#cbd5e0", lw=0.6))
        ax.text(0.08, y + 0.44, f"{r['pair']}\n({r['study']})", ha="left", va="center",
                fontsize=7.6, color="#1a202c", fontweight="bold")

        # Source level
        sl_col = "#e6fffa" if r["source_level"] == "full text" else "#fffaf0"
        sl_txt = "#234e52" if r["source_level"] == "full text" else "#9c4221"
        ax.add_patch(mpatches.Rectangle((1.85, y), 0.87, 0.88, facecolor=sl_col, edgecolor="#cbd5e0", lw=0.6))
        ax.text(2.285, y + 0.44, r["source_level"].title(), ha="center", va="center",
                fontsize=7.6, color=sl_txt, fontweight="bold")

        # Exact class product pair?
        cp = r["exact_pair_in_class_product"].upper()
        cp_col = "#dcfce7" if cp == "YES" else "#f1f5f9"
        ax.add_patch(mpatches.Rectangle((2.75, y), 0.69, 0.88, facecolor=cp_col, edgecolor="#cbd5e0", lw=0.6))
        ax.text(3.095, y + 0.44, cp, ha="center", va="center", fontsize=7.6,
                color="#166534" if cp == "YES" else "#475569", fontweight="bold")

        # Model
        model_short = r["model"].replace("lactating rat dams and adult offspring", "rat dams/offspring").replace("mouse neuroblastoma Neuro-2a cells", "mouse Neuro-2a cells").replace("adult female Aedes aegypti mosquitoes", "Aedes aegypti (insect)").replace("mouse primary cortical neurons", "mouse cortical neurons")
        ax.add_patch(mpatches.Rectangle((3.47, y), 1.35, 0.88, facecolor=bg, edgecolor="#cbd5e0", lw=0.6))
        ax.text(4.145, y + 0.44, model_short, ha="center", va="center", fontsize=7.3, color="#2d3748")

        # Direction badge
        dlabel, dcol = classify_dir(r)
        ax.add_patch(mpatches.Rectangle((4.85, y), 1.52, 0.88, facecolor=dcol, edgecolor="white", lw=0.8))
        ax.text(5.61, y + 0.44, dlabel, ha="center", va="center", fontsize=7.5, color="white", fontweight="bold")

    ax.text(0.0, -0.35,
            "Note: Zero studies in this audit directly measure human-participant binary-mixture psychiatric outcomes. "
            "Abstract-only rows keep unverified CI/dose/n fields blank.",
            fontsize=7.6, color="#4a5568", style="italic")

    fig.suptitle("Expanded Binary-Mixture Candidate Evidence Matrix (10 Study-Level Records)",
                 fontsize=12.4, fontweight="bold", color="#0e2a47")
    fig.savefig(OUT / "candidate_evidence_matrix.png", dpi=220)
    plt.close(fig)


def plot_fig6_susceptibility() -> None:
    """Two-panel figure: A) Hedges 2019 CES vs CYP clearance; B) NHANES 2007-08 co-detection."""
    hedges = load_csv(DB / "hedges_2019_hepatic_clearance.csv")
    nhanes = load_csv(DB / "nhanes_2007_2008_pyrethroids.csv")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.5), layout="constrained")

    # Panel A: Hedges 2019
    labels = [r["compound"] for r in hedges]
    ces = np.array([float(r["ces_pct_adult_liver"]) for r in hedges])
    cyp = np.array([float(r["cyp_pct_adult_liver"]) for r in hedges])
    x = np.arange(len(labels))
    ax1.bar(x, ces, width=0.52, color="#2b5c8f", label="CES1/CES2 hydrolysis (%)", zorder=3)
    ax1.bar(x, cyp, bottom=ces, width=0.52, color="#dd6b20", label="CYP450 oxidation (%)", zorder=3)
    for xi, cv, pv in zip(x, ces, cyp):
        ax1.text(xi, cv / 2, f"{cv:.0f}%", ha="center", va="center", color="white", fontsize=9.0, fontweight="bold")
        ax1.text(xi, cv + pv + 2.2, f"CYP: {pv:.0f}%", ha="center", va="bottom", color="#9c4221", fontsize=8.0, fontweight="bold")
    ax1.set_xticks(x, labels, fontsize=8.8)
    ax1.set_ylim(0, 118)
    ax1.set_ylabel("Scaled adult liver CLint share (%)", fontsize=9.2)
    ax1.grid(axis="y", color="#e2e8f0", lw=0.7, zorder=0)
    ax1.set_title("A. Adult hepatic clearance (Hedges et al. 2019)", fontsize=10.2, fontweight="bold", color="#0e2a47")
    ax1.legend(fontsize=8.0, loc="lower left", frameon=True, facecolor="white", edgecolor="#cbd5e0")

    # Panel B: NHANES 2007-08 (log scale to make n=7 clearly visible alongside n=2130)
    nlabels = ["Both detected\n(cis-DBCA+\ntrans-DCCA)", "cis-DBCA\nonly", "trans-DCCA\nonly", "Neither\n(< LOD)"]
    ncounts = [int(r["count"]) for r in nhanes]
    npcts = [float(r["pct_of_paired"]) for r in nhanes]
    ncolors = ["#c0392b", "#dd6b20", "#2b6cb0", "#a0aec0"]
    x2 = np.arange(len(nlabels))
    bars = ax2.bar(x2, ncounts, width=0.55, color=ncolors, zorder=3)
    ax2.set_yscale("log")
    ax2.set_ylim(1, 7000)
    for bar, cnt, pct in zip(bars, ncounts, npcts):
        ax2.text(bar.get_x() + bar.get_width() / 2, cnt * 1.22, f"{cnt:,}\n({pct:.2f}%)",
                 ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#1a202c")
    ax2.set_xticks(x2, nlabels, fontsize=8.0)
    ax2.set_ylabel("Participants (log scale; n = 2,571 paired)", fontsize=8.9)
    ax2.grid(axis="y", which="major", color="#e2e8f0", lw=0.7, zorder=0)
    ax2.set_title("B. Real-world exposure heterogeneity (NHANES 2007–08)", fontsize=10.2, fontweight="bold", color="#0e2a47")

    fig.suptitle("Individual Susceptibility Drivers: Metabolic Pathway Balance & Population Exposure",
                 fontsize=12.2, fontweight="bold", color="#0e2a47")
    fig.savefig(OUT / "individual_susceptibility_exposure.png", dpi=220)
    plt.close(fig)


def main() -> None:
    edges, summary = build_network_edges()
    plot_fig3_network(edges)
    plot_fig4_chembl_profile()
    plot_fig5_evidence_matrix()
    plot_fig6_susceptibility()
    print(
        f"Built network ({summary['total_nodes']} nodes, {summary['total_edges']} edges) "
        "and generated Figs. 3-6."
    )


if __name__ == "__main__":
    main()
