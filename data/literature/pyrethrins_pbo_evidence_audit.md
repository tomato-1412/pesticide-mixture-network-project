# Pyrethrins + piperonyl butoxide (PBO): primary-evidence audit

Research checkpoint, 2026-12-18. This is an evidence review, **not** a revised report or a final pair selection.

## 1. Exact pair in the supplied source

The classroom workbook `data/source/class_pesticide_ingredients.xlsx` lists Pyrethrins (CAS 8003-34-7) in Ingredient 1 and PBO (CAS 51-03-6) in Ingredient 2 for cases C-082–C-087 and C-089–C-090. PBO is not in the separate surfactant/emulsifier column. Case C-083 gives 0.1% Pyrethrins and 0.4% PBO, a **product mass-percentage ratio** of 1:4. This does not establish that the formulation, delivered dose, or internal exposure equals any study mixture.

PBO was previously omitted as a synergist/auxiliary ingredient. It is included here only as a **new candidate** because the original table records it as Ingredient 2 and the assignment asks about mixture interactions. The user retains the final scope and pair choice. [EPA classifies PBO as a pesticide synergist and registered active ingredient](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1006GKK.TXT).

## 2. Database identity and limits

| Entity | Classroom CAS | PubChem record | ChEMBL record | Interpretation |
|---|---|---|---|---|
| PBO | 51-03-6 | [CID 5794](https://pubchem.ncbi.nlm.nih.gov/compound/5794), InChIKey `FIPWRIJSWJWJAI-UHFFFAOYSA-N` | [CHEMBL1201131](https://www.ebi.ac.uk/chembl/compound_report_card/CHEMBL1201131/), same exact InChIKey | Exact structure match across PubChem and ChEMBL. |
| Pyrethrins | 8003-34-7 | [CID 60202781](https://pubchem.ncbi.nlm.nih.gov/compound/60202781), a two-component Pyrethrin I/II representation | [CHEMBL2108766](https://www.ebi.ac.uk/chembl/compound_report_card/CHEMBL2108766/), `PYRETHRUM EXTRACT`, no structure/InChIKey in record | **No exact structure join.** The commercial extract can contain six esters. Do not treat the PubChem representation as the complete extract or a single molecular target. |

Unmodified API responses and exact endpoint URLs are in `data/database/raw/`, with retrieval times in `retrieval_manifest_pyrethrins_pbo.json`. These are **identity records**, not proof of biological interaction.

## 3. Direct mixture evidence: Norris and Bloomquist 2021

[Norris EJ, Bloomquist JR. *Insects* 2021;12:154, DOI 10.3390/insects12020154](https://doi.org/10.3390/insects12020154). Original open-access [PDF](norris_bloomquist_2021_original.pdf), retrieved from a [public mirror](https://pdfs.semanticscholar.org/8038/1b575729b5f3dac3d3545fe77e29e85345cb.pdf). Copyright 2021 the authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adult female *Aedes aegypti* received natural Pyrethrins alone, PBO alone, or their mixture. Table 1 uses 2 micrograms PBO/insect. Table 2 uses 10 micrograms PBO/insect. The Pyrethrins-alone dose used for the screen was approximately 1.6 nanograms/insect (Methods/Results), so the low-PBO assay is approximately **1:1250 by applied mass**, not the classroom product's 1:4 mass-percentage ratio. Outcomes are 1-hour knockdown and 24-hour mortality.

For each outcome, the paper defines expected effect as Pyrethrins-alone percentage + PBO-alone percentage and co-toxicity factor as `100 * (observed mixture - expected) / expected`. Factors >20 are author-classified synergistic, below -20 antagonistic, and between -20 and 20 additive. This is a **screening rule**, not a reported p-value against the expected sum. All four PBO rows and recalculations are in `experiment/input/pyrethrins_pbo_primary_endpoints.csv`.

| PBO dose | Endpoint | Pyrethrins alone | PBO alone | Mixture | Expected sum | Reported factor | Recalculated factor | What can be concluded |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 2 micrograms/insect | 1-h knockdown | 46.7% | 6.7% | 10.0% | 53.4% | -81.2 | -81.3 | Antagonistic by the study's factor threshold. |
| 2 micrograms/insect | 24-h mortality | 8.9% | 6.7% | 26.7% | 15.6% | +71.2 | +71.2 | Synergistic by the study's factor threshold. |
| 10 micrograms/insect | 1-h knockdown | 46.7% | 21.7% | 21.7% | 68.4% | **-115** | **-68.3** | Both imply antagonism, but the printed factor is inconsistent with the table and formula. Do not reuse -115 without this warning. |
| 10 micrograms/insect | 24-h mortality | 8.9% | 65.0% | 80.0% | 73.9% | +8.2 | +8.3 | Within the paper's additive band. PBO alone is strongly toxic at this dose. |

The paper's Table 3 separately reports an LD50 of **1.53 ng/mg insect** (95% CI 1.0–3.3; N=290) for natural Pyrethrins alone and **0.30 ng/mg insect** (95% CI 0.19–0.44; N=210) with 2 micrograms PBO/insect: a **5.1-fold synergism ratio**. The asterisk is defined there by non-overlap of the reported 95% confidence intervals. This supports increased **24-hour lethality** under that assay. It does not show a human effect or explain the 1-hour knockdown decrease.

**Source discrepancy.** Table 2 prints -115 for 10-microgram 1-hour knockdown, which is impossible under the paper's stated formula for nonnegative observed/expected percentages. The reported component means calculate to -68.3. The direction is unchanged. The analysis file preserves both values and the script `experiment/scripts/check_pyrethrins_pbo_factors.py` flags the mismatch. We have not inferred a corrected author value.

## 4. Separate neural evidence: Kakko et al. 2000

[Kakko I, Toimela T, Tähti H. *Chemosphere* 2000;40:301–305, DOI 10.1016/S0045-6535(99)00264-7](https://doi.org/10.1016/S0045-6535(99)00264-7). [Full-text transcription](https://www.academia.edu/22988856/Piperonyl_butoxide_potentiates_the_synaptosome_ATPase_inhibiting_effect_of_pyrethrin) and [PubMed record](https://pubmed.ncbi.nlm.nih.gov/10665420/).

The study used rat cerebral synaptosomal membranes. It compared a Pyrethrin-only commercial product, a Pyrethrin+PBO commercial product (nominal 1:4), and PBO alone. The measured endpoint was total and Mg2+-activated ATPase activity after incubation, not insect mortality. It reports roughly 15% total-ATPase inhibition with 0.1–10 micromolar Pyrethrin alone and 15–60% with the corresponding Pyrethrin+PBO treatments; at 100 micromolar Pyrethrin, about 50% alone versus 85% with 400 micromolar PBO. Three independent measurements were made in triplicate. The authors describe potentiation. They used ANOVA, but the accessible text does **not** establish a pair-specific statistical comparison to an additive expectation. The two commercial products may also differ in formulation. Therefore this is direct evidence of an **enhanced measured neural effect**, not proof of formal supra-additivity or a human neural outcome. PBO-alone has effects at higher doses, so its independent effect must not be ignored.

The paper discusses PBO inhibition of cytochrome P450 and a possible membrane-level mechanism. [EPA's PBO review](https://www3.epa.gov/pesticides/chem_search/reg_actions/reregistration/red_PC-067501_14-Jun-06.pdf) independently describes inhibition of microsomal enzymes and reduced pyrethrin/pyrethroid breakdown in target organisms. Neither source demonstrates that CYP inhibition *caused* the rat synaptosome ATPase result; that causal edge remains open.

## 5. Conflicting or narrower evidence

[Norris et al. 2019, *Medical and Veterinary Entomology*, DOI 10.1111/mve.12380](https://doi.org/10.1111/mve.12380) tested Pyrethrins/PBO in *Aedes aegypti*. Its Table 3 calls 1% PBO plus Pyrethrins synergistic by co-toxicity factor (+44.6; 12.6% Pyrethrins alone, 6.0% PBO alone, 26.9% mixture, 18.6% expected). Its Results also say the 1% mixture did **not** significantly raise mortality compared with Pyrethrins alone. These statements use different criteria. Do not present the co-toxicity classification as an observed p<0.05 against the expected sum. At 5% PBO, that table reports a factor of -14.1 (the study's additive band). Thus interaction depends on endpoint, dose, and decision rule.

[Roy et al. 2009, DOI 10.2478/v10045-009-0034-0](https://doi.org/10.2478/v10045-009-0034-0) tested Deltamethrin+PBO in tea mosquito bugs and reported a 44.60-fold toxicity ratio versus Deltamethrin alone. C-024/C-025 contain that exact ingredient pair. This is an **insect efficacy** comparison, not a neural endpoint or a formal A+B-versus-additive-sum test. It remains an alternative candidate, not proof of human neurotoxicity.

The exact active-active product pairs were also re-screened by name. [Yoon and Tak 2026](https://doi.org/10.1002/ps.70998) directly classify d-Phenothrin+Prallethrin as additive in a housefly Loewe analysis; the paper's synergistic pair contains Tetramethrin, absent from the class list. The [Imiprothrin+Cyphenothrin patent](https://patents.google.com/patent/WO2010040852A2/en) shows fly knockdown measurements but does not establish an A-only/B-only/mixture interaction against a defined additive reference. Targeted searches for Imiprothrin+Zeta-Cypermethrin and Permethrin+Prallethrin did not yield a verified exact-binary interaction test in this checkpoint. A search miss is **not** proof of no interaction or no study.

## 6. Research status and next gate

The strongest newly checked **pair-level** finding is that Pyrethrins+PBO can increase 24-hour insect mortality while reducing early knockdown in the same primary study. The independent rat synaptosome paper reports enhanced ATPase inhibition. These are distinct systems; one does not establish the other's mechanism. The original classroom product ratio and the insect assay dose ratio are very different. Human mixture outcomes are unverified.

Before selecting a final report claim, compare this pair with alternatives on the exact research question. Any claim of statistically established supra-additivity in rat neural tissue, an exact classroom formulation effect, or a human psychiatric outcome is **not supported** by the records above. No report or skill has been revised at this research checkpoint.
