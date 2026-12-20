"""Check a Solar-authored DOCX for core argument elements and known factual mistakes.

This is a reading aid, not an automatic scientific-validity certificate.
"""

from __future__ import annotations

import csv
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
    page_break_index = next((i for i, p in enumerate(doc.paragraphs[:60]) if 'w:type="page"' in p._p.xml), None)
    first_page_text = "\n".join(p.text for p in doc.paragraphs[:page_break_index]) if page_break_index is not None else ""
    if page_break_index is None or not re.search(r"\bDate\s*:\s*\d{4}-\d{2}-\d{2}\b", first_page_text):
        failures.append("Missing separate title page with an actual date")
    if page_break_index is not None and not any(p.text.strip() and not re.match(r"^(?:Author|Date|Model)\s*:", p.text.strip(), re.I)
                                                for p in doc.paragraphs[:page_break_index]):
        failures.append("Title page needs a visible report title")
    if not re.search(r"\bAuthor\s*:\s*Solar\s+Pro4\b", first_page_text, re.I):
        failures.append("Cover must credit the actual authoring model: Author: Solar Pro4")
    hangul = HANGUL.search(text)
    if hangul:
        excerpt = text[max(0, hangul.start() - 20):hangul.start() + 45].replace("\n", " ")
        excerpt = excerpt.encode("ascii", "backslashreplace").decode("ascii")
        failures.append(f"Korean text found in DOCX near {excerpt!r}")
    with ZipFile(path) as archive:
        images = [name for name in archive.namelist() if name.startswith("word/media/")
                  and name.lower().endswith((".png", ".jpg", ".jpeg"))]
    if not images:
        failures.append("No analysis image is embedded in the DOCX; a figure list is not a figure")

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
    with (ROOT / "data/literature/khan_2013_ratio_ci.csv").open(encoding="utf-8-sig", newline="") as stream:
        khan_categories = {row["combination_index"]: row["interaction_category"]
                           for row in csv.DictReader(stream)}
    for table in doc.tables:
        headers = [cell.text.strip().lower() for cell in table.rows[0].cells]
        if "ci" not in headers or "interpretation" not in headers:
            continue
        ci_col, label_col = headers.index("ci"), headers.index("interpretation")
        for row in table.rows[1:]:
            match = re.search(r"\d+(?:\.\d+)?", row.cells[ci_col].text)
            if not match or match.group() not in khan_categories:
                continue
            value = match.group()
            label = row.cells[label_col].text.strip()
            stated = re.match(r"(?i)synerg|antagon", label)
            if stated and (stated.group().lower().startswith("synerg") != khan_categories[value].startswith("synerg")):
                failures.append(f"Khan CI {value} is {khan_categories[value]} in the source, but the table labels it '{label[:45]}'")

    # Surface omissions for scientific review without forcing an exact sentence or order.
    review_patterns = {
        "F01A/F01B pair selection counts": r"\b29\b.*\b15\b|\b15\b.*\b29\b",
        "F02A assay-level database join": r"\b(?:CHEMBL3073011|12563718|CHEMBL1613886|5066653)\b",
        "F03B/F03C BMD10 estimates": r"\b0\.41\b.*\b0\.38\b|\b0\.38\b.*\b0\.41\b",
        "F03K ratio and strain dependence": r"\b(?:3\.88|0\.39)\b.*\b(?:1\.11|0\.38)\b|\b(?:1\.11|0\.38)\b.*\b(?:3\.88|0\.39)\b",
        "F04A sEPSC result": r"\b(?:sEPSC|spontaneous excitatory postsynaptic current)\b.*\b4\.81\b|\b4\.81\b.*\b(?:sEPSC|spontaneous excitatory postsynaptic current)\b",
        "F04C fipronil human poisoning": r"\bfipronil\b.*\b(?:self.poisoning|poisoning|seizure)\b",
        "F05N1/F05N2 opposing endpoints": r"\b(?:81\.3|81\.2)\b.*\b71\.2\b|\b71\.2\b.*\b(?:81\.3|81\.2)\b",
        "F05G interaction versus PBO toxicity": r"\bGiddings\b.*\b(?:PBO|piperonyl butoxide)\b|\b(?:PBO|piperonyl butoxide)\b.*\bGiddings\b",
        "F06K ATPase comparison": r"\b85\b.*\b(?:40|50)\b|\b(?:40|50)\b.*\b85\b",
        "F07I population-level outcome differences": r"\b25\.3\b.*\b15\.2\b|\b15\.2\b.*\b25\.3\b",
    }
    reviews = [label for label, pattern in review_patterns.items() if not re.search(pattern, flat, re.I | re.S)]

    print(f"Checked {path}: {len(doc.paragraphs)} paragraphs, {len(doc.tables)} tables, {len(images)} embedded images")
    for issue in failures:
        print("FAIL:", issue)
    for issue in reviews:
        print("REVIEW: core finding may be absent:", issue)
    if failures:
        return 1
    print("Core content checks passed. Verify all pivotal claims against original sources.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
