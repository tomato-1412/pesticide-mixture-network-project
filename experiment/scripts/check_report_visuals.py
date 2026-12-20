"""Check report structure and the rendered PDF page limit."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from zipfile import ZipFile

from docx import Document


REPO_ROOT = Path(__file__).resolve().parents[2]
PAGE_LIMIT = 20
MIN_PDF_FIGURES = 4
HANGUL = re.compile(r"[\u1100-\u11FF\u3130-\u318F\uA960-\uA97F\uAC00-\uD7FF]")
FIGURE_CAPTION = re.compile(r"(?m)^\s*(?:Figure|Fig\.)\s+(\d+)\s*(?:[.:\u2013-]|\(\s*source\s*:)", re.I)


def pdf_pages(path: Path):
    """Read rendered pages and count image XObjects on each page."""
    from pypdf import PdfReader

    pages = PdfReader(str(path), strict=False).pages
    return [(page.extract_text() or "", len(page.images)) for page in pages]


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
    normal_font = document.styles["Normal"].font.name
    with ZipFile(args.docx) as archive:
        images = [name for name in archive.namelist() if name.startswith("word/media/") and name.lower().endswith((".png", ".jpg", ".jpeg"))]
    table_columns = [len(table.columns) for table in document.tables]
    long_paragraphs = [
        (index + 1, len(paragraph.text.split()))
        for index, paragraph in enumerate(document.paragraphs)
        if len(paragraph.text.split()) > 120
    ]
    report_text = "\n".join(paragraph.text for paragraph in document.paragraphs)

    print(f"File: {args.docx}")
    print(f"Embedded image files: {len(images)}; editable tables: {len(table_columns)}; table columns: {table_columns}")
    print(f"Paragraphs over 120 words: {long_paragraphs}")

    issues = []
    suggestions = []
    if not images:
        issues.append("no embedded analysis figure")
    if not normal_font or normal_font.casefold() != "batang":
        issues.append(f"Normal style font is {normal_font or 'unset'}; set it to Batang")
    if any(columns > 4 for columns in table_columns):
        suggestions.append("inspect tables wider than four columns for readability")
    if long_paragraphs:
        suggestions.append("inspect paragraphs over 120 words for readability")
    try:
        pdf_data = pdf_pages(args.rendered_pdf)
    except Exception as error:
        issues.append(str(error))
        page_count = 0
    else:
        page_count = len(pdf_data)
        print(f"Rendered PDF pages: {page_count} (maximum {PAGE_LIMIT})")
        pdf_image_count = sum(count for _, count in pdf_data)
        print(f"Rendered PDF image objects: {pdf_image_count}")
        if pdf_image_count < MIN_PDF_FIGURES:
            issues.append(f"rendered PDF has {pdf_image_count} image objects; at least {MIN_PDF_FIGURES} required analysis figures must appear after export")
        for page_number, (page_text, image_count) in enumerate(pdf_data, 1):
            figure_captions = FIGURE_CAPTION.findall(page_text)
            if figure_captions and not image_count:
                issues.append(f"PDF page {page_number} has a figure caption but no figure image; keep the caption with its image")
            if image_count and not figure_captions:
                issues.append(f"PDF page {page_number} has a figure image but no figure caption; keep the image and caption on one page")
        if page_count > PAGE_LIMIT:
            issues.append(
                f"rendered PDF has {page_count} pages; maximum is {PAGE_LIMIT}"
            )
        pdf_text = [value for value, _ in pdf_data]
        normalized_pages = [re.sub(r"\s+", " ", value).casefold() for value in pdf_text]
        for paragraph in document.paragraphs:
            caption = FIGURE_CAPTION.match(paragraph.text)
            if not caption or len(paragraph.text) < 140:
                continue
            start = re.sub(r"\s+", " ", paragraph.text[:70]).casefold()
            end = re.sub(r"\s+", " ", paragraph.text[-70:]).casefold()
            start_pages = [i + 1 for i, value in enumerate(normalized_pages) if start in value]
            end_pages = [i + 1 for i, value in enumerate(normalized_pages) if end in value]
            if len(start_pages) == len(end_pages) == 1 and start_pages[0] != end_pages[0]:
                issues.append(f"Figure {caption.group(1)} caption splits across PDF pages {start_pages[0]} and {end_pages[0]}; shorten it or keep the paragraph together")
        korean_pages = [str(i + 1) for i, value in enumerate(pdf_text) if HANGUL.search(value)]
        if korean_pages:
            issues.append("Korean text found in rendered PDF page(s): " + ", ".join(korean_pages))
        pdf_full_text = re.sub(r"-\s*\n\s*", "-", "\n".join(pdf_text))
        for pattern, message in ((r"fipronil[- ]heavy", "Khan ratio direction is reversed"),
                                 (r"at least as potent as fipronil alone", "BMD10 wording overstates overlapping intervals"),
                                 (r"potency decrease", "LD50 potency direction is reversed"),
                                 (r"phenypyrazole", "chemical class is misspelled"),
                                 (r"(?:reduced|decreased)\s+(?:peak\s+)?sodium current\s+from\s*[−-]583\.6.{0,35}(?:to|toward)\s*[−-]316\.2", "Su control and treated current are reversed"),
                                 (r"seizure(?:s|\s+phenotypes?)\s+in\s+(?:all\s+)?seven\s+(?:cases|patients)", "Mohamed seizure count is overstated")):
            if re.search(pattern, pdf_full_text, re.I):
                issues.append("rendered PDF: " + message)
        if sum(len(value.strip()) for value in pdf_text) < 100:
            issues.append("PDF text could not be extracted for language review; inspect or OCR the rendered pages")
    if issues:
        for issue in issues:
            print(f"FAIL: {issue}")
        return 1
    for suggestion in suggestions:
        print("REVIEW:", suggestion)
    print("Visual structure check passed.")
    print(
        "Manual page-by-page review still required: confirm the Solar Pro4 cover, "
        "legible tables and figures, captions kept with images, no stranded table "
        "rows or headings, and no mostly empty pages."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
