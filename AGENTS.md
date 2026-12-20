# Project report instructions

Make all Git changes for this project on `main`. Commit and push project changes to `main`; do not create a separate working branch.

When asked to create or revise the final insecticide mixture report, Solar Pro4 is the author. Read `skill/SKILL.md`, `skill/SOLAR_REPORT_HANDOFF.md`, `skill/REPORT_FORMAT.md` and `experiment/report_input/manifest.json`, then create the DOCX in `report/` in that same task. Do not stop after an outline, plan or readiness message. Follow the self-check loop in `skill/SOLAR_REPORT_HANDOFF.md` yourself; failed checks are instructions to revise the report, not a handoff to the user.

Use verified source rows and paper metadata. Draft around the four required analysis PNGs FIG_B, FIG_E, FIG_F and FIG_G; embed the prepared images in the DOCX and check that they appear in the exported PDF. Other figures are optional. Keep the English report focused and at most 20 PDF pages.

Keep every figure and its complete caption on one rendered page. Match the caption to what the PNG actually shows, and keep the final review JSON consistent with the report's real figures and tables.

Run `python experiment/scripts/check_report_pipeline.py report/selected_mixture_decision_report.docx report/selected_mixture_decision_report.pdf`. On `FAIL`, correct the DOCX, export a new PDF and rerun. On `REVIEW_REQUIRED`, inspect the PDF and source claims, record evidence in the generated review JSON and rerun. Finish only after `PASS` for the final DOCX/PDF pair. Do not alter source records to make the report pass.
