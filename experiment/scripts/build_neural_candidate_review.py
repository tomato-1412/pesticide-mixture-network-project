"""Build a source-linked candidate comparison from reviewed study-level records."""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "experiment/input/neural_candidate_evidence.csv"
OUTPUT = ROOT / "experiment/output/neural_candidate_evidence_summary.md"


def cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def main() -> None:
    with SOURCE.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    required = {
        "pair", "study", "source_level", "model", "groups_verified", "endpoint",
        "exposure_or_ratio", "sample_size",
        "observed_result", "additivity_assessment", "exact_pair_in_class_product",
        "human_participants", "source_url",
    }
    assert rows and required == set(rows[0]), "Unexpected evidence table schema"
    for row in rows:
        assert all(row.values()), f"Missing evidence field: {row['pair']} / {row['study']}"
        assert row["source_level"] in {"full text", "abstract only"}
        assert row["groups_verified"] in {"yes", "abstract reports singles and binary", "unverified in full text"}
        assert row["exact_pair_in_class_product"] in {"yes", "no"}
        assert row["human_participants"] in {"yes", "no"}
        assert row["source_url"].startswith("https://")

    lines = [
        "# Neural, metabolic, and psychiatric mixture candidate evidence",
        "",
        "Reviewed 2026-12-19. Study-level comparison supporting the researcher's selected two-axis focus:",
        "1) Neuro-2a cell-viability synergy (`Deltamethrin/Permethrin + Fipronil`, full text audited)",
        "2) Exact class ingredient pair with endpoint divergence (`Pyrethrins + PBO`, C-082-C-090); metabolic mediation remains a hypothesis",
        "3) Comparative neuro-behavioral and antipsychotic drug-response context (`Deltamethrin + Permethrin`, `Fenvalerate + Haloperidol`).",
        "",
        "| Pair | Study and source level | A/B/AB groups | Model and endpoint | Dose or ratio; n | Direct result | Interaction assessment | Exact class product pair? | Human participants? |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for row in rows:
        link = f"[{cell(row['study'])}]({row['source_url']})"
        values = [
            row["pair"], f"{link}; {row['source_level']}", row["groups_verified"],
            f"{row['model']}; {row['endpoint']}",
            f"{row['exposure_or_ratio']}; {row['sample_size']}",
            row["observed_result"],
            row["additivity_assessment"], row["exact_pair_in_class_product"],
            row["human_participants"],
        ]
        lines.append("| " + " | ".join(cell(value) for value in values) + " |")
    lines.extend([
        "", "## Evidence boundaries", "",
        "- Cao's p=0.459 tests an 11-pyrethroid mixture. It is not a binary Deltamethrin + Permethrin additivity p-value.",
        "- Ben Slimene's sex-by-treatment interaction is not a chemical A-by-B interaction. Forced-swim groups did not differ significantly.",
        "- Hirano 2023 full text reports CI<1 at most tested effect levels in mouse Neuro-2a cells. Methods give a 1:1 nominal molar pair over 1/3/10/30/100 uM and at least three independent experiments. Exact numeric CI values and their uncertainty are not tabulated; see data/literature/hirano_2023_fulltext_audit.md.",
        "- The fipronil 2.3 nM GABA-A record uses housefly neuronal membranes despite a human ChEMBL target mapping; the 33 nM record uses recombinant human receptor. The PBO 501.2 nM CYP3A4 Potency record is an ambiguous screening result; see data/database/focus_assay_audit.csv.",
        "- Norris & Bloomquist 2021 prints co-toxicity factor -115 for 10 ug PBO 1-h knockdown, inconsistent with its own table means (recalculated -68.3).",
        "- Haloperidol-induced catalepsy is an adverse motor-response model, not a clinical schizophrenia efficacy measure.",
        "- Human gene-disease associations and single-chemical ChEMBL records provide mechanistic context, not proof of human mixture outcomes.",
        "", "Structured input: `experiment/input/neural_candidate_evidence.csv`.",
        "",
    ])
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Reviewed {len(rows)} study-level rows; wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
