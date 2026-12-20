# Final data and analysis audit, 2026-12-20

**Historical audit.** The current report entry point is `../report_input/manifest.json`; its generated findings and indexes supersede this page as report input. Source corrections and validation history below remain useful.

Pre-change local HEAD was `0e136341054dedd6290756036bb5f0f741180131`; remote `main` was fast-forwarded to `3df08dca90e9e6ccd818d4f6e9b26a542ea6b50b` before edits. `git ls-files` was inspected. The older local, untracked DOCX was saved outside the repository at `C:/Users/DS/datamining/repo_untracked_backup_20261220/selected_mixture_decision_report.docx` before the fast-forward. The tracked DOCX is an earlier Solar Pro4 report and was not revised here.

## Authoritative result index

`integrated_research_findings.csv` is the current cross-topic claim index. Detailed values remain in the named source CSVs and original papers. `data/database/outcome_numeric_evidence.csv` is one endpoint per row and uses `NA` plus a reason when exact figure values are unverified. NEW01's printed current is called a density but shown in pA; no pA/pF conversion was made. NEW13 and NEW14 are component-only neural studies. The search audit records that their separate search query/date was not retained.

## Reproduction and checks

Run from the repository root with Python, openpyxl, and matplotlib:

```powershell
python experiment/scripts/build_selection_screen.py
python experiment/scripts/build_connection_tables.py
python experiment/scripts/build_final_findings.py
python experiment/scripts/check_pyrethrins_pbo_factors.py
python experiment/scripts/check_data_integrity.py
git diff --check
```

All six commands exited 0 on 2026-12-20. The local checker reported 111 source cases, 27 selected cases, 14 outcome records, 35 claims, 24 references, and 21 Reactome rows. The new builder reported 29 numeric rows, 9 normalized pairs, 8 product ratios and 13 distinct Reactome pathways. PBO occurs in 15/29 pair cases and 4/9 pairs. This is workbook frequency, not exposure prevalence. Fixed product concentration ratios span 1.75–4.2 PBO/pyrethrins; range rows are possible bounds only. The NaV and GABA-A Reactome ID sets do not intersect. Reactome annotations do not measure a mixture mechanism.

The four Norris simple-sum differences are −43.4, +11.1, −46.7 and +6.1 percentage points in source row order. The 10 µg, 1 h printed factor of −115 conflicts with −68.3 calculated from the printed means. The 1.53 to 0.30 ng/mg LD50 comparison is a separate dose-response result.

## Follow-up review of data and writing guidance

The 2026-12-20 follow-up expanded the numeric table from 29 to **35 rows** by including Norris's separate LD50 dose-response groups and Khan's four ratio/strain CI conditions. It corrected the pyrethrins-alone PBO dose to zero, the NEW01 control dose to zero, and NEW01's mouse-slice model label. Denominators are recorded as `n` for fractional human outcomes. The data inventory now distinguishes the initial twelve Europe PMC checks from the later two PubMed-verified component studies. The report skill was shortened to preserve the research question and source boundaries while allowing the author to choose a clear structure. The visual checker treats table width, paragraph length, and figure choice as review suggestions; the rendered 20-page course limit remains a failure condition.

The committed DOCX predates this audit. Solar Pro4 should revise it, render the delivered PDF *from that exact final DOCX*, and inspect the rendered pages. Run both report checkers, including `--rendered-pdf`, then manually compare the pivotal numerical and directional statements to `integrated_research_findings.csv`, `outcome_numeric_evidence.csv`, the DOI-linked sources, and the Norris input table. In particular check BMD10 versus CI, LD50 decrease, all four PBO factors, NEW13/14 as component-only evidence, and study-specific human denominators. A keyword check alone cannot validate meaning or prove that a PDF came from the delivered DOCX. The cover author convention remains `Author: Solar Pro4` per the current project skill; no human author name is invented.
