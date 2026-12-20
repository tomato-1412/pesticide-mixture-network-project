# Course submission requirements

This file records the evaluation requirements supplied by the researcher, including the grading image provided on 2026-12-20. The original assignment document is not included in this repository.

| Folder | Required contents |
|---|---|
| `data/` | Curated CSV, Excel, or similar extracts containing only the database records needed for the analysis. Downloading complete databases is unnecessary. |
| `experiment/` | Analyses that compare and connect the records in `data/`, including materials used to produce report visualizations. |
| `skill/` | Instructions that the report-writing AI must read. Any AI model may help create this skill. |
| `report/` | Final report file in DOCX or PDF format, free layout, no more than 20 pages. |

**Authoring requirement:** Solar Pro4 must read the committed `skill/`, `data/`, and `experiment/` materials and alone write or revise the final file in `report/`. Other assistants may curate inputs or inspect the output, but must not edit the report. A terminal response or an outline is not the final report. Solar Pro4 may also copy the finished file for separate submission.

**Researcher-required deliverables:** Although the course accepts DOCX or PDF, this project requires both the editable DOCX and a PDF exported from its final version. The entire report must be in English, including the cover, tables and figure captions. The rendered PDF must be at most 20 pages, including cover and references.

The selected extracts are in `data/database/` and `data/source/`; the database connection map, comparisons, decision analyses, and figure assets are in `experiment/`. The report must explain which source records were extracted, how they were linked, what the analyses show, and the limits of each inference.

Project-specific scientific scope, evidence interpretation, and formatting preferences are in `REPORT_BRIEF.md` and `SKILL.md` in this folder; they are separate from the folder requirements above.

## Grading priorities from the supplied image

The image describes five 20-point areas. These are assessment priorities, not five mandatory report chapters:

1. **Database diversity (20):** find meaningful information in multiple databases. Cite each database's distinct contribution rather than counting files. The project uses PubChem for chemical identity, ChEMBL for qualified assay records, UniProt for protein context, and Reactome/QuickGO for pathway or biological-process annotations.
2. **Connections between database information (20):** explain how ingredient identity joins to assays, proteins, processes and the measured outcomes. Make clear which links are exact identifiers and which are biological interpretation. The cross-database link map and claim ledger support this.
3. **Visualization of analysis (20):** choose visualizations that help a reader compare the data and results. The course criteria do not prescribe particular figures; this project's fixed layout uses six required figures and five source-backed tables in the order defined by `report_layout.json`. The consistent display set supports comparison across independent Solar runs. Explain what each display shows.
4. **Skill use and report reproducibility (20):** Solar Pro4 reads the current skill and repository evidence, writes the report itself, and checks that the submitted repository and report reflect the same analysis. The report should not reproduce workflow instructions as prose.
5. **Additional collection and interpretation (20):** collect and relate relevant literature or public data beyond the supplied sheet where it adds a meaningful health-effect question. Existing source audits include component neural studies, mixture experiments, human product observations, and a separate psychiatric evidence screen. Do not infer a diagnosis or genetic mutation from target annotation alone.

The image also requires the report to describe extracted database information, compare information from more than one database, explain the analytical steps and resulting effects, show the relationships with appropriate visualizations, and link further literature to the project question. The repository may contain only selected database extracts needed for the analysis; full database downloads are not required.
