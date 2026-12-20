# Report brief: what the selected insecticide mixtures show

## One research question

Do selected binary insecticide combinations show an interaction beyond the single-agent expectation, and which health-relevant follow-up does the evidence justify? The reader should leave knowing **why these pairs, what changed on mixing, how that could happen, which outcome matters, and what decision follows**.

| Line | Selection route | Direct binary observation | Biological interpretation to test | Decision supported now |
|---|---|---|---|---|
| A: deltamethrin/permethrin + fipronil | Hirano's neural-cell key-event screen; these are literature pairs, absent as exact combinations from the supplied class workbook | Neuro-2a viability combination-index analysis in Hirano (2023); report ratio and effect range; BMD10 is a separate measure | Pyrethroid NaV disruption plus fipronil GABA-A inhibition may shift excitation/inhibition. Acute seizure-like toxicity is a **testable concern**, supported only indirectly by fipronil-only human cases. | Prioritize pair-specific neural-function testing under plausible coexposure. |
| B: pyrethrins + PBO | Eight exact co-listed workbook cases, then retained binary mosquito and separate rat neural evidence | Norris (2021): 1-hour knockdown and 24-hour mortality change in different directions depending on PBO dose; report both components and observed mixture values. At 2 µg PBO, 24-hour LD50 fell 1.53 → 0.30 ng/mg. | Oxidative-metabolism inhibition may contribute, but the insect mediator is unmeasured; Kakko (2000) independently found rat synaptosome ATPase inhibition under mixture exposure. | Test the intended product ratio, route, efficacy endpoints and neural safety before selection or exclusion. |

The workbook screen is a **selection trace**, not the main result: 111 cases → 29 two-ingredient rows → 11 literal pairs → 9 after documented name normalization → eight B cases. Do not claim the eight other normalized pairs have no external evidence. A is not a supplied class product.

## Source boundaries that affect the answer

New targeted outcome records are in `../data/database/selected_outcome_evidence.csv`; the search and interpretation audit is `../experiment/analysis/outcome_evidence_refresh.md`. They add functional neural evidence for A and exact-ingredient human product outcomes for B. Use these results to say **what is observed and what is still missing**, rather than repeat “no evidence.” A same-ingredient veterinary product exists outside the supplied workbook; B head-lice and scabies products have different ratios and uses, so their outcomes cannot be compared as one efficacy estimate.

- A combination index is the interaction measure. Figure A and `data/literature/hirano_2023_bmd10.csv` show BMD10 with overlapping uncertainty intervals; they do not prove CI < 1. The exact CI interpretation comes from Hirano's original text/plot. Khan's housefly ratio-specific results test how portable that conclusion is.
- For B, `experiment/input/pyrethrins_pbo_primary_endpoints.csv` and the original Norris paper provide component-alone, mixture, dose and time values. `experiment/analysis/pbo_co_toxicity_recalculation.csv` shows four factor checks. The 10 µg 1-hour print/recalculation discrepancy is a source caveat, not the headline.
- PBO's human CYP assay, CES annotations, and functional groups do not establish the measured mosquito interaction. Do not imply mixture-induced gene mutation.
- EPA product incidents provide human surveillance context but have inconsistent product-group totals. `experiment/analysis/epa_reconciliation.md` records the issue. Avoid pooled comparative risk estimates; summarize relevant respiratory/skin observations and later Osimitz counterevidence in limited space.
- Psychiatric disorder evidence for the exact combinations was not found in the targeted project search. Do not turn gene-disease associations or pyrethroid-class biomarkers into a mixture diagnosis. Acute seizure-like outcomes are a distinct neural question.

## Reporting

The final report is written/revised **only by Solar Pro4**, in English, as an editable DOCX in `report/`; optional PDF beside it. **Cover: title, Author: Solar Pro4, actual date** on its own page. Maximum 20 rendered pages. Batang, 11 pt body, 160% line spacing, A4, Hangul margins (20/15/30/30 mm). No target page count, figure count, or mandatory database inventory. Use figures and short tables only where they clarify the interaction or decision. Keep captions and table rows intact and avoid blank space from manual page breaks.

The detailed report guide is `SKILL.md`; `data/` and `experiment/` contain the evidence and reproducible analyses. Cite pivotal original sources and distinguish observed binary effects from mechanisms and human hypotheses.
