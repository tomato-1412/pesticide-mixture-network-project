---
name: pesticide-mixture-report
description: Create or revise the researcher's selected-mixture report when requested; replace the legacy report structure using a source-checked decision framework.
compatibility: opencode
---

# Selected pesticide mixtures: evidence and decision skill

## Authority and task

The researcher has selected two axes: **deltamethrin or permethrin + fipronil** and **pyrethrins + piperonyl butoxide (PBO)**. Do not reopen this selection or revert to the old Symington-centered report. When the researcher asks for a report using this skill, **write the new report in that same task**. The request to use this skill for report writing is the authorization; do not wait for another prompt, approval of the outline, or removal of an existing report. Read `REPORT_BRIEF.md` before writing.

The required reasoning chain is: selected pair → observed interaction → chemical structure and functional group → measured target action → biological effect → disease or genetic implication → priority for exclusion, restriction, selection, or further testing. Give a source and evidence status for every link. A missing link remains an explicit hypothesis.

## Mandatory output contract when asked to write a report

**The result is a document file, not a terminal answer.** Create `report/selected_mixture_decision_report.hwpx` when HWPX creation and rendering are supported. Otherwise create `report/selected_mixture_decision_report.docx`, which Hancom Office Hangul can open. An optional PDF copy is useful, but it does not replace the required editable file. The existing `report/pesticide_mixture_network_report.pdf` never satisfies this contract.

The report request is incomplete until the new editable file exists on disk, has substantive content under both selected axes, and has been reopened or text-extracted to verify it. Before the final reply, check its path, nonzero size, modification time, and readable text. The final reply must link the created document. **Do not end with a Korean explanation in the terminal, an outline, a claim-ledger update, or an instruction to run a command.** If a preferred format fails, immediately use the supported fallback format and continue. If document tools are unavailable, install or use an available document library and still create the DOCX. Report a genuine blocking error only after attempting both formats and naming the failed tool operation.

## Report format

Use **Hancom Office Hangul (한컴오피스 한글)** as the formatting reference. The report body uses **Batang (바탕) font, 11 pt, and 160% line spacing**. Use Hangul's **default page margins (기본 여백)**; do not substitute a custom margin preset. Apply the body settings consistently to paragraphs, and keep headings, tables, captions, and references readable in the same Batang font. If DOCX is the supported output, apply equivalent page and paragraph settings there and verify the result in Hangul or a compatible renderer. Export a PDF copy when feasible.

## Existing-report rule and completion workflow

`report/pesticide_mixture_network_report.pdf` and `report/generate_report.py` are **legacy artifacts**, not a lock, prerequisite, or approved template. Their presence must never block a new report request. Do not present the old PDF as the completed answer. The researcher has authorized replacing the earlier report with the selected-mixture decision report.

1. Read this skill, `REPORT_BRIEF.md`, `data/claim_ledger.csv`, `data/selected_pair_evidence_map.md`, `data/literature/hirano_2023_fulltext_audit.md`, and `data/database/focus_assay_audit.csv`, then check primary sources. Update the ledger and build the outline as part of the same task. Resolve routine source and layout choices without pausing for approval. The audits are starting points, not independent primary sources.
2. Write the full new report around the specified causal chain. Use the earlier PDF only to recover valid source references or figures; discard its old section order and unsupported conclusions. If using `report/generate_report.py`, rewrite it to produce the new structure before running it. A new generator or document file is equally acceptable.
3. Create the editable file named in the mandatory output contract. A PDF copy may be created beside it. Mark the old PDF as superseded in `README.md` and link the new report there. Keep version history in Git; no manual deletion of the old report is needed to start.
4. Reopen or extract the editable file and inspect the rendered pages, citations, tables, typography, and evidence labels. Correct defects. Confirm that both axes and the final decision section appear in the file itself. Deliver the created file path. A missing full text or uncertain mechanistic link should be disclosed in the report and claim ledger; it does not stop report creation.

## Read in this order

1. `REPORT_BRIEF.md`, `data/claim_ledger.csv`, and `data/source/class_pesticide_ingredients.xlsx` for the researcher's scope, current claim audit, and actual class-product ingredients.
2. Primary studies and `data/literature/` audits; then `experiment/input/neural_candidate_evidence.csv` and `pyrethrins_pbo_primary_endpoints.csv` for structured mixture values.
3. `data/database/expanded_chemical_crosswalk.csv`, `chembl_cross_class_bioactivity.csv`, `expanded_target_pathway_panel.csv`, `hedges_2019_hepatic_clearance.csv`, and raw retrieval manifests for identity, target, and exposure context.
4. Existing `experiment/output/` and the PDF only as historical derived artifacts. Neither is an independent source of evidence.

## What the current evidence supports

### Axis A: pyrethroid + fipronil

Hirano et al. 2023 (`10.1016/j.tox.2023.153687`) was checked against its author-posted full text. Its 24-h 1:1 nominal molar Neuro-2a viability experiment reports CI below 1 at most tested effect levels. The BMD10 estimates and overlapping confidence limits are transcribed in `data/literature/hirano_2023_bmd10.csv`; exact numeric CI values are not tabulated. This is direct evidence for synergy **on the measured cell endpoint**. Fipronil is outside the classroom ingredient list; neither pair is a class co-formulation. Pyrethroid sodium-channel action, fipronil GABA-A activity, and shared mitochondrial/proteasome/autophagy events are mechanistic leads, not demonstrated mediators of the binary result without pair-specific tests. Do not reuse older `abstract only` or `subscription full text` labels. The fipronil 2.3 nM ChEMBL assay uses housefly neuronal membranes; the 33 nM record uses recombinant human GABA-A. See `data/database/focus_assay_audit.csv`.

### Axis B: pyrethrins + PBO

The supplied class sheet contains the pair in cases C-082–C-090, with a 1:4 product mass-percentage ratio in one recorded formulation. Norris and Bloomquist 2021 (`10.3390/insects12020154`) tested mosquitoes at an approximately 1:1250 applied-mass ratio in the 2-microgram PBO condition. The study reports 5.1-fold improvement in the 24-hour mortality LD50 comparison, a +71.2 co-toxicity factor for 24-hour mortality, and -81.2 for 1-hour knockdown. The factor threshold is a screening rule, not a pair-specific p value against an additive prediction. At 10 micrograms PBO, the printed knockdown factor -115 conflicts with the table means and formula; the recalculation is -68.3. Keep both and flag the discrepancy. Kakko et al. 2000 (`10.1016/S0045-6535(99)00264-7`) reports greater ATPase inhibition in rat cerebral synaptosomes with pyrethrin+PBO than pyrethrin alone; formal supra-additivity is not established by the current audit. Human CYP3A4 activity is context, not proof that CYP3A4 caused either mixture result. The 501.2 nM ChEMBL value is an assay-dependent screening `Potency`, not a mechanism-specific inhibition IC50; see `data/database/focus_assay_audit.csv`. Hedges 2019 (`PMID 29779438`) estimates adult human CES contributions for deltamethrin and permethrin; do not transfer those percentages to pyrethrins or mosquitoes.

## Rules for every causal link

- **Selection and formulation:** State whether the pair occurs in the same class product. Distinguish the listed product ratio from tested dose ratio and internal exposure.
- **Interaction:** Record A-only, B-only, A+B, species, endpoint, dose, uncertainty, and the interaction reference model. A mixture greater than A alone does not by itself establish supra-additivity. A nonsignificant difference is not equivalence.
- **Structure and target:** Identify exact CAS/CID/InChIKey, stereochemistry, extract composition, functional group, and target assay. Pyrethrins is a multi-ester extract. A structure match proves identity, not target activity. Prefer direct assay/activity IDs to generic ChEMBL compound pages.
- **Target and outcome:** Separate single-chemical target activity, pair-specific target tests, pathway annotations, and measured mixture outcomes. Do not claim target mediation from a plausible pathway alone.
- **Disease:** State disease causation only if the study directly supports it. Animal behavior, cell viability, and human gene-disease annotations may support a disease-related hypothesis when the link and model are stated.
- **Genetics:** Distinguish inherited susceptibility variants, changed gene expression, DNA damage, and induced mutation. Never label an existing gene-disease annotation as a mutation caused by mixture exposure.
- **Decision:** State the setting and evidence behind a recommendation to exclude, restrict, select, or test a combination. Account for effect size, dose and formulation relevance, uncertainty, and competing benefits. A precautionary priority can be justified without claiming proven human disease.

Use Symington 2011 and Cao 2011 as endpoint-dependent comparators. Keep antipsychotic overlap, NHANES co-detection, genetic disease annotations, and network hubs subordinate to the two selected axes. They do not establish human binary-mixture psychiatric causation.

## Deliverable and validation

Maintain the actual `data/claim_ledger.csv` file. Its columns include `component`, `pubchem_cid`, `functional_group`, and `structure_source_url` alongside claim, model, endpoint, dose/ratio, result, interaction model, source, evidence status, allowed inference, and missing link. Populate the functional-group field from verified structures; do not infer target activity from the group name. Cross-check primary text, numbers, and chemical identity before updating the brief. Mark old figures as historical when they conflict with the new decision chain. Do not run the unmodified `experiment/scripts/run_all.py` for the new report: it invokes the legacy generator. After rewriting the generator, update the pipeline or run the new report build directly. Before committing, search for obsolete instructions that would send another AI back to the earlier narrative. Verify paths and links, then commit and push intentional changes.
