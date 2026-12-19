# Data inventory and provenance

The CSV/JSON files include both current evidence audits and legacy inputs for the previous report pipeline. `report/generate_report.py` still consumes the legacy tables; a new report must start from `claim_ledger.csv`, `selected_pair_evidence_map.md`, and the source-specific audits below.

## Primary source & normalized English CSVs

| Path | Kind | Description |
|---|---|---|
| `claim_ledger.csv` | Current claim audit | 20 claim-level rows for selected pairs, with functional groups, exact result, source, allowed inference, missing causal link, and a housefly ratio-dependent comparator. |
| `selected_pair_evidence_map.md` | Current synthesis audit | Explicit selection-to-decision chain, with direct versus contextual evidence and decision limits. |
| `source/class_pesticide_ingredients.xlsx` | Supplied original | Classroom spreadsheet (111 cases; 19 raw ingredient strings; 22 surfactants). |
| `source/data_provenance_and_caveats.md` | Provenance note | Original extraction limits and caveats. |
| `database/class_inventory_normalized.csv` | Derived offline CSV | 111 cases with normalized ingredient names (`PBO`, `Metofluthrin`, `Zeta-cypermethrin`, `alpha-Cypermethrin`, `Peppermint oil`) and 9 normalized pair keys. |
| `database/expanded_chemical_crosswalk.csv` | Verified DB snapshot | 25 chemicals (14 class pesticides, PBO synergist, 3 external pesticides, 4 antipsychotics, 3 narcotics/stimulants) with PubChem CID, InChIKey, ChEMBL ID, and stereo caveats. |
| `database/chembl_cross_class_bioactivity.csv` | Legacy broad extract with audit flags | 47 ChEMBL target rows used by the previous report. New `activity_id` and `assay_review_status` columns identify four focus records; the remaining rows are marked `not_reviewed_at_assay_level`. **Do not treat all rows as verified human assays or mechanism-specific inhibition.** The fipronil 2.3 nM row is a housefly membrane assay despite human target mapping; the PBO 501.2 nM row is a screening potency with assay-level ambiguity. See `focus_assay_audit.csv`. |
| `database/focus_assay_audit.csv` | Current assay audit | Activity-level checks for fipronil GABA-A and PBO CYP3A4, including assay description, species/system, activity comment, source type, and report-use flag. |
| `database/chembl_human_activities_reviewed.csv` | Derived offline CSV | All 95 audited human-target ChEMBL records (`Permethrin`, `Deltamethrin`, `d-Phenothrin`) with standardized English review statuses. |
| `database/expanded_target_pathway_panel.csv` | Verified DB snapshot | 20 human UniProtKB/Reactome proteins (12 neural/psychiatric + 8 PK/detoxification enzymes) + rat `Cacna1b` (`Q02294`). |
| `database/hedges_2019_hepatic_clearance.csv` | Curated literature | Adult human liver CES vs CYP scaled clearance shares (`PMID 29779438`: DLM 98/2, CPM 90/10, TPM 99/1). |
| `database/individual_susceptibility_factors.csv` | Curated synthesis | PGx (CYP2D6/2C19/2B6/3A4/CES1/PON1), life stage, sex, neural variants, and NHANES co-exposure drivers. |
| `database/nhanes_2007_2008_pyrethroids.csv` | Derived offline CSV | CDC NHANES 2007–08 (`UPHOPM_E.xpt`, n=2,571 paired urinary metabolite codes; unweighted sample counts). |
| `database/human_exposure_studies.csv` | Derived offline CSV | 6 audited human biomonitoring/PBPK/iPSC exposure studies (`Thepaut 2024`, `Saavedra 2021`, `Quindroit 2021`, `Corcellas 2012`, `HBM4EU 2022`, `Maass 2023`). |
| `database/neural_target_crosswalk.json` | API retrieval log | Raw targeted PubChem/UniProt/Reactome retrieval record (6 compounds, 6 proteins). |
| `database/raw/*.json` | Raw API snapshots | Unmodified PubChem, ChEMBL, and UniProt JSON responses with `retrieval_manifest*.json`. |
| `literature/hirano_2023_fulltext_audit.md` | Primary-text audit | Hirano's Neuro-2a design, CI interpretation, Table 2 BMD10 results, and limits of the mechanistic claim. |
| `literature/hirano_2023_bmd10.csv` | Transcribed primary table | Five BMD10/BMDL10/BMDU10 rows from Hirano 2023 Table 2, with model and endpoint. |

## Archived legacy workbooks & literature

| Path | Kind | Note |
|---|---|---|
| `database/ingredient_identity_pubchem.xlsx` | Archived review | Superseded by `expanded_chemical_crosswalk.csv`; preserves Zeta CAS 52315-07-8 conflict audit. |
| `database/human_bioactivity_exposure_review.xlsx` | Archived review | Source for `chembl_human_activities_reviewed.csv`, `nhanes_2007_2008_pyrethroids.csv`, and `human_exposure_studies.csv`. |
| `database/chembl_ingredient_bioactivity.xlsx` | Archived review | Historical partial extract (1/10 retrieved, 9 API errors); superseded by `chembl_cross_class_bioactivity.csv`. |
| `literature/norris_bloomquist_2021_original.pdf` | Open-access PDF | Norris & Bloomquist 2021, *Insects* 12(2):154, CC BY 4.0. |
| `literature/*.md`, `nine_pair_mixture_evidence.xlsx` | Curated reviews | Detailed primary-source audit notes and endpoint judgments. |

Hirano 2023 has an author-posted full text, audited above; the old `abstract only` and `subscription full text` labels are stale. Some other cited papers are not committed to this repository. The previous PDF, figures, and network edges have **not** been regenerated after the focus-assay audit and must not be used as corrected evidence.
