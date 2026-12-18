# Additional evidence scan after rubric review

Access date: 2026-12-18. This is a bounded follow-up, not an exhaustive literature review. Searches used exact ingredient names and terms for mixture, synergy, antagonism, neural endpoint, and pathway. Records are separated by what was actually tested.

## Direct mixture evidence and near matches

| Source | Compounds and model | Verified result | Relevance and boundary |
|---|---|---|---|
| [Yoon and Tak 2026](https://doi.org/10.1002/ps.70998) | d-Phenothrin + Prallethrin; housefly 24-hour mortality | Authors classify the exact pair as additive using a Loewe-based synergistic ratio. | Exact pair occurs in classroom cases. It does not show a human neural interaction. The synergistic pair in this paper is d-Phenothrin + Tetramethrin; Tetramethrin is absent from the class list. |
| [Symington et al. 2011](https://doi.org/10.1016/j.pestbp.2010.11.009) | Deltamethrin + Permethrin and Deltamethrin + Lambda-cyhalothrin; rat-brain synaptosomes | Three examined endpoints were author-classified additive without a detected departure from the theoretical sum. Deltamethrin + Lambda-cyhalothrin glutamate release was less-than-additive, p<0.05 versus the sum. | Exact chemicals occur individually in class cases. Neither pair appears as an exact class product row. The result is endpoint- and ratio-specific. |
| [Romero et al. 2015](https://pubmed.ncbi.nlm.nih.gov/25688004/) | Six-pyrethroid equitoxic mixture including alpha-cypermethrin, lambda-cyhalothrin, deltamethrin, and cyphenothrin; SH-SY5Y human neuroblastoma, HepG2, and Caco-2 cells | Reported nitric oxide and lipid-peroxide responses were consistent with dose addition. | Human-derived cell lines, not human participants. A six-component result cannot classify any exact binary pair. It adds a distinct cellular endpoint and model. |
| [Schleier and Peterson 2012](https://doi.org/10.1603/EC11267) | Etofenprox + unspecified cypermethrin; Drosophila mortality | Authors report synergistic toxicity for this binary pair. | The classroom list has alpha- and zeta-cypermethrin, not an unspecified cypermethrin entry. The paper cannot establish an exact-isomer class match. |
| [URI 2010 conference abstract, p. 65](https://web.uri.edu/wp-content/uploads/sites/1497/2010-3rd-SURF-Abstract-Book.pdf#page=75) | Deltamethrin + Permethrin; human CaV3.2 expressed in *Xenopus* oocytes | Abstract reports that Permethrin reduced Deltamethrin-induced inhibition at high concentration. | A human protein in an oocyte system is not a human-subject study. Mixture ratios, full statistics, and peer-reviewed article were not verified. Treat as a lead, not a classified interaction outcome. |

The classroom source contains five distinct exact active-ingredient pair name combinations after excluding PBO, pyrethrins, and peppermint oil: Prallethrin + d-Phenothrin; Cyphenothrin + Imiprothrin; Imiprothrin + Zeta-Cypermethrin (including spelling variant); Permethrin + Prallethrin. The spelling variant makes the unnormalized count five and the normalized count four. This search has not yet found a primary exact-binary interaction test for each product pair. A search miss is not proof that no study exists.

## Chemical to protein to pathway: distinct evidence types

| Edge | Identifier, species and source | Evidence type | Allowed interpretation |
|---|---|---|---|
| Deltamethrin alone → CaV2.2 | [PMID 17294162](https://pubmed.ncbi.nlm.nih.gov/17294162/) and [PMID 18383452](https://pubmed.ncbi.nlm.nih.gov/18383452/); rat synaptosomes and heterologous channel system | Separate experimental mechanism studies. Channel blocker and electrophysiology results support action on CaV2.2. | Supports a Deltamethrin single-chemical mechanism. It does not prove mediation of either Symington binary outcome. |
| CaV2.2 → Cacna1b | [UniProtKB Q02294](https://www.uniprot.org/uniprotkb/Q02294/entry), *Rattus norvegicus*, taxon 10116 | Protein identity and gene annotation. Raw response: `data/database/raw/uniprot_protein_Q02294.json`. | Identifies the rat channel record used for cross-reference. |
| Cacna1b → presynaptic depolarization and calcium channel opening | UniProt Q02294 cross-reference to [Reactome R-RNO-112308](https://reactome.org/content/detail/R-RNO-112308), rat | Database pathway mapping. Reactome labels the rat event as computationally inferred from a human event. | Pathway membership is a contextual map. It is not an observed pesticide-induced pathway change. |
| Either binary pair → CaV2.2-mediated glutamate outcome | No pair-specific channel perturbation with those exact binary conditions in the included records | **Not verified** | Keep the causal edge open. |

Retrieval note: the [UniProt REST entry](https://rest.uniprot.org/uniprotkb/Q02294?format=json) returned one accession Q02294 and a Reactome cross-reference R-RNO-112308. The Reactome ContentService mapping request timed out; the stable-ID page was checked directly. No pathway API result is represented as successful. ChEMBL and PubChem raw record retrievals are logged in `data/database/raw/retrieval_manifest.json`.

## Next evidence gate

Continue targeted exact-pair searches and source checks before treating course-scope approval as necessary. For any proposed new pair, require its stereochemical identity, A-only/B-only/A+B groups, endpoint, mixture ratio, reference model, and uncertainty or statistical test. For pathway claims, keep observed single-compound action, database annotation, and untested binary mediation in separate columns. Only a checked exact-pair result should change the final interaction classification.
