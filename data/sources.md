# Data provenance and interpretation

- `symington_2011_endpoints.csv`: manually transcribed from Tables 1–2 of Symington et al. 2011, DOI https://doi.org/10.1016/j.pestbp.2010.11.009. Expected and observed columns are mean ± SE in separate fields; n counts synaptosomal preparations, 8 replicates per preparation. Asterisks in the paper denote observed vs theoretical p<0.05. The three non-asterisked rows have no exact p value published; `no significant departure reported` is not equivalence proof. Extraction checked against the user-provided original PDF on 2026-12-18.
- `candidate_selection.csv`: editorial selection audit derived from the nine-pair evidence workbook and each row's cited original source. `focus_pair=yes` means comparability and direct binary endpoint evidence, not observed synergy. Users retain final pair selection.
- The two selected focus pairs do not co-occur as pairs in any original class case row. Their individual ingredients occur in separate rows. `raw_pair_case_ids=none` in the candidate audit records this; do not describe them as observed co-formulations.
- `수업_살충제_원자료.xlsx`: class-provided candidate ingredient source. CAS/name identity and isomer ambiguity must be checked before joining with external DBs.
- `살충제_성분_CAS_PubChem_식별.xlsx`: bounded PubChem/CAS chemical-identity audit with source and API-query logs; inspect the internal source columns before using a row.
- `살충제_9개조합_상호작용근거.xlsx`: broader nine-pair literature screen, endpoint classification, source URLs and exclusions. Its older summary says only author classifications; use the transcribed Symington CSV for exact primary-paper statistics.
- `사람_생물활성_노출_DB_검토.xlsx`: ChEMBL/human assay and exposure audit. Human single-chemical activity and exposure do not establish human binary-mixture effects. Inspect species and assay columns.
- `ChEMBL_성분별_생물활성.xlsx`: additional ChEMBL activity extract. Binding/activity for a chemical must not be promoted to demonstrated mediation of the binary effect.

Chemical identifiers from PubChem: Deltamethrin CID 40585; Permethrin CID 40326; lambda-cyhalothrin CID 6440557. Public record links: https://pubchem.ncbi.nlm.nih.gov/compound/40585 ; https://pubchem.ncbi.nlm.nih.gov/compound/40326 ; https://pubchem.ncbi.nlm.nih.gov/compound/6440557 .
