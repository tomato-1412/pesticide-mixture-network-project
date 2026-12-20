# Insecticide mixture project / 살충제 혼합물 연구

**Solar Pro4 report-writing entry point:** read [skill/SKILL.md](skill/SKILL.md), then create the DOCX in the same response to the user's writing request. Complete export, review and corrections without asking the user for a second start command. The commands below regenerate or check inputs; they do not launch report authoring and are not prerequisites for starting it.

The repository name is historical. The study asks whether selected **insecticide combinations** change an observed response relative to individual ingredients, how that interaction might arise, and which neural-health effect is consequently possible. Product ratios and exposure context bound that inference; product approval or selection is not the main conclusion.

The researcher selected two lines: **deltamethrin or permethrin + fipronil** (literature-derived neural-cell combinations) and **pyrethrins + piperonyl butoxide (PBO)** (co-listed in eight supplied class cases). The first line is not an exact product in the supplied workbook. The central evidence is the direct binary outcome, followed by a clearly labelled mechanism and a bounded health interpretation.

| Required folder | Purpose |
|---|---|
| `data/` | Supplied workbook, selected database extracts, original papers/source extracts, claim ledger. |
| `experiment/` | Analysis, reproducible figures and the [single report input manifest](experiment/report_input/manifest.json). |
| `skill/` | Short [Solar Pro4 writing contract](skill/SKILL.md) and course criteria. |
| `report/` | Final DOCX written and revised by Solar Pro4, plus PDF exported from that DOCX; rendered PDF at most 20 pages. |

The [course criteria](skill/ASSIGNMENT_CRITERIA.md) require Solar Pro4 to read the skill and the data/experiment materials when writing the final report. **Solar Pro4 alone authors or revises the report. The cover credits “Author: Solar Pro4,”** the model that actually writes it. Earlier generated reports are outputs to replace, not sources.

For report writing, start with [Solar Pro4's final report handoff](skill/SOLAR_REPORT_HANDOFF.md), then use [the manifest](experiment/report_input/manifest.json), [its short usage guide](experiment/report_input/README.md) and the [figure gallery](skill/FIGURE_GALLERY.md). They provide current findings, actual downloadable PNGs, optional tables, verified papers and institutional sources. Solar Pro4 creates and revises the DOCX directly, including a separate first-page title cover. The underlying research files remain available for source checks and regeneration. Earlier reports remain in Git history, not as current report inputs.

## Reproduce and validate

Python 3.14.7 was used with the pinned packages in [requirements-report.txt](experiment/requirements-report.txt). The following commands regenerate the research inputs from the repository root; they are not required for Solar to create the DOCX:

```powershell
python experiment/scripts/build_selection_screen.py
python experiment/scripts/build_connection_tables.py
python experiment/scripts/build_final_findings.py
python experiment/scripts/build_report_figures.py
python experiment/scripts/build_report_input.py
python experiment/scripts/check_data_integrity.py
python experiment/scripts/check_report_input.py
```

The report-writing step is direct DOCX creation and revision in `report/`; it does not require a Markdown draft or a rendering command. Export the final PDF from that DOCX and verify the PDF has no more than 20 pages. The source-linked analyses remain in `data/` and `experiment/analysis/`. Repository checks can help inspect the completed files, but the final pages and scientific claims still need direct review.
