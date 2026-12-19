---
name: pesticide-mixture-report
description: Maintain evidence and instructions for the researcher's selected pesticide mixtures, and hand off a source-checked decision framework to a separate report-writing AI.
compatibility: opencode
---

# Selected pesticide mixtures: evidence and decision skill

## Authority and task

The researcher has selected two axes: **deltamethrin or permethrin + fipronil** and **pyrethrins + piperonyl butoxide (PBO)**. Do not reopen this selection or revert to the old Symington-centered report. Maintain the Git evidence package and the report brief. **Do not write or regenerate the final report unless the researcher separately requests it.** The report-writing AI must read `REPORT_BRIEF.md`.

The required reasoning chain is: selected pair → observed interaction → chemical structure and functional group → measured target action → biological effect → disease or genetic implication → priority for exclusion, restriction, selection, or further testing. Give a source and evidence status for every link. A missing link remains an explicit hypothesis.

## Report format for the later writing task

Use **Hancom Office Hangul (한컴오피스 한글)** as the formatting reference. The report body uses **Batang (바탕) font, 11 pt, and 160% line spacing**. Use Hangul's **default page margins (기본 여백)**; do not substitute a custom margin preset. Apply the body settings consistently to paragraphs, and keep headings, tables, captions, and references readable in the same Batang font. If another file format or PDF is produced, reproduce these Hangul settings as closely as the format allows and inspect the rendered result. These are instructions for the later report-writing task; this skill update does not generate the report.

## Read in this order

1. `REPORT_BRIEF.md` and `data/source/class_pesticide_ingredients.xlsx` for the researcher's scope and actual class-product ingredients.
2. Primary studies and `data/literature/` audits; then `experiment/input/neural_candidate_evidence.csv` and `pyrethrins_pbo_primary_endpoints.csv` for structured mixture values.
3. `data/database/expanded_chemical_crosswalk.csv`, `chembl_cross_class_bioactivity.csv`, `expanded_target_pathway_panel.csv`, `hedges_2019_hepatic_clearance.csv`, and raw retrieval manifests for identity, target, and exposure context.
4. Existing `experiment/output/` and the PDF only as historical derived artifacts. Neither is an independent source of evidence.

## What the current evidence supports

### Axis A: pyrethroid + fipronil

Hirano et al. 2023 (`10.1016/j.tox.2023.153687`) reports lower cell viability and benchmark doses for deltamethrin+fipronil and permethrin+fipronil than for single treatments, with combination index below 1 in a mammalian neuronal cell model. This is direct evidence for synergy **on the measured cell endpoint**. Fipronil is outside the classroom ingredient list; neither pair is a class co-formulation. Pyrethroid sodium-channel action, fipronil GABA-A activity, and shared mitochondrial/proteasome/autophagy events are mechanistic leads, not demonstrated mediators of the binary result without pair-specific tests. Older files call this paper `abstract only` or `subscription full text`; PubMed lists it as a free article and an author-posted full text is available. Check the full text for doses, CI values, repetitions, and statistics before reusing those labels.

### Axis B: pyrethrins + PBO

The supplied class sheet contains the pair in cases C-082–C-090, with a 1:4 product mass-percentage ratio in one recorded formulation. Norris and Bloomquist 2021 (`10.3390/insects12020154`) tested mosquitoes at an approximately 1:1250 applied-mass ratio in the 2-microgram PBO condition. The study reports 5.1-fold improvement in the 24-hour mortality LD50 comparison, a +71.2 co-toxicity factor for 24-hour mortality, and -81.2 for 1-hour knockdown. The factor threshold is a screening rule, not a pair-specific p value against an additive prediction. At 10 micrograms PBO, the printed knockdown factor -115 conflicts with the table means and formula; the recalculation is -68.3. Keep both and flag the discrepancy. Kakko et al. 2000 (`10.1016/S0045-6535(99)00264-7`) reports greater ATPase inhibition in rat cerebral synaptosomes with pyrethrin+PBO than pyrethrin alone; formal supra-additivity is not established by the current audit. Human CYP3A4 activity is context, not proof that CYP3A4 caused either mixture result. Hedges 2019 (`PMID 29779438`) estimates adult human CES contributions for deltamethrin and permethrin; do not transfer those percentages to pyrethrins or mosquitoes.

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

Maintain a claim ledger with: axis, claim, A/B/AB design, model, endpoint, dose/ratio, result and uncertainty, interaction model, direct source URL/DOI/activity ID, evidence status, allowed inference, and missing link. Cross-check primary text, numbers, and chemical identity before updating the brief. Mark the old PDF and figures as historical when they conflict with the new decision chain. Do not run `experiment/scripts/run_all.py` merely to refresh documentation: it calls `report/generate_report.py` and recreates the old report. Before committing, search for obsolete instructions that would send another AI back to the earlier narrative. Verify paths and links, then commit and push intentional changes.
