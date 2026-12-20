"""Record reproducible pass/fail results for a Solar-authored DOCX and its PDF."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from zipfile import BadZipFile, ZipFile

from pypdf import PdfReader
from pypdf.errors import PdfReadError
from docx import Document

ROOT = Path(__file__).resolve().parents[2]
RUBRIC_REVIEW = {
    "database_diversity": "Distinct, useful records from multiple databases are explained and attributed.",
    "database_connections": "A concrete identity-to-assay/target-to-context-to-outcome link is shown; inferred links are labelled.",
    "analysis_visualization": "Measured effects are compared with readable, cited displays embedded near their explanation.",
    "skill_reproducibility": "Solar used current repository inputs and pivotal claims agree with source records.",
    "additional_interpretation": "Relevant added literature or public data informs the health question without overclaiming human effects.",
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def review_template(docx_hash, pdf_hash):
    return {
        "docx_sha256": docx_hash,
        "pdf_sha256": pdf_hash,
        "rendered_pages_inspected": False,
        "source_claims_checked": False,
        "source_claims_evidence": "",
        "pdf_exported_from_final_docx": False,
        "rubric": {key: {"question": question, "pass": False, "evidence": ""}
                   for key, question in RUBRIC_REVIEW.items()},
    }


def check_review(path, docx_hash, pdf_hash, docx_path):
    if not path.is_file():
        path.write_text(
            json.dumps(review_template(docx_hash, pdf_hash), indent=2) + "\n",
            encoding="utf-8",
        )
        return False, [f"Fill the generated review file: {path}"]
    try:
        review = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return False, [f"Review file cannot be read: {error}"]
    if not isinstance(review, dict):
        return False, ["Review file must contain a JSON object"]
    problems = []
    if review.get("docx_sha256") != docx_hash or review.get("pdf_sha256") != pdf_hash:
        problems.append("Review hashes are stale; inspect the revised DOCX/PDF and update the review file")
    for field in ("rendered_pages_inspected", "source_claims_checked", "pdf_exported_from_final_docx"):
        if review.get(field) is not True:
            problems.append(f"Confirm {field} after checking the final files")
    if not isinstance(review.get("source_claims_evidence"), str) or not review["source_claims_evidence"].strip():
        problems.append("Record which report claims were compared with which source files, and correct every mismatch")
    rubric = review.get("rubric", {})
    if not isinstance(rubric, dict):
        return False, ["Review rubric must contain a JSON object"]
    for key in RUBRIC_REVIEW:
        item = rubric.get(key, {})
        if (not isinstance(item, dict) or item.get("pass") is not True
                or not isinstance(item.get("evidence"), str) or not item["evidence"].strip()):
            problems.append(f"Review {key} and record brief evidence; if it fails, revise the report")
    if docx_path.is_file():
        document = Document(docx_path)
        local_tables = {
            int(match.group(1))
            for paragraph in document.paragraphs
            if (match := re.match(r"\s*Table\s+(\d+)\s*[.]", paragraph.text, re.I))
        }
        visualization = rubric.get("analysis_visualization", {})
        evidence = visualization.get("evidence", "") if isinstance(visualization, dict) else ""
        if isinstance(evidence, str):
            mentioned = {int(value) for value in re.findall(r"\bTable\s+(\d+)\b", evidence, re.I)}
            for number in sorted(mentioned - local_tables):
                problems.append(f"Visualization review claims Table {number}, but the DOCX has no Table {number} caption")
        connection = rubric.get("database_connections", {})
        connection_evidence = connection.get("evidence", "") if isinstance(connection, dict) else ""
        if isinstance(connection_evidence, str):
            for value in sorted(set(re.findall(r"\bTable\s+(\d+)\b", connection_evidence, re.I))):
                number = int(value)
                if number > len(document.tables):
                    problems.append(f"Database review claims Table {number}, but the DOCX has only {len(document.tables)} tables")
                    continue
                cells = " ".join(cell.text for row in document.tables[number - 1].rows for cell in row.cells)
                if not re.search(r"\b(?:CID|CAS|InChIKey|ChEMBL|PubChem|UniProt|Reactome|assay|target|gene|protein)\b", cells, re.I):
                    problems.append(f"Database review cites Table {number} as a database link, but that table contains no identifier, assay or target fields")
    return not problems, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", type=Path)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--qa", type=Path, help="Output JSON; defaults beside DOCX")
    parser.add_argument("--review", type=Path, help="Rubric review JSON; defaults beside DOCX")
    parser.add_argument("--docx-only", action="store_true", help="Run the preflight checks before PDF export")
    args = parser.parse_args()
    qa_path = args.qa or args.docx.with_suffix(".validation.json")
    review_path = args.review or args.docx.with_suffix(".review.json")
    checks = {}
    expected_docx = ROOT / "report/selected_mixture_decision_report.docx"
    expected_pdf = ROOT / "report/selected_mixture_decision_report.pdf"
    checks["repository_location"] = {
        "pass": args.docx.resolve() == expected_docx.resolve() and args.pdf.resolve() == expected_pdf.resolve(),
        "expected_docx": str(expected_docx),
        "expected_pdf": str(expected_pdf),
    }
    docx_exists = args.docx.is_file()
    pdf_exists = args.pdf.is_file()
    export_is_current = False
    if docx_exists and pdf_exists:
        try:
            export_is_current = args.pdf.stat().st_mtime_ns >= args.docx.stat().st_mtime_ns
        except OSError:
            pass
    checks["deliverables"] = {
        "pass": docx_exists and pdf_exists,
        "output": "" if docx_exists and pdf_exists else
        "Create the final DOCX and export its PDF in report/ before running final validation",
    }
    checks["export_order"] = {
        "pass": export_is_current,
        "output": "" if export_is_current
        else "PDF is missing or older than the DOCX; export a new PDF from the final DOCX",
    }
    commands = {
        "revision": [sys.executable, str(ROOT / "experiment/scripts/check_report_revision.py"), str(args.docx)],
        "input": [sys.executable, str(ROOT / "experiment/scripts/check_report_input.py")],
        "content": [sys.executable, str(ROOT / "experiment/scripts/check_report_content.py"), str(args.docx)],
        "visual": [sys.executable, str(ROOT / "experiment/scripts/check_report_visuals.py"), str(args.docx), "--rendered-pdf", str(args.pdf)],
        "structure": [sys.executable, str(ROOT / "experiment/scripts/check_report_structure.py"), str(args.docx), str(args.pdf)],
    }
    if args.docx_only:
        checks = {"docx_location": {"pass": docx_exists, "output": "DOCX is missing" if not docx_exists else ""}}
        commands = {
            "revision": commands["revision"],
            "input": commands["input"],
            "content": commands["content"],
            "structure": [sys.executable, str(ROOT / "experiment/scripts/check_report_structure.py"), str(args.docx)],
        }
    for label, command in commands.items():
        if (label in {"revision", "content"} and not docx_exists) or (label in {"visual", "structure"} and not (docx_exists and pdf_exists)):
            checks[label] = {"pass": False, "exit_code": None, "command": command,
                             "output": "Skipped until the required DOCX/PDF exists"}
            continue
        result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
        checks[label] = {"pass": result.returncode == 0, "exit_code": result.returncode,
                         "command": command, "output": (result.stdout + result.stderr).strip()}
    if docx_exists and not args.docx_only:
        try:
            with ZipFile(args.docx) as archive:
                image_count = sum(name.startswith("word/media/") and name.lower().endswith((".png", ".jpg", ".jpeg")) for name in archive.namelist())
        except (BadZipFile, OSError) as error:
            checks["embedded_images"] = {"pass": False, "actual": "DOCX unreadable",
                                         "output": f"Recreate the DOCX; it could not be read: {error}"}
        else:
            checks["embedded_images"] = {"pass": image_count >= 6, "actual": image_count,
                                         "expected": "the six required analysis figures; structure check verifies their source hashes"}
    elif not args.docx_only:
        checks["embedded_images"] = {"pass": False, "actual": "DOCX missing"}
    if pdf_exists and not args.docx_only:
        try:
            pages = len(PdfReader(str(args.pdf), strict=False).pages)
        except (PdfReadError, OSError, ValueError) as error:
            checks["page_limit"] = {"pass": False, "actual": "PDF unreadable",
                                    "output": f"Export the PDF again; it could not be read: {error}"}
        else:
            checks["page_limit"] = {"pass": pages <= 20, "actual": pages, "maximum": 20}
    elif not args.docx_only:
        checks["page_limit"] = {"pass": False, "actual": "PDF missing"}
    auto_pass = all(v["pass"] for v in checks.values())
    docx_hash = sha(args.docx) if docx_exists else None
    pdf_hash = sha(args.pdf) if pdf_exists else None
    review_pass, review_problems = (
        check_review(review_path, docx_hash, pdf_hash, args.docx)
        if auto_pass and not args.docx_only else (auto_pass if args.docx_only else False, [] if args.docx_only else ["Fix all automated failures, export PDF again, then complete rubric review"])
    )
    overall = "PASS" if auto_pass and review_pass else ("REVIEW_REQUIRED" if auto_pass else "FAIL")
    result = {"schema_version": "1.2", "docx": str(args.docx.resolve()),
              "docx_sha256": docx_hash,
              "pdf": str(args.pdf.resolve()),
              "pdf_sha256": pdf_hash,
              "checks": checks,
              "overall": overall,
              "review_file": str(review_path.resolve()),
              "review_problems": review_problems,
              "rubric_review": {key: {"status": "PASS" if review_pass else "REVIEW_REQUIRED", "question": question}
                                for key, question in RUBRIC_REVIEW.items()},
              "manual_review": "Inspect every rendered page, verify pivotal claims and citations, and confirm the PDF came from the final DOCX."}
    qa_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{result['overall']}: {qa_path}")
    for name, value in checks.items():
        print(f"{name}: {'PASS' if value['pass'] else 'FAIL'}")
        if (not value["pass"] or name == "revision") and value.get("output"):
            print(value["output"])
    if not auto_pass:
        print("NEXT: Correct the listed report failures, export a new PDF from the final DOCX, and rerun this command. Do not submit.")
    else:
        for problem in review_problems:
            print("REVIEW:", problem)
        if not review_pass:
            print("NEXT: Inspect every PDF page and the five grading areas, revise any weak section, export again, then update the review JSON with brief evidence and rerun. Do not submit yet.")
    if overall == "PASS":
        print("PASS: automated checks and documented final review completed for these exact DOCX/PDF hashes.")
    return 0 if overall == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
