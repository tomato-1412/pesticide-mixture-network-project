# Pyrethrins + PBO: selected insecticide-pair audit

Updated 2026-12-19. This is a source audit for the selected **insecticide** combination, not a finished report or a human disease conclusion.

## Supplied class products and chemical identity

The original `data/source/class_pesticide_ingredients.xlsx` lists pyrethrins (CAS 8003-34-7) with piperonyl butoxide (PBO; CAS 51-03-6) in cases C-082-C-087 and C-089-C-090. The exact eight rows are in `data/source/selected_class_cases.csv`. C-083 lists 0.1% pyrethrins and 0.4% PBO, a **1:4 product mass-percentage ratio**. The ratio is not a measured delivered or internal dose.

PBO [PubChem CID 5794](https://pubchem.ncbi.nlm.nih.gov/compound/5794) has an exact identity match to CHEMBL1201131. Pyrethrins [PubChem CID 60202781](https://pubchem.ncbi.nlm.nih.gov/compound/60202781) is a botanical extract represented by multiple ester constituents. CHEMBL2108766 is `PYRETHRUM EXTRACT` without an exact structure key; do not represent the commercial extract as one molecular structure.

## Direct mosquito experiment

[Norris and Bloomquist 2021](https://doi.org/10.3390/insects12020154), *Insects* 12(2):154, tested adult female *Aedes aegypti*. The [original PDF](norris_bloomquist_2021_original.pdf) is retained here. The low-PBO condition uses 2 µg PBO per insect against approximately 1.6 ng pyrethrins, an approximately **1:1250 applied-mass ratio**. It therefore does not test the class product's 1:4 ratio. The four PBO rows are transcribed in `experiment/input/pyrethrins_pbo_primary_endpoints.csv`.

| PBO dose | Endpoint | Pyrethrins alone | PBO alone | Mixture | Expected simple sum | Paper factor | Recalculated factor |
|---|---|---:|---:|---:|---:|---:|---:|
| 2 µg/insect | 1-h knockdown | 46.7% | 6.7% | 10.0% | 53.4% | -81.2 | -81.3 |
| 2 µg/insect | 24-h mortality | 8.9% | 6.7% | 26.7% | 15.6% | +71.2 | +71.2 |
| 10 µg/insect | 1-h knockdown | 46.7% | 21.7% | 21.7% | 68.4% | **-115** | **-68.3** |
| 10 µg/insect | 24-h mortality | 8.9% | 65.0% | 80.0% | 73.9% | +8.2 | +8.3 |

The authors define co-toxicity factor as `100 × (mixture − expected) / expected`, using `>20` for synergistic and `<-20` for antagonistic screening categories. This threshold classification is **not** a pair-specific p value against the expected sum. The 10-µg knockdown paper value `-115` is incompatible with its nonnegative component means and stated formula; the recomputed `-68.3` retains the antagonistic direction. Do not silently replace the printed value.

Table 3 separately gives pyrethrins LD50 **1.53 ng/mg insect** (95% CI 1.0-3.3; N=290) and pyrethrins+2 µg PBO LD50 **0.30 ng/mg insect** (95% CI 0.19-0.44; N=210). The mixture LD50 is lower by a factor of **5.1**, indicating greater mosquito susceptibility (or approximately 5.1-fold greater lethal potency) at 24 h under the tested conditions. It does not mean that LD50 increased. This is mosquito efficacy under the tested conditions, not a human neurotoxicity or disease measurement.

The two Table 3 confidence intervals do not overlap, and the paper marks this LD50 comparison significant by that criterion. This gives the B efficacy conclusion a stronger quantitative basis than the co-toxicity factor alone; it remains specific to the paper's 2 µg PBO condition.

## Separate rat neural experiment and mechanism limit

[Kakko et al. 2000](https://pubmed.ncbi.nlm.nih.gov/10665420/) reports greater total ATPase inhibition in rat cerebral synaptosomes exposed to a pyrethrin+PBO product than pyrethrin alone, with a nominal 1:4 pair. The reported range is approximately 15-60% inhibition with the combination versus approximately 15% with pyrethrin alone at lower concentrations, and 85% versus 50% at 100 µM pyrethrin. The current record does **not** establish a formal pair-versus-additive statistical test or show that CYP inhibition caused this neural endpoint. Product formulations may differ.

Human CYP3A4 assay results for PBO are in `data/database/focus_assay_audit.csv`. The 501.2 nM ChEMBL `Potency` comes from a broad inhibitors-and-substrates screen, while a separate activators screen at the same value says `Not Active`; 3000 nM IC50 comes from patent assay context. None is a pair-specific mosquito or rat mediation test. Human adult-liver deltamethrin/permethrin clearance shares cannot be applied directly to pyrethrins or mosquitoes.

**Evidence-based priority:** this exact ingredient pair warrants testing the actual class formulation at its product ratio and measuring both early knockdown and later mortality, with an independent neural endpoint if human relevance is the question. The current sources do not establish a human disease outcome or induced mutation from this exact pair.
