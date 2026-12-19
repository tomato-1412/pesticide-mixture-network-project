# Report brief: selected insecticide mixtures / 살충제 혼합물

This project examines **insecticides (살충제)**. The repository and supplied workbook contain the older word `pesticide` in their names; that does not widen the report to all pesticides. The researcher selected two axes and does not need to select them again:

1. Deltamethrin or permethrin + fipronil: literature-derived cell-neurotoxicity pairs, not exact supplied class products.
2. Pyrethrins + PBO: exact co-listed class ingredient pair in eight supplied cases.

## Required argument

For each axis: **I selected this pair → the direct experiment gives reason to suspect this interaction → these component structures and functional groups have these separately evidenced target actions → the measured biological effects and supported disease/genetic implications are these → therefore this is the justified priority for exclusion, restriction, selection, or additional testing in the stated use setting.** Mark an unverified causal link as unverified. Evidence may support a strong health or genetic claim if the actual experiment warrants it; never infer induced mutation from a pre-existing gene-disease annotation.

Start with `../experiment/analysis/effect_to_decision.csv` and `../experiment/analysis/decision_framework.md`: state the observed mixture endpoint and decision before adding component structure or targets. Then use `../data/claim_ledger.csv`, `../experiment/analysis/selected_pair_evidence_map.md`, and the primary sources described in `../data/README.md` to check every causal link. Cite each pivotal result near the claim. Give more space to the measured biological result, health relevance, uncertainty, and decision than to chemical identification. Keep the exact class-product ratio distinct from the literature assay ratio, and keep cell, insect, rat, and human outcomes distinct. The retained seven-gene panel is biological context, not measured binary-mixture disease evidence.

Use `../experiment/analysis/exposure_comparison.csv` to distinguish product percentages, applied dose, and nominal cell concentration. Apply `../experiment/analysis/decision_criteria.md` to make selection or exclusion conditional on the stated goal and evidence; use `../experiment/analysis/mechanism_validation_plan.md` for the next causal test. Insert the two source-bound figures documented in `../experiment/figures/README.md`, with their captions and limitations. Figures cannot substitute for the decision argument.

## Deliverable and format

The supplied evaluation requires a **DOCX or PDF, at most 20 pages, authored by Solar Pro4 after reading the skill and committed data/experiment files**; see `skill/ASSIGNMENT_CRITERIA.md`. Save the final editable DOCX at `../report/selected_mixture_decision_report.docx` (relative to this brief); an optional PDF may be saved in the same folder. Copy the file for separate submission when required. Retain the researcher's typography preference: **바탕 (Batang) font, 11 pt body text, 160% body line spacing, and default Hangul page margins**. Show the database sources and qualified joins before the pair analysis. Verify both axes, two evidence figures, source-linked results, and final decisions in the saved file. Terminal prose alone does not complete the task.

The old report PDF and network figures are absent. Build the new report from the selected evidence data and the two current figures in `../experiment/figures/`; do not ask for an older template or regenerate an old network report.
