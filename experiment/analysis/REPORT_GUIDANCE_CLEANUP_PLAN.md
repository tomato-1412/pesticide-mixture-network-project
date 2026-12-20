# Report guidance cleanup plan

Baseline: `check_data_integrity.py`, `check_report_input.py`, and `check_pyrethrins_pbo_factors.py` pass; local Markdown links have no broken relative targets.

1. Keep the four project-required figures consistent across the skill, assignment note, figure guide, and input README. Keep the other four optional.
2. Make the writing entry point favor a small number of decisive comparisons and actual database links. Separate report authoring from optional input regeneration.
3. Archive version-specific report revision history outside the current writing path. Replace `REVISION_NOTES.md` with a concise source-linked current checklist.
4. Regenerate the manifest hash and rerun the baseline checks, local-link check, and `git diff --check`. Do not change scientific source CSVs or report artifacts.
