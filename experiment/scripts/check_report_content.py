"""Check a Solar-authored DOCX for core argument elements and known factual mistakes.

This is a reading aid, not an automatic scientific-validity certificate.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree

from docx import Document

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "report/selected_mixture_decision_report.docx"
HANGUL = re.compile(r"[\u1100-\u11FF\u3130-\u318F\uA960-\uA97F\uAC00-\uD7FF]")


def all_visible_text(path: Path) -> str:
    """Include headers, footers and text boxes, not just body paragraphs."""
    parts = []
    with ZipFile(path) as archive:
        for name in archive.namelist():
            if not (name.startswith("word/") and name.endswith(".xml")):
                continue
            root = ElementTree.fromstring(archive.read(name))
            for paragraph in root.iter():
                if paragraph.tag.rsplit("}", 1)[-1] == "p":
                    parts.append("".join(
                        item.text or "" for item in paragraph.iter()
                        if item.tag.rsplit("}", 1)[-1] == "t"
                    ))
    return "\n".join(parts)


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    if not path.is_file():
        print(f"Missing DOCX: {path}")
        return 2
    doc = Document(path)
    text = all_visible_text(path)
    flat = text.replace(",", "").replace("−", "-").replace("–", "-")
    failures = []

    # Empty spacer paragraphs on a cover must not hide a visible author credit.
    first_page_text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    first_page_text = "\n".join(first_page_text.splitlines()[:12])
    if not re.search(r"\bAuthor\s*:\s*Solar\s+Pro4\b", first_page_text, re.I):
        failures.append("Cover must credit the actual authoring model: Author: Solar Pro4")
    if HANGUL.search(text):
        failures.append("Korean text found in the English report")

    # These checks protect the study's actual comparison, without forcing
    # every database audit, gene, reference, or prepared image into the report.
    required = {
        "both A pyrethroids": r"\bdeltamethrin\b.*\bpermethrin\b|\bpermethrin\b.*\bdeltamethrin\b",
        "A partner": r"\bfipronil\b",
        "B pair": r"\bpyrethrins?\b.*\b(?:PBO|piperonyl butoxide)\b",
        "A interaction measure": r"\bcombination index\b|\bCI\s*[<≤]",
        "A condition dependence": r"\bKhan\b|\bratio.{0,100}\bCI\b",
        "B early endpoint": r"\bknockdown\b",
        "B late endpoint": r"\bmortality\b",
        "B LD50 direction": r"\bLD50\b",
        "B mammalian neural result": r"\bATPase\b",
        "B neural pathway context": r"\b(?:oxidative|mitochondri\w*|ROS)\b",
        "references": r"\bReferences\b",
    }
    for label, pattern in required.items():
        if not re.search(pattern, flat, re.I | re.S):
            failures.append(f"Missing core element: {label}")

    if re.search(r"\bLD50\b.{0,90}\b(?:increased|rose|higher)\s+(?:from\s+)?1\.53\b", flat, re.I):
        failures.append("LD50 direction appears reversed")
    if re.search(r"\b(?:assay|assay ID)\s*[:=]?\s*CHEMBL1201131\b", flat, re.I):
        failures.append("PBO compound ID mislabeled as assay ID")
    if re.search(r"\b(?:Figure|Fig\.)\s*A\b.{0,100}\bCI\s+(?:plot|graph|curve)\b", flat, re.I | re.S):
        failures.append("Existing Figure A is BMD10, not a CI plot")
    if re.search(r"\b(?:gene mutation|genetic mutation)\b.{0,50}\b(?:caused|induced)\s+by\s+(?:the\s+)?mixture\b", flat, re.I):
        failures.append("Mixture-induced mutation claim needs direct evidence")
    if re.search(r"fipronil[- ]heavy|fipronil[- ]rich", flat, re.I):
        failures.append("Khan 1:6.79 and 1:4.84 are deltamethrin-heavy in fipronil:deltamethrin order")
    if re.search(r"\bEPSP\b.{0,80}\b4\.81\b|\b4\.81\b.{0,80}\bEPSP\b", flat, re.I | re.S):
        failures.append("Su 2025 reports sEPSC frequency, not EPSP frequency")

    print(f"Checked {path}: {len(doc.paragraphs)} paragraphs, {len(doc.tables)} tables, {len(doc.inline_shapes)} inline images")
    for issue in failures:
        print("FAIL:", issue)
    if failures:
        return 1
    print("Core content checks passed. Verify all pivotal claims against original sources.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
