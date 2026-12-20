"""Regression checks for the fixed report block contract."""

from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

SCRIPTS = Path(__file__).resolve().parents[2] / "experiment/scripts"
sys.path.insert(0, str(SCRIPTS))

from assemble_report import build_document  # noqa: E402
from check_report_structure import check_docx, thumbnail, image_rms  # noqa: E402
from report_layout_data import ROOT, load_layout  # noqa: E402


class ReportStructureTest(unittest.TestCase):
    def setUp(self):
        self.layout = load_layout()
        slots = {block["slot"] for block in self.layout["body"] if "slot" in block}
        self.payload = {
            "date": "2026-12-21",
            "sections": {slot: [f"Source-linked test paragraph for {slot}."] for slot in slots},
            "paper_dois": self.layout["required_paper_dois"],
            "institutional_ids": self.layout["required_institutional_ids"],
        }

    def check_document(self, document):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "test.docx"
            document.save(path)
            return check_docx(path, self.layout)

    def test_canonical_assembly_has_fixed_source_blocks(self):
        self.assertEqual(self.check_document(build_document(self.payload, self.layout)), [])

    def test_changed_figure_number_fails(self):
        document = build_document(self.payload, self.layout)
        caption = next(p for p in document.paragraphs if p.text.startswith("Figure 1."))
        caption.text = caption.text.replace("Figure 1.", "Figure 2.", 1)
        self.assertTrue(self.check_document(document))

    def test_extra_heading_fails(self):
        document = build_document(self.payload, self.layout)
        document.add_heading("New unapproved section", 3)
        self.assertTrue(self.check_document(document))

    def test_four_prepared_figures_are_visually_distinct(self):
        figures = [b for b in self.layout["body"] if b["type"] == "figure"]
        thumbs = [thumbnail((ROOT / b["path"]).read_bytes()) for b in figures]
        for index, left in enumerate(thumbs):
            for right in thumbs[index + 1:]:
                self.assertGreater(image_rms(left, right), 8.0)

    def test_report_tables_are_summarized_and_fit_a4_content_width(self):
        from report_layout_data import table_rows
        pathway = next(block for block in self.layout["body"] if block.get("id") == "TAB_PATHWAY")
        self.assertEqual(len(table_rows(pathway)) - 1, 7)
        widths = {3: (88, 38, 38), 4: (32, 75, 16, 41), 5: (30, 34, 16, 18, 66),
                  6: (18, 18, 24, 24, 38, 42), 8: (23, 20, 16, 20, 20, 18, 24, 23)}
        for block in (b for b in self.layout["body"] if b["type"] == "table"):
            self.assertLessEqual(sum(widths[len(table_rows(block)[0])]), 164)


if __name__ == "__main__":
    unittest.main()
