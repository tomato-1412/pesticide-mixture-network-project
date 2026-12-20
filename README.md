# Insecticide mixture project / 살충제 혼합물 연구

**Solar Pro4 report-writing entry point:** read [skill/SKILL.md](skill/SKILL.md) and the [fixed layout](experiment/report_input/report_layout.json). Solar writes new English prose for its named slots, invokes the assembler, exports the PDF and corrects any failed checks in the same task. The commands below regenerate inputs or validate existing files; they do not author the prose.

The repository name is historical. The study asks whether selected **insecticide combinations** change an observed response relative to individual ingredients, how that interaction might arise, and which neural-health effect is consequently possible. Product ratios and exposure context bound that inference; product approval or selection is not the main conclusion.

The researcher selected two lines: **deltamethrin or permethrin + fipronil** (literature-derived neural-cell combinations) and **pyrethrins + piperonyl butoxide (PBO)** (co-listed in eight supplied class cases). The first line is not an exact product in the supplied workbook. The central evidence is the direct binary outcome, followed by a clearly labelled mechanism and a bounded health interpretation.

| Required folder | Purpose |
|---|---|
| `data/` | Supplied workbook, selected database extracts, original papers/source extracts, claim ledger. |
| `experiment/` | Analysis, reproducible figures and the [single report input manifest](experiment/report_input/manifest.json). |
| `skill/` | Short [Solar Pro4 writing contract](skill/SKILL.md) and course criteria. |
| `report/` | Final DOCX written and revised by Solar Pro4, plus PDF exported from that DOCX; rendered PDF at most 20 pages. |

`data/` contains supplied or verified source records; `experiment/` contains analysis outputs, reproducible figures, report-input manifests, assembly/validation scripts and regression tests; `skill/` contains only the short Solar writing and format contracts; `report/` is reserved for the fresh DOCX/PDF produced by a new Solar session and its final review records.

The [course criteria](skill/ASSIGNMENT_CRITERIA.md) require Solar Pro4 to read the skill and the data/experiment materials when writing the final report. **Solar Pro4 alone authors or revises the report. The cover credits “Author: Solar Pro4,”** the model that actually writes it. Earlier generated reports are outputs to replace, not sources.

For report writing, follow [SKILL.md](skill/SKILL.md), the [final handoff](skill/SOLAR_REPORT_HANDOFF.md), and the [format guide](skill/REPORT_FORMAT.md). Select evidence through the [manifest](experiment/report_input/manifest.json); its [usage guide](experiment/report_input/README.md) and [figure gallery](skill/FIGURE_GALLERY.md) locate the sources and prepared displays. The [layout contract](experiment/report_input/report_layout.json) fixes seven body sections, Results A/B/C, six required figures and five required tables. Solar invokes the assembler with its own prose; earlier reports remain outputs, not inputs.

## Reproduce inputs (optional)

Python 3.14.7 was used with the pinned packages in [requirements-report.txt](experiment/requirements-report.txt). The following commands regenerate the research inputs from the repository root; they are not required for Solar to create the DOCX:

```powershell
python experiment/scripts/build_selection_screen.py
python experiment/scripts/build_connection_tables.py
python experiment/scripts/build_final_findings.py
python experiment/scripts/build_report_figures.py
python experiment/scripts/build_report_input.py
```

## Validate inputs and the finished report

These checks inspect existing data or Solar's completed DOCX/PDF; they do not write the report.

```powershell
python experiment/scripts/check_data_integrity.py
python experiment/scripts/check_report_input.py
python experiment/scripts/check_report_pipeline.py report/selected_mixture_decision_report.docx report/selected_mixture_decision_report.pdf --docx-only
# Export the PDF only after the DOCX preflight passes, then run the full check:
powershell -NoProfile -ExecutionPolicy Bypass -File experiment/scripts/export_report_pdf.ps1 -Document report/selected_mixture_decision_report.docx -Output report/selected_mixture_decision_report.pdf
python experiment/scripts/check_report_pipeline.py report/selected_mixture_decision_report.docx report/selected_mixture_decision_report.pdf
```

The report-writing step starts with Solar's new `report/solar_prose.json`, followed by `python experiment/scripts/assemble_report.py --prose report/solar_prose.json --output report/selected_mixture_decision_report.docx`. Export the final PDF from that DOCX and verify it has no more than 20 pages. The source-linked analyses remain in `data/` and `experiment/analysis/`. Automated checks and Solar's direct page and source review must agree before completion.
