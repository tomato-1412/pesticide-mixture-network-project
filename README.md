# Insecticide mixture project / 살충제 혼합물 연구

The repository name is historical. The study asks whether selected **insecticide combinations** change an observed response relative to individual ingredients, how that interaction might arise, and which neural-health effect is consequently possible. Product ratios and exposure context bound that inference; product approval or selection is not the main conclusion.

The researcher selected two lines: **deltamethrin or permethrin + fipronil** (literature-derived neural-cell combinations) and **pyrethrins + piperonyl butoxide (PBO)** (co-listed in eight supplied class cases). The first line is not an exact product in the supplied workbook. The central evidence is the direct binary outcome, followed by a clearly labelled mechanism and a bounded health interpretation.

| Required folder | Purpose |
|---|---|
| `data/` | Supplied workbook, selected database extracts, original papers/source extracts, claim ledger. |
| `experiment/` | Analysis, reproducible figures and the [single report input manifest](experiment/report_input/manifest.json). |
| `skill/` | Short [Solar Pro4 writing contract](skill/SKILL.md) and course criteria. |
| `report/` | Final DOCX/PDF written by Solar Pro4, at most 20 rendered pages. |

The [course criteria](skill/ASSIGNMENT_CRITERIA.md) require Solar Pro4 to read the skill and the data/experiment materials when writing the final report. **Solar Pro4 alone authors or revises the report. The cover credits “Author: Solar Pro4,”** the model that actually writes it. Earlier generated reports are outputs to replace, not sources.

For report writing, start with [the manifest](experiment/report_input/manifest.json) and [its short usage guide](experiment/report_input/README.md). It selects current findings, figures, optional tables, verified papers and institutional sources. The renderer creates a separate first-page title cover with the current date. The underlying research files remain available for source checks and regeneration. Older analysis pages and the committed DOCX are history, not alternate report inputs.

## Reproduce and validate

Python 3.14.7 was used with the pinned packages in [requirements-report.txt](experiment/requirements-report.txt). PDF rendering uses Microsoft Word 16 on Windows via `pywin32`. Run from the repository root:

```powershell
python experiment/scripts/build_selection_screen.py
python experiment/scripts/build_connection_tables.py
python experiment/scripts/build_final_findings.py
python experiment/scripts/build_report_figures.py
python experiment/scripts/build_report_input.py
python experiment/scripts/check_data_integrity.py
python experiment/scripts/check_report_input.py
```

After Solar Pro4 authors the English Markdown, assemble it without altering its prose:

```powershell
python experiment/scripts/render_solar_report.py path/to/solar-authored.md --output report/selected_mixture_decision_report.docx --pdf report/selected_mixture_decision_report.pdf
python experiment/scripts/check_report_content.py report/selected_mixture_decision_report.docx
python experiment/scripts/check_report_visuals.py report/selected_mixture_decision_report.docx --rendered-pdf report/selected_mixture_decision_report.pdf
python experiment/scripts/check_report_pipeline.py report/selected_mixture_decision_report.docx report/selected_mixture_decision_report.pdf
```

The renderer writes a `.qa.json` assembly record beside the DOCX; the last command writes a separate `.validation.json` with pass/fail evidence. No current report is certified by this pipeline until Solar Pro4 supplies new prose and the rendered pages are inspected. The source-linked analyses remain in `data/` and `experiment/analysis/`.
