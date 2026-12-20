# Solar Pro4: final report handoff

Solar Pro4 writes and revises the **English** final report. Draft the title, body, tables and captions in English from the start; do not reuse Korean text from a previous draft. Start from `experiment/report_input/manifest.json` and verify important claims in the linked source files. The DOCX outside this repository is a failed draft, not report input.

For the first draft, embed a relevant prepared PNG in Results before finishing the prose. Include all four distinct core figures FIG_B, FIG_E, FIG_F and FIG_G in the finished DOCX and verify they appear in its PDF; the other four are optional to control length. Check the PDF itself after export; the DOCX image count alone cannot prove that the reader sees the figures. Use only traceable references with correct authors, title, study model and DOI, PMID or official URL. If a passage calls Kakko a fipronil/human GABA study, Hirano a mosquito study, or Khan a neural-cell study, repair it against the source before continuing. Do not invent EPA class numbers or use report-writing instructions as report prose.

Use a question-led title: **“How Do Selected Insecticide Mixtures Alter Measured Toxicity and What Neural Health Effects Are Plausible?”** Do not use the project name as the title.

## Keep the report focused

Read the source-linked [current revision notes](../experiment/report_input/REVISION_NOTES.md) when selecting and checking evidence. Apply them within the existing concise report, not as extra chapters.

Answer the selected mixture question with a small number of decisive comparisons. Use only the data, figures and references needed to explain the result and its limits. The five 20-point grading areas are **review criteria, not five chapters or a quota of findings**. The complete PDF, including cover and references, must be at most 20 pages.

| Grading area | Final review question |
|---|---|
| Database diversity | Does the report explain what useful, distinct information came from multiple databases, with source attribution? |
| Database connections | Does it show how selected ingredient identities, assay or target records, biological context and measured outcomes connect, while marking inferred links? |
| Analysis and visualization | Are the comparisons and effects explained with readable, relevant displays that are actually embedded, labelled and discussed? |
| Skill use and reproducibility | Did Solar use the current `skill/`, `data/` and `experiment/` inputs, and does the final report agree with the cited source records? |
| Additional collection and interpretation | Is relevant literature or public data beyond the class sheet integrated into the health-effect question without turning association or component evidence into a pair-specific human conclusion? |

The report needs both selected research lines: deltamethrin or permethrin with fipronil, and pyrethrins with PBO. Check pivotal numbers and directions against their source rows. In particular, Khan CI 3.88 and 1.11 are antagonistic; 0.39 and 0.38 are synergistic. Do not treat workbook co-listing as exposure, BMD10 as CI, or the disputed EPA pooled denominators as verified rates.

## Submit and check

Create `report/selected_mixture_decision_report.docx` **inside this repository** and export `report/selected_mixture_decision_report.pdf` from its final revision. Use a separate English cover with `Author: Solar Pro4` and the actual date. All visible report text, including tables and captions, must be English. The outside draft failed this requirement and embedded no analysis figures.

Set the Word Normal style and all visible text to **Batang (바탕)**; check the rendered PDF font visually.

Run from the repository root:

These are checks after authoring, not a request for the user to start another task. Solar runs them and performs the corrections itself. If the environment cannot execute Python, still create the DOCX and PDF with available document tools, inspect their pages against the same criteria, and state that automated validation could not run. Never claim a pipeline PASS that was not obtained.

```powershell
python experiment/scripts/check_report_pipeline.py report/selected_mixture_decision_report.docx report/selected_mixture_decision_report.pdf
```

The command checks document structure, English text in **both** files, embedded figures and the PDF page limit. **If it fails, correct the DOCX, export a new PDF, and run it again. Do not submit a failed report.** When automated checks pass, the command creates `report/selected_mixture_decision_report.review.json`. Inspect every rendered page and the five grading questions; revise weak sections and repeat the export and check. Mark each area `pass: true` with a brief evidence note only after checking it, and confirm the three final-file review fields. Rerun the command. Completion requires its final `PASS` for the exact DOCX/PDF hashes; any later change requires a new review.

Check review evidence against the actual report before marking PASS. The figure and table numbers, their topics, page placement, and descriptions must match the final PDF. Do not claim a database-link table or solid links in FIG_E if the displayed item does not show them. A valid hash only proves which files were reviewed; it does not make a false review statement true.

A separately generated checklist, even one marked all PASS, does not replace this command or the source-to-report review. Use the delivered PDF and its matching DOCX when recording evidence.

## Solar self-check loop

Work from the repository root. If `report/` has no final DOCX/PDF, create them in this task before running the pipeline. After each DOCX revision, export a new PDF from that exact DOCX, then run the pipeline above. Read every `FAIL:` line in its output and the `checks` and `review_problems` fields in the generated `report/selected_mixture_decision_report.validation.json`. Correct the report at the cited source boundary, export again, and rerun. Do not edit a source CSV, the validator, or the review JSON to hide a report error.

Before marking the review complete, compare the recurring source and display risks in [current revision notes](../experiment/report_input/REVISION_NOTES.md) with the actual final pages. Check the model, condition, comparator, unit, direction, figure or table, citation, and inference limit of each pivotal claim. Keep each entire figure and caption on one PDF page.

Inspect every rendered PDF page, including cover and references. Compare DOCX and PDF text, figure count, captions and page placement; an older PDF is not the final export even if it is under 20 pages. Check the five grading areas against the real pages. Only then record concise, truthful source-to-page evidence in `report/selected_mixture_decision_report.review.json`, including the exact current DOCX/PDF hashes. Rerun the pipeline and finish only on `PASS`. If a check cannot run, report the concrete blocker and the checks completed; do not claim `PASS`.
