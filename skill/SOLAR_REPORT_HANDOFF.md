# Solar Pro4: final report handoff

Solar Pro4 writes and revises the **English** final report. Start from `experiment/report_input/manifest.json` and verify important claims in the linked source files. The DOCX outside this repository is a failed draft, not report input.

## Keep the report focused

Answer the selected mixture question with a small number of decisive comparisons. Use only the data, figures and references needed to explain the result and its limits. The five 20-point grading areas are **review criteria, not five chapters or a quota of findings**. The complete PDF, including cover and references, must be at most 20 pages.

| Grading area | Final review question |
|---|---|
| Database diversity | Does the report explain what useful, distinct information came from multiple databases, with source attribution? |
| Database connections | Does it show how selected ingredient identities, assay or target records, biological context and measured outcomes connect, while marking inferred links? |
| Analysis and visualization | Are the comparisons and effects explained with readable, relevant displays that are actually embedded, labelled and discussed? |
| Skill use and reproducibility | Did Solar use the current `skill/`, `data/` and `experiment/` inputs, and does the final report agree with the cited source records? |
| Additional collection and interpretation | Is relevant literature or public data beyond the class sheet integrated into the health-effect question without turning association or component evidence into a pair-specific human conclusion? |

The report needs both selected research lines: deltamethrin or permethrin with fipronil, and pyrethrins with PBO. Check pivotal numbers and directions against their source rows. In particular, Khan CI 3.88 and 1.11 are antagonistic; 0.39 and 0.38 are synergistic. Do not treat workbook co-listing as exposure, BMD10 as CI, or the disputed EPA pooled denominators as verified rates.

## Submit and check

Create `report/selected_mixture_decision_report.docx` **inside this repository** and export `report/selected_mixture_decision_report.pdf` from its final revision. Use a separate English cover with `Author: Solar Pro4` and the actual date. All visible report text, including tables and captions, must be English. The outside draft failed this requirement and embedded no analysis figures.

Run from the repository root:

```powershell
python experiment/scripts/check_report_pipeline.py report/selected_mixture_decision_report.docx report/selected_mixture_decision_report.pdf
```

The command checks document structure, English text in **both** files, embedded figures and the PDF page limit. It also prints the five grading questions for a final human review. An automated pass cannot establish scientific accuracy or figure legibility: inspect each rendered page and compare pivotal claims with the cited records before calling the report complete.
