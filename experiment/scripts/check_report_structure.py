"""Check the fixed report blocks and source displays in the DOCX and rendered PDF."""

from __future__ import annotations

import argparse
from hashlib import sha256
from io import BytesIO
import re
from zipfile import BadZipFile

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph
from PIL import Image, ImageChops, ImageOps, ImageStat
from pypdf import PdfReader
from pypdf.errors import PdfReadError

from report_layout_data import ROOT, load_layout, table_rows


FIGURE = re.compile(r"^\s*Figure\s+(\d+)\s*[.]", re.I)
TABLE = re.compile(r"^\s*Table\s+(\d+)\s*[.]", re.I)
PDF_FIGURE = re.compile(r"(?m)^\s*Figure\s+(\d+)\s*[.]", re.I)
PDF_TABLE = re.compile(r"(?m)^\s*Table\s+(\d+)\s*[.]", re.I)
PDF_IMAGE_MAX_RMS = 8.0


def expected_events(layout):
    events = []
    for block in layout["body"]:
        match block["type"]:
            case "section":
                events.append(("heading", block["level"], block["heading"]))
            case "figure":
                events.append(("image", block["id"], sha256((ROOT / block["path"]).read_bytes()).hexdigest()))
                events.append(("figure_caption", block["number"], block["caption"]))
            case "table":
                events.append(("table_caption", block["number"], block["caption"]))
                events.append(("table", block["id"], table_rows(block)))
    return events


def docx_events(path):
    document = Document(path)
    events = []
    for element in document.element.body.iterchildren():
        if element.tag == qn("w:tbl"):
            table = Table(element, document)
            rows = tuple(tuple(cell.text for cell in row.cells) for row in table.rows)
            events.append(("table", None, rows))
            continue
        if element.tag != qn("w:p"):
            continue
        paragraph = Paragraph(element, document)
        if match := re.fullmatch(r"Heading ([1-9])", paragraph.style.name):
            events.append(("heading", int(match.group(1)), paragraph.text))
        elif match := FIGURE.match(paragraph.text):
            events.append(("figure_caption", int(match.group(1)), paragraph.text))
        elif match := TABLE.match(paragraph.text):
            events.append(("table_caption", int(match.group(1)), paragraph.text))
        for blip in element.iter(qn("a:blip")):
            rid = blip.get(qn("r:embed"))
            if not rid or rid not in document.part.rels or document.part.rels[rid].is_external:
                events.append(("image", None, "missing or external image relationship"))
            else:
                blob = document.part.rels[rid].target_part.blob
                events.append(("image", None, sha256(blob).hexdigest()))
    return events


def check_docx(path, layout):
    expected = expected_events(layout)
    actual = docx_events(path)
    problems = []
    if len(actual) != len(expected):
        problems.append(f"DOCX has {len(actual)} structural blocks; fixed layout requires {len(expected)}")
    for index, (wanted, found) in enumerate(zip(expected, actual), 1):
        if wanted[0] != found[0] or wanted[2] != found[2] or (wanted[0] not in {"image", "table"} and wanted[1] != found[1]):
            problems.append(
                f"DOCX block {index}: expected {wanted[0]} {str(wanted[2])[:65]!r}; "
                f"found {found[0]} {str(found[2])[:65]!r}"
            )
            break
    return problems


def thumbnail(data):
    with Image.open(BytesIO(data)) as raw:
        rgba = raw.convert("RGBA")
        white = Image.new("RGBA", rgba.size, "white")
        white.alpha_composite(rgba)
        gray = white.convert("L")
        return ImageOps.pad(gray, (96, 64), method=Image.Resampling.LANCZOS, color=255)


def image_rms(left, right):
    return ImageStat.Stat(ImageChops.difference(left, right)).rms[0]


def check_pdf(path, layout):
    figures = [block for block in layout["body"] if block["type"] == "figure"]
    tables = [block for block in layout["body"] if block["type"] == "table"]
    expected_images = {block["id"]: thumbnail((ROOT / block["path"]).read_bytes()) for block in figures}
    reader = PdfReader(str(path), strict=False)
    observed_images = []
    observed_captions = []
    observed_tables = []
    problems = []
    for page_number, page in enumerate(reader.pages, 1):
        text = page.extract_text() or ""
        captions = [int(value) for value in PDF_FIGURE.findall(text)]
        observed_captions.extend((number, page_number) for number in captions)
        observed_tables.extend((int(value), page_number) for value in PDF_TABLE.findall(text))
        for image in page.images:
            current = thumbnail(image.data)
            scores = [(image_rms(current, expected), figure_id) for figure_id, expected in expected_images.items()]
            score, figure_id = min(scores)
            if score > PDF_IMAGE_MAX_RMS:
                problems.append(f"PDF page {page_number} has an image outside the fixed figure set (RMS {score:.1f})")
            observed_images.append((figure_id, page_number))
    if [figure_id for figure_id, _ in observed_images] != [block["id"] for block in figures]:
        problems.append("PDF figure identities/order differ from the fixed layout")
    if [number for number, _ in observed_captions] != [block["number"] for block in figures]:
        problems.append("PDF figure caption numbers/order differ from the fixed layout")
    for (figure_id, image_page), (number, caption_page) in zip(observed_images, observed_captions):
        if image_page != caption_page:
            problems.append(f"PDF {figure_id} image and Figure {number} caption are on different pages")
    if [number for number, _ in observed_tables] != [block["number"] for block in tables]:
        problems.append("PDF table caption numbers/order differ from the fixed layout")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx")
    parser.add_argument("pdf", nargs="?", help="Rendered PDF; omit for DOCX-only preflight")
    args = parser.parse_args()
    layout = load_layout()
    problems = []
    try:
        problems.extend(check_docx(args.docx, layout))
    except (BadZipFile, OSError, ValueError) as error:
        problems.append(f"DOCX structure could not be read: {error}")
    if args.pdf:
        try:
            problems.extend(check_pdf(args.pdf, layout))
        except (PdfReadError, OSError, ValueError) as error:
            problems.append(f"PDF structure could not be read: {error}")
    for problem in problems:
        print("FAIL:", problem)
    if problems:
        return 1
    print("Fixed DOCX/PDF structure and source displays passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
