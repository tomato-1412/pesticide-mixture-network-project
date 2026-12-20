"""Record reproducible pass/fail results for a Solar-authored DOCX and its PDF."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

from pypdf import PdfReader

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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", type=Path)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--qa", type=Path, help="Output JSON; defaults beside DOCX")
    args = parser.parse_args()
    qa_path = args.qa or args.docx.with_suffix(".validation.json")
    checks = {}
    expected_docx = ROOT / "report/selected_mixture_decision_report.docx"
    expected_pdf = ROOT / "report/selected_mixture_decision_report.pdf"
    checks["repository_location"] = {
        "pass": args.docx.resolve() == expected_docx.resolve() and args.pdf.resolve() == expected_pdf.resolve(),
        "expected_docx": str(expected_docx),
        "expected_pdf": str(expected_pdf),
    }
    commands = {
        "input": [sys.executable, str(ROOT / "experiment/scripts/check_report_input.py")],
        "content": [sys.executable, str(ROOT / "experiment/scripts/check_report_content.py"), str(args.docx)],
        "visual": [sys.executable, str(ROOT / "experiment/scripts/check_report_visuals.py"), str(args.docx), "--rendered-pdf", str(args.pdf)],
    }
    for label, command in commands.items():
        result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
        checks[label] = {"pass": result.returncode == 0, "exit_code": result.returncode,
                         "command": command, "output": (result.stdout + result.stderr).strip()}
    if args.docx.is_file():
        with ZipFile(args.docx) as archive:
            image_count = sum(name.startswith("word/media/") and name.lower().endswith((".png", ".jpg", ".jpeg")) for name in archive.namelist())
        checks["embedded_images"] = {"pass": image_count > 0, "actual": image_count, "expected": "at least one relevant figure; inspect adequacy manually"}
    else:
        checks["embedded_images"] = {"pass": False, "actual": "DOCX missing"}
    if args.pdf.is_file():
        pages = len(PdfReader(str(args.pdf), strict=False).pages)
        checks["page_limit"] = {"pass": pages <= 20, "actual": pages, "maximum": 20}
    else:
        checks["page_limit"] = {"pass": False, "actual": "PDF missing"}
    auto_pass = all(v["pass"] for v in checks.values())
    result = {"schema_version": "1.1", "docx": str(args.docx.resolve()),
              "docx_sha256": sha(args.docx) if args.docx.is_file() else None,
              "pdf": str(args.pdf.resolve()),
              "pdf_sha256": sha(args.pdf) if args.pdf.is_file() else None,
              "checks": checks,
              "overall": "AUTO_PASS_REVIEW_REQUIRED" if auto_pass else "FAIL",
              "rubric_review": {key: {"status": "REVIEW_REQUIRED", "question": question}
                                for key, question in RUBRIC_REVIEW.items()},
              "manual_review": "Inspect every rendered page, verify pivotal claims and citations, and confirm the PDF came from the final DOCX."}
    qa_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{result['overall']}: {qa_path}")
    for name, value in checks.items():
        print(f"{name}: {'PASS' if value['pass'] else 'FAIL'}")
    print("Five grading areas requiring final review:")
    for name, question in RUBRIC_REVIEW.items():
        print(f"REVIEW {name}: {question}")
    return 0 if auto_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
