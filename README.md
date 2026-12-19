# Insecticide mixture evidence / 살충제 혼합물 근거

**Research scope: insecticides (살충제), not pesticides in general (농약 전반).** The GitHub repository name is historical. The researcher has already selected two axes:

1. **Deltamethrin or permethrin + fipronil:** a literature-derived pair. Hirano 2023 found CI < 1 at most tested effect levels for 24-hour mouse Neuro-2a cell viability. Fipronil does not occur in the supplied class-product sheet. [Primary-text audit](data/literature/hirano_2023_fulltext_audit.md).
2. **Pyrethrins + piperonyl butoxide (PBO):** both ingredients occur in eight supplied class cases. Norris 2021 found a 5.1-fold 24-hour mosquito mortality LD50 comparison and reduced 1-hour knockdown under its tested conditions. A separate rat synaptosome study found greater ATPase inhibition with the pair. [Pair audit](data/literature/pyrethrins_pbo_evidence_audit.md).

The report question is **why each pair was selected, what the mixture changed, which health effects are plausible, and what decision follows**. The [health comparison](experiment/analysis/mixture_health_priority.csv), [source audit](data/literature/mixture_health_database_audit.md), [effect-to-decision data](experiment/analysis/effect_to_decision.csv), and [report brief](skill/REPORT_BRIEF.md) are available as reference material without a prescribed reading order. Axis A has a direct neural-cell interaction and a separate fipronil-only human seizure phenotype, supporting a specific acute neurotoxicity hypothesis. Axis B has direct mosquito endpoints plus a human poison-center comparison of products with and without PBO: aggregate moderate-or-worse proportions were nearly identical, while some respiratory and skin symptoms were reported more often within moderate cases involving pair-containing products. These observations support a respiratory and skin symptom hypothesis for relevant product exposure.

The [course submission criteria](skill/ASSIGNMENT_CRITERIA.md) require a final **DOCX or PDF report of at most 20 pages**, authored by Solar Pro4 using this repository's skill, data, and experiment files. The database join method is recorded in [the cross-database link map](experiment/analysis/cross_database_link_map.csv).

## Repository layout

| Folder | Contents |
|---|---|
| `data/` | Selected source records and database extracts needed for the analysis. |
| `experiment/` | Cross-database links, comparisons, decisions, analysis scripts, and figures derived from `data/`. |
| `skill/` | The project report-writing skill. |
| `report/` | Final Solar Pro4 DOCX or PDF, at most 20 pages. |

The project skill in `skill/SKILL.md` contains the report-writing workflow and can be loaded in any assistant or terminal environment. Run project-relative commands from the repository root.

## Retained materials

| Path | Purpose |
|---|---|
| `data/source/class_pesticide_ingredients.xlsx` | Supplied original 111-case ingredient sheet; retained under its original filename. |
| `data/source/selected_class_cases.csv` | The 27 rows containing the selected axis-A ingredients or the exact pyrethrins+PBO pair; 8 are exact pyrethrins+PBO cases. |
| `data/database/selected_chemical_crosswalk.csv` | Identity records for the five selected components. |
| `data/database/selected_target_context.csv` | Seven relevant protein/gene annotations, explicitly separated from mixture outcomes. |
| `data/database/focus_assay_audit.csv` | Six assay-level ChEMBL checks, including species and assay interpretation. |
| `experiment/analysis/cross_database_link_map.csv` | Qualified joins from class CAS and PubChem identities to ChEMBL assay and UniProt context. |
| `experiment/analysis/effect_to_decision.csv` | Direct mixture outcomes, separate health context, missing causal links, and what each result permits in a decision. |
| `experiment/analysis/mixture_health_priority.csv` | Selection reason, binary result, concrete clinical endpoint, and decision for both axes. |
| `data/literature/mixture_health_database_audit.md` | Human product surveillance, fipronil clinical cases, denominators, limits, and retrieval provenance. |
| `experiment/analysis/decision_framework.md` | Outcome-first interpretation and conditional decisions for each selected axis. |
| `experiment/analysis/exposure_comparison.csv` | Product concentration, laboratory dose, ratio basis, and transfer limits side by side. |
| `experiment/analysis/decision_criteria.md` | Evidence needed for follow-up testing, conditional efficacy selection, or human-health restriction. |
| `experiment/analysis/mechanism_validation_plan.md` | Unverified causal links and the comparisons that could test them. |
| `experiment/figures/` | Four reproducible report figures and their captions, sources, and interpretation limits. |
| `experiment/analysis/report_database_table.csv`, `report_exposure_table.csv` | Compact four-column inputs for editable report tables. |
| `experiment/scripts/check_report_visuals.py` | Checks embedded figures, table width, and overly long paragraphs in a DOCX. |
| `data/literature/` | Hirano full-text audit and BMD table, Norris original PDF, and the pyrethrins+PBO audit. |
| `experiment/input/pyrethrins_pbo_primary_endpoints.csv` | Four transcribed Norris PBO endpoint rows. |
| `experiment/scripts/check_pyrethrins_pbo_factors.py` | Arithmetic check for Norris's printed co-toxicity-factor discrepancy. |
| `skill/SKILL.md` | Report-writing instructions for Solar Pro4; assignment criteria and the brief are in the same folder. |

The final report belongs in `report/` and must be written by Solar Pro4 after reading `skill/`, `data/`, and `experiment/`. The directory is currently a placeholder for that final deliverable; the earlier 19-page draft was removed. The skill targets 2,500-3,200 body words and 10-12 pages, with the course maximum of 20 pages. The obsolete DOCX generator was removed because it embedded superseded health claims.
