# Pesticide mixture network project

This repository compares pesticide mixtures by measured neural, behavioral, and drug-response endpoints. The researcher has not selected a final pair. The supplied classroom spreadsheet is an ingredient source, not evidence that ingredients listed in separate products were co-formulated. Literature candidates outside the spreadsheet are also considered, with their origin marked.

**Current evidence checkpoint:** [study-level candidate comparison](experiment/output/neural_candidate_evidence_summary.md), [primary-study scan](data/literature/neural_psychiatric_pair_scan.md), and [target/pathway/disease audit](data/literature/neural_pathway_disease_db_audit.md). Deltamethrin + Permethrin has a directly observed suppression of a sodium-influx response in mouse neurons. Deltamethrin or Permethrin + Fipronil has a reported CI<1 cell-viability result, currently verified only in an abstract. Fenvalerate + Haloperidol has an abstract-level catalepsy result. These are different endpoints and evidence strengths. None establishes a human psychiatric disease outcome.

The committed PDF is an **earlier Symington-focused report**, retained as a traceable artifact. It has not been revised to incorporate the later candidate search. Its two pairs are not the final project selection.

## Repository map

| Directory | Role |
|---|---|
| `data/source/` | Original classroom spreadsheet and provenance notes. |
| `data/database/` | Reviewed database workbooks. `raw/` holds unmodified API JSON responses and retrieval metadata. |
| `data/literature/` | Curated literature reviews and one licensed open-access original paper. Other primary PDFs are cited but not committed. |
| `experiment/input/` | Manually prepared study-level candidate table, earlier pair screening, and four Symington endpoint rows. |
| `experiment/scripts/` | Repeatable identifier joins, evidence summaries, chart generation, and optional API snapshot refresh. |
| `experiment/output/` | Generated candidate comparison, earlier synaptosome figure, crosswalk, and evidence notes. |
| `skill/` | Report-writing skill at `skill/pesticide-mixture-report/SKILL.md`. Root `opencode.json` registers this directory with OpenCode. |
| `report/` | Earlier PDF and its generator. The PDF predates the expanded candidate comparison. |

The raw API snapshots were retrieved after the reviewed workbooks were made. They document selected chemical, assay, and rat Cacna1b records; they are not claimed to be the complete original source for every workbook cell. See [data/README.md](data/README.md) for the exact inventory and source limits.

## Reproduce

From the repository root, with Python installed:

```bash
python -m pip install -r requirements.txt
python experiment/scripts/build_neural_candidate_review.py
python experiment/scripts/verify_chemical_identifiers.py
python experiment/scripts/build_mixture_evidence.py
```

These commands regenerate the candidate evidence table, chemical crosswalk, and earlier Symington figure and screening summary from committed inputs. `fetch_neural_target_crosswalk.py` and `fetch_database_snapshots.py` are optional network refreshes. The current [PDF](report/pesticide_mixture_network_report.pdf) can be regenerated with `python report/generate_report.py`, but that generator still covers the **earlier scope**. The report-writing [skill](skill/pesticide-mixture-report/SKILL.md) must update the generator and inspect the PDF when a new report is requested.

## Evidence boundaries

- The database crosswalk establishes chemical identity using CAS, PubChem CID, and exact InChIKey matches. It does not establish a target, pathway, or mixture mechanism.
- The ChEMBL ADRA2A and CNR1 activities concern permethrin alone in human-target assays. They are screening records, not human mixture outcomes.
- Symington directly tested both earlier comparison pairs in rat-brain synaptosomes. Three endpoint results were author-classified additive without a detected departure from the expected sum. One Deltamethrin + Lambda-cyhalothrin glutamate endpoint was less-than-additive at p<0.05. Nonsignificance does not prove additivity or equivalence.
- Cao et al. (2011) studied sodium influx in mouse cortical neurons. Ben Slimene et al. (2026) studied rat offspring after maternal co-exposure. These support distinct questions and are not pooled into a single interaction score.
- Hirano et al. (2023) reports CI<1 for two Fipronil combinations in its abstract. Exact CI values, dose matrix, cell line, and n remain unverified without the full text. Mandhane and Chopde (1997) reports attenuation of Haloperidol-induced catalepsy in an abstract. It is not evidence of altered antipsychotic efficacy.
- UniProt/Reactome/OECD records explain protein function, pathway membership, and genetic disease context. They do not establish that any mixture caused a human disease.

See [experiment/output/report_evidence_map.md](experiment/output/report_evidence_map.md) for the earlier PDF's links, [experiment/output/additional_evidence_scan.md](experiment/output/additional_evidence_scan.md) for other leads, and [assignment_criteria_status.md](assignment_criteria_status.md) for remaining work.

## New candidate research checkpoint

The [Pyrethrins + PBO audit](data/literature/pyrethrins_pbo_evidence_audit.md) checks an exact class product pair in mosquito endpoints. Its transcribed results and formula check are in `experiment/input/pyrethrins_pbo_primary_endpoints.csv` and `experiment/scripts/check_pyrethrins_pbo_factors.py`. Mosquito mortality and knockdown cannot be substituted for mammalian neural or psychiatric endpoints.
