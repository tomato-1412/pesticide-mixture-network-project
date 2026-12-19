# Assignment criteria and evidence status

> Historical assessment of the previous PDF, dated 2026-12-18. For the researcher's current selected-pair decision framework, use `REPORT_BRIEF.md` and `skill/pesticide-mixture-report/SKILL.md`. The `Complete` labels below refer to the previous deliverable, not to a newly written decision report.

Updated 2026-12-18 against `최종 제출물.hwpx`. All offline scripts, 6 matplotlib figures, skill instructions, and the final English PDF report are synchronized.

| Criterion | Status in Repository | Remaining Verification Note |
|---|---|---|
| **Database breadth (20 pts)** | **Complete:** PubChem (25 chemicals), ChEMBL (47 cross-class quantitative records + 95 audited human records), UniProtKB (20 human + 1 rat protein), Reactome, OECD AOP 442, CDC NHANES 2007–08, and PubMed. Covers class pesticides, PBO synergist, external pesticides, 4 antipsychotics, and 3 narcotics/stimulants. | ChEMBL returned no exact InChIKey hits for Imiprothrin, Metofluthrin, and Prallethrin; documented transparently. |
| **Database linkage (20 pts)** | **Complete:** `build_network_analysis.py` constructs a 4-layer directed NetworkX graph (`network_edges.csv`, `network_summary.json`) linking Chemicals → Targets/CYP & CES Enzymes → Reactome/AOP Pathways → Context Outcomes with explicit evidence tags. | Single-compound bioactivities and genetic annotations are kept distinct from causal mixture mediation. |
| **Visualization & readability (20 pts)** | **Complete:** 6 offline-reproducible matplotlib figures — Fig. 1 (4-layer network), Fig. 2 (ChEMBL pChEMBL heatmap + 95-record audit), Fig. 3 (10-study evidence matrix), Fig. 4 (Symington 2×2), Fig. 5 (Pyrethrins+PBO divergence & arithmetic audit), Fig. 6 (CES vs CYP clearance + NHANES co-detection). All report tables fit within A4 printable width (178 mm) with no duplicated tables. | Visually verify rendered PDF pages after any future edit. |
| **Skill-based reproducibility (20 pts)** | **Complete:** `skill/pesticide-mixture-report/SKILL.md` specifies exact execution order (`run_all.py`), canonical English CSVs, finalized two-axis conclusions, and QA rules. `report/generate_report.py` reads data dynamically and uses ReportLab `multiBuild()` for exact automatic TOC page numbers. | Final grading run uses Solar Pro4 reading `SKILL.md`, `experiment/`, and `data/`. |
| **Bonus: Psychiatric links & individual variability (20 pts)** | **Complete:** Integrates `SCN1A/SCN8A/GABRA1/SLC6A3/DRD2` disease annotations, antipsychotic/stimulant/opioid target overlap, `Fenvalerate + Haloperidol` context, and an explicit individual-susceptibility analysis (Hedges 2019 CES vs CYP clearance, CYP2D6/2C19/2B6/3A4/PON1 PGx, fetal/infant life stage, sex-specific rodent outcomes, NHANES 2007–08 exposure skew). Report kept compact (well under 20 pages). | Human-participant binary-mixture psychiatric causation remains unverified in public literature. |

## Core follow-up gate (if expanding further)

Obtain the subscription full-text PDF for **Hirano et al. 2023** (`10.1016/j.tox.2023.153687`) to replace `abstract-verified` placeholders with exact CI values, dose matrix, and sample sizes; similarly check full texts of `Mandhane & Chopde 1997` (`PMID 9357167`) and `Kakko 2000` (`PMID 10665420`).
