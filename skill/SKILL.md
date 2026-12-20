---
name: pesticide-mixture-report
description: Evidence and writing guide for the selected insecticide-mixture report.
---

# Insecticide mixture report

## Purpose and scope

Ask whether the three selected combinations change a measured response relative to individual ingredients and what neural-health possibility follows. Axis A comprises **deltamethrin + fipronil** and **permethrin + fipronil**, selected from Hirano's neural-cell experiment. Axis B is **pyrethrins + piperonyl butoxide (PBO)**, co-listed in eight class-workbook cases and tested in several models. Explain these selection routes without ranking every workbook pair for toxicity.

Build a readable argument from **measured mixture result → biological interpretation → health-relevant possibility → useful next test**. Give the positive result first. State a material limit where it changes the interpretation; avoid repeating the same caveat after every result. Choose the section order, tables, and figures that best explain the evidence. Product use and exposure context can inform interpretation without turning the report into a commercial-product approval decision.

## Required deliverable

Per `ASSIGNMENT_CRITERIA.md`, **Solar Pro4 alone writes or revises** the final English report in `report/` after reading the committed `skill/`, `data/`, and `experiment/` materials. Produce an editable DOCX at `report/selected_mixture_decision_report.docx`; a PDF may be rendered beside it. The cover identifies the authoring model as **Author: Solar Pro4** and gives the actual date; do not invent a human author. The report must explain which source records were extracted, how the selected databases were linked, what the analyses found, and their limits.

The report has **at most 20 rendered pages**, including cover and references. Use A4 portrait, Batang 11 pt body, 160% line spacing, and margins of 20 mm top, 15 mm bottom, and 30 mm left/right. Keep tables, captions, and figures readable. Use as many pages as the argument needs.

The grading image values meaningful **database diversity, cross-database connections, analysis visualizations, skill-based authorship, and relevant additional research**. Make these visible through the scientific argument: identify what PubChem, ChEMBL, UniProt and Reactome/QuickGO contributed, trace the identifier and inference steps, and show at least the comparisons needed to understand the results. A collection of database names or decorative figures does not establish the analysis. See `ASSIGNMENT_CRITERIA.md` for the rubric transcription.

**Use the prepared visual evidence.** The next report should embed at least four relevant, source-backed figures from `experiment/figures/`, including a direct mixture comparison, a condition-dependent result, the paired mammalian neural result, and a database/process connection. A practical set is B, F, G, and E; Figure A or H may add value if space allows. Follow [the visual replacement plan](../experiment/analysis/REPORT_VISUAL_REVISION_PLAN.md). Insert the image files into the DOCX itself, with an adjacent numbered caption and source, then verify that the images are present in the saved DOCX and readable in its rendered PDF. Replace overlapping raw-data tables and repeated prose rather than adding figures on top of them. A figure is useful only if its axis, comparator, model, and limitation are clear.

## Evidence to carry into the report

- **Axis A:** Hirano 2023 measured 1:1 mixtures in mouse Neuro-2a cells after 24 h and reported CI < 1 at most plotted viability effect levels for both pairs. The BMD10 estimates and their overlapping intervals are a different result; do not use them as CI values. Khan 2013 shows that deltamethrin + fipronil CI direction varies by housefly ratio and strain. Separate component EEG, MEA, and permethrin experiments identify neural-function endpoints; fipronil-only poisoning cases provide an acute seizure-related human phenotype. Present these as distinct evidence levels, then explain what pair-specific neural-function test would resolve the inference.
- **Axis B:** Norris 2021 reports 1-hour knockdown and 24-hour mortality for pyrethrins alone, PBO alone, and the mixture at 2 and 10 µg PBO. Compare the observed mixture to the authors' stated simple-sum reference. At 2 µg PBO, the separate 24-hour LD50 experiment found 1.53 → 0.30 ng/mg insect. Kakko 2000 measured paired rat synaptosome ATPase inhibition; Giddings 2016 separated additive and synergistic components in amphipods. NEW13/14 report pyrethrins-only or Pyrethrin-II-only neural injury pathways, not a PBO mixture. Distinguish each model and endpoint while explaining the neural-effect possibility.
- **Human context:** Exact-ingredient head-lice and scabies product studies have different formulations, populations, schedules, and denominators. Report useful study-specific outcomes without ranking their efficacy across studies or treating them as a component-additivity test. EPA incident denominators conflict across source tables; do not derive a pooled comparative rate. Psychiatric associations and protein annotations are context for hypotheses, not evidence of mixture-caused diagnosis or inherited mutation.

The [brief](REPORT_BRIEF.md) is a short map; [integrated findings](../experiment/analysis/integrated_research_findings.csv) indexes the results. Check pivotal values in the cited source tables or original papers. [Numeric evidence](../data/database/outcome_numeric_evidence.csv) marks missing values and source-unit ambiguities. The source workbook, cross-database link map, source audits, and figure notes are available in `data/` and `experiment/`. A target or pathway annotation does not show that mixture exposure changed that target. CI, BMD10, co-toxicity factor, ATPase inhibition, and symptom proportions have different references and must remain separate.

## Finish

Inspect the final rendered pages and verify the central numbers, direction of effects, citations, cover, and page count. Run `python experiment/scripts/check_report_content.py report/selected_mixture_decision_report.docx` and `python experiment/scripts/check_report_visuals.py report/selected_mixture_decision_report.docx --rendered-pdf report/selected_mixture_decision_report.pdf`. These checks are reading aids; passing them does not certify scientific accuracy or prove that an independently supplied PDF was rendered from the final DOCX.
