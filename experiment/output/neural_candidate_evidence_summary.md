# Neural and psychiatric mixture candidate evidence

Reviewed 2026-12-18. This is a study-level comparison, not a final pair selection.
A mixture group differs from a single group, an expected-addition test, and a chemical A×B interaction test are distinct claims.
Human-derived cells are not human participants. Disease relevance is biological context unless directly measured.

| Pair | Study and source level | A/B/AB groups | Model and endpoint | Dose or ratio; n | Direct result | Interaction assessment | Exact class product pair? | Human participants? |
|---|---|---|---|---|---|---|---|---|
| Deltamethrin + Permethrin | [Symington 2011](https://doi.org/10.1016/j.pestbp.2010.11.009); full text | yes | rat brain synaptosomes; Ca2+ influx and glutamate release | Ca2+ ratio 1:10; glutamate ratio 1:100; Ca2+ n=4; glutamate n=9 | authors classified both endpoints additive | no significant departure from expected sum detected; not proof of additivity | no | no |
| Deltamethrin + Lambda-cyhalothrin | [Symington 2011](https://doi.org/10.1016/j.pestbp.2010.11.009); full text | yes | rat brain synaptosomes; Ca2+ influx and glutamate release | Ca2+ ratio 1:100; glutamate ratio 1:100; Ca2+ n=5; glutamate n=4 | glutamate release less than additive with p<0.05 versus expected sum; calcium endpoint author-classified additive | expected versus observed compared for both endpoints | no | no |
| Deltamethrin + Permethrin | [Cao 2011](https://doi.org/10.1289/ehp.1003394); full text | yes | mouse primary cortical neurons; Na+ influx | Permethrin 1/3/10/30 uM with Deltamethrin concentration response; 3 independent experiments | permethrin shifted deltamethrin dose response rightward in a concentration-dependent manner | binary functional antagonism assessed; p=0.459 belongs to an 11-pyrethroid mixture | no | no |
| Deltamethrin + Permethrin | [Ben Slimene 2026](https://doi.org/10.1016/j.neuro.2026.103468); full text | yes | lactating rat dams and adult offspring; behavior and hippocampal measures | Deltamethrin 1.35 mg/kg/day plus Permethrin 34 mg/kg/day on PND7-21; varies by endpoint; consult full text | co-exposure outcomes vary by endpoint and sex; forced-swim groups did not differ significantly | chemical A-by-B additivity or interaction not tested | no | no |
| Deltamethrin + Fipronil | [Hirano 2023](https://doi.org/10.1016/j.tox.2023.153687); abstract only | abstract reports singles and binary | mammalian neuronal cell model; cell viability | not verified; not verified | authors report lower viability and combination index below 1 | combination index below 1 reported in abstract; exact values and uncertainty unverified | no | no |
| Permethrin + Fipronil | [Hirano 2023](https://doi.org/10.1016/j.tox.2023.153687); abstract only | abstract reports singles and binary | mammalian neuronal cell model; cell viability | not verified; not verified | authors report lower viability and combination index below 1 | combination index below 1 reported in abstract; exact values and uncertainty unverified | no | no |
| Fenvalerate + Haloperidol | [Mandhane and Chopde 1997](https://pubmed.ncbi.nlm.nih.gov/9357167/); abstract only | unverified in full text | mice; haloperidol-induced catalepsy | Fenvalerate 15/30/45 mg/kg; Haloperidol dose not verified; not verified | fenvalerate attenuated catalepsy dose-dependently | full-text groups and chemical interaction statistics unverified | no | no |
| Deltamethrin + Imidacloprid | [Life 2025](https://www.mdpi.com/2075-1729/15/4/538); full text | yes | adult zebrafish; behavior and brain markers | not verified; not verified | some mixture groups differed from single-compound groups | one-way ANOVA and Tukey comparisons do not test deviation from an additive prediction | no | no |
| Pyrethrins + PBO | [Norris and Bloomquist 2021](https://doi.org/10.3390/insects12020154); full text | yes | mosquitoes; 24-hour mortality and 1-hour knockdown | experimental mass ratio approximately 1:1250; class product ratio 1:4; consult primary endpoint table | mortality synergism and knockdown antagonism were endpoint-specific | reported synergy factors require original-paper arithmetic caveat; human neural interpretation unsupported | yes | no |

## Evidence boundaries

- Cao's p=0.459 tests an 11-pyrethroid mixture. It is not a binary Deltamethrin + Permethrin additivity p-value.
- Ben Slimene's sex×treatment interaction is not a chemical A×B interaction. Its forced-swim result does not establish a stronger mixture effect.
- Hirano's CI<1 is reported in the abstract. Cell line, dose matrix, CI values, confidence limits, and n remain unverified without full text.
- Haloperidol-induced catalepsy is an adverse motor-response model. It does not measure antipsychotic efficacy or schizophrenia symptoms.
- A human gene-disease association does not establish that a pesticide mixture causes that disease.

The structured input is `experiment/input/neural_candidate_evidence.csv`. Detailed primary-source checks are in `data/literature/neural_psychiatric_pair_scan.md` and `data/literature/neural_pathway_disease_db_audit.md`.
