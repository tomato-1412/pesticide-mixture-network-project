# Visual revision plan for the next Solar Pro4 DOCX

**Superseded as report instructions by `../report_input/manifest.json` and `../report_input/figure_index.csv`.** This page records the audit of the earlier zero-figure DOCX. The manifest now gives figure options without a fixed count.

The newly generated `C:/Users/DS/datamining/report/selected_mixture_decision_report.docx` was inspected on 2026-12-20: **184 body paragraphs, 10 tables, zero embedded images, about 6,037 words**. It is a new text-heavy report, not the older committed DOCX. A 9-column Norris table and a 6-column human-product table carry comparisons that a reader cannot scan easily on A4. The project already contains eight generated figures. The next report should use selected figures as the main analysis displays and leave only compact tables for values that need exact lookup.

| Place in argument | Embed from `experiment/figures/` | Replace or shorten | What the reader should learn |
|---|---|---|---|
| Axis B direct result | `figure_b_mosquito_endpoints.png` | Replace the 9-column four-condition table with this visual plus a compact four-row factor table or Figure F | At 2 µg PBO, early knockdown and later mortality move in different directions relative to the single agents. Caption states *Aedes aegypti*, 1 h/24 h, percentages ± reported SE and Norris 2021 Table 1. |
| Condition dependence across axes | `figure_f_interaction_conditions.png` | Replace the separate four-row Khan CI table and repeated paragraph-long factor listings | A's ratio/strain CI and B's dose/time co-toxicity factors change classification. The two panels use **different scales**. Caption identifies Khan Tables 2/4 and Norris Tables 1/2 and flags the printed −115 discrepancy. |
| Axis B mammalian neural result | `figure_g_rat_atpase.png` | Replace the vague Kakko paragraph with measured ranges and a caption | The mixture affects rat cerebral synaptosome ATPase; the 40/50% high-dose text conflict is a source discrepancy, not uncertainty bars. Cite Kakko 2000 and its extract. |
| Database connection | `figure_e_gene_pathway.png` | Shorten the long identifier and pathway prose; keep a small provenance table only if it adds traceability | PubChem/ChEMBL identity and activity connect to UniProt/GO functional context, while dashed links mark a hypothesis. Caption identifies GO IDs and the fipronil binding assay. |
| Optional selection context | `figure_h_class_pair_frequency.png` | Replace the workbook frequency paragraph if selection needs a visual | PBO is common among the 29 two-ingredient listings; frequency is not exposure or toxicity. |
| Optional A BMD10 context | `figure_a_bmd10.png` | Replace the five-row BMD10 table if using BMD10 in the main text | BMD10 intervals overlap; this is **not** a CI plot. The direct CI result must be stated separately with Hirano Fig. 5C–D. |

The human-product studies need denominators, so a short editable table may be appropriate. Avoid a second table that merely repeats a plotted figure. Figure C is secondary because the EPA denominator conflict makes its pooled comparison easy to misuse; Figure D is a conceptual recap and can be omitted if the argument is already clear. Select images for legibility at A4 width, not to fill a quota. The four core figures above are the intended minimum because this grading rubric explicitly scores visualization of analysis.

## Corrections noticed while reading the new DOCX

- The sentence describing Khan's `fipronil:deltamethrin = 1:6.79` condition as **“fipronil-heavy” is reversed**: deltamethrin is the larger component in that ordered ratio. Preserve the mixture order in `data/literature/khan_2013_ratio_ci.csv` and Figure F.
- The cover includes repository and page-format workflow notes. The report skill asks for a reader-facing English cover with title, authoring model and date; move workflow metadata out of the cover.
- The new DOCX states that it uses tables below but embeds no figure. After saving, count `word/media` entries or `Document(...).inline_shapes` and inspect the rendered pages. The older committed DOCX and any separate PDF are not substitutes for checking this new file.

Solar Pro4 alone revises the final report under `skill/ASSIGNMENT_CRITERIA.md` and `skill/SKILL.md`. This plan is evidence and layout guidance; it does not change the report file.
