# Report brief: selected mixtures and evidence-based decision

This is the researcher's current instruction for any AI asked to write the report. The selected axes are (A) deltamethrin or permethrin + fipronil and (B) pyrethrins + PBO. Do not ask the researcher to select pairs again. A request to write the report authorizes creating the new document immediately, even when an older PDF already exists in `report/`.

**Required deliverable:** Create `report/selected_mixture_decision_report.hwpx`, or `report/selected_mixture_decision_report.docx` if HWPX generation is not supported. Verify that the editable file exists and contains the completed report before responding. A terminal explanation, outline, or old PDF is not the deliverable. A PDF export may accompany the editable file.

## Document format

Follow **Hancom Office Hangul (한컴오피스 한글)** conventions: **Batang (바탕) font**, **11 pt body text**, **160% body line spacing**, and **Hangul's default page margins (기본 여백)**. Preserve these settings when exporting to PDF or preparing another editable format. Check the rendered document for consistent paragraphs and readable tables, captions, and references.

## Central question and narrative

For each selected axis, explain: **I selected this combination → I suspect an enhanced or otherwise important interaction because of these measured results → these identified structures and functional groups act at these targets → these target effects can lead to these measured biological outcomes and, where supported, disease or genetic consequences → therefore this combination deserves this specific priority for exclusion, restriction, selection, or further testing.**

Use the existing `data/claim_ledger.csv` as the starting audit and update it against primary sources. Its `functional_group` and `structure_source_url` columns make the chemical-structure step explicit. Provide a compact evidence table for each arrow. Label it `direct mixture result`, `single-chemical evidence`, `database annotation`, `mechanistic hypothesis`, or `not yet verified`. Evidence may support strong disease or genetic claims; do not forbid them categorically. Match the wording to the actual study design and distinguish genetic susceptibility, expression changes, DNA damage, and induced mutation.

## Required evidence checks

1. **Axis A:** Verify Hirano 2023 full text (`10.1016/j.tox.2023.153687`), including pair-specific concentrations, combination-index results, cell model, sample size, uncertainty, and tested mitochondrial/proteolytic events. Explain separately what shows synergy and what proposes its mechanism. Fipronil is not in the class product sheet.
2. **Axis B:** Explain that pyrethrins+PBO is an exact class ingredient pair (C-082–C-090), but the 1:4 product ratio differs from Norris 2021's approximately 1:1250 applied-mass condition. Show the 24-hour mortality increase and 1-hour knockdown decrease, the study's co-toxicity rule, and its inconsistent printed -115 value. Treat Kakko 2000 rat ATPase findings as separate neural evidence. Test the CYP-inhibition explanation against actual pair-specific evidence before calling it the cause.
3. **Structure and pathways:** Verify identities and functional groups for each component. Link each proposed target to a direct record and distinguish human assays from insect or rodent experiments. A network edge or shared disease gene alone is insufficient for a causal chain.
4. **Decision:** Give each axis its own evidence-calibrated recommendation and state the application: classroom product ingredient policy, exposure management, or research priority. Do not equate insect efficacy with human disease risk. Explain which missing experiment could change the recommendation.

## Repository entry points

`skill/pesticide-mixture-report/SKILL.md` contains the operating rules. `data/source/` is the class input. `data/literature/` holds literature audits. `experiment/input/` contains transcribed mixture values. `data/database/` contains chemical, target, and exposure records. `report/pesticide_mixture_network_report.pdf` and `report/generate_report.py` reflect the previous report structure. Their existence does not block replacement. When asked to write the report, build the claim ledger and new outline during that task, then create the complete new document. Rewrite the old generator if using it, or create a new document workflow. The researcher has already approved the selected scope; no additional outline approval is required.
