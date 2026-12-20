"""Validate the report manifest and every source, result, figure and table link."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "experiment/report_input/manifest.json"
KINDS = {"original_analysis", "published_observation", "mechanistic_context", "hypothesis"}
PRIORITIES = {"core", "supporting", "optional"}


def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        result = list(reader)
        assert reader.fieldnames and all(None not in r for r in result), path
        return result


def check():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert manifest["schema_version"] == "1.0"
    findings = rows(manifest["findings"])
    figures = rows(manifest["figures"])
    tables = rows(manifest["tables"])
    references = rows(manifest["references"])
    institutions = rows(manifest["institutional_references"])
    fids = {r["finding_id"] for r in findings}
    image_ids = {r["figure_id"] for r in figures}
    table_ids = {r["table_id"] for r in tables}
    assert len(fids) == len(findings) and len(image_ids) == len(figures) and len(table_ids) == len(tables)
    assert set(manifest["priority_finding_ids"]) == {r["finding_id"] for r in findings if r["priority"] == "core"}
    assert set(manifest["required_question_ids"]) <= {r["question_id"] for r in findings}
    assert set(manifest["required_figure_ids"]) <= image_ids
    layout = json.loads((ROOT / manifest["layout"]).read_text(encoding="utf-8"))
    assert layout["schema_version"] == "1.0"
    blocks = layout["body"]
    assert len([b for b in blocks if b["type"] == "section" and b["level"] == 1]) == 7
    assert len([b for b in blocks if b["type"] == "section" and b["level"] == 2]) == 3
    assert [b["id"] for b in blocks if b["type"] == "figure"] == ["FIG_A", "FIG_F", "FIG_B", "FIG_G", "FIG_E", "FIG_C"]
    assert [b["id"] for b in blocks if b["type"] == "table"] == ["TAB_PAIR", "TAB_DB", "TAB_PATHWAY", "TAB_KHAN", "TAB_EPA"]
    assert [b["number"] for b in blocks if b["type"] == "figure"] == [1, 2, 3, 4, 5, 6]
    assert [b["number"] for b in blocks if b["type"] == "table"] == [1, 2, 3, 4, 5]
    assert len({b["slot"] for b in blocks if "slot" in b}) == len([b for b in blocks if "slot" in b])
    for block in blocks:
        if block["type"] == "figure":
            assert block["path"] == next(r["path"] for r in figures if r["figure_id"] == block["id"])
        if block["type"] == "table":
            assert block["source"] == next(r["path"] for r in tables if r["table_id"] == block["id"])
        if block["type"] in {"figure", "table"}:
            assert (ROOT / block["path" if block["type"] == "figure" else "source"]).is_file()
            assert block["caption"].startswith(f'{"Figure" if block["type"] == "figure" else "Table"} {block["number"]}.')
    dois = {r["doi"].lower() for r in references}
    assert {doi.lower() for doi in layout["required_paper_dois"]} <= dois
    assert set(layout["required_institutional_ids"]) <= {r["source_id"] for r in institutions}
    assert {r["source_id"] for r in institutions} >= {"EPA_2004", "PUBCHEM", "CHEMBL", "UNIPROT", "REACTOME"}
    assert all(r["organization"] and r["title"] and r["year"] and r["url"].startswith("https://") for r in institutions)
    outcome_ids = {r["evidence_id"] for r in rows("data/database/selected_outcome_evidence.csv")}
    for r in findings:
        assert r["priority"] in PRIORITIES and r["evidence_type"] in KINDS, r
        assert all(r[k] for k in ("model", "endpoint", "value", "unit", "comparator", "uncertainty", "source_id", "source_location", "source_path", "interpretation_scope")), r["finding_id"]
        assert (ROOT / r["source_path"]).is_file(), r["finding_id"]
        assert r["figure_id"] == "NA" or r["figure_id"] in image_ids, r["finding_id"]
        assert r["table_id"] == "NA" or r["table_id"] in table_ids, r["finding_id"]
        for source in r["source_id"].split(";"):
            if source.startswith("10."):
                assert source.lower() in dois, (r["finding_id"], source)
            if source.startswith("NEW"):
                assert source in outcome_ids, (r["finding_id"], source)
        if r["value"] == "NA":
            assert r["uncertainty"] != "NA", r["finding_id"]
    for r in figures:
        assert r["priority"] in PRIORITIES and set(r["finding_ids"].split(";")) <= fids
        assert (ROOT / r["generator"]).is_file(), r["figure_id"]
        assert r["raw_url"] == "https://raw.githubusercontent.com/tomato-1412/pesticide-mixture-network-project/main/" + r["path"], r["figure_id"]
        with Image.open(ROOT / r["path"]) as img:
            assert min(img.size) >= 800, (r["figure_id"], img.size)
        assert r["caption_facts"] and r["caption_limit"]
    for r in tables:
        assert r["priority"] in PRIORITIES and set(r["finding_ids"].split(";")) <= fids
        with (ROOT / r["path"]).open(encoding="utf-8-sig", newline="") as stream:
            columns = csv.DictReader(stream).fieldnames
        assert set(r["columns"].split(";")) <= set(columns), (r["table_id"], r["columns"])
    for path, expected in manifest["source_sha256"].items():
        assert (ROOT / path).is_file(), path
        content = (ROOT / path).read_bytes()
        if Path(path).suffix.lower() in {".csv", ".md", ".json", ".py"}:
            content = content.replace(b"\r\n", b"\n")
        assert hashlib.sha256(content).hexdigest() == expected, f"stale input hash: {path}"
    assert next(r for r in findings if r["finding_id"] == "F04A")["endpoint"] == "sEPSC frequency"
    assert "deltamethrin-heavy" in next(r for r in findings if r["finding_id"] == "F03K2")["interpretation_scope"]
    assert "F03A" not in next(r for r in figures if r["figure_id"] == "FIG_A")["finding_ids"]
    assert "F05L" not in next(r for r in figures if r["figure_id"] == "FIG_B")["finding_ids"]
    assert next(r for r in findings if r["finding_id"] == "F07M")["question_id"] == "psychiatric_context"
    assert next(r for r in findings if r["finding_id"] == "F07I")["question_id"] == "individual_difference"
    assert {"TAB_DB", "TAB_PATHWAY"} <= table_ids
    from mixture_rules import co_toxicity_class
    assert [co_toxicity_class(x) for x in (-20.01, -20, 20, 20.01)] == ["antagonistic", "additive", "additive", "synergistic"]
    factors = rows("experiment/analysis/pbo_co_toxicity_recalculation.csv")
    assert [float(r["recomputed_factor"]) for r in factors] == [-81.3, 71.2, -68.3, 8.3]
    assert [r["interaction_category"] for r in factors] == ["antagonistic", "synergistic", "antagonistic", "additive"]
    bmd = rows("data/literature/hirano_2023_bmd10.csv")
    expected = [(9.20,1.03,25.06),(5.62,0.83,24.43),(0.47,0.35,3.10),(0.41,0.31,0.90),(0.38,0.29,0.96)]
    assert [tuple(float(r[k]) for k in ("bmd10_uM","bmdl10_uM","bmdu10_uM")) for r in bmd] == expected
    paths = rows("data/database/reactome_selected_gene_pathways.csv")
    assert len(paths) == 21 and len({r["uniprot_accession"] for r in paths}) == 7
    print(f"Report input valid: {len(findings)} findings, {len(figures)} figures, {len(tables)} table options, {len(references)} references")


if __name__ == "__main__":
    try:
        check()
    except (AssertionError, KeyError, OSError, ValueError) as error:
        print(f"REPORT INPUT FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
