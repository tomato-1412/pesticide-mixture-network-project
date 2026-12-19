# Insecticide mixture evidence / 살충제 혼합물 근거

**Research scope: insecticides (살충제), not pesticides in general (농약 전반).** The GitHub repository name is historical. The researcher has already selected two axes:

1. **Deltamethrin or permethrin + fipronil:** a literature-derived pair. Hirano 2023 found CI < 1 at most tested effect levels for 24-hour mouse Neuro-2a cell viability. Fipronil does not occur in the supplied class-product sheet. [Primary-text audit](data/literature/hirano_2023_fulltext_audit.md).
2. **Pyrethrins + piperonyl butoxide (PBO):** both ingredients occur in eight supplied class cases. Norris 2021 found a 5.1-fold 24-hour mosquito mortality LD50 comparison and reduced 1-hour knockdown under its tested conditions. A separate rat synaptosome study found greater ATPase inhibition with the pair. [Pair audit](data/literature/pyrethrins_pbo_evidence_audit.md).

The report question is **what each mixture actually changed, how that effect might arise, whether it supports a health conclusion, and what decision follows**. Ingredient identity and functional groups support that argument; they are not its conclusion. Start with [the effect-to-decision data](data/effect_to_decision.csv), [the decision framework](data/decision_framework.md), and [REPORT_BRIEF.md](REPORT_BRIEF.md). Use [the claim ledger](data/claim_ledger.csv) and [the evidence map](data/selected_pair_evidence_map.md) to check each causal link and its source.

The [course submission criteria](ASSIGNMENT_CRITERIA.md) require a final **English report of at most 20 pages**, authored by Solar Pro4 using this repository's skill, data, and experiment files. The database join method is recorded in [the cross-database link map](data/database/cross_database_link_map.csv).

## Retained materials

| Path | Purpose |
|---|---|
| `data/source/class_pesticide_ingredients.xlsx` | Supplied original 111-case ingredient sheet; retained under its original filename. |
| `data/source/selected_class_cases.csv` | The 27 rows containing the selected axis-A ingredients or the exact pyrethrins+PBO pair; 8 are exact pyrethrins+PBO cases. |
| `data/database/selected_chemical_crosswalk.csv` | Identity records for the five selected components. |
| `data/database/selected_target_context.csv` | Seven relevant protein/gene annotations, explicitly separated from mixture outcomes. |
| `data/database/focus_assay_audit.csv` | Six assay-level ChEMBL checks, including species and assay interpretation. |
| `data/database/cross_database_link_map.csv` | Qualified joins from class CAS and PubChem identities to ChEMBL assay and UniProt context. |
| `data/effect_to_decision.csv` | Direct mixture outcomes, separate health context, missing causal links, and what each result permits in a decision. |
| `data/decision_framework.md` | Outcome-first interpretation and conditional decisions for each selected axis. |
| `data/exposure_comparison.csv` | Product concentration, laboratory dose, ratio basis, and transfer limits side by side. |
| `data/decision_criteria.md` | Evidence needed for follow-up testing, conditional efficacy selection, or human-health restriction. |
| `data/mechanism_validation_plan.md` | Unverified causal links and the comparisons that could test them. |
| `figures/` | Two reproducible report figures and mandatory captions, sources, and graphic cautions. |
| `data/literature/` | Hirano full-text audit and BMD table, Norris original PDF, and the pyrethrins+PBO audit. |
| `experiment/input/pyrethrins_pbo_primary_endpoints.csv` | Four transcribed Norris PBO endpoint rows. |
| `experiment/scripts/check_pyrethrins_pbo_factors.py` | Arithmetic check for Norris's printed co-toxicity-factor discrepancy. |
| `skill/pesticide-mixture-report/SKILL.md` | The report-writing skill; its directory name is historical, while its instructions specify the insecticide scope. |

The previous report, figures, network aggregates, broad drug/psychiatric extracts, and their generators were removed after the focus-assay audit. No final report is currently committed. A requested report must be a new editable file under `report/`, not a revival of the old PDF.
