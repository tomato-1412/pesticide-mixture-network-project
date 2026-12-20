# Research input validation

The research inputs were last regenerated and checked on 2026-12-20. The commands below validate the source material that Solar Pro4 may use while writing the final DOCX directly; they do not create or approve a report.

| Step | Command | Recorded result |
|---|---|---|
| Pair selection | `python experiment/scripts/build_selection_screen.py` | 111 source cases, 29 two-ingredient cases, nine normalized pairs. |
| Database connections | `python experiment/scripts/build_connection_tables.py` | 21 Reactome rows and 13 pathway IDs. |
| Evidence summary | `python experiment/scripts/build_final_findings.py` | 35 numeric evidence rows. |
| Prepared figures | `python experiment/scripts/build_report_figures.py` | Seven figures regenerated from source-bound inputs. |
| Report input package | `python experiment/scripts/build_report_input.py` | 26 findings, eight figure options, five table options. |
| Source integrity | `python experiment/scripts/check_data_integrity.py` | Passed. |
| Report input integrity | `python experiment/scripts/check_report_input.py` | Passed, including source paths, hashes and table columns. |

The report itself must be created and revised by Solar Pro4 in `report/`. No final DOCX is present in this repository revision. Earlier renderer experiments are retained in Git history, not as the current workflow.
