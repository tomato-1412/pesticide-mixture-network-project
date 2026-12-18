# Pesticide mixture network project: reproducible submission staging

The course requires a GitHub repository with `data/`, `experiment/`, `skill/`, and `report/`. The final report must be written **in English by Solar Pro4** using the skill and committed data/experiment files; it is not yet present.

## Reproduce the current figure and selection summary

```bash
python -m pip install -r requirements.txt
python experiment/analyze.py
```

The script reads `data/symington_2011_endpoints.csv` and `data/candidate_selection.csv`, then recreates the matplotlib figure and candidate selection table in `experiment/output/`. Inputs are committed extracts; the source paper for the four endpoint values is Symington et al., 2011, doi:10.1016/j.pestbp.2010.11.009, Tables 1–2. The original paper PDFs are not included; DOI and local handoff inventory identify them.

The main claim is limited to rat-brain synaptosomes at specified mixture ratios. Three author-classified additive endpoints showed no detected departure from the expected sum; this is not proof of equivalence. Deltamethrin+lambda-cyhalothrin glutamate release was less-than-additive at p<0.05. The selected focus pairs do not establish synergism.

## Repository layout

- `data/`: bounded chemical and assay extracts, endpoint CSV, candidate audit, source metadata.
- `experiment/`: repeatable analysis code, selection table, figures.
- `skill/`: Solar Pro4 writing instructions.
- `report/`: reserved for the Solar Pro4-produced English DOCX/PDF (maximum 20 pages).

Do not infer unverified causal links or human mixture outcomes from these extracts. See `채점기준_점검_20261218.md` for gaps against the assignment.
