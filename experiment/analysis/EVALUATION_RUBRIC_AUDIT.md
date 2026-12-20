# Evaluation rubric audit, 2026-12-20

**Historical readiness audit.** Current Solar inputs start at `../report_input/manifest.json`; figure choices are indexed there. This page records the earlier report problem and should not be treated as a second writing prompt.

This checks the repository against the grading image transcribed in `../../skill/ASSIGNMENT_CRITERIA.md`. It is a readiness check, not a claim of a score. The committed DOCX is an older Solar Pro4 output; its content does not yet reflect the current data and analyses.

| Rubric area | Evidence already in the repository | Remaining report task |
|---|---|---|
| Database diversity | PubChem chemical identities, ChEMBL assay records, UniProt targets, Reactome pathways, QuickGO processes; curated extracts in `data/database/` | Say what each source contributed to the question, with selected examples and provenance. Do not count database names as findings. |
| Cross-database connections | `cross_database_link_map.csv`, `target_to_health_bridge.csv`, `claim_ledger.csv`, 13-pathway matrix and 16 shared GO terms | Show the CAS → identity → assay/target → function → measured outcome chain. Separate exact joins from inferred biology. |
| Analysis and visualization | Pair screen (29 two-ingredient cases, 9 normalized pairs), eight product ratios, four Norris calculations, Hirano BMD10/CI distinction, Khan CIs, EPA reconciliation, eight optional figures | Choose a small set of displays that makes the comparisons understandable. Label model, units, comparator and source. The eight PNGs are options, not a quota. |
| Skill use and reproducibility | `skill/SKILL.md`, source audits, scripts, integrity checker and final findings index | Solar Pro4 must write the new DOCX, inspect its own rendered PDF and use current committed data. The existing DOCX fails the cover author check. |
| Additional evidence | 14 targeted outcome records, verified DOI/PMID metadata, Norris and EPA source PDFs, psychiatric search audit and recent neural studies | Integrate the relevant new findings into the scientific argument. Distinguish direct mixture results, component-only experiments and human product observations. |

## Current report blockers

`python experiment/scripts/check_report_content.py report/selected_mixture_decision_report.docx` fails because the cover does not say `Author: Solar Pro4`. Reading the committed DOCX also shows the older EPA pooled comparison `479/4532` versus `760/7175`, although `epa_reconciliation.md` documents an internal source-denominator conflict that invalidates those as verified pooled rates. The DOCX also predates the NEW01–NEW14 evidence integration, the pair-network analysis, and the current neural-possibility synthesis. Its four figures and six tables demonstrate that visualization exists, but they do not by themselves make the current analysis visible.

An untracked local PDF was supplied to the visual checker and has **19 pages**, within the 20-page limit. That check cannot establish whether the PDF came from the committed DOCX. The PDF is not part of the tracked repository. The final DOCX and any submitted PDF must be generated and inspected together by Solar Pro4.

The data integrity checker passes on the current curated files. The remaining blocker is the **report revision and final render**, not a need to download full databases or add more decorative figures.

## Newly supplied DOCX outside the repository

The later file at `C:/Users/DS/datamining/report/selected_mixture_decision_report.docx` is distinct from the committed `report/` DOCX. Direct inspection found **zero embedded figures, ten tables, and 184 paragraphs**. It omits the prepared plots despite the visualization criterion; the 9-column Norris table is especially difficult to read on A4. The next Solar Pro4 revision should follow [the figure replacement plan](REPORT_VISUAL_REVISION_PLAN.md). The report visual checker now flags fewer than four embedded analysis figures. This criterion responds to the supplied grading image and the researcher's request for the prepared visual assets to be used.
