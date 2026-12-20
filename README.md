# Insecticide mixture evidence / 살충제 혼합물 근거

**Research scope: insecticide mixtures (살충제 혼합물).** The GitHub repository name is historical. The research follows two selected axes:

1. **Deltamethrin or permethrin + fipronil:** a literature-derived pair. Hirano 2023 found CI < 1 at most tested effect levels for 24-hour mouse Neuro-2a cell viability. Fipronil does not occur in the supplied class-product sheet. [Primary-text audit](data/literature/hirano_2023_fulltext_audit.md).
2. **Pyrethrins + piperonyl butoxide (PBO):** both ingredients occur in eight supplied class cases. In Norris 2021, the 24-hour mosquito LD50 decreased from 1.53 to 0.30 ng/mg insect (5.1-fold lower, indicating greater susceptibility at the tested ratio), while 1-hour knockdown decreased. A separate rat synaptosome study found greater ATPase inhibition with the pair. [Pair audit](data/literature/pyrethrins_pbo_evidence_audit.md).

The report question is **how each pair emerged from the source screen, what the mixture changed, which health effects are plausible, and what decision follows**. The [selection audit](experiment/analysis/selection_and_database_linking.md) records 11 literal and 9 normalized workbook pairs and Hirano's separate neural-cell selection route. The [pathway analysis](experiment/analysis/pathway_and_disease_analysis.md) maps seven proteins, and the [EPA reconciliation](experiment/analysis/epa_reconciliation.md) identifies a conflict between the 1993–1998 review's product-group totals. **The formerly cited near-equal pooled EPA proportions are not validated group rates.** The [four-row co-toxicity recheck](experiment/analysis/pbo_co_toxicity_recalculation.csv), [psychiatric screen](experiment/analysis/psychiatric_evidence_audit.md), and [source audit](data/literature/mixture_health_database_audit.md) add project analysis while keeping each source's limits visible. The next Solar Pro4 report should use these new results rather than expand the previous prose.

The [course submission criteria](skill/ASSIGNMENT_CRITERIA.md) require a final **DOCX or PDF report of at most 20 pages**, authored by Solar Pro4 using this repository's skill, data, and experiment files. Solar Pro4 is the authoring agent; the cover must credit the actual human author. The database join method is recorded in [the cross-database link map](experiment/analysis/cross_database_link_map.csv).

## Repository layout

| Folder | Contents |
|---|---|
| `data/` | Selected source records and database extracts needed for the analysis. |
| `experiment/` | Cross-database links, comparisons, decisions, analysis scripts, and figures derived from `data/`. |
| `skill/` | The project report-writing skill. |
| `report/` | Final Solar Pro4 DOCX or PDF, at most 20 pages. |

The project skill in `skill/SKILL.md` contains the report-writing workflow and can be loaded in any assistant or terminal environment. Run project-relative commands from the repository root. Recreate curated outputs with `python experiment/scripts/build_selection_screen.py`, `python experiment/scripts/analyze_epa_incidents.py`, `python experiment/scripts/check_pyrethrins_pbo_factors.py`, `python experiment/scripts/fetch_reactome_gene_paths.py`, `python experiment/scripts/screen_psychiatric_evidence.py`, `python experiment/scripts/fetch_reference_metadata.py`, and `python experiment/scripts/build_report_figures.py`. Validate the Solar report with `python experiment/scripts/check_report_content.py report/selected_mixture_decision_report.docx` and `python experiment/scripts/check_report_visuals.py report/selected_mixture_decision_report.docx --rendered-pdf report/selected_mixture_decision_report.pdf`; the PDF must be rendered from the final DOCX and contain no more than 20 pages.

## Retained materials

| Path | Purpose |
|---|---|
| `data/source/class_pesticide_ingredients.xlsx` | Supplied original 111-case ingredient sheet; retained under its original filename. |
| `data/source/selected_class_cases.csv` | The 27 rows containing the selected axis-A ingredients or the exact pyrethrins+PBO pair; 8 are exact pyrethrins+PBO cases. |
| `data/database/selected_chemical_crosswalk.csv` | Identity records for the five selected components. |
| `data/database/selected_target_context.csv` | Seven relevant protein/gene annotations, explicitly separated from mixture outcomes. |
| `data/database/focus_assay_audit.csv` | Six assay-level ChEMBL checks, including species and assay interpretation. |
| `experiment/analysis/cross_database_link_map.csv` | Qualified joins from class CAS and PubChem identities to ChEMBL assay and UniProt context. |
| `experiment/analysis/class_pair_screen.csv`, `selection_and_database_linking.md` | Reproducible literal pair counts and the distinct selection path for each axis. |
| `experiment/analysis/class_pair_screen_normalized.csv` | Nine pairs after explicit PBO and Zeta-cypermethrin spelling normalization. |
| `experiment/analysis/target_to_health_bridge.csv` | Identity → target → binary result → clinical endpoint → decision, with evidence status at each link. |
| `data/database/reactome_selected_gene_pathways.csv`, `experiment/analysis/pathway_and_disease_analysis.md` | Seven proteins, 21 Reactome mapping rows, pathway interpretation and its limits. |
| `experiment/analysis/epa_reconciliation.md`, `epa_subgroup_analysis.csv` | EPA source-table conflict and occupational/age subgroup comparisons. |
| `experiment/analysis/pbo_co_toxicity_recalculation.csv`, `psychiatric_evidence_audit.md` | Four original-versus-recomputed factors and distinct psychiatric evidence screen. |
| `experiment/analysis/effect_to_decision.csv` | Direct mixture outcomes, separate health context, missing causal links, and what each result permits in a decision. |
| `experiment/analysis/mixture_health_priority.csv` | Selection reason, binary result, concrete clinical endpoint, and decision for both axes. |
| `data/literature/mixture_health_database_audit.md` | Human product surveillance, fipronil clinical cases, denominators, limits, and retrieval provenance. |
| `experiment/analysis/decision_framework.md` | Outcome-first interpretation and conditional decisions for each selected axis. |
| `experiment/analysis/exposure_comparison.csv` | Product concentration, laboratory dose, ratio basis, and transfer limits side by side. |
| `experiment/analysis/decision_criteria.md` | Evidence needed for follow-up testing, ratio-matched efficacy selection, or human-health restriction. |
| `experiment/analysis/mechanism_validation_plan.md` | Unverified causal links and the comparisons that could test them. |
| `experiment/figures/` | Five reproducible report figures (A–E) and their captions, sources, and interpretation limits. |
| `experiment/analysis/report_database_table.csv`, `report_exposure_table.csv` | Compact four-column inputs for editable report tables. |
| `experiment/scripts/check_report_visuals.py` | Checks embedded figures, required C/E captions, table width and paragraphs over 120 words; with `--rendered-pdf`, checks the rendered page count against the 20-page limit. |
| `data/literature/` | Hirano full-text audit and BMD table, Norris original PDF, and the pyrethrins+PBO audit. |
| `experiment/input/pyrethrins_pbo_primary_endpoints.csv` | Four transcribed Norris PBO endpoint rows. |
| `experiment/scripts/check_pyrethrins_pbo_factors.py` | Arithmetic check for Norris's printed co-toxicity-factor discrepancy. |
| `experiment/scripts/build_selection_screen.py` | Regenerates literal and explicitly normalized pair counts from the source workbook. |
| `experiment/scripts/check_report_content.py` | Checks required analyses, EPA/LD50 direction, key reference metadata, editable pathway/exposure tables, and prohibited report-process text. |
| `skill/SKILL.md` | Report-writing instructions for Solar Pro4; assignment criteria and the brief are in the same folder. |

The committed [DOCX report](report/selected_mixture_decision_report.docx) is an older Solar Pro4 output and **predates the EPA reconciliation and new analysis files**. The separately generated `C:\Users\DS\datamining\report\selected_mixture_decision_report.docx` reviewed on 2026-12-20 also predates these corrections. Solar Pro4 must regenerate the final report from the current committed materials. The course maximum is 20 rendered pages; the updated skill aims for a concise 12–14. The source workbook is retained under its original filename.
