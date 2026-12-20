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
    result = {"schema_version": "1.0", "docx": str(args.docx.resolve()),
              "docx_sha256": sha(args.docx) if args.docx.is_file() else None,
              "pdf": str(args.pdf.resolve()),
              "pdf_sha256": sha(args.pdf) if args.pdf.is_file() else None,
              "checks": checks,
              "overall": "PASS" if all(v["pass"] for v in checks.values()) else "FAIL",
              "manual_review": "Confirm source meaning, citation relevance, figure readability, repeated limitations and PDF provenance from the final DOCX"}
    qa_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{result['overall']}: {qa_path}")
    for name, value in checks.items():
        print(f"{name}: {'PASS' if value['pass'] else 'FAIL'}")
    return 0 if result["overall"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
