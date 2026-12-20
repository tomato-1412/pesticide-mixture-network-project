"""Check whether a Solar-produced DOCX includes the new analyses and avoids known errors."""

import re
import sys
from pathlib import Path

from docx import Document


ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "report/selected_mixture_decision_report.docx"


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    if not path.is_file():
        print(f"Missing DOCX: {path}")
        return 2
    doc = Document(path)
    paragraphs = [p.text for p in doc.paragraphs]
    cells = [cell.text for table in doc.tables for row in table.rows for cell in row.cells]
    content = "\n".join(paragraphs + cells)
    normalized = content.replace(",", "").replace("−", "-").replace("–", "-")
    required = {
        "normalized pair count": (r"\b11\b", r"\b9\b"),
        "seven protein panel": (r"SCN1A", r"SCN8A", r"GABRA1", r"GABRB3", r"CES1", r"CES2", r"CYP3A4"),
        "Reactome pathway": (r"R-HSA-977443", r"R-HSA-211945"),
        "EPA table conflict": (r"\b7105\b", r"\b4489\b", r"\b4532\b", r"\b7175\b"),
        "EPA three subgroups": (r"25\.3", r"15\.2", r"13\.5", r"13\.0", r"5\.93", r"4\.56"),
        "opposite symptom directions": (r"1\.93", r"0\.62"),
        "four factor check": (r"-81\.2", r"71\.2", r"-115", r"-68\.3", r"8\.2"),
        "LD50 comparison": (r"5\.1",),
        "ChEMBL assay identifier": (r"CHEMBL1613886",),
        "psychiatric distinction": (r"psychiatr|mood|panic|depressi",),
        "correct EPA period": (r"1993-1998",),
        "Hirano exact title": (r"An adverse outcome pathway-based approach to assess the neurotoxicity by combined exposure to current-use pesticides",),
    }
    failures = []
    for label, patterns in required.items():
        missing = [pattern for pattern in patterns if not re.search(pattern, normalized, re.I)]
        if missing:
            failures.append(f"MISSING {label}: {', '.join(missing)}")
    prohibited = {
        "PBO molecule ID mislabeled as assay": r"assay\s*[:=]?\s*CHEMBL1201131",
        "incorrect Hirano volume": r"Toxicology\s*,?\s*494\b",
        "incorrect Hirano first author": r"Hirano\s*,\s*S\.",
        "incorrect Kakko first author": r"Kakko\s*,\s*L\.",
        "incorrect Khan first author": r"Khan\s*,\s*M\.A\.",
        "BMD limits mislabeled as CI intervals": r"CI\s+(confidence\s+)?intervals?\s+overlap",
    }
    for label, pattern in prohibited.items():
        if re.search(pattern, normalized, re.I):
            failures.append(f"KNOWN ERROR {label}")
    print(f"Checked {path}: {len(doc.paragraphs)} paragraphs, {len(doc.tables)} tables, {len(doc.inline_shapes)} inline images")
    if failures:
        print("\n".join(failures))
        return 1
    print("Content checks passed. Still inspect primary sources and rendered layout.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
