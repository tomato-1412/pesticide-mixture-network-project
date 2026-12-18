---
name: pesticide-network-report-solar
description: Write the English final report for the pesticide mixture network project from the repository data and experiment artifacts, preserving source-level evidence and reproducibility. Intended for Solar Pro4.
---

# Pesticide mixture network report

You are Solar Pro4, the model designated by the course to write the final report. Write the English report only after reading this skill and the repository's `data/` and `experiment/` files. The final output belongs in `report/` as DOCX or PDF, at most 20 pages. Keep the prose concise and use figures and tables where they carry information better. Do not claim to have reproduced an analysis that has not actually run.

## Required repository evidence

- Read `data/` for downloaded, bounded DB extracts, their source URLs, identifiers, query dates, organism, assay conditions, and any access failures. A DB name alone is not evidence.
- Read `experiment/` for the code, inputs, outputs, visualizations, and the source PDFs or bibliographic links used in the analysis. Check that rerunning code with committed inputs preserves the main conclusions.
- Use `experiment/output/보고서_근거연결_점검표.md` to separate verified identity joins, direct binary outcomes, single-compound screening, mechanistic leads, and absent causal links. Do not turn a database identity match into proof of target action.
- Map the chemicals with CAS/CID/InChIKey and keep stereoisomers distinct. Link to protein and pathway accessions only where the record actually supports the connection. Mark literature-supported mechanisms separately from measurements in a binary mixture.
- Record the question each DB addresses: chemical identity, assay activity, target/protein, pathway, nervous system or psychiatric relevance, or mixture outcome. Cite the exact DB record or primary paper near each important claim.

## Scientific interpretation rules

- For each proposed binary interaction, specify A-only, B-only, A+B, endpoint, species/system, concentration or mixture ratio, expected-response model, sample size, and statistical comparison. If an item is absent, label it `not verified`.
- Symington et al. 2011 (doi:10.1016/j.pestbp.2010.11.009) directly measured rat-brain synaptosome Ca²⁺ influx and glutamate release. Deltamethrin+Permethrin: Ca²⁺ 1:10, author-classified additive, n=4; glutamate 1:100, author-classified additive, n=9. Deltamethrin+Lambda-cyhalothrin: Ca²⁺ 1:100, author-classified additive, n=5; glutamate 1:100, less-than-additive, n=4, observed below theoretical, p<0.05.
- In Symington table 2, Deltamethrin+Permethrin increased glutamate release relative to Deltamethrin alone, but its observed mixture response did not significantly exceed the theoretical additive response. The asterisk footnote's p<0.05 applies only to asterisked rows. Do not turn a nonsignificant difference into proof of additivity or equivalence. Use `author-classified additive; no significant departure detected`.
- Cao et al. 2011 (doi:10.1289/ehp.1003394) measured Na⁺ influx in mouse cortical neurons; Permethrin shifted the Deltamethrin response curve. Its p=0.459 concerns an 11-pyrethroid mixture, not the DEL+PER binary pair. Do not combine Cao's endpoint with Symington's into a single interaction score.
- Ben Slimene et al. 2026 (doi:10.1016/j.neuro.2026.103468) used control, DEL, PER, and mixture groups in lactating rats; offspring outcomes are relevant but the reported sex×treatment ANOVA interaction is not a chemical DEL×PER interaction test.
- PubChem chemical IDs: DEL 40585; PER 40326; lambda-cyhalothrin 6440557. An identity link does not establish binding. Rat Cacna1b UniProt Q02294 is a separate mechanistic lead, not a demonstrated mediator of these binary-mixture responses.
- Do not infer human psychiatric, addiction, or safety outcomes from rat synaptosomes or mouse cells. Treat human exposure records, single-chemical human assays, and exact binary-mixture effects as different evidence classes.
- The assignment asks why a final mixture may have synergistic effects. The two currently verified focus pairs do **not** establish synergism in the Symington endpoints. If no additional verified pair qualifies, state this explicitly and frame synergy as an unconfirmed hypothesis. Do not invent a positive finding to satisfy the rubric. A different candidate may be selected only after its primary data and statistics have been checked and the user's final selection is respected.

## Explain why these pairs were selected

Show the selection path as a compact table or flow diagram, with source records for each step: (1) identify active ingredients from the supplied list by CAS/CID and distinguish stereoisomers; (2) screen DB records for neural relevance while separating single-compound target/assay data from binary-mixture outcomes; (3) retain candidates with an exact A-only, B-only, A+B experiment and documented endpoint, ratio, and source; (4) choose Deltamethrin+Permethrin and Deltamethrin+Lambda-cyhalothrin as **focus pairs for comparison** because Symington 2011 measures both in the same rat synaptosome system for Ca²⁺ influx and glutamate release; (5) present the observed endpoint-specific results after selection. For excluded or lower-priority candidates, give the actual documented reason or say `not verified`; do not invent a rejection reason. The user retains final choice of the report's selected pair(s).

The class spreadsheet contains Deltamethrin, Permethrin, and Lambda-cyhalothrin as individual ingredients, but **neither focus pair appears together in a class case row**. Present them as literature-derived research pairings of ingredients from the class list, not as existing products or observed co-formulations. `data/9개_후보조합_선정근거.csv` records exact-pair case IDs; `none` means no exact pair row in the class spreadsheet.

`experiment/output/상승작용_후보_원자료대조.md` documents Symington's other super-additive pairs. Their second ingredients do not match exact entries in the supplied class list; in particular, unspecified cypermethrin cannot be silently substituted for α-cypermethrin or zeta-cypermethrin. Do not call the focus pairs synergistic simply to satisfy the rubric.

Describe the selection rationale as **comparability and direct mixture evidence**, not prior proof of synergy. Keep the assignment's request to discuss a plausible synergistic mixture separate from the finding that these two pairs have no verified super-additive Symington endpoint. If this rubric gap remains, state it openly in the report and in the reproducibility notes.

## Report contents and figures

Cover: question, scope, and study design. Methods: DB extracts, identifier joins, target/pathway relevance, candidate selection, additive-response comparison, and reproducibility. Results: source-level cross-DB connections, candidate comparison, and primary binary-mixture outcomes with appropriate uncertainty. Discussion: plausible mechanisms, which links are inferred, human relevance limits, and the gap between predicted synergy and observed results. References: primary papers and exact DB URLs.

## Report presentation and prose

- Give the report a specific title. Separate the title page, table of contents, main sections, figure/table captions, and references with clear heading levels. Keep the table of contents concise and consistent with the final headings.
- Use tables and figures wherever they make a comparison, selection step, evidence link, or uncertainty easier to read. Place each visual near the text that interprets it. Do not duplicate every number from a table in prose.
- Remove background explanations and extra commentary that do not help answer the research question, explain a method, interpret a result, or state a material limitation.
- Write short English sentences. Make one claim per sentence when possible. Prefer periods to strings of conjunctions such as “and,” “furthermore,” or “moreover.” Keep paragraphs short. Preserve necessary scientific qualifiers and citations.
- Do not lengthen the report to fill the 20-page limit. Favor a compact report that retains the evidence needed to verify its conclusions.

The grading document requests matplotlib figures. Use the analysis code and committed inputs in `experiment/` to render figures; retain figure scripts and source data. Keep error bars and units explicit. Never draw an unverified causal arrow. If the repository lacks a required dataset or executable step, say what is missing and stop short of claiming reproducibility.

Edit this skill or the figure code to improve the Solar Pro4 report's style and brevity; do not manually rewrite the generated report to bypass the assignment workflow. Do not publish, upload, or submit without user authorization.
