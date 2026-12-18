# Assignment criteria and current evidence status

This status note tracks the course rubric. It does not predict a grade. The rubric source is the supplied `최종 제출물.hwpx`, outside this repository.

| Area | Current state | Limit or next action |
|---|---|---|
| GitHub and reproducibility | The repository contains `data/`, `experiment/`, `skill/`, and `report/`. Local scripts regenerate the crosswalk, figure, candidate summary, and PDF. | Verify the uploaded commit and rerun from a clean clone before submission. |
| Database breadth | PubChem and ChEMBL focus records are saved as raw JSON snapshots. Curated workbooks include additional database reviews. | The raw snapshots cover only selected records. They do not reconstruct every curated workbook field. |
| Cross-database links | CAS/CID/InChIKey joins are verified for three focus chemicals. ChEMBL activities provide single-chemical screening context. | A causal protein or pathway link to a binary outcome remains unverified. |
| Visualization | A reproducible four-panel mixture comparison figure and evidence tables are included. | Preserve units, mixture ratios, n, SE, and source labels. |
| Skill and report | The OpenCode and project skills have the same instructions. The English PDF and generator are in `report/`. | Visually inspect the final PDF and verify bibliography and table of contents after each regeneration. |
| Human or psychiatric outcomes | Human-target single-chemical assays and a rat offspring co-exposure study are discussed separately. | No verified human binary-mixture psychiatric or addiction outcome is included. |
| Mixture interpretation | Symington 2011 measured both focus pairs in rat-brain synaptosomes. One glutamate endpoint is less-than-additive at p<0.05; none of the four endpoints is verified as super-additive. | Do not present nonsignificant departures as proof of additivity or claim synergy for the focus pairs. |

The user retains final pair selection. These two pairs were chosen for direct comparability in one study, not because a synergistic result was known.
