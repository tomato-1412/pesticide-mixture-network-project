# Data inventory and evidence audit — 2026-12-20

This inventory covers every retained file in `data/` except this audit. The study concerns **insecticide combinations**. The data support a report about **measured mixture effects and decisions**, rather than a chemical-ID or gene catalogue. File counts below were checked by opening the CSVs, workbook and PDFs.

## Verification performed

- All 27 selected source rows were compared cell by cell with the 111-case workbook for ingredient, CAS and concentration: **no mismatches**.
- All **5 PubChem CID–InChIKey pairs**, **6 ChEMBL activity IDs/assays/targets/values**, and **21 Reactome pathway mappings** were rechecked against their live API records on 2026-12-20: **no identity or mapping mismatches**.
- All **12 newly curated outcome DOI–PMID pairs** matched Europe PMC records. The reference list was checked for blank or incomplete metadata. The 1988 head-lice paper had two omitted coauthors, an incorrectly modernized journal name and an abbreviated page entry in Crossref; the 2002 resistant-lice paper lacked pages. PubMed metadata now supplies the complete author list and page ranges in `verified_references.csv`, and the refresh script preserves those corrections.
- UniProt REST disease **comment** counts matched six of seven saved values; SCN1A now has **7**, rather than the saved 6. The field was renamed to make clear it counts annotation comments, not patients or diseases caused by exposure.
- The 11-page Norris PDF is text-searchable; Table 3 contains LD50 **1.53 (1.0–3.3)** versus **0.3 (0.19–0.44)** ng/mg and marks the nonoverlapping-interval comparison significant. The 12-page EPA PDF is image-only; its extracted rows retain the source-table provenance and its denominator conflict. OCR text is not treated as a substitute for the original page image.
- The claim ledger's former `C-082 to C-090` shorthand wrongly implied C-088 was included. It now names **C-082–C-087 and C-089–C-090**. The twelve newer claim rows now state their actual measured result and comparison, rather than using an evidence-category label as the claim.
- Visual inspection of the EPA scan's Tables 1 and 6 confirmed the retained denominators and symptom counts. Its Table 6 calls the displayed values “odds ratios,” but the footnote computes **symptom count / moderate-or-worse cases** in each group; the displayed 1.93 dyspnea comparison is a **ratio of fractions**. The data and reconciliation now use that mathematical description.

| File | Contents and size | What it can support |
|---|---|---|
| `README.md` | Data-use guide | Navigation; no experimental claim |
| `claim_ledger.csv` | 33 source-linked claims | Distinguishes direct binary results, component context, product observations and decision conditions |
| `source/class_pesticide_ingredients.xlsx` | Original 111-case sheet, 10 columns | Researcher's product screen; fipronil is absent from this sheet |
| `source/selected_class_cases.csv` | 27 selected rows | 12 deltamethrin, 7 permethrin and 8 exact pyrethrins+PBO cases; these are selection categories, not 27 independent mixture experiments |
| `database/selected_chemical_crosswalk.csv` | 5 identities | CAS/CID/ChEMBL identity, stereochemistry and pyrethrins extract distinction |
| `database/focus_assay_audit.csv` | 6 ChEMBL activities | Species- and assay-qualified fipronil binding/PBO screening values; **single-compound context** |
| `database/selected_target_context.csv` | 7 gene/protein annotations | Candidate neural or clearance functions; inherited-disease entries are not mixture outcomes |
| `database/reactome_selected_gene_pathways.csv` | 21 protein–pathway rows | Pathway lookup and context; no measured joint NaV–GABA-A response |
| `database/selected_outcome_evidence.csv` | 12 targeted outcome records | Additional A neural-function/exposure and B additive-reference/human product observations, each with a scope condition |
| `literature/hirano_2023_fulltext_audit.md` | Primary-text extraction | A's 1:1, 24-hour Neuro-2a viability CI result and exactly what the paper measured |
| `literature/hirano_2023_bmd10.csv` | 5 BMD10 estimates | A dose-response estimates and intervals; **not** the CI values |
| `literature/norris_bloomquist_2021_original.pdf` | 11-page primary paper | B's dose/time-specific mosquito mixture data and LD50 |
| `literature/pyrethrins_pbo_evidence_audit.md` | Primary-study extraction | Four Norris endpoint rows, arithmetic check, Kakko rat synaptosome comparison |
| `literature/epa_2004_pbo_incident_review.pdf` | 12-page regulatory source | Product-incident observations and their internally conflicting group totals |
| `literature/epa_2004_subgroup_extract.csv` | 3 group rows | EPA occupational/age-specific moderate-or-worse proportions as source-labelled |
| `literature/epa_2004_table6_symptoms.csv` | 20 symptom rows | EPA source-labelled symptom directions; denominator conflict travels with each row |
| `literature/mixture_health_database_audit.md` | Human-outcome source audit | Fipronil-only clinical phenotype and B product surveillance/human studies |
| `literature/verified_references.csv` | 22 DOI/PMID metadata records | Citation identity, not outcome proof |

The former seven-row `literature/epa_pyrethrins_pbo_product_outcomes.csv` was removed because it duplicated part of Table 6 while its product-group denominators conflict with other EPA tables. The original PDF, complete 20-row Table 6 extract and reconciliation in `experiment/analysis/` remain. The two generic “no diagnosis/no mutation” rows were removed from the claim ledger because they were caveats rather than measured data; substantive interpretation boundaries remain attached to actual claim rows.

## Where the argument is now strong

| Link | Best evidence | Report-ready inference |
|---|---|---|
| A pair selection → measured interaction | Hirano 2023 directly tested both 1:1 pairs; CI < 1 at most reported effect levels for Neuro-2a viability | Both are justified **cell-interaction research priorities** under the stated assay conditions. BMD10 intervals are a separate result. |
| A target → neural function | Permethrin-alone seizure/electrophysiology, component EEG/MEA, fipronil human poisoning, and distinct ratio-specific Khan housefly CI | Acute neural-function tests are an intelligible next step. The components do not all produce the same direction at every concentration. |
| A co-use setting | 112-bedroom dust study associated pets with higher permethrin and fipronil residues; veterinary co-formulation study exists | The pair is absent from the supplied workbook **but not absent from real-world products or shared settings**. Dust detection is not a measured personal pair dose. |
| B pair → interaction, with additive reference | Norris mosquito 1-hour/24-hour comparison; Giddings amphipod additive decomposition; Kakko rat synaptosome ATPase | B effects depend on dose, time, organism and endpoint. At 2 µg PBO, Norris 24-hour mosquito LD50 **fell 1.53 → 0.30 ng/mg**. Giddings distinguished interaction from PBO's own toxicity. |
| B pair → human product outcome | Randomized 1988, 1998 and 2010 head-lice trials; 2004/2023 scabies observations; Osimitz poison-center study | Same-ingredient products have **measured human efficacy and tolerability**. Their different results justify product- and indication-specific selection, not a single universal efficacy percentage. |

## What still requires a different measurement

1. **A's cell viability → human neurological outcome:** The strongest binary interaction is cellular. Component-level seizure/EEG evidence gives a concrete biological bridge, but the selected pairs have not been shown in these records to alter seizure incidence in people. A useful report statement is: “The 1:1 pairs produced a Neuro-2a viability interaction, and component experiments identify neural excitability as the next endpoint to test.” One sentence can state the model transfer condition.
2. **B's ingredient interaction → class product decision:** The workbook's 1:4 mass-percentage product is not Norris's applied-mass condition or the human lice/scabies formulations. Product trials establish that same-ingredient formulations can work and cause local symptoms; they do not isolate the effect PBO adds. A useful statement is: “The efficacy decision turns on the intended formulation, ratio, organism and observation time.” The missing evidence is an **actual class-product component-controlled assay**, which a literature database cannot substitute.
3. **Structure/DB annotation → causal mediator:** Pyrethrins is a variable ester extract; a human CYP3A4 screening value is not proof of mosquito enzyme inhibition in the selected experiment. The Nav/GABA interpretation is a biologically grounded **testable mechanism**, supported by separate component-function studies. It is not necessary to repeat a negative caveat after every annotation.
4. **EPA surveillance → disease rate:** The source has conflicting product-group totals. The subgroup and symptom rows are useful for deciding *which outcomes to monitor*; they should not dominate the report or be converted into a pooled causal risk.

## Reporting rule derived from the data

Use **positive, bounded statements**: name the measured effect, model, dose/time, and what decision it supports. State the one material condition that changes the decision. Avoid a repeated list of everything a paper did not measure. Do not convert a plausible disease-related outcome into an established diagnosis or remove a material source conflict to make the prose sound certain.

## Portability note

All source paths above are repository-relative. The CSVs, workbook and two original PDFs travel with a fresh Git clone. Most external papers are represented by DOI/PMID and extracted values rather than downloaded PDFs, so an offline machine can inspect the curated data but needs network access to recheck those originals. The old DOCX in `report/` is a prior output and should not be used as evidence.
