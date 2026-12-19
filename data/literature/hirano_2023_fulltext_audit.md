# Hirano et al. 2023: primary-text audit for the selected pairs

Source: Hirano et al., *Toxicology* 500 (2023) 153687, DOI [10.1016/j.tox.2023.153687](https://doi.org/10.1016/j.tox.2023.153687). The [author-posted CC BY full text](https://www.researchgate.net/publication/376064676_An_adverse_outcome_pathway-based_approach_to_assess_the_neurotoxicity_by_combined_exposure_to_current-use_pesticides) was checked on 2026-12-19. This supersedes older `abstract only` and `subscription full text` labels for this paper.

## Binary experiment: methods and results

- Model: mouse Neuro-2a neuroblastoma cells; 24-hour exposure; WST-8 cell-viability endpoint (Methods 2.1 and 2.5, Fig. 5). At least three independent experiments are stated for the study's quantitative data (Methods 2.8). Do not infer an exact n for each plotted point beyond that statement.
- Groups: each chemical alone and equal amounts of permethrin+fipronil or deltamethrin+fipronil. Methods 2.5 lists 1, 3, 10, 30, and 100 µM of each test compound or equal amounts of the pair. This is a 1:1 nominal molar pair design, not a class-product formulation or measured internal dose.
- The authors calculated combination index (CI) using CompuSyn (Methods 2.7; Fig. 5C-D). They report CI < 1 at **most** plotted effect levels, with stronger apparent synergy at lower concentrations. Exact numeric CI values and CI uncertainty intervals are not tabulated in the accessible text; do not invent them. The Fig. 5 significance marks compare treatments with vehicle control, not an independent statistical test of CI < 1.
- Table 2 reports BMD10 / BMDL10 / BMDU10 (µM): permethrin 9.20 / 1.03 / 25.06; deltamethrin 5.62 / 0.83 / 24.43; fipronil 0.47 / 0.35 / 3.10; permethrin+fipronil 0.41 / 0.31 / 0.90; deltamethrin+fipronil 0.38 / 0.29 / 0.96. The confidence limits overlap with fipronil alone; BMD ranking by itself does not establish statistically significant superiority over fipronil.
- The results section reports that the mixture first differed significantly from vehicle at 3 µM for permethrin+fipronil and 1 µM for deltamethrin+fipronil. These are **vehicle comparisons**, not pair-versus-single or pair-versus-additive p values.

## Mechanistic boundary

The paper measured mitochondrial membrane potential, autophagy markers, and proteasome activity after **single-chemical exposure** (Table 1; Figs. 2-4, generally 100 µM for 24 h). The authors used overlapping key-event patterns to select pairs for the later viability experiment. They did not establish by pair-specific rescue or target perturbation that any one of these key events mediated the observed CI result. Pyrethroid NaV effects and fipronil GABA-A effects are additional external mechanistic context, not tested mediation in this binary assay.

The experiment establishes a cell-viability interaction under specified in-vitro conditions. It does not measure a human diagnosis, induced mutation, or the effect of a classroom product. Fipronil is not in the supplied class ingredient sheet.
