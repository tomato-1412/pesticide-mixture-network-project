"""Check whether a Solar-produced DOCX includes the new analyses and avoids known errors."""

import re
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree

from docx import Document


ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "report/selected_mixture_decision_report.docx"
HANGUL_RE = re.compile(r"[\u1100-\u11FF\u3130-\u318F\uA960-\uA97F\uAC00-\uD7FF]")


def visible_ooxml_paragraphs(path: Path):
    """Yield visible text paragraphs from every WordprocessingML XML part."""
    with ZipFile(path) as archive:
        for name in archive.namelist():
            if not name.startswith("word/") or not name.endswith(".xml"):
                continue
            root = ElementTree.fromstring(archive.read(name))
            paragraph_number = 0
            for paragraph in root.iter():
                if paragraph.tag.rsplit("}", 1)[-1] != "p":
                    continue
                text = "".join(
                    node.text or ""
                    for node in paragraph.iter()
                    if node.tag.rsplit("}", 1)[-1] == "t"
                )
                if text.strip():
                    paragraph_number += 1
                    yield name, paragraph_number, text


def duplicate_sentences(texts: list[str]) -> list[tuple[int, str]]:
    """Return repeated substantive sentences as manual-review warnings."""
    occurrences: Counter[str] = Counter()
    display: dict[str, str] = {}
    for text in texts:
        for sentence in re.split(r"(?<=[.!?])\s+", text):
            normalized = re.sub(r"[\W_]+", " ", sentence.lower()).strip()
            if len(normalized.split()) < 10:
                continue
            occurrences[normalized] += 1
            display.setdefault(normalized, sentence.strip())
    return [
        (count, display[sentence])
        for sentence, count in occurrences.items()
        if count > 1
    ]


def has_unsupported_epa_rate_claim(text: str) -> bool:
    """Flag old pooled EPA fractions asserted as comparable risk rates."""
    numbers = ("479", "4532", "760", "7175")
    claim = re.compile(
        r"\b(?:rate|risk|incidence|proportion)s?\b.*"
        r"\b(?:equal|similar|comparable|equivalent|show|indicate|demonstrate)\b"
        r"|\b(?:equal|similar|comparable|equivalent)\b.*"
        r"\b(?:rate|risk|incidence|proportion)s?\b",
        re.I,
    )
    qualification = re.compile(
        r"\b(?:not|cannot|can't|unvalidated|unresolved|conflict|"
        r"should not|must not|do not|does not)\b",
        re.I,
    )
    for sentence in re.split(r"(?<=[.!?])\s+", text):
        compact = sentence.replace(",", "")
        if all(re.search(rf"\b{number}\b", compact) for number in numbers):
            if claim.search(compact) and not qualification.search(compact):
                return True
    return False


def table_contains_terms(tables, terms: tuple[str, ...]) -> bool:
    """Return whether one editable table contains every required term."""
    for table in tables:
        text = " ".join(
            cell.text
            for row in table.rows
            for cell in row.cells
        ).casefold()
        normalized = re.sub(r"[\W_]+", " ", text)
        if all(
            re.sub(r"[\W_]+", " ", term.casefold()) in normalized
            for term in terms
        ):
            return True
    return False


def reference_section_text(paragraphs: list[str]) -> str:
    """Collect bibliography prose after the References heading."""
    for index, paragraph in enumerate(paragraphs):
        if paragraph.strip().casefold() == "references":
            return "\n".join(paragraphs[index + 1 :])
    return ""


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
    xml_paragraphs = list(visible_ooxml_paragraphs(path))
    required = {
        "normalized pair count": (r"\b11\b", r"\b9\b"),
        "seven-protein map": (r"SCN1A", r"SCN8A", r"GABRA1", r"GABRB3", r"CES1", r"CES2", r"CYP3A4"),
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
        "Solar Pro4 credited as report author": r"(?:author|written|prepared)\s*(?:by|:|=)\s*Solar\s+Pro4",
        "repository/process metadata in report": r"github\.com/tomato-1412|Format:\s*Editable DOCX",
        "placeholder author": r"(?:author\s*:\s*)(?:tbd|your name|author name|name here)",
    }
    for label, pattern in prohibited.items():
        if re.search(pattern, normalized, re.I):
            failures.append(f"KNOWN ERROR {label}")
    if has_unsupported_epa_rate_claim(normalized):
        failures.append(
            "KNOWN ERROR old EPA pooled fractions asserted as comparable rates"
        )
    gene_terms = (
        "SCN1A", "SCN8A", "GABRA1", "GABRB3", "CES1", "CES2", "CYP3A4",
        "P35498", "Q9UQD0", "P14867", "P28472", "P23141", "O00748", "P08684",
        "R-HSA-5576892", "R-HSA-977443", "R-HSA-211945", "R-HSA-211981",
    )
    if not table_contains_terms(doc.tables, gene_terms):
        failures.append(
            "MISSING editable four-column gene/protein/accession/pathway map"
        )
    exposure_terms = ("Hirano", "C-083", "Norris", "Kakko")
    if not table_contains_terms(doc.tables, exposure_terms):
        failures.append(
            "MISSING editable exposure comparison for cell, product, insect, and rat ratios"
        )

    references = reference_section_text(paragraphs)
    if not references:
        failures.append("MISSING References section")
    else:
        for pmid in (
            "15641641",
            "19306908",
            "14706423",
            "24755890",
            "35904735",
        ):
            if pmid not in references:
                failures.append(
                    f"MISSING bibliography entry for required clinical/context source PMID {pmid}"
                )
    for part, number, text in xml_paragraphs:
        if HANGUL_RE.search(text):
            excerpt = re.sub(r"\s+", " ", text).strip()
            failures.append(
                f"HANGUL text in {part} paragraph {number}: "
                f"{excerpt[:100].encode('unicode_escape').decode('ascii')}"
            )

    repeated = duplicate_sentences(paragraphs + cells)
    print(
        f"Checked {path}: {len(doc.paragraphs)} paragraphs, "
        f"{len(doc.tables)} tables, {len(doc.inline_shapes)} inline images"
    )
    if failures:
        print("\n".join(failures))
    if repeated:
        print("REVIEW possible repeated substantive sentences:")
        for count, sentence in repeated:
            print(f"  repeated {count} times: {sentence[:180]}")
    if failures:
        return 1
    print("Content checks passed. Still inspect primary sources and rendered layout.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
