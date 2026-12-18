# Pesticide mixture network project: reproducible submission staging

The course requires a GitHub repository with `data/`, `experiment/`, `skill/`, and `report/`. The final report must be written **in English by Solar Pro4** using the skill and committed data/experiment files; it is not yet present.

For the handoff to Solar Pro4, see `SOLAR_PRO4_실행안내.md`. This repository is private; give the model access or provide the downloaded ZIP.

OpenCode's project skill is `.opencode/skills/pesticide-mixture-report/SKILL.md`. When asked to create or regenerate the report, the skill directs the agent through the full workflow without a separate instruction file.

## Reproduce the current figure and selection summary

```bash
python -m pip install -r requirements.txt
python experiment/혼합실험_결과그림_생성.py
python experiment/성분_PubChem_ChEMBL_연결검증.py
```

The figure script reads `data/Symington_두조합_측정값.csv` and `data/9개_후보조합_선정근거.csv`, then recreates the matplotlib figure and candidate selection table in `experiment/output/`. Inputs are committed extracts; the source paper for the four endpoint values is Symington et al., 2011, doi:10.1016/j.pestbp.2010.11.009, Tables 1–2. The original paper PDFs are not included; DOI and local handoff inventory identify them.

`성분_PubChem_ChEMBL_연결검증.py` joins the three focus ingredients in class case rows to PubChem and ChEMBL identity extracts by exact InChIKey. It does not assert target binding or mixture mechanism. The two focus pairs are literature-derived research pairings; they do **not** co-occur as pairs in the class case rows.

`experiment/output/상승작용_후보_원자료대조.md` checks the paper's super-additive pairs against exact ingredient names in the supplied class list. The reviewed super-additive pairs are not exact eligible matches; isomer-specific names are not replaced by generic cypermethrin.

`experiment/output/보고서_근거연결_점검표.md` tells the report-writing model which cross-DB identity links and mixture outcomes are verified, and which proposed target/pathway edges remain unverified.

The main claim is limited to rat-brain synaptosomes at specified mixture ratios. Three author-classified additive endpoints showed no detected departure from the expected sum; this is not proof of equivalence. Deltamethrin+lambda-cyhalothrin glutamate release was less-than-additive at p<0.05. The selected focus pairs do not establish synergism.

## Repository layout

- `data/`: bounded chemical and assay extracts, endpoint CSV, candidate audit, source metadata.
- `experiment/`: repeatable analysis code, selection table, figures.
- `skill/`: Solar Pro4 writing instructions.
- `report/`: reserved for the Solar Pro4-produced English DOCX/PDF (maximum 20 pages).

### Excel files in `data/`

| File | Contents |
|---|---|
| `수업_살충제_원자료.xlsx` | Original classroom ingredient and product-case table |
| `살충제_성분_CAS_PubChem_식별.xlsx` | Ingredient identity checks and PubChem identifiers |
| `살충제_9개조합_상호작용근거.xlsx` | Nine candidate pairs and direct-mixture evidence audit |
| `사람_생물활성_노출_DB_검토.xlsx` | Human bioactivity and exposure database screening |
| `ChEMBL_성분별_생물활성.xlsx` | Additional single-ingredient ChEMBL activity extract |

Do not infer unverified causal links or human mixture outcomes from these extracts. See `채점기준_준비현황.md` for gaps against the assignment.
