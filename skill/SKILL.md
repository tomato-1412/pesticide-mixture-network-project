---
name: pesticide-mixture-report
description: Write the selected insecticide-mixture report from the verified Git input package.
---

# Report writing

**Start with [SOLAR_REPORT_HANDOFF.md](SOLAR_REPORT_HANDOFF.md).** It gives a short review against the five grading areas and the final check command.

The researcher has already authorized the final report. On the first report-writing request, read the current inputs and create the DOCX in the same turn. Continue through export, review and corrections without waiting for another user command. Do not end with a plan, readiness message, outline, or request to confirm writing. An empty `report/` is the starting state. Use `skill/REPORT_FORMAT.md` for layout and `SOLAR_REPORT_HANDOFF.md` for final review; neither is a prerequisite command the user must run.

Read `experiment/report_input/manifest.json` and use its indexed findings, figures, tables, sources and references selectively. Open `skill/FIGURE_GALLERY.md` to see the prepared PNGs. Verify central claims in the underlying `data/` and `experiment/` records. Write a concise **English** data-mining report that answers the research question without trying to include every indexed finding. Solar Pro4 alone authors and revises the scientific prose, interpretation and conclusion. The supplied data, figures and citations are inputs, not paragraphs to copy.

Make each Results subsection answer one measured comparison first, then add only the database link and health context needed to interpret it. Prefer a few source-linked results explained well over an inventory of findings, identifiers, or literature. The four project-required figures are FIG_B, FIG_E, FIG_F and FIG_G; other figures and tables are optional when they add a distinct point.

Before drafting results, select the source rows and displays that answer each research line. For every stated comparison, carry over its named model, control or single-agent condition, treated condition, units and inference limit. Insert a chosen figure image when its caption is written; otherwise use an actual table and omit the figure caption. This first-pass source check applies to the abstract and conclusion as well as Results.

Before writing full prose, place at least one relevant prepared analysis PNG into the DOCX results section and verify the image is visible there. Then draft around the chosen figures and source rows. Use the exact paper metadata in `data/literature/verified_references.csv` or the institutional ledger; if a paper, experiment, endpoint or reference cannot be matched, omit that claim. In particular, Kakko 2000 is rat synaptosome pyrethrin + PBO ATPase, Hirano 2023 is mouse Neuro-2a cell viability, and Khan 2013 is housefly mortality. Never transfer a model or endpoint from one source to another.

The title must state the research question directly. Preferred title: **“How Do Selected Insecticide Mixtures Alter Measured Toxicity and What Neural Health Effects Are Plausible?”** Use this title unless the verified results require a more precise version. Do not use the repository name, project label, or “Insecticide Mixture Network” as the report title.

Distinguish **published observations, project calculations, mechanistic context and hypotheses**. Explain the database joins and what the mixture actually changed. Embed source-linked analysis figures as actual images and use tables for exact values when they help; follow `REPORT_FORMAT.md` for their placement. Verify the Khan interaction labels against `data/literature/khan_2013_ratio_ci.csv`: CI 3.88 and 1.11 are antagonistic; 0.39 and 0.38 are synergistic. Do not invent values or infer a human mixture diagnosis from component-only or pathway evidence. Put shared limitations together once near the end; keep a brief qualification beside a result only when the reader needs it to interpret that result correctly. Choose the report structure and wording that make the results easiest to understand.

Create and revise the DOCX directly in the repository report/ folder, then export its final PDF. Deliverable paths, English language, the 20-page limit, cover layout and review steps are specified in REPORT_FORMAT.md and SOLAR_REPORT_HANDOFF.md. Use available document tools; a Markdown draft or local generation script is not required. Follow the correction loop through completion without asking for a second instruction.
