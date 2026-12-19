"""Check that a Solar-authored DOCX contains the prepared visual material."""

from __future__ import annotations

import argparse
from pathlib import Path
from zipfile import ZipFile

from docx import Document


REPO_ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "docx",
        nargs="?",
        type=Path,
        default=REPO_ROOT / "report" / "selected_mixture_decision_report.docx",
    )
    args = parser.parse_args()
    if not args.docx.is_file():
        parser.error(f"DOCX not found: {args.docx}")

    document = Document(args.docx)
    with ZipFile(args.docx) as archive:
        images = [name for name in archive.namelist() if name.startswith("word/media/") and name.lower().endswith((".png", ".jpg", ".jpeg"))]
    table_columns = [len(table.columns) for table in document.tables]
    long_paragraphs = [len(paragraph.text.split()) for paragraph in document.paragraphs if len(paragraph.text.split()) > 130]

    print(f"File: {args.docx}")
    print(f"Embedded image files: {len(images)}; editable tables: {len(table_columns)}; table columns: {table_columns}")
    print(f"Paragraphs over 130 words: {len(long_paragraphs)}")

    issues = []
    if len(images) < 4:
        issues.append("fewer than four embedded figure images")
    if len(table_columns) < 3:
        issues.append("fewer than three editable tables")
    if any(columns > 4 for columns in table_columns):
        issues.append("a table has more than four columns")
    if long_paragraphs:
        issues.append("a paragraph exceeds 130 words")
    if issues:
        for issue in issues:
            print(f"FAIL: {issue}")
        return 1
    print("Visual structure check passed; inspect the rendered pages for legibility.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
