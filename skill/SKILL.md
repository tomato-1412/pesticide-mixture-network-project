---
name: pesticide-mixture-report
description: Write the selected insecticide-mixture report from the verified Git input package.
---

# Report writing

Solar Pro4 authors the English scientific prose, interpretation and conclusion. Complete the DOCX, PDF, page review and corrections in the same task. The researcher has already authorized report writing; do not stop at an outline or ask for another start command.

1. Read `experiment/report_input/manifest.json`, `report_layout.json`, the source-linked findings and [current revision notes](../experiment/report_input/REVISION_NOTES.md). Verify pivotal comparisons in `data/` and `experiment/` before writing. Use the two selected research lines and only evidence that answers the report question.
2. Write fresh prose for every named slot in the layout contract as `report/solar_prose.json`. Do not copy a previous report, previous conversation, generated prose script, or the examples in the skill into the new report. Keep measured outcomes, component context, mechanisms, human observations and hypotheses distinct.
3. Select only cited papers and institutions from the verified reference ledgers. Run `python experiment/scripts/assemble_report.py --prose report/solar_prose.json --output report/selected_mixture_decision_report.docx`. The assembler places the fixed source-backed figures, tables and references; Solar supplies all scientific discussion. Do not alter the layout or add extra displays.
4. Export `report/selected_mixture_decision_report.pdf` from that final DOCX. Run `python experiment/scripts/check_report_pipeline.py report/selected_mixture_decision_report.docx report/selected_mixture_decision_report.pdf`. Inspect every rendered page and compare the important claims with their sources. Correct failed prose in `solar_prose.json`, assemble and export again, then rerun until the exact final pair reports `PASS`.

Follow [REPORT_FORMAT.md](REPORT_FORMAT.md) for page and caption rules and [SOLAR_REPORT_HANDOFF.md](SOLAR_REPORT_HANDOFF.md) for the final evidence review. Keep the PDF within 20 pages. Report the page count, figure/table counts, final hashes and any unresolved validation gap; never describe a failed or unrun check as passing.
