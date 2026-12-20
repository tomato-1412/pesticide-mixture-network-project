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

For report writing, start with [the manifest](experiment/report_input/manifest.json) and [its short usage guide](experiment/report_input/README.md). It selects current findings, figures, optional tables, verified papers and institutional sources. The renderer creates a separate first-page title cover with the current date. The underlying research files remain available for source checks and regeneration. Earlier reports remain in Git history, not as current report inputs.

## Reproduce and validate

Python 3.14.7 was used with the pinned packages in [requirements-report.txt](experiment/requirements-report.txt). PDF rendering uses Microsoft Word on Windows or an installed LibreOffice on other systems. Run from the repository root:

```powershell
python experiment/scripts/build_selection_screen.py
python experiment/scripts/build_connection_tables.py
python experiment/scripts/build_final_findings.py
python experiment/scripts/build_report_figures.py
python experiment/scripts/build_report_input.py
python experiment/scripts/check_data_integrity.py
python experiment/scripts/check_report_input.py
```

Solar Pro4 writes `report_draft.md` in the repository root and then runs the complete rendering and validation step itself:

```powershell
python experiment/scripts/finalize_solar_report.py report_draft.md
```

The command writes `.qa.json` and `.validation.json` records beside the DOCX after the checks pass. If a check fails, Solar revises and reruns the draft; the existing final files are retained. No current report is certified by this pipeline until Solar Pro4 supplies new prose and the rendered pages are inspected. The source-linked analyses remain in `data/` and `experiment/analysis/`.
