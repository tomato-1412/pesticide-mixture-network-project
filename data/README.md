# Data for the selected insecticide-mixture study

The [complete file inventory and evidence audit](DATA_INVENTORY_AND_EVIDENCE_AUDIT.md) explains every retained file, its measured endpoint, its use in the argument, and the connections that need a different experiment.

Run `python experiment/scripts/check_data_integrity.py` from the repository root to verify the workbook extract, CSV structure, key counts, source-to-claim links, DOI/PMID joins and EPA arithmetic before a report is generated. This is a local consistency check; original papers remain the authority for scientific interpretation.

**Start with outcomes, then use identities and pathways to explain them.** `claim_ledger.csv` links 33 claims to their sources. `database/selected_outcome_evidence.csv` holds 12 targeted additional records on neural function, plausible co-use, exact-ingredient additive analysis, and human product outcomes. DOI/PMID citation identities for 22 papers are in `literature/verified_references.csv`. The [search audit](../experiment/analysis/outcome_evidence_refresh.md) records query scope and count reconciliation.

The original classroom sheet is `source/class_pesticide_ingredients.xlsx` (111 cases). `source/selected_class_cases.csv` contains 27 relevant rows, including eight pyrethrins+PBO cases. Fipronil is absent from the classroom sheet but appears in a separately studied veterinary co-formulation; these are different statements. The 1:4 product percentage for class case C-083 is not the applied-mass ratio in the Norris mosquito experiment.

The pivotal mixture sources are Hirano's [audited original text](literature/hirano_2023_fulltext_audit.md), the retained [Norris PDF](literature/norris_bloomquist_2021_original.pdf), and the [B-pair source audit](literature/pyrethrins_pbo_evidence_audit.md). `literature/hirano_2023_bmd10.csv` gives BMD10 estimates, not the combination index. `literature/epa_2004_pbo_incident_review.pdf` and its subgroup/Table 6 extracts support a limited human-surveillance comparison; the report has inconsistent product-group totals, documented in [the reconciliation](../experiment/analysis/epa_reconciliation.md). The older partial Table 6 extract was removed to avoid duplicate and misleading denominator use.

EPA Table 6 labels its symptom comparisons “odds ratios,” but the printed footnote computes ratios of symptom fractions within the moderate-or-worse subset. `literature/epa_2004_table6_symptoms.csv` records that definition explicitly; do not relabel those numbers as conventional odds ratios or population disease risks.

The five-substance identity map, six qualified ChEMBL records, seven protein annotations, and 21 Reactome mappings in `database/` are **context**, not measured binary outcomes. The pyrethrins entry represents an extract rather than one exact molecule. Fipronil's 2.3 nM housefly membrane binding value must not be called a human potency measurement; its 33 nM recombinant human receptor assay is separate. PBO's 501.2 nM screening potency does not alone establish a CYP inhibition mechanism in the insect experiment.

Use the data to make a **positive, bounded inference** for each selected pair: observed mixture response, plausible biological route, relevant health/product endpoint, and the action supported by that response. A report needs the decisive condition once, not repeated “no evidence” language.
