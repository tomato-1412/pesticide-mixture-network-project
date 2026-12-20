---
name: pesticide-mixture-report
description: Write the selected insecticide-mixture report from the verified Git input package.
---

# Report writing

Read `experiment/report_input/manifest.json` and its referenced findings, figures, tables, sources and verified references. Use the underlying `data/` and `experiment/` records to check central claims. Write a concise **English** data-mining report that answers the research question using all core finding groups. Solar Pro4 alone authors and revises the scientific prose, interpretation and conclusion. The supplied data, figures and citations are inputs, not paragraphs to copy.

Distinguish **published observations, project calculations, mechanistic context and hypotheses**. Explain the database joins and what the mixture actually changed. Use the provided figures where they clarify the analysis; replace overlapping tables and repeated prose. Do not invent values or infer a human mixture diagnosis from component-only or pathway evidence. Put shared limitations together once near the end; keep a brief qualification beside a result only when the reader needs it to interpret that result correctly. Choose the report structure and wording that make the results easiest to understand.

Write `report_draft.md` in the repository root, then **run `python experiment/scripts/finalize_solar_report.py report_draft.md` yourself**. Revise the draft and rerun until it passes; finish only after the editable DOCX and PDF exist in `report/` and the validation result is PASS. Do not stop after saving Markdown or hand the rendering commands to the user. The renderer makes a separate first-page title cover with the report title, **Author: Solar Pro4**, and the actual date; the body starts on page 2. The PDF must have at most **20 pages including cover and references**. A4 portrait and legible Batang 11 pt body text with 160% line spacing are the preferred layout. Inspect the rendered PDF; automated checks assist review but do not prove scientific validity.
