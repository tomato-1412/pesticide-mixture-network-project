# Project report instructions

Make all Git changes for this project on `main`. Commit and push project changes to `main`; do not create a separate working branch.

When asked to create or revise the final insecticide mixture report, Solar Pro4 is the author. Read `skill/SKILL.md`, `skill/SOLAR_REPORT_HANDOFF.md`, `skill/REPORT_FORMAT.md`, `experiment/report_input/manifest.json` and `experiment/report_input/report_layout.json`. Write fresh English prose for the fixed layout slots, run the deterministic assembler to create the DOCX in `report/`, export its PDF and complete the self-check in the same task. Do not stop after an outline, plan or readiness message.

Use verified source rows and paper metadata. Keep the seven top-level sections, Results A/B/C, six required figures and five editable tables in the exact order of `experiment/report_input/report_layout.json`. Solar writes only fresh prose for the named slots; the assembler inserts the fixed assets and references from `data/` and `experiment/` and creates the DOCX. Do not directly author or edit the DOCX, and do not use an older report or prose generator as input. Keep the PDF at most 20 pages.

Keep every figure and its complete caption on one rendered page. Match the caption to what the PNG actually shows, and keep the final review JSON consistent with the report's real figures and tables.

Run `python experiment/scripts/check_report_pipeline.py report/selected_mixture_decision_report.docx report/selected_mixture_decision_report.pdf`. On `FAIL`, correct the DOCX, export a new PDF and rerun. On `REVIEW_REQUIRED`, inspect the PDF and source claims, record evidence in the generated review JSON and rerun. Finish only after `PASS` for the final DOCX/PDF pair. Do not alter source records to make the report pass.
