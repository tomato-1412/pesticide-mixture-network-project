# Pesticide mixture network project

This repository documents a course project on two literature-derived pyrethroid mixtures: deltamethrin + permethrin and deltamethrin + lambda-cyhalothrin. The class ingredient spreadsheet lists the chemicals separately. It does not identify either pair as a product formulation.

The direct comparison is from Symington et al. (2011), DOI [10.1016/j.pestbp.2010.11.009](https://doi.org/10.1016/j.pestbp.2010.11.009). Three of the four examined endpoints were called additive by the authors, with no significant departure from the expected sum detected. Deltamethrin + lambda-cyhalothrin glutamate release was less-than-additive, p<0.05. A nonsignificant difference is not proof of additivity or equivalence. Human mixture outcomes are not established here.

## Repository map

| Directory | Role |
|---|---|
| `data/source/` | Original classroom spreadsheet and provenance notes. |
| `data/database/` | Reviewed database workbooks. `raw/` holds unmodified API JSON responses and retrieval metadata. |
| `data/literature/` | Reviewed literature evidence workbook. It is a curated extract, not a publisher raw file. |
| `experiment/input/` | Manually prepared analysis inputs: the candidate audit and four Symington endpoint rows. |
| `experiment/scripts/` | Repeatable identifier join, chart generation, and optional API snapshot refresh. |
| `experiment/output/` | Generated crosswalk, candidate summary, figure, and evidence review notes. |
| `skill/` | Report-writing skill at `skill/pesticide-mixture-report/SKILL.md`. Root `opencode.json` registers this directory with OpenCode. |
| `report/` | PDF, its generator, and the updated overall evaluation review. |

The raw API snapshots were retrieved after the reviewed workbooks were made. They document selected chemical, assay, and rat Cacna1b records; they are not claimed to be the complete original source for every workbook cell. See [data/README.md](data/README.md) for the exact inventory and source limits.

## Reproduce

From the repository root, with Python installed:

```bash
python -m pip install -r requirements.txt
python experiment/scripts/verify_chemical_identifiers.py
python experiment/scripts/build_mixture_evidence.py
python report/generate_report.py
```

The scripts read committed inputs and write the crosswalk, candidate summary, comparison figure, and PDF. `fetch_database_snapshots.py` is an optional network refresh; report generation itself uses local files. The report PDF is [report/pesticide_mixture_network_report.pdf](report/pesticide_mixture_network_report.pdf).

The [overall evaluation review](report/overall_evaluation_review.hwpx) assesses the current evidence and remaining work, including neural and psychiatric candidate pairs investigated after the PDF was generated. It is a review document; the PDF has not yet been revised to cover those candidates.

## Evidence boundaries

- The database crosswalk establishes chemical identity using CAS, PubChem CID, and exact InChIKey matches. It does not establish a target, pathway, or mixture mechanism.
- The ChEMBL ADRA2A and CNR1 activities concern permethrin alone in human-target assays. They are screening records, not human mixture outcomes.
- The Symington study directly tested both focus pairs in rat-brain synaptosomes, with different ratios by endpoint. The reported outcomes do not demonstrate super-additivity for either focus pair.
- Cao et al. (2011) studied sodium influx in mouse cortical neurons. Ben Slimene et al. (2026) studied rat offspring after maternal co-exposure. These support distinct questions and are not pooled into a single interaction score.

See [experiment/output/report_evidence_map.md](experiment/output/report_evidence_map.md), [experiment/output/additional_evidence_scan.md](experiment/output/additional_evidence_scan.md), and [assignment_criteria_status.md](assignment_criteria_status.md) for verified links, new leads, and remaining gaps.

## New candidate research checkpoint

The [Pyrethrins + PBO primary-evidence audit](data/literature/pyrethrins_pbo_evidence_audit.md) is a new, provisional investigation of an exact ingredient pair in the class spreadsheet. Its four directly extracted endpoint rows and formula check are in `experiment/input/pyrethrins_pbo_primary_endpoints.csv` and `experiment/scripts/check_pyrethrins_pbo_factors.py`. The current report and report skill still describe the earlier two-pair analysis. No final pair change or report rewrite has been made from this checkpoint.
