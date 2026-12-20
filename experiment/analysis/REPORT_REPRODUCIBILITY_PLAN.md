# Fixed report generation plan

Source instruction: user-provided report reproducibility PDF (2026-12-21). Preserve the four repository folders and research scope. Solar Pro4 alone authors scientific interpretation and conclusion. Older reports and their prose are not generation inputs.

## Layout decision

Freeze the existing seven top-level body sections and Results A/B/C. Use exactly four prepared PNGs in physical order FIG_E, FIG_B, FIG_G, FIG_F, with sequential Figure 1–4 captions, and exactly two editable source-backed tables in order: Khan CI and EPA subgroup comparisons. This follows the latest local report's display placement while repairing its out-of-order figure numbers. Reuse the current inputs and avoid new literature or displays.

Solar supplies fresh prose for named slots. A deterministic assembly tool inserts the fixed displays, captions and source-backed table cells. The assembly code contains no scientific discussion or conclusion. The final validator checks actual DOCX display identities, order, numbering, table data and rendered PDF layout in addition to the existing scientific checks.

## Evidence and gates

Baseline: current untracked 14-page DOCX/PDF reports pipeline `PASS` although its figure numbers appear 2, 1, 4, 3. Preserve these files as user work; do not use them as an input for fresh generations. New layout validation must reject that order and accept a canonical output. Data integrity and manifest checks must continue to pass.

After implementation, commit the pipeline to `main`, then attempt three independent Solar Pro4 runs from the same clean commit with isolated output directories. Record model ID, environment, commit and input hashes, output hashes, validator result and any blocker. Only report three-run reproducibility as passed if all three actual DOCX/PDF pairs pass.
