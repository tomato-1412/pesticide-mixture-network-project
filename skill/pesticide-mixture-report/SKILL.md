---
name: pesticide-mixture-report
description: Generate or revise this project's reproducible English PDF report (`report/pesticide_mixture_network_report.pdf`) from the verified offline CSV/JSON datasets, network analysis outputs, and matplotlib figures. Designed for Solar Pro4 and OpenCode without requiring extra prompts.
compatibility: opencode
---

# Pesticide Mixture Network Report Skill

Use this skill to reproduce or revise `report/pesticide_mixture_network_report.pdf` (English, target 12–15 pages, strictly <= 20 pages). Always run the offline pipeline before generating the report, and inspect the rendered PDF visually before declaring it final.

## 1. Execution workflow (exact order)

From the repository root, run:

```bash
python experiment/scripts/run_all.py
```

`run_all.py` executes in sequence:
1. `experiment/scripts/export_legacy_workbooks.py` — exports English CSVs from `data/source/class_pesticide_ingredients.xlsx` and `data/database/human_bioactivity_exposure_review.xlsx`.
2. `experiment/scripts/verify_chemical_identifiers.py` — validates all 25 normalized chemicals and 9 class product pairs.
3. `experiment/scripts/build_neural_candidate_review.py` — builds `experiment/output/neural_candidate_evidence_summary.md` (10 study-level rows).
4. `experiment/scripts/build_mixture_evidence.py` — renders Fig. 4 (`mixture_response_comparison.png`) and Fig. 5 (`pyrethrins_pbo_divergence.png`).
5. `experiment/scripts/check_pyrethrins_pbo_factors.py` — verifies co-toxicity factor math and flags the printed `-115` discrepancy.
6. `experiment/scripts/build_network_analysis.py` — builds `network_edges.csv`, `network_summary.json`, and renders Fig. 1 (`mixture_mechanism_network.png`), Fig. 2 (`chembl_human_bioactivity_profile.png`), Fig. 3 (`candidate_evidence_matrix.png`), and Fig. 6 (`individual_susceptibility_exposure.png`).
7. `report/generate_report.py` — dynamically builds `report/pesticide_mixture_network_report.pdf` using ReportLab `multiBuild()` and auto-generated TOC page numbers.

If modifying prose or structure, edit `report/generate_report.py` (never patch the PDF manually), re-run it, and verify the output PDF.

## 2. Canonical input files (read these first)

- `README.md`, `data/README.md`, `assignment_criteria_status.md`
- `data/database/expanded_chemical_crosswalk.csv` (25 chemicals: 14 class pesticides, PBO synergist, 3 external pesticides, 4 antipsychotics, 3 narcotics/stimulants)
- `data/database/chembl_cross_class_bioactivity.csv` (ChEMBL human target & CYP pChEMBL values)
- `data/database/chembl_human_activities_reviewed.csv` (95 audited human-target records for Permethrin, Deltamethrin, d-Phenothrin)
- `data/database/expanded_target_pathway_panel.csv` (20 human UniProt/Reactome proteins + rat Cacna1b Q02294)
- `data/database/hedges_2019_hepatic_clearance.csv` (adult liver CES vs CYP % clearance, PMID 29779438)
- `data/database/individual_susceptibility_factors.csv` (PGx, age, sex, neural variant, exposure drivers)
- `data/database/nhanes_2007_2008_pyrethroids.csv` and `human_exposure_studies.csv`
- `experiment/input/neural_candidate_evidence.csv` (10 study-level binary mixture rows)
- `experiment/input/symington_pair_endpoints.csv` and `pyrethrins_pbo_primary_endpoints.csv`
- `experiment/output/network_edges.csv` and `network_summary.json`

## 3. Fixed final scope and two-axis narrative

Do **not** leave the final selection undecided. Center the report on the project's finalized two-axis framework plus comparative psychiatric/drug context:

1. **Axis A — Dual-Target Neurotoxicity Synergy (`Deltamethrin/Permethrin + Fipronil`)**:
   - Why synergy is plausible: pyrethroids prolong NaV opening while fipronil potently blocks GABA-A (ChEMBL human IC50 2.3–33 nM) and both converge on mitochondrial membrane potential, proteasome inhibition, and autophagy key events.
   - Evidence tag: Hirano et al. 2023 (DOI `10.1016/j.tox.2023.153687`) reports `CI < 1` in mouse Neuro-2a cells. Keep exact CI values, doses, and `n` explicitly marked **not verified (subscription full text)**.
2. **Axis B — Exact Class-Product Metabolic Inhibition (`Pyrethrins + PBO`, cases C-082–C-090)**:
   - Why synergy occurs and reverses by endpoint: PBO inhibits CYP3A4 (ChEMBL potency 501.2 nM, IC50 3,000 nM), raising 24-h *Aedes aegypti* mortality LD50 synergism (5.1-fold; co-toxicity factor `+71.2`), yet antagonizes 1-h knockdown (`-81.2` at 2 ug; printed `-115` vs recalculated `-68.3` at 10 ug). In rat synaptosomes (Kakko 2000, abstract), 1:4 pyrethrin+PBO potentiates total ATPase inhibition.
3. **Comparative Neuro-Behavioral & Psychotropic Context**:
   - `Deltamethrin + Permethrin`: endpoint/system divergence across Symington 2011 (additive, no sig. departure), Cao 2011 (Na+ functional antagonism; `p=0.459` is an 11-pyrethroid mix), and Ben Slimene 2026 (sex-dependent developmental offspring outcomes; no chemical A×B test).
   - `Fenvalerate + Haloperidol` (Mandhane & Chopde 1997, abstract) and cross-class overlap with 4 antipsychotics (`Haloperidol`, `Chlorpromazine`, `Risperidone`, `Clozapine`) and 3 narcotics/stimulants (`Cocaine`, `Methamphetamine`, `Morphine`) across `NaV_brain`, `ADRA2A`, `DRD2`, `SLC6A3`, `CYP3A4`, `CYP2D6`, `CYP2C19`, and `CES1/CES2`.

## 4. Required report sections (compact 12–15 pages)

1. Cover page (title, subtitle, scope, date, honest repository author label)
2. Auto-generated Table of Contents (`multiBuild` verified)
3. Executive Summary & Final Mixture Scope (concise thesis + KPI strip)
4. Data Sources, Chemical Inventory & Cross-DB Identity Verification (all 25 chemicals + stereochemistry caveats)
5. Multi-Layer Network Linkage Methodology & Topology (Fig. 1 + node/edge/hub tables)
6. Cross-Class Human Target & Drug-Metabolism Bioactivity (Fig. 2 + key shared PD/PK hubs)
7. Direct Binary-Mixture Evidence & Quantitative Comparison (Figs. 3, 4, 5 + single unified endpoint table)
8. Mechanistic Convergence: Why Synergy & Endpoint Reversal Occur
9. Psychiatric Disease Context & Individual Adverse-Effect Variability (Fig. 6 + susceptibility matrix)
10. Limitations, Evidence Boundaries & Reproducibility (exact commands + next experiments)
11. References (verified DOIs, PMIDs, URLs)

## 5. Five non-negotiable scientific boundaries

1. **Identity ≠ activity ≠ mixture interaction**: InChIKey matches confirm chemical identity only. Single-compound ChEMBL records and DB pathway annotations do not prove binary-mixture mediation.
2. **Nonsignificance ≠ equivalence**: For Symington 2011 non-asterisked rows, write *"author-classified additive; no significant departure detected"*.
3. **Keep source levels & models distinct**: Clearly label `abstract only` entries (Hirano 2023, Mandhane & Chopde 1997, Kakko 2000), species (insect vs rodent vs human-derived cells vs human cohort), and exact class-product pairs vs literature pairings.
4. **Preserve stereochemical caveats**: Do not substitute generic cypermethrin for `alpha-Cypermethrin` or `Zeta-cypermethrin` (CAS 52315-07-8 mismatch); note `Pyrethrins` is an extract without a single exact ChEMBL structure join.
5. **Genetic/animal context ≠ human psychiatric causation**: Frame `SCN1A/SCN8A/GABRA1/SLC6A3/DRD2` variants, catalepsy, forced-swim, and NHANES co-detection strictly as biological context, mechanistic susceptibility, or exposure heterogeneity.

## 6. Layout & PDF QA checklist

Before finalizing `report/pesticide_mixture_network_report.pdf`:
- Every table width fits inside printable width (`178 mm` on A4 with 16 mm margins; target `<= 176 mm`).
- No duplicated data tables, no raw Markdown backticks in rendered text, no `TA_JUSTIFY` word-per-line wrapping defects.
- Use `multiBuild()` TOC; confirm rendered page numbers match actual section headings.
- Use `KeepTogether` so short tables/figures stay attached to their captions; repeat headers if a table splits.
- Inspect rendered PNGs of cover, TOC, dense tables, all 6 figures, and references to verify legibility and zero missing glyphs.
