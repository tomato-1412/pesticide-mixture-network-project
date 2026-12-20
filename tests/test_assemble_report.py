"""CLI regression coverage for the report assembly contract."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]


class AssembleReportTest(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.prose = self.directory / "prose.json"
        self.output = self.directory / "report.docx"
        layout = json.loads((ROOT / "experiment/report_input/report_layout.json").read_text(encoding="utf-8"))
        self.payload = {
            "date": "2026-12-21",
            "sections": {
                block["slot"]: [f'Regression fixture paragraph for {block["slot"]}.']
                for block in layout["body"] if "slot" in block
            },
            "paper_dois": layout["required_paper_dois"],
            "institutional_ids": layout["required_institutional_ids"],
        }

    def assemble(self, *opts):
        self.prose.write_text(json.dumps(self.payload), encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(ROOT / "experiment/scripts/assemble_report.py"),
             "--prose", str(self.prose), "--output", str(self.output), *opts],
            cwd=self.directory, capture_output=True, text=True,
        )

    def test_embeds_local_assets_in_order_with_source_rows_and_supplied_prose(self):
        result = self.assemble()
        self.assertEqual(result.returncode, 0, result.stderr)
        document = Document(self.output)
        self.assertEqual(document.styles["Normal"].font.name, "Batang")
        self.assertEqual(document.styles["Normal"].font.size.pt, 11)
        self.assertEqual(document.core_properties.author, "Solar Pro4")
        self.assertIn("Date: 2026-12-21", [item.text for item in document.paragraphs])
        self.assertEqual(len(document.tables), 2)
        self.assertEqual(
            [cell.text for cell in document.tables[0].rows[2].cells],
            ["Laboratory susceptible", "Fipronil + Deltamethrin: 1:6.79", "0.39", "Synergistic"],
        )
        self.assertEqual(
            [cell.text for cell in document.tables[1].rows[1].cells],
            ["Occupational adults and older children", "146, 25.3%", "435, 15.2%"],
        )
        actual_hashes = []
        paragraphs = document.paragraphs
        for index, paragraph in enumerate(paragraphs):
            for blip in paragraph._p.iter(qn("a:blip")):
                blob = document.part.related_parts[blip.get(qn("r:embed"))].blob
                actual_hashes.append(hashlib.sha256(blob).digest())
                self.assertTrue(paragraph.paragraph_format.keep_with_next)
                self.assertTrue(paragraphs[index + 1].text.startswith(f"Figure {len(actual_hashes)}. "))
        self.assertEqual(actual_hashes, [
            hashlib.sha256((ROOT / "experiment/figures" / name).read_bytes()).digest()
            for name in ("figure_e_gene_pathway.png", "figure_b_mosquito_endpoints.png",
                         "figure_g_rat_atpase.png", "figure_f_interaction_conditions.png")
        ])
        self.assertTrue(any("https://doi.org/10.1371/journal.pone.0060929" in p.text for p in paragraphs))
        self.assertTrue(any("https://pubchem.ncbi.nlm.nih.gov/" in p.text for p in paragraphs))
        self.assertEqual([p.text for p in paragraphs if "fixture paragraph" in p.text],
                         [lines[0] for lines in self.payload["sections"].values()])

    def test_missing_conclusion_or_unknown_reference_cannot_create_output(self):
        conclusion = self.payload["sections"].pop("conclusion")
        result = self.assemble()
        self.assertEqual(result.returncode, 1)
        self.assertIn("conclusion", result.stderr)
        self.assertFalse(self.output.exists())
        self.payload["sections"]["conclusion"] = conclusion
        self.payload["paper_dois"].append("10.1234/unknown")
        result = self.assemble()
        self.assertEqual(result.returncode, 1)
        self.assertIn("10.1234/unknown", result.stderr)
        self.assertFalse(self.output.exists())

    def test_existing_output_requires_explicit_overwrite(self):
        self.output.write_bytes(b"existing artifact")
        result = self.assemble()
        self.assertEqual(result.returncode, 1)
        self.assertEqual(self.output.read_bytes(), b"existing artifact")
        result = self.assemble("--overwrite")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(Document(self.output).core_properties.author, "Solar Pro4")


if __name__ == "__main__":
    unittest.main()
