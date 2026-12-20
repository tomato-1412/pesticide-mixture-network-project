"""Render and validate Solar's draft, then publish the DOCX/PDF.

Run from any directory: python experiment/scripts/finalize_solar_report.py report_draft.md
The report/ outputs are replaced only after all checks pass.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FINAL = ROOT / "report/selected_mixture_decision_report"


def default_draft() -> Path:
    for candidate in (ROOT / "report_draft.md", ROOT.parent / "report_draft.md"):
        if candidate.is_file():
            return candidate
    return ROOT / "report_draft.md"


def run(command: list[str]) -> bool:
    print("Running:", " ".join(command), flush=True)
    result = subprocess.run(command, cwd=ROOT)
    return result.returncode == 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", nargs="?", type=Path, default=default_draft())
    args = parser.parse_args()
    draft = args.draft.resolve()
    if not draft.is_file() and not args.draft.is_absolute():
        draft = next((candidate for candidate in (ROOT / args.draft, ROOT.parent / args.draft)
                      if candidate.is_file()), draft)
    if not draft.is_file():
        parser.error(f"Solar draft not found: {draft}")
    content = draft.read_text(encoding="utf-8-sig")
    issues = []
    if re.search(r"\((?:PubChem|ChEMBL)\)", content, re.I):
        issues.append("Replace the (PubChem)/(ChEMBL) placeholder cells with verified identifiers, or remove the duplicate placeholder table and use {{table:TAB_DB}}.")
    if re.search(r"(?m)^## References\s*$", content):
        issues.append("Remove the manually written References section. Cite sources in the body with [@DOI] or [@SOURCE_ID]; the renderer builds the verified list.")
    if issues:
        for issue in issues:
            print("DRAFT NEEDS REVISION:", issue, file=sys.stderr)
        return 1

    with tempfile.TemporaryDirectory(prefix="solar_report_") as directory:
        staged = Path(directory) / FINAL.name
        docx = staged.with_suffix(".docx")
        pdf = staged.with_suffix(".pdf")
        validation = staged.with_suffix(".validation.json")
        if not run([sys.executable, str(ROOT / "experiment/scripts/render_solar_report.py"),
                    str(draft), "--output", str(docx), "--pdf", str(pdf)]):
            print("Rendering failed. Revise the draft or resolve the reported error, then rerun this command.", file=sys.stderr)
            return 1
        if not run([sys.executable, str(ROOT / "experiment/scripts/check_report_pipeline.py"),
                    str(docx), str(pdf), "--qa", str(validation)]):
            print("Validation failed. Revise the draft or resolve the reported checks, then rerun this command.", file=sys.stderr)
            return 1

        FINAL.parent.mkdir(parents=True, exist_ok=True)
        final_docx, final_pdf = FINAL.with_suffix(".docx"), FINAL.with_suffix(".pdf")
        shutil.copy2(docx, final_docx)
        shutil.copy2(pdf, final_pdf)
        assembly = json.loads(staged.with_suffix(".qa.json").read_text(encoding="utf-8"))
        assembly.update(docx=str(final_docx), pdf=str(final_pdf))
        FINAL.with_suffix(".qa.json").write_text(json.dumps(assembly, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        checked = json.loads(validation.read_text(encoding="utf-8"))
        checked.update(docx=str(final_docx), pdf=str(final_pdf))
        for item in checked["checks"].values():
            if "command" in item:
                item["command"] = [str(final_docx) if x == str(docx) else str(final_pdf) if x == str(pdf) else x
                                   for x in item["command"]]
        FINAL.with_suffix(".validation.json").write_text(json.dumps(checked, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"PASS: {final_docx} and {final_pdf}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
