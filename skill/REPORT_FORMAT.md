# Final report format

Use this structure as the default for the English DOCX. Adjust heading wording or the space given to a section when that improves the scientific explanation; keep the sequence of question, data, measured results, interpretation and conclusion.

Set the DOCX **Normal style to Batang (바탕), 11 pt** before writing. Apply Batang to visible headings, tables, captions, headers and footers as well; adjust size and weight for hierarchy. Inspect the exported PDF to confirm the intended font rendered correctly. The report language remains English.

1. **Title page:** use the research question as the title: **“How Do Selected Insecticide Mixtures Alter Measured Toxicity and What Neural Health Effects Are Plausible?”** A shorter title is acceptable only if it still names mixture effects and the plausible neural-health question. Do not title the report with the repository or project name. Add Author: Solar Pro4 and the actual date in YYYY-MM-DD format. Insert an explicit page break and start the body on the next page.
2. **Executive summary:** one short paragraph stating the selected pairs, the most important measured difference, and the bounded health implication. Do not repeat the conclusion word for word.
3. **Research question and pair selection:** explain why each pair was chosen and distinguish workbook co-listing from measured exposure.
4. **Data sources and analysis:** show what PubChem, ChEMBL, UniProt and Reactome contributed; explain the identifier joins and how the workbook, CI, co-toxicity and subgroup comparisons were calculated. Keep source identity separate from biological inference.
5. **Results:** use separate subsections for (a) deltamethrin or permethrin + fipronil, (b) pyrethrins + PBO, and (c) neural, human and individual-difference context. Present measured mixture results before proposed mechanisms. Put each selected figure next to the result it explains.
6. **Integrated discussion and limitations:** compare the two lines without combining incompatible endpoints. State shared limitations once here; keep a short qualification next to any result that would otherwise be misleading.
7. **Conclusion:** answer the research question directly and state what remains a possibility rather than a demonstrated human effect.
8. **References:** use consistent citations with verified DOI or official source URL. Include only sources actually used in the report.

Embed the four distinct analysis figures FIG_B, FIG_E, FIG_F and FIG_G from [FIGURE_GALLERY.md](FIGURE_GALLERY.md) as legible PNGs with accurate numbered captions near their discussion. These four are required; other prepared figures are optional. A list of figure filenames is not a figure. Use compact tables for precise values, not as the main way to tell the story. On A4 portrait, split a wide table instead of shrinking six or seven columns into unreadable text. Use clear heading styles, short paragraphs and a consistent citation style. Avoid placeholders, workflow instructions as report prose and repeated caveats.

Number captions consistently as `Figure 1.` and `Table 1.` in the final report. Keep each caption next to the display it describes and use the same number in the surrounding prose and review evidence.

Keep each figure and its complete caption on the same PDF page. Make captions brief: identify the plotted model, measures, source and the one limit needed to read the figure; put interpretation in Results. Check that labels remain readable at normal PDF viewing size. FIG_E shows GO annotations, an observed binary cell result, a separate human phenotype and dashed hypothesis links; it does not draw solid PubChem-to-Reactome joins. Describe database joins in prose or a separate accurate display. Keep shared limitations concise and remove reader-facing references to the repository, file names or report-writing process unless needed for reproducibility.

Export the final DOCX to PDF, inspect the rendered pages and confirm the PDF has **20 pages or fewer**, including the title page and references. Save both final files in the repository's `report/` folder.

Run the pipeline in `SOLAR_REPORT_HANDOFF.md` after every final-file revision. If it reports `FAIL` or `REVIEW_REQUIRED`, correct the DOCX, export the PDF again when content changes, and rerun. Declare completion only after `PASS`.

## Required final review

Before calling the report complete, open the final DOCX and its newly exported PDF and check all of these items. Revise the DOCX and re-export the PDF if any item fails.

- Every visible part is in **English**, including the cover, figure captions, table cells and headings.
- Relevant analysis PNGs are actually embedded and readable; their captions, in-text explanations and cited sources agree. A figure inventory table does not satisfy this check.
- The important numbers and interaction labels agree with the linked source records, especially the Khan CI categories; there are no placeholders or reversed effect directions.
- The PDF has **20 pages or fewer**, including cover and references, and was exported from the last DOCX revision.
- Both files exist inside this repository's `report/` directory. State the PDF page count and number of embedded figures when reporting completion.
