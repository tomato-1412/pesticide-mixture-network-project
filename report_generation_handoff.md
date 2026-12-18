# Report generation handoff

In OpenCode (or Solar Pro4), open this repository and invoke `@pesticide-mixture-report`. The root `opencode.json` registers `./skill` automatically, and `skill/pesticide-mixture-report/SKILL.md` contains the complete, self-contained workflow.

To reproduce all offline data exports, network analysis, 6 matplotlib figures, and the final English PDF report in one command:

```bash
python -m pip install -r requirements.txt
python experiment/scripts/run_all.py
```

The generated PDF (`report/pesticide_mixture_network_report.pdf`) uses dynamic CSV/JSON data binding and ReportLab `multiBuild()` for guaranteed-accurate Table of Contents page numbers. All source links and evidence boundaries (including abstract-only verification flags for Hirano 2023, Mandhane & Chopde 1997, and Kakko 2000) are preserved directly in the committed datasets.
