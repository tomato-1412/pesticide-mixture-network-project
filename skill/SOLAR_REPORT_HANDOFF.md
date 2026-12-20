# Solar Pro4: final report handoff

Write the report from the current source package in a fresh session. The fixed block sequence, six required figures and five editable tables are defined in [report_layout.json](../experiment/report_input/report_layout.json). Solar writes only the scientific prose for the named slots and invokes the assembler; the assembler creates the DOCX from the fixed layout, source-backed displays and selected verified references. Do not directly author or edit the DOCX. Earlier DOCX/PDF files and old generated prose scripts are outputs, not inputs.

## Evidence review before assembly

Use [findings.csv](../experiment/report_input/findings.csv) and [current revision notes](../experiment/report_input/REVISION_NOTES.md) to verify each central comparison's model, control, treatment, units, direction, uncertainty and inference limit against its source. The priority finding IDs guide coverage; they are not paragraphs or headings to copy. Explain one concrete database identity-to-assay/target-to-context connection without promoting annotations into measured mixture effects. Keep shared limitations together and cite only used sources.

Create `report/solar_prose.json` with a nonempty English paragraph list for every `slot` in the layout. Include `date` (`YYYY-MM-DD`), `paper_dois` and `institutional_ids` from the two verified reference ledgers. Solar alone drafts and corrects all prose. The fixed layout prevents variations in section order, images and tables; it does not dictate Solar's interpretation or sentences.

## Assemble, render and check

Run from the repository root. If correcting an earlier local assembly, pass `--overwrite` only after updating Solar's prose file.

```powershell
python experiment/scripts/assemble_report.py --prose report/solar_prose.json --output report/selected_mixture_decision_report.docx
python experiment/scripts/check_report_pipeline.py report/selected_mixture_decision_report.docx report/selected_mixture_decision_report.pdf --docx-only
powershell -NoProfile -ExecutionPolicy Bypass -File experiment/scripts/export_report_pdf.ps1 -Document report/selected_mixture_decision_report.docx -Output report/selected_mixture_decision_report.pdf
python experiment/scripts/check_report_pipeline.py report/selected_mixture_decision_report.docx report/selected_mixture_decision_report.pdf
```

The PDF must be exported from the final DOCX, in English, with at most 20 pages including cover and references. On `FAIL`, read each check in `report/selected_mixture_decision_report.validation.json`, repair the identified source or layout issue, reassemble, export and rerun. Do not edit source records or the validator to hide a report failure. On `REVIEW_REQUIRED`, inspect every PDF page, compare pivotal claims with source rows, then write truthful page/source evidence in the generated review JSON and rerun. A hash match identifies reviewed files; it does not prove that an inaccurate claim is true. Finish only on `PASS` for the exact final files.

## Five final grading questions

| Area | Check on the actual rendered report |
|---|---|
| Database diversity | Does each database supply a distinct, attributed role? |
| Database connections | Is a concrete identity-to-assay/target-to-context link shown with inferred links labelled? |
| Analysis and visualization | Are the fixed figures and tables legible, correctly numbered and explained beside their results? |
| Skill use and reproducibility | Does the report agree with the current source package and fixed layout? |
| Additional interpretation | Does added literature inform the health question without claiming a human mixture diagnosis? |

Record the PDF page count, six figure identities and five table identities, current DOCX/PDF hashes, source-to-page checks and any remaining limitation. A separate self-written checklist cannot replace the pipeline or direct source review.
