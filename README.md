# Insecticide mixture project / 살충제 혼합물 연구

The repository name is historical. The study asks whether selected **insecticide combinations** change an observed response relative to individual ingredients, how that interaction might arise, and what health-relevant testing or selection decision follows.

The researcher selected two lines: **deltamethrin or permethrin + fipronil** (literature-derived neural-cell combinations) and **pyrethrins + piperonyl butoxide (PBO)** (co-listed in eight supplied class cases). The first line is not an exact product in the supplied workbook. The central evidence is the direct binary outcome, followed by a clearly labelled mechanism and a bounded health interpretation.

| Required folder | Purpose |
|---|---|
| `data/` | Supplied workbook, selected database extracts, original papers/source extracts, claim ledger. |
| `experiment/` | Pair screen, endpoint calculations, source comparisons, analyses, scripts and optional figures based on `data/`. |
| `skill/` | Instructions Solar Pro4 must read to write the report; start with [SKILL.md](skill/SKILL.md) and [REPORT_BRIEF.md](skill/REPORT_BRIEF.md). |
| `report/` | Final DOCX/PDF written by Solar Pro4, at most 20 rendered pages. |

The [course criteria](skill/ASSIGNMENT_CRITERIA.md) require Solar Pro4 to read the skill and the data/experiment materials when writing the final report. **Solar Pro4 alone authors or revises the report. The cover credits “Author: Solar Pro4,”** the model that actually writes it. Earlier generated reports are outputs to replace, not sources.

Key source paths: `data/source/class_pesticide_ingredients.xlsx` and `experiment/analysis/selection_and_database_linking.md` document pair selection; `data/literature/hirano_2023_fulltext_audit.md` and `data/literature/norris_bloomquist_2021_original.pdf` support the direct mixture findings; `experiment/input/pyrethrins_pbo_primary_endpoints.csv` and `experiment/analysis/pbo_co_toxicity_recalculation.csv` support B endpoint comparison. The new `data/database/selected_outcome_evidence.csv` and `experiment/analysis/outcome_evidence_refresh.md` add functional neural, exact-pair additive, and real-use human product evidence with explicit transfer limits. The other `data/database/` and `experiment/analysis/` audits are supporting context, not a required inventory for the report. `experiment/figures/` contains optional source-bound visual assets; select only those that clarify the argument.

Report checks: `python experiment/scripts/check_report_content.py report/selected_mixture_decision_report.docx` and `python experiment/scripts/check_report_visuals.py report/selected_mixture_decision_report.docx --rendered-pdf report/selected_mixture_decision_report.pdf`. These checks do not replace source verification or manual review of the rendered pages.
