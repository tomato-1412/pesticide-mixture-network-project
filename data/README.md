# Data guide: selected insecticide mixtures

This directory supports only the two researcher-selected insecticide axes. The original classroom workbook retains its historical filename. Source status is assigned per claim and assay; a database target label is not proof of a human experiment or a mixture mechanism.

## Read order

1. **Begin with the result:** `effect_to_decision.csv` separates observed binary effects from single-chemical human context and identifies the decision each permits. `decision_framework.md` develops that chain for both axes. Read the primary source for any pivotal result.
2. `source/class_pesticide_ingredients.xlsx` is the supplied original. `source/selected_class_cases.csv` copies only relevant rows: 12 deltamethrin cases, 7 permethrin cases, and 8 exact pyrethrins+PBO cases. Fipronil is absent from the class sheet. `C-083` records 0.1% pyrethrins and 0.4% PBO (1:4 product mass ratio).
3. `literature/hirano_2023_fulltext_audit.md` and `hirano_2023_bmd10.csv` give the 24-hour Neuro-2a pair design, CI interpretation, and five BMD10 estimates from Hirano 2023. The author's CI < 1 classification applies to the measured cell endpoint; the listed BMD confidence limits overlap with fipronil alone.
4. `literature/norris_bloomquist_2021_original.pdf`, `literature/pyrethrins_pbo_evidence_audit.md`, and `../experiment/input/pyrethrins_pbo_primary_endpoints.csv` supply the mosquito endpoints and source discrepancy. The class product 1:4 ratio differs from the study's approximately 1:1250 applied-mass condition.
5. `database/selected_chemical_crosswalk.csv` identifies the five selected components by CAS, PubChem CID, InChIKey when available, and stereochemistry or extract caveat. `claim_ledger.csv` provides their functional groups and the source for each structural statement.
6. `database/focus_assay_audit.csv` checks six ChEMBL activities at assay level. Fipronil 2.3 nM is a housefly membrane assay despite human target mapping; 33 nM is a recombinant human GABA-A binding assay. PBO 501.2 nM is screening Potency in an inhibitors-and-substrates assay, not an inhibition-specific IC50. These are single-chemical data.
7. `database/selected_target_context.csv` contains seven selected target/clearance genes. Its disease annotations describe variants or protein functions, **not diseases or mutations caused by either binary mixture**.
8. `claim_ledger.csv` and `selected_pair_evidence_map.md` state which inference each source permits and which causal link is still untested. The ledger is an audit index; primary papers and assay records remain the evidence.
9. `exposure_comparison.csv` distinguishes class-product mass percentages, mosquito-applied mass, cell nominal molarity, and rat synaptosome concentration. `decision_criteria.md` sets conditional decision gates; `mechanism_validation_plan.md` lists causal links requiring direct tests. Current report figures and their caption rules are in `../figures/README.md`.

The retained `../experiment/scripts/check_pyrethrins_pbo_factors.py` recomputes Norris's co-toxicity factors from the transcribed input. It is the only retained analysis script. Previous broad extracts, network outputs, figures, and the old report were removed because they used superseded framing or assay interpretation. Git history retains them if provenance review is needed.
