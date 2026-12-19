# Pesticide Mixture Network Project

> **Current research direction:** The researcher selected deltamethrin or permethrin + fipronil and pyrethrins + PBO. Read [REPORT_BRIEF.md](REPORT_BRIEF.md) and [skill/pesticide-mixture-report/SKILL.md](skill/pesticide-mixture-report/SKILL.md) before new work. The PDF and `run_all.py` below reproduce the previous report structure. An existing PDF does not block a requested new report: create the new document and replace or clearly supersede the old artifact.

Integrated multi-database analysis of pesticide mixture neurotoxicity, CYP450/CES metabolic bottlenecks, psychiatric drug overlap, and inter-individual susceptibility. The committed figures and old PDF reproduce offline; the next requested report follows the selected-mixture decision brief.

**Previous report artifact:** [report/pesticide_mixture_network_report.pdf](report/pesticide_mixture_network_report.pdf) — dynamically built by [report/generate_report.py](report/generate_report.py). Its framing must be revised for the current decision question before reuse.

## Researcher-selected two-axis scope

1. **Axis A — Neuro-2a viability synergy (`Deltamethrin` / `Permethrin` + `Fipronil`):** Hirano et al. (2023) report `CI < 1` at most tested effect levels after 24-h 1:1 nominal molar exposure. The [full-text audit](data/literature/hirano_2023_fulltext_audit.md) records the design and BMD10 values. Shared mitochondrial/proteasome/autophagy events were measured for single chemicals and are a mechanistic hypothesis for the binary response.
2. **Axis B — Exact class ingredient pair with endpoint divergence (`Pyrethrins` + `PBO`, C-082–C-090):** Norris & Bloomquist 2021 report a 5.1-fold 24-h mosquito mortality LD50 comparison and reduced 1-h knockdown; Kakko 2000 reports greater rat synaptosome ATPase inhibition with the pair. CYP inhibition is a proposed mechanism, not a demonstrated cause of either result. The [assay audit](data/database/focus_assay_audit.csv) qualifies the human CYP3A4 records, and the [evidence map](data/selected_pair_evidence_map.md) keeps the 1:4 class-product and approximately 1:1250 mosquito-assay ratios separate.
3. **Comparative neuro-psychiatric & drug-interaction context:** Same-class pyrethroid pairs (`Deltamethrin + Permethrin`, `Deltamethrin + Lambda-cyhalothrin`; Symington 2011, Cao 2011, Ben Slimene 2026), `Fenvalerate + Haloperidol` (Mandhane & Chopde 1997), and cross-class ChEMBL/UniProt/Reactome overlap across 4 antipsychotics (`Haloperidol`, `Chlorpromazine`, `Risperidone`, `Clozapine`) and 3 narcotics/stimulants (`Cocaine`, `Methamphetamine`, `Morphine`).

## Repository map

| Directory | Role |
|---|---|
| `data/source/` | Original classroom spreadsheet (`class_pesticide_ingredients.xlsx`, 111 cases) and provenance notes. |
| `data/database/` | Normalized English CSV crosswalks (`expanded_chemical_crosswalk.csv`, `chembl_cross_class_bioactivity.csv`, `chembl_human_activities_reviewed.csv`, `expanded_target_pathway_panel.csv`, `individual_susceptibility_factors.csv`, `hedges_2019_hepatic_clearance.csv`, `nhanes_2007_2008_pyrethroids.csv`, `human_exposure_studies.csv`, `class_inventory_normalized.csv`), raw API JSON snapshots, and archived reviewed workbooks. |
| `data/claim_ledger.csv` | Current claim audit with functional groups, structure sources, direct mixture results, allowed inferences, and missing causal links. Update against primary sources when writing the new report. |
| `data/literature/` | Curated literature audits and open-access PDF (`norris_bloomquist_2021_original.pdf`). |
| `experiment/input/` | Study-level mixture records (`neural_candidate_evidence.csv`, 10 rows), `symington_pair_endpoints.csv`, `pyrethrins_pbo_primary_endpoints.csv`, and historical `candidate_pair_screening.csv`. |
| `experiment/scripts/` | Complete offline pipeline (`run_all.py`) generating crosswalks, network edges, summary metrics, and 6 matplotlib figures, plus optional API refresh scripts. |
| `experiment/output/` | Generated CSV/JSON/MD outputs and 6 publication-quality matplotlib figures (Figs. 1–6). |
| `skill/` | Solar Pro4 / OpenCode report-writing skill at `skill/pesticide-mixture-report/SKILL.md`. |
| `report/` | Legacy ReportLab generator (`generate_report.py`) and previous PDF (`pesticide_mixture_network_report.pdf`), both replaceable when the new report is requested. |

## Reproduce the previous artifacts offline

```bash
python -m pip install -r requirements.txt
python experiment/scripts/run_all.py
```

`run_all.py` runs export → identity verification → candidate review → Symington & PBO figures → arithmetic audit → NetworkX graph & Figs. 3–6 → final PDF generation with automatic `multiBuild()` TOC page numbers.

## Key evidence boundaries

- No verified study in this repository directly measures a human-participant binary pesticide mixture causing a psychiatric disorder.
- Chemical identity joins (InChIKey), single-chemical ChEMBL assays, database annotations, and genetic disease variants are explicitly distinguished from direct binary-mixture experiments.
- Non-significant departure from an expected additive sum (Symington 2011) is **not** proof of additivity or safety.
- Abstract-only mixture results (`Hirano 2023`, `Mandhane & Chopde 1997`, `Kakko 2000`) keep unverified full-text statistics blank.

See [assignment_criteria_status.md](assignment_criteria_status.md) and [data/README.md](data/README.md) for detailed inventory and evaluation alignment.
