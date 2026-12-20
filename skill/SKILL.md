---
name: pesticide-mixture-report
description: Write the selected insecticide-mixture report from the verified Git input package.
---

# Report writing

**Start with [SOLAR_REPORT_HANDOFF.md](SOLAR_REPORT_HANDOFF.md).** It gives a short review against the five grading areas and the final check command.

The researcher has already authorized the final report. When asked to produce it, start creating the DOCX immediately. An empty `report/` is the starting state, not a reason to ask whether to write the report or which format to use. Use `skill/REPORT_FORMAT.md` for the default section order and layout.

Read `experiment/report_input/manifest.json` and use its indexed findings, figures, tables, sources and references selectively. Open `skill/FIGURE_GALLERY.md` to see the prepared PNGs. Verify central claims in the underlying `data/` and `experiment/` records. Write a concise **English** data-mining report that answers the research question without trying to include every indexed finding. Solar Pro4 alone authors and revises the scientific prose, interpretation and conclusion. The supplied data, figures and citations are inputs, not paragraphs to copy.

Distinguish **published observations, project calculations, mechanistic context and hypotheses**. Explain the database joins and what the mixture actually changed. Embed source-linked analysis figures as actual images and use tables for exact values when they help; follow `REPORT_FORMAT.md` for their placement. Verify the Khan interaction labels against `data/literature/khan_2013_ratio_ci.csv`: CI 3.88 and 1.11 are antagonistic; 0.39 and 0.38 are synergistic. Do not invent values or infer a human mixture diagnosis from component-only or pathway evidence. Put shared limitations together once near the end; keep a brief qualification beside a result only when the reader needs it to interpret that result correctly. Choose the report structure and wording that make the results easiest to understand.

Create `report/selected_mixture_decision_report.docx` **directly inside this Git repository** with your document tools, then review and revise that DOCX until the report is complete. The repository root is the directory containing `skill/`, `data/` and `experiment/`; a sibling `report/` folder is outside the repository. Do not use a Markdown draft or a local rendering script as an intermediate requirement. Put the report title, **Author: Solar Pro4**, and the actual date on a separate first-page cover; begin the body on page 2. A4 portrait and legible Batang 11 pt body text with 160% line spacing are preferred, but use the layout that makes the evidence readable. **Export `report/selected_mixture_decision_report.pdf` from the final DOCX. Both files are required. Count the rendered PDF pages and revise the DOCX and re-export until the PDF is at most 20 pages, including cover and references.** Run the final pipeline in `SOLAR_REPORT_HANDOFF.md`. A failed check is an instruction to fix the report, export the PDF again and rerun; an automated pass still requires the documented five-area review. Do not declare completion until the pipeline reports `PASS`.
