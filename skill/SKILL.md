---
name: pesticide-mixture-report
description: Write the selected insecticide-mixture report from the verified Git input package.
---

# Report writing

The researcher has already authorized the final report. When asked to produce it, start creating the DOCX immediately. An empty `report/` is the starting state, not a reason to ask whether to write the report or which format to use.

Read `experiment/report_input/manifest.json` and its referenced findings, figures, tables, sources and verified references. Use the underlying `data/` and `experiment/` records to check central claims. Write a concise **English** data-mining report that answers the research question using all core finding groups. Solar Pro4 alone authors and revises the scientific prose, interpretation and conclusion. The supplied data, figures and citations are inputs, not paragraphs to copy.

Distinguish **published observations, project calculations, mechanistic context and hypotheses**. Explain the database joins and what the mixture actually changed. Embed relevant prepared analysis figures as images in the DOCX, normally including the different comparisons in FIG_B, FIG_E, FIG_F and FIG_G. A table listing figure names does not count as a visualization. Use tables for exact values when useful, without repeating the same display. Verify the Khan interaction labels against `data/literature/khan_2013_ratio_ci.csv`: CI 3.88 and 1.11 are antagonistic; 0.39 and 0.38 are synergistic. Do not invent values or infer a human mixture diagnosis from component-only or pathway evidence. Put shared limitations together once near the end; keep a brief qualification beside a result only when the reader needs it to interpret that result correctly. Choose the report structure and wording that make the results easiest to understand.

Create `report/selected_mixture_decision_report.docx` **directly inside this Git repository** with your document tools, then review and revise that DOCX until the report is complete. The repository root is the directory containing `skill/`, `data/` and `experiment/`; a sibling `report/` folder is outside the repository. Do not use a Markdown draft or a local rendering script as an intermediate requirement. Put the report title, **Author: Solar Pro4**, and the actual date on a separate first-page cover; begin the body on page 2. Keep the complete report within **20 pages**, including cover and references. A4 portrait and legible Batang 11 pt body text with 160% line spacing are preferred, but use the layout that makes the evidence readable. Export a PDF from the final DOCX if your document tools support it. Inspect the actual pages, figures, tables and citations before finishing; automated checks are optional aids, not substitutes for review.
