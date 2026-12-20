# Solar Pro4: final report handoff

This is the working brief for the **final English report**. Solar Pro4 must author and revise the report itself. The files under `data/` and `experiment/` are evidence and displays, not prose to paste into the report. The existing file outside this repository at `C:/Users/DS/datamining/report/selected_mixture_decision_report.docx` is a failed draft, not a source or a deliverable.

## Deliverables and first action

1. Read `skill/SKILL.md`, `skill/ASSIGNMENT_CRITERIA.md`, `skill/REPORT_FORMAT.md`, and `experiment/report_input/manifest.json` with its indexed files.
2. Open the original records behind pivotal findings, especially `data/literature/khan_2013_ratio_ci.csv`, `experiment/input/pyrethrins_pbo_primary_endpoints.csv`, `experiment/analysis/pbo_co_toxicity_recalculation.csv`, and `experiment/analysis/epa_reconciliation.md`.
3. Write `report/selected_mixture_decision_report.docx` **inside this repository**. Export `report/selected_mixture_decision_report.pdf` from the final DOCX. Both files are required; the PDF must have at most 20 pages including cover and references.
4. Inspect every rendered page and run the two report checks described below. Revise the DOCX, export again, and repeat until it passes.

Do not ask whether to start writing: the researcher has authorized the report. Do not copy the failed draft or a generated report script. The cover is a separate first page with an English title, `Author: Solar Pro4`, and the actual date. All visible text, tables and captions are in English.

## Five grading areas: evidence the report must show

The supplied course image assigns **20 points each** to the following areas. They are grading priorities, not five required chapters.

| Grading area | Show this in the report | Evidence to use |
|---|---|---|
| Database diversity | Explain the distinct contribution of each database with selected records. PubChem resolves chemical identity; ChEMBL gives qualified assay activity; UniProt identifies protein context; Reactome and QuickGO give pathway/process annotations. | `data/database/selected_chemical_crosswalk.csv`, `data/database/focus_assay_audit.csv`, `data/database/selected_target_context.csv`, `data/database/reactome_selected_gene_pathways.csv`, `data/database/quickgo_selected_biological_processes.csv` |
| Cross-database connections | Trace at least one concrete identifier chain from ingredient to assay, target and process, then state where the argument becomes a biological inference. Relate this chain to measured mixture outcomes without claiming that annotations measure a mixture mechanism. | `experiment/analysis/cross_database_link_map.csv`, `experiment/analysis/target_to_health_bridge.csv`, `data/claim_ledger.csv` |
| Analysis and visualization | Compare the two research lines using actual measured outcomes, units, model, comparator and source. Embed readable analysis PNGs as images beside the results and explain each. The starting set is FIG_B, FIG_E, FIG_F and FIG_G; four distinct useful figures are the project acceptance target. A figure inventory or URL alone does not count. | `experiment/report_input/figure_index.csv`, `skill/FIGURE_GALLERY.md`, `experiment/figures/` |
| Skill use and reproducibility | The report must agree with the committed inputs, show how the selected records were linked and calculated, and have a final DOCX/PDF pair checked after the last revision. Do not put workflow instructions in reader-facing prose. | `experiment/report_input/manifest.json`, `experiment/report_input/findings.csv`, checks below |
| Additional collection and interpretation | Integrate relevant literature and public human observations beyond the class workbook. Separate direct mixture experiments, component-only neural studies, product-group observations and hypotheses. Discuss the possible neural-health effect with its evidence limit. | `data/literature/verified_references.csv`, `data/literature/institutional_references.csv`, `data/database/selected_outcome_evidence.csv`, `experiment/analysis/psychiatric_evidence_audit.md` |

## Scientific claims to protect

- The two lines are **deltamethrin or permethrin + fipronil** and **pyrethrins + piperonyl butoxide (PBO)**. Workbook co-listing is not measured exposure. The first line is not an exact workbook product pair.
- In Khan's ordered fipronil:deltamethrin ratios, CI **3.88 and 1.11 are antagonistic**; **0.39 and 0.38 are synergistic**. Ratios 1:6.79 and 1:4.84 are deltamethrin-heavy. Do not equate CI with Hirano's BMD10.
- Norris's fixed-dose mosquito screen differs by dose and time: at 2 micrograms PBO, 1-hour knockdown is lower than the simple sum while 24-hour mortality is higher. The separate LD50 experiment decreases from **1.53 to 0.30 ng pyrethrins/mg insect** with PBO. State the endpoint and experimental design beside each number.
- Kakko's rat synaptosome ATPase observation is paired mammalian neural-tissue evidence; it is not a formal additivity or human disease test. The source uses both 40% and 50% for the pyrethrin-alone high-dose comparison.
- The EPA product-group denominators conflict. Do not present a pooled PBO versus no-PBO rate as verified. Component-only neural studies and psychiatric associations cannot establish a selected-pair human diagnosis, susceptibility, or induced mutation.

## Known failures in the outside draft

The outside DOCX has a Korean cover line despite the English requirement, no embedded analysis images, a list of figure descriptions in place of figures, and incorrect Khan interaction categories. Earlier drafts also used wide tables that are hard to read on A4. Rebuild the report from current repository evidence; do not patch these symptoms by adding a figure list or relabelling one table alone.

## Final checks

Run from the repository root after exporting the final PDF:

```powershell
python experiment/scripts/check_report_input.py
python experiment/scripts/check_report_content.py report/selected_mixture_decision_report.docx
python experiment/scripts/check_report_visuals.py report/selected_mixture_decision_report.docx --rendered-pdf report/selected_mixture_decision_report.pdf
```

These checks catch structural omissions. Manually inspect the PDF page by page for legible figures, captions, tables and references, and compare pivotal claims to their source rows. Report the PDF page count and embedded figure count when finished.
