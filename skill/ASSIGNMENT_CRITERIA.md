# Course submission requirements

This file records the evaluation requirements supplied by the researcher. The original assignment document is not included in this repository.

| Folder | Required contents |
|---|---|
| `data/` | Curated CSV, Excel, or similar extracts containing only the database records needed for the analysis. Downloading complete databases is unnecessary. |
| `experiment/` | Analyses that compare and connect the records in `data/`, including materials used to produce report visualizations. |
| `skill/` | Instructions that the report-writing AI must read. Any AI model may help create this skill. |
| `report/` | Final report file in DOCX or PDF format, free layout, no more than 20 pages. |

**Authoring requirement:** Solar Pro4 must read the committed `skill/`, `data/`, and `experiment/` materials and alone write or revise the final file in `report/`. Other assistants may curate inputs or inspect the output, but must not edit the report. A terminal response or an outline is not the final report. Solar Pro4 may also copy the finished file for separate submission.

The selected extracts are in `data/database/` and `data/source/`; the database connection map, comparisons, decision analyses, and figure assets are in `experiment/`. The report must explain which source records were extracted, how they were linked, what the analyses show, and the limits of each inference.

Project-specific scientific scope, evidence interpretation, and formatting preferences are in `REPORT_BRIEF.md` and `SKILL.md` in this folder; they are separate from the folder requirements above.
