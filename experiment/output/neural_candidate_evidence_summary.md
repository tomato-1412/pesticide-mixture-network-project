# Neural, metabolic, and psychiatric mixture candidate evidence

Reviewed 2026-12-18 (offline checkpoint). Study-level comparison supporting the project's two-axis focus:
1) Dual-target neurotoxicity synergy (`Deltamethrin/Permethrin + Fipronil`, abstract-level pending full text)
2) Exact class-product metabolic inhibition & endpoint divergence (`Pyrethrins + PBO`, C-082-C-090)
3) Comparative neuro-behavioral and antipsychotic drug-response context (`Deltamethrin + Permethrin`, `Fenvalerate + Haloperidol`).

| Pair | Study and source level | A/B/AB groups | Model and endpoint | Dose or ratio; n | Direct result | Interaction assessment | Exact class product pair? | Human participants? |
|---|---|---|---|---|---|---|---|---|
| Deltamethrin + Permethrin | [Symington 2011](https://doi.org/10.1016/j.pestbp.2010.11.009); full text | yes | rat brain synaptosomes; Ca2+ influx and glutamate release | Ca2+ ratio 1:10; glutamate ratio 1:100; Ca2+ n=4; glutamate n=9 | authors classified both endpoints additive | no significant departure from expected sum detected; not proof of additivity | no | no |
| Deltamethrin + Lambda-cyhalothrin | [Symington 2011](https://doi.org/10.1016/j.pestbp.2010.11.009); full text | yes | rat brain synaptosomes; Ca2+ influx and glutamate release | Ca2+ ratio 1:100; glutamate ratio 1:100; Ca2+ n=5; glutamate n=4 | glutamate release less than additive with p<0.05 versus expected sum; calcium endpoint author-classified additive | expected versus observed compared for both endpoints | no | no |
| Deltamethrin + Permethrin | [Cao 2011](https://doi.org/10.1289/ehp.1003394); full text | yes | mouse primary cortical neurons; Na+ influx | Permethrin 1/3/10/30 uM with Deltamethrin concentration response; 3 independent experiments | permethrin shifted deltamethrin dose response rightward in a concentration-dependent manner | binary functional antagonism assessed; p=0.459 belongs to an 11-pyrethroid mixture | no | no |
| Deltamethrin + Permethrin | [Ben Slimene 2026](https://doi.org/10.1016/j.neuro.2026.103468); full text | yes | lactating rat dams and adult offspring; behavior and hippocampal measures | Deltamethrin 1.35 mg/kg/day plus Permethrin 34 mg/kg/day on PND7-21; varies by endpoint; consult full text | co-exposure outcomes vary by endpoint and sex; forced-swim groups did not differ significantly | chemical A-by-B additivity or interaction not tested | no | no |
| Deltamethrin + Fipronil | [Hirano 2023](https://doi.org/10.1016/j.tox.2023.153687); abstract only | abstract reports singles and binary | mouse neuroblastoma Neuro-2a cells; cell viability and AOP KEs (mitochondria/proteasome/autophagy) | not verified (subscription full text); not verified | lower cell viability and benchmark dose; shared mitochondrial/proteasome/autophagy KEs; CI<1 reported | synergistic by combination index CI<1 in abstract; exact CI and CIs unverified | no | no |
| Permethrin + Fipronil | [Hirano 2023](https://doi.org/10.1016/j.tox.2023.153687); abstract only | abstract reports singles and binary | mouse neuroblastoma Neuro-2a cells; cell viability and AOP KEs (mitochondria/proteasome/autophagy) | not verified (subscription full text); not verified | lower cell viability and benchmark dose; shared mitochondrial/proteasome/autophagy KEs; CI<1 reported | synergistic by combination index CI<1 in abstract; exact CI and CIs unverified | no | no |
| Fenvalerate + Haloperidol | [Mandhane and Chopde 1997](https://pubmed.ncbi.nlm.nih.gov/9357167/); abstract only | unverified in full text | mice; haloperidol-induced catalepsy | Fenvalerate 15/30/45 mg/kg; Haloperidol dose not verified; not verified | fenvalerate attenuated catalepsy dose-dependently | full-text groups and chemical interaction statistics unverified | no | no |
| Deltamethrin + Imidacloprid | [Life 2025](https://www.mdpi.com/2075-1729/15/4/538); full text | yes | adult zebrafish; behavior and brain markers | not verified; not verified | some mixture groups differed from single-compound groups | one-way ANOVA and Tukey comparisons do not test deviation from an additive prediction | no | no |
| Pyrethrins + PBO | [Norris and Bloomquist 2021](https://doi.org/10.3390/insects12020154); full text | yes | adult female Aedes aegypti mosquitoes; 24-hour mortality and 1-hour knockdown | experimental mass ratio ~1:1250 (2 ug PBO); class product ratio 1:4; LD50 N=290 (single) and N=210 (mix) | 24h mortality LD50 5.1x synergism (+71.2 factor); 1h knockdown antagonism (-81.2 / printed -115 vs calc -68.3) | co-toxicity factor threshold rule; not a p-value vs expected sum; printed -115 flagged | yes | no |
| Pyrethrins + PBO | [Kakko 2000](https://pubmed.ncbi.nlm.nih.gov/10665420/); abstract only | yes | rat cerebral synaptosomes; total and Mg2+-activated ATPase inhibition | 1:4 ratio (0.1-100 uM pyrethrin + 0.4-400 uM PBO); 3 independent measurements in triplicate | total ATPase inhibition rose from ~15% (0.1-10 uM alone) to 15-60% (mix) and 50% to 85% at 100 uM | authors report potentiation; formal additive-sum p-value not verified in abstract | yes | no |

## Evidence boundaries

- Cao's p=0.459 tests an 11-pyrethroid mixture. It is not a binary Deltamethrin + Permethrin additivity p-value.
- Ben Slimene's sex-by-treatment interaction is not a chemical A-by-B interaction. Forced-swim groups did not differ significantly.
- Hirano 2023 reports CI<1 in mouse neuroblastoma Neuro-2a cells (abstract/open metadata). Exact CI values, dose matrix, and n remain unverified pending subscription full text.
- Norris & Bloomquist 2021 prints co-toxicity factor -115 for 10 ug PBO 1-h knockdown, inconsistent with its own table means (recalculated -68.3).
- Haloperidol-induced catalepsy is an adverse motor-response model, not a clinical schizophrenia efficacy measure.
- Human gene-disease associations and single-chemical ChEMBL records provide mechanistic context, not proof of human mixture outcomes.

Structured input: `experiment/input/neural_candidate_evidence.csv`.
