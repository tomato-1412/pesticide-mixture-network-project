"""Assemble Solar-authored Markdown and report IDs into DOCX and a Word-rendered PDF.

Usage: python experiment/scripts/render_solar_report.py solar-authored.md --output report/final.docx
Directives on their own line: {{figure:FIG_B}}, {{table:TAB_NORRIS}}.
Citations in text: [@10.3390/insects12020154]. The renderer never writes research prose.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "experiment/report_input/manifest.json"
FIGURE = re.compile(r"^\{\{figure:(FIG_[A-Z])\}\}$")
TABLE = re.compile(r"^\{\{table:(TAB_[A-Z]+)\}\}$")
FIGURE_IDS = re.compile(r"\bFIG_([A-Z])\b")
CITE = re.compile(r"\[@(10\.[^\]]+|EPA_2004|PUBCHEM|CHEMBL|UNIPROT|REACTOME)\]", re.I)
SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9])")
MD_TABLE_SEPARATOR = re.compile(r"^\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?$" )


def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def export_pdf(docx: Path, pdf: Path) -> None:
    """Use Word on Windows or an installed LibreOffice elsewhere."""
    if sys.platform == "win32":
        import win32com.client
        word = win32com.client.DispatchEx("Word.Application")
        word.Visible = False
        try:
            opened = word.Documents.Open(str(docx.resolve()), ReadOnly=True)
            try:
                opened.ExportAsFixedFormat(str(pdf.resolve()), 17)
            finally:
                opened.Close(False)
        finally:
            word.Quit()
        return
    office = shutil.which("libreoffice") or shutil.which("soffice")
    if office is None:
        raise RuntimeError("PDF export requires Microsoft Word on Windows or LibreOffice on this system")
    with tempfile.TemporaryDirectory(prefix="solar_pdf_") as directory:
        result = subprocess.run([office, "--headless", "--convert-to", "pdf:writer_pdf_Export",
                                 "--outdir", directory, str(docx.resolve())],
                                capture_output=True, text=True, timeout=120)
        generated = Path(directory) / f"{docx.stem}.pdf"
        if result.returncode or not generated.is_file():
            raise RuntimeError(f"LibreOffice PDF export failed: {result.stdout} {result.stderr}")
        shutil.copy2(generated, pdf)


def render(source: Path, output: Path, pdf: Path | None, smoke_test=False):
    from check_report_input import check
    check()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    figures = {r["figure_id"]: r for r in rows(manifest["figures"])}
    recommended_figures = set(manifest["recommended_figure_ids"])
    tables = {r["table_id"]: r for r in rows(manifest["tables"])}
    references = {r["doi"].lower(): r for r in rows(manifest["references"])}
    institutions = {r["source_id"].lower(): r for r in rows(manifest["institutional_references"])}
    content = source.read_text(encoding="utf-8-sig")
    if not smoke_test and "Author: Solar Pro4" not in content:
        raise ValueError("Solar-authored input must contain Author: Solar Pro4")
    if not re.search(r"^# .+", content, re.M):
        raise ValueError("Solar-authored input needs a report title as '# ...'")
    title = re.search(r"^# (.+)$", content, re.M).group(1).strip()
    repeated = repeated_sentences(content)
    if repeated:
        print("REVIEW: repeated sentence(s) found in Solar-authored input:")
        for sentence, count in repeated:
            print(f"  {count}x: {sentence}")
    used_refs = []
    author_year = re.compile(r"\b([A-Z][A-Za-z-]+)(?:\s+et al\.)?(?:\s*(?:&|and)\s*[A-Z][A-Za-z-]+)?\s*\((\d{4})\)")
    for surname, year in author_year.findall(content):
        matches = [doi for doi, item in references.items()
                   if item["publication_year"] == year
                   and surname.casefold() in {name.strip().split()[-1].casefold()
                                              for name in item["authors_full"].split(";")}]
        if len(matches) == 1 and matches[0] not in used_refs:
            used_refs.append(matches[0])

    def cite(match):
        doi = match.group(1).lower()
        if doi in institutions:
            if doi not in used_refs:
                used_refs.append(doi)
            item = institutions[doi]
            return f"({item['organization']}, {item['year']})"
        if doi not in references:
            raise ValueError(f"Citation absent from verified references: {doi}")
        if doi not in used_refs:
            used_refs.append(doi)
        r = references[doi]
        surnames = [name.strip().split()[-1] for name in r["authors_full"].split(";")]
        authors = surnames[0] if len(surnames) == 1 else (
            f"{surnames[0]} & {surnames[1]}" if len(surnames) == 2 else f"{surnames[0]} et al.")
        return f"({authors}, {r['publication_year']})"

    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin, section.bottom_margin = Cm(1.5), Cm(1.5)
    section.left_margin = section.right_margin = Cm(2)
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = "Batang", Pt(11)
    normal.paragraph_format.line_spacing = 1.6
    normal.paragraph_format.space_after = Pt(3)
    for style in ("Title", "Heading 1", "Heading 2", "Heading 3"):
        doc.styles[style].font.name = "Batang"
    cover_title = doc.add_paragraph(title, style="Title")
    cover_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cover_author = doc.add_paragraph("Author: Solar Pro4")
    cover_author.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cover_date = doc.add_paragraph(f"Date: {date.today().isoformat()}")
    cover_date.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_page_break()
    used_figures = []
    used_tables = []
    paragraphs = []
    lines = content.splitlines()
    index = 0

    def flush():
        if paragraphs:
            doc.add_paragraph(CITE.sub(cite, " ".join(paragraphs)))
            paragraphs.clear()

    while index < len(lines):
        raw = lines[index]
        index += 1
        line = raw.strip()
        if line == f"# {title}" or re.match(r"^(?:Author|Date)\s*:", line, re.I):
            continue
        if not line:
            flush()
            continue
        if line.startswith("|") and index < len(lines) and MD_TABLE_SEPARATOR.fullmatch(lines[index].strip()):
            flush()
            header = [c.strip() for c in line.strip("|").split("|")]
            index += 1
            data_rows = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                data_rows.append([c.strip() for c in lines[index].strip().strip("|").split("|")])
                index += 1
            table = doc.add_table(rows=1, cols=len(header))
            table.style = "Table Grid"
            for cell, value in zip(table.rows[0].cells, header):
                cell.text = re.sub(r"\*\*(.*?)\*\*", r"\1", value)
            for values in data_rows:
                if len(values) != len(header):
                    raise ValueError(f"Markdown table row has {len(values)} cells; expected {len(header)}")
                for cell, value in zip(table.add_row().cells, values):
                    cell.text = re.sub(r"\*\*(.*?)\*\*", r"\1", value)
            used_tables.append("markdown")
            continue
        if line == "---":
            flush()
            continue
        if line.startswith("> "):
            flush()
            paragraph = doc.add_paragraph(CITE.sub(cite, line[2:]))
            paragraph.style = "Quote"
            continue
        if re.match(r"^\d+\.\s+", line):
            flush()
            paragraph = doc.add_paragraph(re.sub(r"^\d+\.\s+", "", line))
            paragraph.style = "List Number"
            continue
        if line.startswith("**") and line.endswith("**") and len(line) > 4:
            flush()
            paragraph = doc.add_paragraph()
            paragraph.add_run(line[2:-2]).bold = True
            continue
        m = FIGURE.fullmatch(line)
        if m:
            flush()
            fid = m.group(1)
            if fid not in figures:
                raise ValueError(f"Unknown figure ID: {fid}")
            item = figures[fid]
            doc.add_picture(str(ROOT / item["path"]), width=Cm(12))
            caption = doc.add_paragraph(f"Figure {len(used_figures)+1}. {item['caption_facts']}. {item['caption_limit']}.")
            caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
            used_figures.append(fid)
            continue
        figure_ids = ["FIG_" + letter for letter in FIGURE_IDS.findall(line)]
        if figure_ids:
            line = FIGURE_IDS.sub("", line)
        m = TABLE.fullmatch(line)
        if m:
            flush()
            tid = m.group(1)
            if tid not in tables:
                raise ValueError(f"Unknown table ID: {tid}")
            item = tables[tid]
            columns = item["columns"].split(";")
            values = rows(item["path"])
            tab = doc.add_table(rows=1, cols=len(columns))
            tab.style = "Table Grid"
            for cell, name in zip(tab.rows[0].cells, columns):
                cell.text = name.replace("_", " ")
            for value in values:
                for cell, name in zip(tab.add_row().cells, columns):
                    cell.text = value[name]
            used_tables.append(tid)
            continue
        if line.startswith("# "):
            flush()
            doc.add_paragraph(CITE.sub(cite, line[2:]), style="Title")
        elif line.startswith("## "):
            flush()
            doc.add_paragraph(CITE.sub(cite, line[3:]), style="Heading 1")
        elif line.startswith("### "):
            flush()
            doc.add_paragraph(CITE.sub(cite, line[4:]), style="Heading 2")
        elif line.startswith("- "):
            flush()
            doc.add_paragraph(CITE.sub(cite, line[2:]), style="List Bullet")
        else:
            paragraphs.append(re.sub(r"\*\*(.*?)\*\*", r"\1", line))
        for fid in figure_ids:
            if fid not in used_figures and fid in figures and fid in recommended_figures:
                item = figures[fid]
                doc.add_picture(str(ROOT / item["path"]), width=Cm(12))
                caption = doc.add_paragraph(f"Figure {len(used_figures)+1}. {item['caption_facts']}. {item['caption_limit']}.")
                caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
                used_figures.append(fid)
    flush()
    if not used_figures and not smoke_test:
        raise ValueError("No analysis figure selected; use relevant figure IDs from the manifest")
    if used_refs:
        doc.add_paragraph("References", style="Heading 1")
        for doi in used_refs:
            if doi in institutions:
                r = institutions[doi]
                citation = f"{r['organization']}. ({r['year']}). {r['title']}. {r['url']}"
            else:
                r = references[doi]
                citation = f"{r['authors_full'].replace(';', ',')}. ({r['publication_year']}). {r['title']}. {r['journal']}, {r['volume']}({r['issue']}), {r['pages_or_article']}. https://doi.org/{r['doi']}"
            doc.add_paragraph(citation)
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)
    count = None
    if pdf:
        export_pdf(output, pdf)
        count = len(PdfReader(str(pdf), strict=False).pages)
        if count > 20:
            raise RuntimeError(f"Rendered PDF has {count} pages (limit 20): {pdf}")
        print(f"Rendered {count} PDF pages: {pdf}")
    print(f"Assembled {output}: {len(used_figures)} figures, {len(used_tables)} tables, {len(used_refs)} source references")
    qa = {"schema_version": "1.0", "source_markdown": str(source.resolve()),
          "source_sha256": hashlib.sha256(content.encode("utf-8")).hexdigest(),
          "docx": str(output.resolve()), "pdf": str(pdf.resolve()) if pdf else None,
          "pdf_pages": count, "figure_ids": used_figures, "table_ids": used_tables,
          "reference_ids": used_refs, "repeated_sentence_review": repeated,
          "renderer_smoke_test": smoke_test}
    output.with_suffix(".qa.json").write_text(json.dumps(qa, indent=2) + "\n", encoding="utf-8")


def repeated_sentences(content: str):
    """Find verbatim repeated prose while ignoring Markdown headings and citations."""
    counts = {}
    for raw in content.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("{{") or line.startswith("[@"):
            continue
        line = re.sub(r"\[@10\.[^\]]+\]", "", line)
        for sentence in SENTENCE.split(line):
            normalized = re.sub(r"\s+", " ", sentence).strip(" -*\t").casefold()
            if len(normalized.split()) >= 8:
                counts.setdefault(normalized, [sentence.strip(), 0])[1] += 1
    return sorted((sentence, count) for sentence, count in counts.values() if count > 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("solar_markdown", type=Path)
    parser.add_argument("--output", type=Path, default=ROOT / "report/selected_mixture_decision_report.docx")
    parser.add_argument("--pdf", type=Path)
    parser.add_argument("--smoke-test", action="store_true", help="Allow a clearly labelled renderer test fixture without author attribution")
    args = parser.parse_args()
    render(args.solar_markdown, args.output, args.pdf, args.smoke_test)
