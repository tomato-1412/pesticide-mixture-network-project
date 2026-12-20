"""Check report structure and the rendered PDF page limit."""

from __future__ import annotations

import argparse
from pathlib import Path
from zipfile import ZipFile

from docx import Document


REPO_ROOT = Path(__file__).resolve().parents[2]
PAGE_LIMIT = 20


def pdf_page_count(path: Path) -> int:
    """Read the rendered page count using an installed PDF library."""
    try:
        from pypdf import PdfReader
    except ImportError:
        try:
            import fitz
        except ImportError as error:
            raise RuntimeError(
                "Install pypdf or PyMuPDF to inspect rendered PDF pages."
            ) from error
        with fitz.open(path) as document:
            return len(document)
    return len(PdfReader(str(path), strict=False).pages)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "docx",
        nargs="?",
        type=Path,
        default=REPO_ROOT / "report" / "selected_mixture_decision_report.docx",
    )
    parser.add_argument(
        "--rendered-pdf",
        type=Path,
        help="PDF rendered from this DOCX; required to verify the actual page limit",
    )
    args = parser.parse_args()
    if not args.docx.is_file():
        parser.error(f"DOCX not found: {args.docx}")

    if args.rendered_pdf is None:
        parser.error("Pass --rendered-pdf with the final DOCX rendered to PDF.")
    if not args.rendered_pdf.is_file():
        parser.error(f"Rendered PDF not found: {args.rendered_pdf}")

    document = Document(args.docx)
    with ZipFile(args.docx) as archive:
        images = [name for name in archive.namelist() if name.startswith("word/media/") and name.lower().endswith((".png", ".jpg", ".jpeg"))]
    table_columns = [len(table.columns) for table in document.tables]
    long_paragraphs = [
        (index + 1, len(paragraph.text.split()))
        for index, paragraph in enumerate(document.paragraphs)
        if len(paragraph.text.split()) > 120
    ]
    report_text = "\n".join(paragraph.text for paragraph in document.paragraphs)
    missing_figure_captions = [
        label
        for label in ("Figure C", "Figure E")
        if label.casefold() not in report_text.casefold()
    ]

    print(f"File: {args.docx}")
    print(f"Embedded image files: {len(images)}; editable tables: {len(table_columns)}; table columns: {table_columns}")
    print(f"Paragraphs over 120 words: {long_paragraphs}")

    issues = []
    if len(images) < 5:
        issues.append("fewer than five embedded figure images")
    if len(table_columns) < 3:
        issues.append("fewer than three editable tables")
    if any(columns > 4 for columns in table_columns):
        issues.append("a table has more than four columns")
    if long_paragraphs:
        issues.append("a paragraph exceeds the 120-word guidance")
    if missing_figure_captions:
        issues.append(
            "missing required captions: " + ", ".join(missing_figure_captions)
        )
    try:
        page_count = pdf_page_count(args.rendered_pdf)
    except RuntimeError as error:
        issues.append(str(error))
        page_count = 0
    else:
        print(f"Rendered PDF pages: {page_count} (maximum {PAGE_LIMIT})")
        if page_count > PAGE_LIMIT:
            issues.append(
                f"rendered PDF has {page_count} pages; maximum is {PAGE_LIMIT}"
            )
    if issues:
        for issue in issues:
            print(f"FAIL: {issue}")
        return 1
    print("Visual structure check passed.")
    print(
        "Manual page-by-page review still required: confirm an English-only cover, "
        "legible tables and figures, captions kept with images, no stranded table "
        "rows or headings, and no mostly empty pages."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
