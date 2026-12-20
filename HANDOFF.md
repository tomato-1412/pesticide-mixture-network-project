# Project handoff: insecticide-mixture data and analysis

Updated: 2026-12-20  
Repository: `tomato-1412/pesticide-mixture-network-project`  
Latest relevant commit: `eb27bad` (`Connect mixture evidence to neural effect possibilities`)

## 1. Research purpose — keep this fixed

This project examines **whether combining insecticides can change biological responses in ways that raise a plausible neural-health concern**. The work should connect, with evidence, **why a combination is examined → what changes in a mixture experiment → what biological process could connect that change to neural function → what health-related effect is therefore possible**.

The purpose is to identify and explain a **possibility supported by measured results and a biological bridge**. It is not to decide whether a particular commercial product should be chosen, approved, prohibited, or excluded. Product ratios, exposure routes, and population data help interpret how far a study can be applied; they do not gate whether a supported possibility can be discussed. Do not make the report mainly a chemical inventory, a regulatory decision memo, or a list of caveats.

The two axes are different evidence routes into this common question:

- **Axis A: deltamethrin or permethrin + fipronil.** Hirano et al. directly measured 1:1 mixtures in mouse Neuro-2a cells and reported CI < 1 at most plotted effect levels for 24-hour viability. Other ratio and strain results show the effect is condition dependent. Component-level neural function and fipronil poisoning reports give acute neural dysfunction, including seizures, as a concrete health-relevant possibility to examine.
- **Axis B: pyrethrins + PBO.** The mixture changes mosquito mortality and early knockdown in different directions, and a separate rat cerebral synaptosome study measures a paired neural-tissue ATPase response. Pyrethrins-only neural-cell and zebrafish data, plus a Pyrethrin II neural-cell pathway/rescue study, supply a route through oxidative stress, mitochondrial function, neural injury, and altered gene expression. These results support investigating a neural-effect possibility; they do not directly measure a human disease caused by the pair.

## 2. Work completed

### Data audit and repair — commit `d2691cc`

- Compared 27 selected source rows with the 111-row class workbook, cell by cell; no mismatches.
- Rechecked five PubChem identity pairs, six ChEMBL activity/assay records, 21 Reactome mappings, and DOI/PMID joins.
- Corrected the PBO-pyrethrins case IDs (eight cases; C-082–C-087 and C-089–C-090), reference metadata, and EPA Table 6 statistic description. The EPA table's printed calculation is a ratio of symptom fractions, not a conventional odds ratio.
- Added `experiment/scripts/check_data_integrity.py` and a full inventory in `data/DATA_INVENTORY_AND_EVIDENCE_AUDIT.md`.

### Connection analysis — commit `eb27bad`

- Reframed `data/` and `experiment/analysis/` around neural-effect possibility rather than final product selection.
- Added a common-provenance screen for nine normalized workbook pairs and two literature-derived fipronil pairs. Unreviewed candidates are marked as not assessed, not low risk.
- Added the actual Hirano figure-level CI classifications separately from BMD10 values.
- Added four Khan housefly CI results across two ratios and two strains; this makes ratio/population dependence visible.
- Added a structured Kakko rat ATPase extract, including the 40% vs 50% source-text discrepancy and PBO-alone effects.
- Retrieved 158 QuickGO human biological-process annotations for seven proteins; calculated 68 unique GO terms and 16 terms shared by two or more genes. Kept annotation evidence codes and provenance. The GO connection is protein-function context, not a measured chemical-induced pathway.
- Added the 2024 pyrethrins neural-cell/zebrafish evidence and 2026 Pyrethrin II HT-22 pathway/rescue evidence to the outcome evidence table and verified their DOI/PMID metadata.
- Added/reworked connection figures, including condition-dependent interaction results and the rat ATPase comparison.

## 3. Key results and interpretation

| Evidence | What was measured | What it supports |
|---|---|---|
| Hirano 2023 | Neuro-2a WST-8 viability after 24 h; CI < 1 at most plotted effect levels for both 1:1 pairs | A measured cell-mixture interaction and reason to examine acute neural function. Exact numeric CI points are not tabulated in the accessible text; do not invent or derive them from BMD10. |
| Khan 2013 | Deltamethrin + fipronil housefly mortality CI: laboratory 3.88 at 1:1, 0.39 at 1:6.79; field 1.11 at 1:1, 0.38 at 1:4.84 | The same pair can shift across the CI=1 boundary with ratio and strain. This defines condition dependence, not a refutation of the cell result. |
| Norris 2021 | Mosquito 2 µg PBO: 24-h mortality factor +71.2, 1-h knockdown −81.2; 10 µg: +8.3 and −68.3 recalculated (paper prints −115 for knockdown) | Endpoint and dose affect interaction direction. Co-toxicity factors are the authors’ screening rule, not p-values. Table 3 LD50 also drops from 1.53 to 0.30 ng/mg at the tested condition. |
| Kakko 2000 | Rat cerebral synaptosome total ATPase inhibition: mixture 15–60% across lower concentrations; ~85% at 100/400 µM; pyrethrin-alone high-dose text is 40% in Results vs 50% in abstract | Direct paired mammalian neural-tissue response. Higher PBO alone has an effect, so do not claim a formal additive-reference test from these values. |
| Pyrethrins neural studies | SH-SY5Y/zebrafish: cell injury, mitochondrial/ATP and ROS changes, DNA damage, neurodevelopment-related mRNA changes. Pyrethrin II HT-22: ROS/MAPK/mitochondrial injury with partial perturbation rescue. | Specific component pathways and endpoints that can be compared with the paired ATPase result. The studies did not include PBO. DNA damage and mRNA changes are not inherited mutations. |
| QuickGO | GO:0001508 action potential for SCN1A/SCN8A; GO:0051932 GABAergic transmission and GO:0007214 GABA signaling for GABRA1/GABRB3; GO:0006811 broad ion transport for all four | A functional link between neural modules. These are annotations, not pair-induced expression or pathway measurements. |

## 4. Start here in the repository

- `data/README.md`: how to use the data.
- `data/DATA_INVENTORY_AND_EVIDENCE_AUDIT.md`: file-by-file inventory and audit.
- `data/claim_ledger.csv`: source-linked claims.
- `data/database/selected_outcome_evidence.csv`: targeted neural, human, and mixture outcome records.
- `data/database/quickgo_selected_biological_processes.csv`: full GO annotation rows with source query and evidence code.
- `data/literature/hirano_2023_fulltext_audit.md`: direct A mixture evidence and CI/BMD distinction.
- `data/literature/khan_2013_ratio_ci.csv`: four A-pair ratio/strain CI values.
- `data/literature/kakko_2000_atpase_extract.csv`: B-pair mammalian neural-tissue results.
- `data/literature/pyrethrins_pbo_evidence_audit.md`: Norris and Kakko source audit.
- `experiment/analysis/neural_possibility_synthesis.md`: central evidence chain and current scientific interpretation.
- `experiment/analysis/candidate_evidence_screen.csv`: candidate provenance and evidence presence.
- `experiment/analysis/go_shared_processes.csv`: calculated shared GO terms.
- `experiment/analysis/selection_and_database_linking.md`, `selected_pair_evidence_map.md`, `pathway_and_disease_analysis.md`: supporting selection and mechanism links.
- `experiment/figures/README.md`: figure meanings and limitations; seven source-bound figures are available.

## 5. Reproducible commands

Run from the repository root:

```powershell
python experiment/scripts/fetch_quickgo_processes.py
python experiment/scripts/build_connection_tables.py
python experiment/scripts/build_report_figures.py
python experiment/scripts/check_data_integrity.py
```

The integrity checker was last run successfully after the connection work. It reported 111 source cases, 27 selected cases, 14 targeted outcome records, 35 claims, 24 references, and 21 Reactome rows. Python compilation and `git diff --check` also passed. QuickGO refresh needs network access. The source PDFs retained under `data/literature/` remain the authority for extracted values.

## 6. Next work for the report-writing agent

1. Read `skill/SKILL.md`, `skill/REPORT_BRIEF.md`, this handoff, and then the central synthesis and source audits.
2. Build the English report around the purpose in section 1. Each axis should carry one connected argument: why it is examined, what the mixture changed, which neural function or process provides the biological bridge, and what health effect is plausible from that chain.
3. Keep measured mixture outcomes distinct from component-only, database annotation, and human case/product context. Label transitions across models as inference, but make the supported possibility explicit rather than letting caveats bury it.
4. Use `figure_f_interaction_conditions.png` to show ratio/time dependence and `figure_g_rat_atpase.png` for the paired mammalian neural response if useful. `figure_a_bmd10.png` is not a CI figure. Prefer source-backed quantitative tables/figures; do not pad with a chemical inventory.
5. Keep EPA poison-center results as secondary symptom context. The internal denominator conflict remains documented; do not use a pooled rate from it as the central neural argument.
6. Do not turn product ratio or product-selection criteria into the study's main conclusion. Explain the evidence-supported possibility first; state one important model-transfer condition where needed.
7. Solar Pro4 is the designated model to author the final English DOCX report. The report skill contains the file and formatting requirements. The report itself has not been changed in this work.

## 7. Scientific boundaries worth preserving

- “Possibility” means a clear, evidence-linked inference; it does not mean claiming the pair caused a human disease that was not measured.
- A component-only result can establish a plausible branch or endpoint, not a mixture-specific mechanism.
- A protein annotation can make the chain biologically intelligible, not show that exposure altered that protein.
- Report increased gene expression, altered mRNA, DNA damage, and inherited mutation as distinct outcomes.
- Do not merge CI, co-toxicity factor, BMD10, ATPase inhibition, and symptom ratios into one score.
- Do not make the report repeat caveats after each sentence. Put each material scope condition near the result it qualifies.

