"""Check whether a Solar-produced DOCX includes the new analyses and avoids known errors."""

import csv
import re
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree

from docx import Document


ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "report/selected_mixture_decision_report.docx"
REFERENCE_METADATA = ROOT / "data/literature/verified_references.csv"
HANGUL_RE = re.compile(r"[\u1100-\u11FF\u3130-\u318F\uA960-\uA97F\uAC00-\uD7FF]")
REQUIRED_REFERENCES = {
    "10.1016/j.tox.2023.153687": ("38040083", "Tetsushi Hirano"),
    "10.3390/insects12020154": ("33670293", "Edmund J. Norris"),
    "10.1371/journal.pone.0060929": ("23613758", "Hafiz Azhar Ali Khan"),
    "10.1016/s0045-6535(99)00264-7": ("10665420", "Irma Kakko"),
    "10.1016/j.fct.2009.03.015": ("19306908", "Thomas G. Osimitz"),
    "10.1081/clt-200041784": ("15641641", "Fahim Mohamed"),
    "10.1016/s0006-3223(03)00689-9": ("14706423", "Yasue Horiuchi"),
    "10.1038/npp.2014.92": ("24755890", "Laura M Hodges"),
    "10.1007/s11356-022-22203-9": ("35904735", "Hui-ru Li"),
    "10.1542/peds.2010-0133": ("21300677", "Megan K. Horton"),
}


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


def has_ld50_direction_error(text: str) -> bool:
    """Detect statements that describe the 5.1-fold LD50 direction backwards."""
    invalid_patterns = (
        r"\bLD50\b(?:\s+\w+){0,4}\s+(?:increased|rose|went\s+up|was\s+higher)\b",
        r"\b5\.1[- ]fold\s+(?:increase|rise)\s+(?:in|of)\s+(?:the\s+)?LD50\b",
        r"\bLD50\b.{0,40}\b(?:increased|rose|higher)\s+by\s+5\.1[- ]fold\b",
    )
    return any(re.search(pattern, text, re.I) for pattern in invalid_patterns)


def has_correct_ld50_direction(texts: list[str]) -> bool:
    """Require the measured decrease from 1.53 to 0.30 to be stated explicitly."""
    for text in texts:
        if not re.search(r"\bLD50\b", text, re.I):
            continue
        if not re.search(r"\b1\.53\b", text) or not re.search(r"\b0\.30\b", text):
            continue
        if re.search(
            r"\b(?:decreased|fell|dropped|declined|reduced|lower)\b",
            text,
            re.I,
        ):
            return True
    return False


def validate_reference_metadata() -> list[str]:
    """Validate required DOI/PMID and author metadata against the curated CSV."""
    if not REFERENCE_METADATA.is_file():
        return [f"MISSING reference metadata file: {REFERENCE_METADATA}"]
    with REFERENCE_METADATA.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        required_columns = {
            "doi", "pmid", "authors_full", "title", "journal",
            "volume", "pages_or_article", "publication_year",
        }
        missing_columns = required_columns.difference(reader.fieldnames or [])
        if missing_columns:
            return [
                "REFERENCE METADATA missing columns: "
                + ", ".join(sorted(missing_columns))
            ]
        rows = {
            row["doi"].casefold(): row
            for row in reader
            if row.get("doi")
        }
    problems = []
    for doi, (pmid, author) in REQUIRED_REFERENCES.items():
        row = rows.get(doi.casefold())
        if row is None:
            problems.append(f"REFERENCE METADATA missing DOI {doi}")
            continue
        if row.get("pmid") != pmid:
            problems.append(
                f"REFERENCE METADATA DOI/PMID mismatch for {doi}: "
                f"expected {pmid}, found {row.get('pmid')}"
            )
        if author.casefold() not in row.get("authors_full", "").casefold():
            problems.append(
                f"REFERENCE METADATA wrong or missing author for {doi}: {author}"
            )
        for field in ("title", "journal", "volume", "pages_or_article", "publication_year"):
            if not row.get(field):
                problems.append(f"REFERENCE METADATA missing {field} for {doi}")
    return problems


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
        "LD50 data and ratio": (r"\b1\.53\b", r"\b0\.30\b", r"\b5\.1\b"),
        "LD50 decrease direction": (r"LD50", r"decreased|fell|dropped|declined|reduced|lower"),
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
        "fipronil case series misattributed": r"\bDech[eè]ne\b",
        "BMD limits mislabeled as CI intervals": r"CI\s+(confidence\s+)?intervals?\s+overlap",
        "Solar Pro4 credited as report author": r"(?:author|written|prepared)\s*(?:by|:|=)\s*Solar\s+Pro4",
        "repository/process metadata in report": r"github\.com/tomato-1412|Format:\s*Editable DOCX",
        "placeholder author": r"(?:author\s*:\s*)(?:tbd|your name|author name|name here)",
    }
    for label, pattern in prohibited.items():
        if re.search(pattern, normalized, re.I):
            failures.append(f"KNOWN ERROR {label}")
    if has_ld50_direction_error(normalized):
        failures.append("KNOWN ERROR LD50 direction reversed")
    if not has_correct_ld50_direction(paragraphs + cells):
        failures.append(
            "MISSING explicit statement that mosquito LD50 fell from 1.53 to 0.30"
        )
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

    failures.extend(validate_reference_metadata())
    references = reference_section_text(paragraphs)
    if not references:
        failures.append("MISSING References section")
    else:
        for doi, (pmid, _) in REQUIRED_REFERENCES.items():
            if doi.casefold() not in references.casefold() and pmid not in references:
                failures.append(
                    f"MISSING bibliography link for DOI {doi} / PMID {pmid}"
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
