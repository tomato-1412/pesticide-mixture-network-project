---
name: pesticide-mixture-report
description: Write the selected insecticide-mixture (살충제 혼합물) evidence and decision report as a verified editable document.
compatibility: opencode
---

# Selected insecticide mixture report / 살충제 혼합물 보고서

The skill ID and GitHub repository slug are historical. **The research scope is insecticides (살충제), not pesticides in general (농약 전반).** The researcher has already selected (A) deltamethrin or permethrin + fipronil and (B) pyrethrins + piperonyl butoxide (PBO). Do not reopen selection, add unrelated drug classes as a main topic, or revive the removed network report.

## Required output when asked to write the report

Create a complete **editable document** at `report/selected_mixture_decision_report.hwpx`; if HWPX creation is unsupported, create `report/selected_mixture_decision_report.docx`. An optional PDF may accompany it. Terminal prose, a plan, or a data summary is not the deliverable. The request to use this skill for report writing authorizes creating the file without another approval step. Before replying, reopen or extract it and verify that both selected axes, the source-linked evidence chain, and a decision section are present. Link the created file in the final reply. If one format fails, use the fallback and continue.

Use Hancom Office Hangul (한컴오피스 한글) formatting: **바탕 (Batang) font, 11 pt body text, 160% body line spacing, and Hangul default page margins**. Apply equivalent settings in DOCX. Inspect rendered pages and tables.

## Source order: only retained materials

1. `REPORT_BRIEF.md`, `data/effect_to_decision.csv`, and `data/decision_framework.md` define the observed outcomes, human-health context, missing links, and conditional decisions. Read these first. Then use `data/README.md`, `data/claim_ledger.csv`, and `data/selected_pair_evidence_map.md` to verify claims and source levels. The ledger is an audit index, not a primary study.
2. `data/source/class_pesticide_ingredients.xlsx` is the supplied original. `data/source/selected_class_cases.csv` is its selected-row extract: 12 deltamethrin cases, 7 permethrin cases, 8 exact pyrethrins+PBO cases. Fipronil is absent from the original sheet. Do not call axis A a class product.
3. `data/database/selected_chemical_crosswalk.csv` identifies the five substances. `data/database/focus_assay_audit.csv` gives assay-level ChEMBL checks. `data/database/selected_target_context.csv` gives seven gene/protein annotations, not mixture outcomes.
4. `data/literature/hirano_2023_fulltext_audit.md` and `hirano_2023_bmd10.csv` summarize the author-posted full text of Hirano 2023. `data/literature/norris_bloomquist_2021_original.pdf`, `pyrethrins_pbo_evidence_audit.md`, and `experiment/input/pyrethrins_pbo_primary_endpoints.csv` support axis B. Check the primary papers or direct assay URLs when making a pivotal claim.
5. `data/exposure_comparison.csv`, `data/decision_criteria.md`, and `data/mechanism_validation_plan.md` give the setting-to-study comparison, explicit decision gates, and questions needed to verify causal mechanisms. `figures/README.md` identifies the two ready-to-insert figures, their data, captions, and visual limits.

## Report argument and evidence boundaries

For **each** selected axis, write: why selected → directly measured binary outcome and interaction measure → possible target pathway with its evidence level → biological and human-health relevance → justified priority for exclusion, restriction, selection, or further testing. Use constituent structures and functional groups only where they help explain a supported pathway. Include model, species, exposure time, ratio/dose, endpoint, interaction reference model, uncertainty, and source at the relevant claim. Label direct mixture results, single-chemical assays, human observational or clinical context, database annotations, and hypotheses separately.

**Axis A:** Hirano 2023 reports CI < 1 at most tested effect levels for 24-h Neuro-2a cell viability after equal-amount 1:1 nominal molar pair exposure. Table 2 BMD10 estimates and confidence limits are in the retained CSV. The mixture and fipronil-alone confidence limits overlap, so BMD ordering alone is insufficient for the synergy claim. Mitochondrial, autophagy, and proteasome key events were measured for single chemicals; pair-specific mediation was not shown. Fipronil's 2.3 nM ChEMBL result is a housefly membrane assay despite human target mapping; 33 nM is a separate recombinant human GABA-A binding assay. A housefly mortality comparator in the ledger changes CI category by ratio; do not claim universal synergy.

**Axis B:** Pyrethrins+PBO occurs in eight original class cases. One product lists a 1:4 mass ratio; Norris 2021's 2-µg condition is approximately 1:1250 applied mass. Report the 24-h mosquito mortality increase and 1-h knockdown decrease as distinct endpoints. The co-toxicity factor is an author-defined screening threshold, not a pair-specific p value. Preserve the printed -115 versus recalculated -68.3 inconsistency at 10 µg PBO. Kakko 2000's rat ATPase result is separate neural evidence without a demonstrated additive-reference test. PBO CYP3A4 assay values are qualified in the focus audit; CYP inhibition was not demonstrated as the cause of either binary endpoint.

**Structure and health:** A functional group does not itself prove target engagement. Pyrethrins is a multi-ester extract. A gene-disease annotation concerns inherited variants or protein function, not mutation caused by a mixture. State disease causation only when the study design supports it. Cell viability, insect lethality, and rat ATPase cannot be promoted to a human psychiatric diagnosis. A justified precautionary research or exposure priority is allowed when the evidence and uncertainty are stated.

**Emphasis and decision:** For each selected axis, spend more of the report on observed binary outcomes, downstream biology, health relevance, and the final conditional decision than on ingredient identity or functional groups. State the decision target (mosquito efficacy or human safety), exact model and ratio, and the missing evidence. For axis A distinguish cell-model research priority from restricting a real product: the supplied class sheet contains no fipronil. For axis B report both increased 24-hour mosquito mortality and decreased 1-hour knockdown, and compare the study ratio with the class product's 1:4 ratio. The California DPR fipronil review and ATSDR pyrethrin/pyrethroid profile provide single-chemical or class health context; Horton 2011 is observational PBO/permethrin context. None is direct human disease evidence for either selected binary mixture. Use `data/effect_to_decision.csv` for sources and limits.

## Figures and tables

Read `figures/README.md` before making visuals. Include `figures/figure_a_bmd10.png` and `figures/figure_b_mosquito_endpoints.png` in the editable report with their source-linked captions and caveats; if the files are unavailable, regenerate them using `python experiment/scripts/build_report_figures.py`. Add a compact, editable comparison table from `data/exposure_comparison.csv` and a decision table from `data/decision_criteria.md`. A causal-chain diagram may use editable shapes, with solid links only for results observed in the same mixture experiment and dashed links for unverified transfer or mediation. Do not draw a disease or gene-mutation arrow from cell viability, mosquito mortality, rat ATPase, or gene annotations. Check the rendered document for legible axes, uncropped labels, figure captions, and both time-specific outcomes.

## Completion check

Update `data/claim_ledger.csv` if source checking changes a claim. Create the new document from the retained evidence; there is no existing report PDF or network figure to reuse. Confirm file existence, nonzero size, readable text, both axes, the two evidence figures and their captions, references, and a decision tied to each axis. Do not finish with only terminal text or ask the researcher to copy it into Hangul.
