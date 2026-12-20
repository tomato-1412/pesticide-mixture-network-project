# Report input and renderer validation

Base repository HEAD before this pipeline work: `2a085673132c44180a19d3438c1377898cbb10a0`. Source hashes are recorded in `manifest.json` with text line endings canonicalized to LF; this allows the same hash checks on a clean Windows checkout. The package was built with Python 3.14.7, dependencies pinned in `experiment/requirements-report.txt`, and Microsoft Word 16 for PDF export.

| Step | Command or method | Result |
|---|---|---|
| Analysis | `build_selection_screen.py`, `build_connection_tables.py`, `build_final_findings.py`, `build_report_figures.py` | PASS: 111 workbook cases, 29 two-ingredient cases, 9 normalized pairs, 35 numeric evidence rows, 13 Reactome IDs and seven rebuilt A–G images. |
| Package | `python experiment/scripts/build_report_input.py` | PASS: 25 atomic findings, eight figure options, four table options and a source-hash manifest. |
| Input validation | `python experiment/scripts/check_report_input.py` | PASS: core IDs, source paths/hashes, DOI/NEW references, table columns and image dimensions resolved. |
| Renderer smoke test | Clearly labelled technical fixture in the OS temporary directory; `render_solar_report.py ... --smoke-test` | PASS: one embedded figure, one indexed table, one verified citation; Microsoft Word produced a two-page PDF. The fixture is **not** a Solar-authored report. |
| Final report content | `check_report_pipeline.py` on the technical fixture | Expected FAIL: no scientific body. Other input, figure and PDF-page checks passed. |
| Final Solar report | New Solar-authored Markdown → DOCX/PDF with this pipeline | NOT RUN: Solar has not supplied a new manuscript after this pipeline was built. |
| Clean checkout | Detached worktree at commit `2ae990d39f94a9868660651b97b5b1d54a6680d8`: `check_report_input.py`, `build_report_input.py`, `check_report_input.py` | PASS before and after rebuild. Generated text differs only by Windows working-tree line endings; normalized content is identical. Test worktree was removed. |

The earlier 32-page, zero-figure DOCX supplied outside the repository is a failed prior output, not a renderer test fixture or a source for findings. No final report was authored or modified by Codex. Source-value and scientific-meaning review remains a manual gate after rendering.

## 2026-12-20 input refinement

The rebuilt package contains 26 findings, eight figure options, five table options and five institutional source records alongside 24 verified papers. `build_report_input.py` and `check_report_input.py` passed. A technical Markdown fixture confirmed that the renderer makes a distinct title page and resolves EPA and ChEMBL citations; `check_report_content.py` found no cover failure and correctly reported the fixture's absent scientific content. A new Solar-authored final report has not been generated in this refinement.

## Automatic finalization check

`finalize_solar_report.py` passed a technical fixture through rendering, content, visual, input and page-limit checks, then published its DOCX/PDF and validation records to a temporary output directory. The 2026-12-20 Solar draft was also tested: direct rendering made 23 pages, and the new finalizer correctly stops before replacing final files because the draft contains placeholder database IDs and a duplicated manual reference section. Solar must revise that draft and rerun the finalizer; this technical fixture is not a final scientific report.
