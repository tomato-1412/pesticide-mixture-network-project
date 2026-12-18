# Data inventory and provenance

| Path | Kind | What it contains |
|---|---|---|
| `source/class_pesticide_ingredients.xlsx` | Supplied original | Classroom product-case and ingredient rows. |
| `source/data_provenance_and_caveats.md` | Provenance note | Sources and limits of later extracts. |
| `database/ingredient_identity_pubchem.xlsx` | Curated database review | CAS, PubChem CID and identity checks. |
| `database/human_bioactivity_exposure_review.xlsx` | Curated database review | Human-target bioactivity and exposure screening. |
| `database/chembl_ingredient_bioactivity.xlsx` | Curated database review | ChEMBL ingredient activity records. |
| `database/raw/*.json` | Raw API snapshots | Unmodified PubChem, ChEMBL, and UniProt JSON responses for focus records. |
| `database/raw/retrieval_manifest.json` | Retrieval log | Exact URL, UTC retrieval time, and result for each snapshot. |
| `database/raw/retrieval_manifest_pyrethrins_pbo.json` | Retrieval log | Exact URLs and UTC times for the Pyrethrins/PBO candidate identity records. |
| `literature/nine_pair_mixture_evidence.xlsx` | Curated literature review | Nine candidate pairs and their evidence status. |
| `literature/pyrethrins_pbo_evidence_audit.md` | Primary-study audit | New candidate: A-only/B-only/mixture outcomes, statistics, source links, and an original-paper arithmetic inconsistency. |
| `literature/norris_bloomquist_2021_original.pdf` | Open-access primary paper | Norris and Bloomquist 2021, *Insects* 12:154, DOI 10.3390/insects12020154; CC BY 4.0. |

The reviewed workbooks combine findings from multiple searches and manual judgments. They are not raw API exports. The nine source-record snapshots were fetched for three focus chemicals, two permethrin ChEMBL activities, and rat Cacna1b (UniProt Q02294) after the workbooks had been prepared. They support a subset of the identifiers and assays in the report. They do not reconstruct every workbook row.

The two analysis CSV files are in `experiment/input/`. They are transcribed and selected inputs for the analysis, so they are kept with the experiment. The original Symington, Cao, and Ben Slimene article PDFs are not committed; use the DOIs in the report to locate the publications. The supplied class spreadsheet is the only unmodified course source file here.
