# Final revision audit, 2026-12-21

Applied the supplied five-page instruction for the 15-page report to source-linked inputs and validation, without editing the report. The existing report files are local untracked outputs and are not included in this change.

- Verified Norris Methods in the saved original PDF: -20 and +20 are inclusive additive boundaries. Added one shared classification function and generated classification values in the factor table and findings. The published -115 discrepancy remains.
- Verified the five BMD10 source rows and all confidence limits; linked the fipronil comparator interval explicitly. Verified seven UniProt accessions across 21 Reactome rows. The existing DB join and pathway tables remain the source of exact IDs and assay scope.
- Confirmed Giddings PMID 26762236 abstract: 1.4–1.6-fold synergistic LC50 change and up to 3.2-fold additional PBO toxicity are separate contributions. Existing NEW13/14, EPA and psychiatric inputs remain within their original evidence scope.
- Added concise revision notes, hash-linked in the manifest. No new studies, fixed figure quota, or extra mandatory chapters were introduced. About 15 pages remains the editing goal; 20 pages remains the submission maximum.
- Added caption-local image relationship and placeholder checks, known Norris misclassification checks, per-finding review output and DOI-master mismatch warnings. Semantic coverage, author-year citation mapping, full BMD display, image meaning, PDF layout and legibility still require Solar's documented review. A nearby-image match is structural evidence, not a proof that the correct plot is shown.

Validation: `build_final_findings.py`, `build_report_input.py`, `check_report_input.py`, and `check_data_integrity.py` completed successfully. The input package retains 26 findings, eight figures and five table options. The revision checker correctly rejects the current local DOCX for sign-only Norris interpretation, +8.3 labelled synergistic, a bracketed figure placeholder, and a Figure 4 caption without a nearby image. The scientific report must be revised by Solar before submission.

Use `git log -1` for the exact revision commit. Run `check_report_pipeline.py` on Solar's newly generated DOCX/PDF; input validation does not certify that future report.
