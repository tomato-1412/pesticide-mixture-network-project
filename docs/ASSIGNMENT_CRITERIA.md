# Course submission requirements

This file records the evaluation requirements supplied by the researcher. The original assignment document is not included in this repository.

| Folder | Required contents |
|---|---|
| `data/` | Curated CSV, Excel, or similar extracts containing only the database records needed for the analysis. Downloading complete databases is unnecessary. |
| `experiment/` | Analyses that compare and connect the records in `data/`, including materials used to produce report visualizations. |
| `skill/` | Instructions that the report-writing AI must read. Any AI model may help create this skill. |
| `report/` | Final report file in DOCX or PDF format, free layout, no more than 20 pages. |

**Authoring requirement:** Solar Pro4 must read the committed `skill/`, `data/`, and `experiment/` materials and write the final file in `report/`. A terminal response or an outline is not the final report. The final file may also be copied for separate submission.

The selected extracts are in `data/database/` and `data/source/`; the database connection map, comparisons, decision analyses, and figure assets are in `experiment/`. The report must explain which source records were extracted, how they were linked, what the analyses show, and the limits of each inference.

Project-specific scientific scope, source hierarchy, and formatting preferences are in `docs/REPORT_BRIEF.md` and `skill/pesticide-mixture-report/SKILL.md`; they are separate from the folder requirements above.
