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
        "# Neural and psychiatric mixture candidate evidence",
        "",
        "Reviewed 2026-12-18. This is a study-level comparison, not a final pair selection.",
        "A mixture group differs from a single group, an expected-addition test, and a chemical A×B interaction test are distinct claims.",
        "Human-derived cells are not human participants. Disease relevance is biological context unless directly measured.",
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
        "- Ben Slimene's sex×treatment interaction is not a chemical A×B interaction. Its forced-swim result does not establish a stronger mixture effect.",
        "- Hirano's CI<1 is reported in the abstract. Cell line, dose matrix, CI values, confidence limits, and n remain unverified without full text.",
        "- Haloperidol-induced catalepsy is an adverse motor-response model. It does not measure antipsychotic efficacy or schizophrenia symptoms.",
        "- A human gene-disease association does not establish that a pesticide mixture causes that disease.",
        "", "The structured input is `experiment/input/neural_candidate_evidence.csv`. Detailed primary-source checks are in `data/literature/neural_psychiatric_pair_scan.md` and `data/literature/neural_pathway_disease_db_audit.md`.",
        "",
    ])
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Reviewed {len(rows)} study-level rows; wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
