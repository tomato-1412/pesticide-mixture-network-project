"""Assemble the fixed DOCX from prose written by Solar Pro4 and local assets."""

import argparse
from datetime import date, datetime, timezone
from io import BytesIO
import json
from pathlib import Path
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor

from report_layout_data import ROOT, load_layout, read_rows, table_rows

HANGUL = re.compile(r"[\u1100-\u11FF\u3130-\u318F\uA960-\uA97F\uAC00-\uD7FF]")
DISPLAY_CAPTION = re.compile(r"^(?:Figure|Fig\.|Table)\s+\d+\s*(?:[.:\u2013-]|\(\s*source\s*:)", re.I)


def validated_payload(path, layout):
    payload = json.loads(path.read_text(encoding="utf-8-sig"))
    fields = {"date", "sections", "paper_dois", "institutional_ids"}
    if not isinstance(payload, dict) or set(payload) != fields:
        raise ValueError("Prose JSON must contain date, sections, paper_dois, and institutional_ids.")
    report_date = payload["date"]
    if not isinstance(report_date, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", report_date):
        raise ValueError("date must be a real YYYY-MM-DD date.")
    date.fromisoformat(report_date)
    slots = {block["slot"] for block in layout["body"] if "slot" in block}
    sections = payload["sections"]
    if not isinstance(sections, dict) or set(sections) != slots:
        provided = set(sections) if isinstance(sections, dict) else set()
        raise ValueError(f"Invalid prose slots. Missing {sorted(slots - provided)}. Extra {sorted(provided - slots)}.")
    for slot, paragraphs in sections.items():
        if not isinstance(paragraphs, list) or not paragraphs:
            raise ValueError(f"{slot} must contain a list of English paragraphs.")
        for paragraph in paragraphs:
            if not isinstance(paragraph, str) or not paragraph.strip() or HANGUL.search(paragraph):
                raise ValueError(f"{slot} must contain nonempty English paragraphs.")
            if any(DISPLAY_CAPTION.match(line.strip()) for line in paragraph.splitlines()):
                raise ValueError(f"Remove the display caption in {slot}. Assembly inserts the fixed captions.")
    return payload


def selected_records(values, required, records, normalize, label):
    if not isinstance(values, list) or any(not isinstance(value, str) or not value.strip() for value in values):
        raise ValueError(f"{label} must be a list of nonempty source identifiers.")
    selected = {normalize(value.strip()) for value in values}
    missing = {normalize(value) for value in required} - selected
    unknown = selected - records.keys()
    if missing or unknown:
        raise ValueError(f"Invalid {label}. Missing {sorted(missing)}. Unknown {sorted(unknown)}.")
    return [records[key] for key in sorted(selected)]


def reference_entries(payload, layout):
    papers = {row["doi"].casefold(): row for row in read_rows("data/literature/verified_references.csv")}
    institutions = {row["source_id"]: row for row in read_rows("data/literature/institutional_references.csv")}
    selected_papers = selected_records(
        payload["paper_dois"], layout["required_paper_dois"], papers, str.casefold, "paper_dois"
    )
    selected_institutions = selected_records(
        payload["institutional_ids"], layout["required_institutional_ids"], institutions, str.upper,
        "institutional_ids",
    )
    entries = []
    for row in selected_papers:
        journal = row["journal"]
        if row["volume"]:
            journal += f', {row["volume"]}'
            if row["issue"]:
                journal += f'({row["issue"]})'
        if row["pages_or_article"]:
            journal += f', {row["pages_or_article"]}'
        entries.append(
            f'{row["authors_full"]} ({row["publication_year"]}). {row["title"].rstrip(".")}. '
            f'{journal}. https://doi.org/{row["doi"]}'
        )
    for row in selected_institutions:
        entries.append(f'{row["organization"]} ({row["year"]}). {row["title"]}. {row["url"]}')
    return sorted(entries, key=str.casefold)


def configure_document(document, payload, layout):
    section = document.sections[0]
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.left_margin = section.right_margin = Mm(23)
    section.top_margin = section.bottom_margin = Mm(23)
    section.different_first_page_header_footer = True
    for name, size in (("Normal", 11), ("Title", 25), ("Heading 1", 15), ("Heading 2", 12), ("Caption", 10)):
        style = document.styles[name]
        style.font.name = "Batang"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string("222222")
        fonts = style.element.get_or_add_rPr().rFonts
        fonts.set(qn("w:eastAsia"), "Batang")
        fonts.set(qn("w:cs"), "Batang")
    normal = document.styles["Normal"].paragraph_format
    normal.space_after = Pt(7)
    normal.line_spacing = 1.18
    caption = document.styles["Caption"]
    caption.font.italic = False
    caption.paragraph_format.keep_together = True
    caption.paragraph_format.keep_with_next = False
    properties = document.core_properties
    properties.title = layout["title"]
    properties.author = layout["author"]
    properties.created = properties.modified = datetime.fromisoformat(payload["date"]).replace(tzinfo=timezone.utc)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)


def add_table(document, block):
    caption = document.add_paragraph(block["caption"], style="Caption")
    caption.paragraph_format.keep_with_next = True
    rows = table_rows(block)
    table = document.add_table(rows=len(rows), cols=len(rows[0]), style="Table Grid")
    table.autofit = False
    width_map = {
        3: (88, 38, 38),
        4: (32, 75, 16, 41),
        5: (30, 34, 16, 18, 66),
        6: (18, 18, 24, 24, 38, 42),
        8: (23, 20, 16, 20, 20, 18, 24, 23),
    }
    widths = width_map.get(len(rows[0]), tuple(174 // len(rows[0]) for _ in rows[0]))
    for column, width in zip(table.columns, widths, strict=True):
        column.width = Mm(width)
    for index, (row, values) in enumerate(zip(table.rows, rows, strict=True)):
        properties = row._tr.get_or_add_trPr()
        properties.append(OxmlElement("w:cantSplit"))
        if index == 0:
            properties.append(OxmlElement("w:tblHeader"))
        for cell, value, width in zip(row.cells, values, widths, strict=True):
            cell.width = Mm(width)
            paragraph = cell.paragraphs[0]
            paragraph.paragraph_format.space_after = Pt(3)
            paragraph.paragraph_format.keep_with_next = index < len(rows) - 1
            run = paragraph.add_run(value)
            run.bold = index == 0
            run.font.size = Pt(8.5 if len(rows[0]) >= 6 else 10)
    if block.get("note"):
        note = document.add_paragraph(block["note"], style="Caption")
        note.paragraph_format.keep_together = True
        note.paragraph_format.space_before = Pt(2)
        note.paragraph_format.space_after = Pt(8)
        for run in note.runs:
            run.italic = True
            run.font.size = Pt(9)


def build_document(payload, layout):
    references = reference_entries(payload, layout)
    document = Document()
    configure_document(document, payload, layout)
    title = document.add_paragraph(layout["title"], style="Title")
    title.paragraph_format.space_before = Pt(140)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for credit in (f'Author: {layout["author"]}', f'Date: {payload["date"]}'):
        document.add_paragraph(credit).alignment = WD_ALIGN_PARAGRAPH.CENTER
    document.add_page_break()
    for block in layout["body"]:
        match block["type"]:
            case "section":
                document.add_heading(block["heading"], block["level"])
            case "figure":
                image = document.add_paragraph()
                image.alignment = WD_ALIGN_PARAGRAPH.CENTER
                image.paragraph_format.keep_with_next = True
                image.add_run().add_picture(str(ROOT / block["path"]), width=Mm(164))
                document.add_paragraph(block["caption"], style="Caption")
            case "table":
                add_table(document, block)
            case "prose":
                pass
            case _:
                raise ValueError(f'Unknown layout block: {block["type"]}')
        if "slot" in block:
            for paragraph in payload["sections"][block["slot"]]:
                document.add_paragraph(paragraph.strip())
    for reference in references:
        document.add_paragraph(reference)
    return document


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prose", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    try:
        if args.output.suffix.lower() != ".docx":
            raise ValueError("--output must end in .docx.")
        if args.output.resolve() == args.prose.resolve():
            raise ValueError("Prose input and DOCX output must be different files.")
        if args.output.exists() and not args.overwrite:
            raise FileExistsError(f"{args.output} already exists. Use --overwrite to replace it.")
        layout = load_layout()
        payload = validated_payload(args.prose, layout)
        document = build_document(payload, layout)
        with BytesIO() as buffer:
            document.save(buffer)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            with args.output.open("wb" if args.overwrite else "xb") as stream:
                stream.write(buffer.getbuffer())
    except (ValueError, OSError) as error:
        parser.exit(1, f"Assembly failed. {error}\n")
    print(f"Created {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
