#!/usr/bin/env python3
"""Generate the final DOCX in report/ from committed data.

One caption per figure, no Hangul or process/self-reference text in the body, corrected
bibliographic references, and at most five columns per portrait table.
Typography target: Batang, 11 pt body, 160% body line spacing, Hangul default margins.
"""
from __future__ import annotations

from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = Path(__file__).resolve().parents[2]
FIG_A = ROOT / "experiment" / "figures" / "figure_a_bmd10.png"
FIG_B = ROOT / "experiment" / "figures" / "figure_b_mosquito_endpoints.png"
OUT = ROOT / "report" / "selected_mixture_decision_report.docx"

BODY_FONT = "Batang"
BODY_PT = 11
LINE_SP = 1.6
HEAD_PT = 13
SUB_PT = 11
MONO_PT = 9.5

MARGIN_LR = Cm(3.0)
MARGIN_TB = Cm(2.5)

ROW_SHADE = "F2F4F7"


def set_cell_shade(cell, hex_fill: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def set_repeat_header(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)


def add_run(paragraph, text: str, bold: bool = False, italic: bool = False,
            size: int = BODY_PT, font: str = BODY_FONT, color: str | None = None,
            underline: bool = False) -> None:
    r = paragraph.add_run(text)
    r.bold = bold
    r.italic = italic
    r.underline = underline
    r.font.size = Pt(size)
    r.font.name = font
    r._element.rPr.rFonts.set(qn("w:eastAsia"), font)
    r._element.rPr.rFonts.set(qn("w:ascii"), font)
    r._element.rPr.rFonts.set(qn("w:hAnsi"), font)
    if color:
        r.font.color.rgb = RGBColor.from_string(color)
    return r


def para(doc, text: str = "", align: WD_ALIGN_PARAGRAPH = WD_ALIGN_PARAGRAPH.JUSTIFY,
         space_after: int = 6, space_before: int = 0, line: float = LINE_SP,
         bold: bool = False, italic: bool = False, size: int = BODY_PT,
         font: str = BODY_FONT, color: str | None = None) -> None:
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(space_before)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = line
    if text:
        add_run(p, text, bold=bold, italic=italic, size=size, font=font, color=color)
    return p


def heading(doc, text: str, level: int = 1, size: int = HEAD_PT,
            space_before: int = 8, space_after: int = 3) -> None:
    p = doc.add_paragraph(style=f"Heading {level}")
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.keep_with_next = True
    sizes = {1: HEAD_PT, 2: SUB_PT}
    add_run(p, text, bold=True, size=sizes.get(level, size),
            color="1F3A5F" if level == 1 else "2A2A2A")
    return p


def numbered(doc, num: str, body: str, size: int = BODY_PT) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = LINE_SP
    pf.space_after = Pt(4)
    pf.left_indent = Cm(0.6)
    pf.first_line_indent = Cm(-0.6)
    add_run(p, f"{num} ", bold=True)
    add_run(p, body, size=size)
    return p


def dot_lead(doc, lead: str, body: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = LINE_SP
    pf.space_after = Pt(4)
    add_run(p, "• ", bold=True)
    add_run(p, lead, bold=True)
    add_run(p, body)
    return p


def caption(doc, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(2)
    pf.space_after = Pt(8)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = LINE_SP
    add_run(p, text, italic=True, size=SUB_PT, color="333333")
    return p


def make_table(doc, headers: list[str], rows: list[list[str]],
               col_widths: list[Cm | None] | None = None) -> None:
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    table.autofit = False
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        set_cell_shade(hdr[i], "1F3A5F")
        p = hdr[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.space_before = Pt(1)
        add_run(p, h, bold=True, size=SUB_PT, font=BODY_FONT, color="FFFFFF")
    set_repeat_header(table.rows[0])
    for r_idx, row in enumerate(rows):
        cells = table.add_row().cells
        for c_idx, val in enumerate(row):
            if r_idx % 2 == 1:
                set_cell_shade(cells[c_idx], ROW_SHADE)
            p = cells[c_idx].paragraphs[0]
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
            p.paragraph_format.line_spacing = 1.15
            add_run(p, val, size=BODY_PT)
    if col_widths:
        for i, w in enumerate(col_widths):
            if w is not None:
                for row in table.rows:
                    row.cells[i].width = w
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


def hr(doc) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "B0B6C0")
    pbdr.append(bottom)
    pPr.append(pbdr)
    return p


def image_block(doc, path: Path, width_cm: float, caption_text: str) -> None:
    if not path.is_file():
        raise FileNotFoundError(f"Figure file missing: {path}")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run()
    run.add_picture(str(path), width=Cm(width_cm))
    caption(doc, caption_text)


def note(doc, text: str) -> None:
    para(doc, text, size=MONO_PT, italic=True, color="555555", space_before=2, space_after=6)
    return None


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = BODY_FONT
    normal.font.size = Pt(BODY_PT)
    rPr = normal.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia"):
        rFonts.set(qn(a), BODY_FONT)
    pf = normal.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = LINE_SP

    for section in doc.sections:
        section.left_margin = MARGIN_LR
        section.right_margin = MARGIN_LR
        section.top_margin = MARGIN_TB
        section.bottom_margin = MARGIN_TB

    # ---- Title block (neutral, no process claims) ----
    title = doc.add_paragraph(style="Title")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(2)
    title.paragraph_format.line_spacing = 1.1
    add_run(title, "Selected Insecticide-Mixture Decision Report", bold=True, size=15, color="1F3A5F")
    subtitle = doc.add_paragraph(style="Subtitle")
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.paragraph_format.space_after = Pt(2)
    subtitle.paragraph_format.line_spacing = 1.1
    add_run(subtitle, "Deltamethrin or Permethrin + Fipronil   \u00b7   Pyrethrins + Piperonyl Butoxide", italic=True, size=SUB_PT, color="555555")

    # ---- 1. Methods and data sources ----
    heading(doc, "1. Methods and data sources", 1)
    para(doc,
         "This report examines two researcher-selected insecticide pairs. It is written from the committed "
         "repository files: the skill folder, skill/ASSIGNMENT_CRITERIA.md, the data folder, the experiment folder, and `experiment/figures/`. No external network analysis or earlier broad-extract figures were used. The report follows "
         "the required argument order: observed mixture result first, then biological pathway context, then human-health "
         "context, then the conditional decision for the stated use setting. Direct mixture results, single-chemical "
         "experiments, human observational or clinical context, database annotations, and hypotheses are kept separate.")

    heading(doc, "1.1 Database source roles and limits", 2)
    dot_lead(doc, "PubChem — ",
             "identity and structural record role. PubChem supplied the selected ingredient identity, CAS, PubChem "
             "CID, and InChIKey where available. It was used to establish that the five selected components are the same "
             "molecular or extract identity records across sources, and to record structural groups as descriptions, not "
             "as proven target-engagement evidence. PubChem was not downloaded in full; only the selected CAS/CID "
             "records were retrieved and checked.")
    dot_lead(doc, "ChEMBL — ",
             "assay and activity record role. ChEMBL supplied compound-to-activity links for the selected chemicals, "
             "including assay identifiers, assay-system descriptions, target records, and metric values (IC50, Potency). "
             "The focus assay audit distinguished a housefly membrane assay from a recombinant human GABA-A binding assay "
             "for fipronil, and a broad inhibitors-and-substrates CYP3A4 screen from a separate activators screen for PBO. "
             "ChEMBL was used to qualify what each datum does and does not show; empty activity fields in the link map "
             "mean no exact retained assay, not an absent effect.")
    dot_lead(doc, "UniProt — ",
             "protein/gene context role. UniProt supplied the selected gene/protein annotations, pathway context, and "
             "disease-count context for NaV and GABA channel subunits, esterases, and CYP3A4. These annotations describe "
             "inherited variants or protein function; they were used as susceptibility/context only. No selected binary "
             "mixture was tested against these exact genes or pathways, and gene-disease annotations do not establish a "
             "mixture-caused disease or mutation outcome.")
    dot_lead(doc, "Primary studies and supplied class data — ",
             "Hirano et al. 2023 (DOI 10.1016/j.tox.2023.153687) and Norris and Bloomquist 2021 "
             "(DOI 10.3390/insects12020154) provide the direct binary endpoints. The supplied class workbook "
             "data/source/class_pesticide_ingredients.xlsx and its selected extract data/source/selected_class_cases.csv "
             "provide the exact pyrethrins+PBO ingredient co-occurrence and the 1:4 product mass-percent ratio for case "
             "C-083. The California DPR fipronil review and the ATSDR pyrethrins/pyrethroids profile provide single-"
             "chemical or class health context; Horton et al. 2011 provides observational PBO/permethrin context. None "
             "is direct human disease evidence for either selected binary mixture.")

    heading(doc, "1.2 Cross-database joining method", 2)
    para(doc,
         "The selected pairs were joined across databases using exact molecular identity where it exists and extract-level "
         "matching where a single exact structure does not exist. The join chain is:")
    numbered(doc, "(1)",
             "selected class ingredient name and CAS to PubChem CID and, where defined, InChIKey "
             "(selected_chemical_crosswalk.csv; claim_ledger.csv);")
    numbered(doc, "(2)",
             "PubChem CID to ChEMBL compound identity, then to activity, assay, and target/gene records where an exact "
             "retained activity exists (cross_database_link_map.csv; focus_assay_audit.csv);")
    numbered(doc, "(3)",
             "target/gene record to UniProt protein and gene context (selected_target_context.csv).")
    para(doc,
         "Exact joins: deltamethrin, permethrin, fipronil, and PBO each have an exact InChIKey identity match between "
         "PubChem and ChEMBL. Non-exact joins and caveats: pyrethrins is a botanical multi-ester extract; PubChem "
         "represents the Pyrethrin I/II pair and ChEMBL stores the extract without one exact structure key, so no single "
         "molecular structure or exact ChEMBL molecule is assigned to the whole extract. Two assay identity corrections "
         "were applied: fipronil 2.3 nM is from housefly neuronal membranes despite a human target mapping and was "
         "excluded from the human potency range; fipronil 33 nM is a recombinant human GABA-A EBOB binding IC50 and is "
         "retained only as single-chemical human binding context. The PBO 501.2 nM value is active in a CYP3A4 "
         "inhibitors-and-substrates screen but Not Active in a separate activators screen, so it is retained as screening "
         "context, not as proof of inhibition or mixture mediation.")
    para(doc,
         "These are methods tables; they do not themselves establish a mixture mechanism, a human experiment, or a disease "
         "outcome. Target mapping is distinct from the assay organism and from any direct mixture observation. For "
         "example, fipronil's human target record does not make the housefly 2.3 nM assay a human result, and a ChEMBL "
         "target link does not make NaV or GABA-A the demonstrated mediator of the Neuro-2a combination index.")

    heading(doc, "Table 1. Cross-database link for the five selected components", 2)
    make_table(doc,
               ["Ingredient", "CAS", "PubChem CID", "ChEMBL identity join", "Retained activity / UniProt context"],
               [
                   ["Deltamethrin", "52918-63-5", "40585", "Exact InChIKey to CHEMBL1593566",
                    "No exact retained activity in the audit; NaV context via SCN1A (P35498) and SCN8A (Q9UQD0) — not a pair-specific target test."],
                   ["Permethrin", "52645-53-1", "40326", "Exact InChIKey to CHEMBL1525",
                    "No exact retained activity in the audit; NaV context via SCN1A (P35498) and SCN8A (Q9UQD0) — not a pair-specific target test."],
                   ["Fipronil", "120068-37-3", "3352", "Exact InChIKey to CHEMBL101326",
                    "33 nM IC50, recombinant human GABA-A α1β3γ2 EBOB binding (activity 12563718). 2.3 nM housefly membrane assay (activity 1448338) excluded from human range. UniProt: GABRA1 P14867, GABRB3 P28472 — binding context only."],
                   ["Pyrethrins", "8003-34-7", "60202781", "Extract; no exact structure join to CHEMBL2108766",
                    "ChEMBL stores PYRETHRUM EXTRACT without one exact structure key; do not assign one structure or one exact ChEMBL molecule to all constituents. Sodium-channel class context; multiple ester constituents."],
                   ["Piperonyl butoxide", "51-03-6", "5794", "Exact InChIKey to CHEMBL1201131",
                    "501.2 nM Potency, human CYP3A4 inhibitors-and-substrates screen (activity 5066653); same value Not Active in activators screen (5001792); 3000 nM IC50 in patent assay context (17706609). UniProt CYP3A4 P08684 — screening context only; not binary mediation."],
               ],
               col_widths=[Cm(2.5), Cm(2.0), Cm(1.7), Cm(3.4), Cm(6.4)])
    note(doc,
         "Reading guide: the CAS → CID/InChIKey → ChEMBL compound/activity/assay → target/gene → UniProt chain is an "
         "identity and context join, not an experimental mechanism. A database target record, activity number, or gene "
         "annotation was not used as a human experiment or a mixture mechanism.")

    # ---- 2. Exposure comparability (compact, 5 columns) ----
    heading(doc, "2. Exposure comparability across settings", 1)
    para(doc,
         "The selected pairs appear in several settings that are not equivalent. The table keeps product percentages, "
         "mosquito applied mass, cell nominal molarity, and rat synaptosome nominal concentration separate. The same "
         "ingredient names can appear in different ratios, formulations, and exposure routes, so numeric comparisons are "
         "only valid within the stated setting.")
    make_table(doc,
               ["Setting", "Pair", "Component 1", "Component 2", "Ratio basis and endpoint context"],
               [
                   ["Class sheet", "A: deltamethrin or permethrin + fipronil", "Deltamethrin or permethrin", "Not co-listed",
                    "No class-product exposure attributable to axis A; fipronil is absent from the class sheet."],
                   ["Hirano 2023", "Deltamethrin + fipronil", "1–100 µM each", "Equal amount at each level",
                    "Nominal molar 1:1; mouse Neuro-2a, in vitro; 24 h cell viability. External and internal human exposure not measured."],
                   ["Hirano 2023", "Permethrin + fipronil", "1–100 µM each", "Equal amount at each level",
                    "Nominal molar 1:1; mouse Neuro-2a, in vitro; 24 h cell viability. External and internal human exposure not measured."],
                   ["Class case C-083", "B: pyrethrins + PBO", "Pyrethrins 0.1%", "PBO 0.4%",
                    "Product mass-percent ratio 1:4; ingredient list, not delivered dose. Actual application and internal exposure unknown."],
                   ["Norris 2021", "Pyrethrins + PBO", "≈1.6 ng/insect", "2 µg/insect",
                    "Topical applied-mass ratio ≈1:1250; adult female Aedes aegypti; 1 h knockdown and 24 h mortality. Not the same as the class-product mass fraction or a human dose."],
                   ["Norris 2021", "Pyrethrins + PBO", "≈1.6 ng/insect", "10 µg/insect",
                    "Topical applied-mass ratio ≈1:6250; adult female Aedes aegypti; 1 h knockdown and 24 h mortality. PBO alone is highly toxic at this dose; factor discrepancy at 1 h."],
                   ["Kakko 2000", "Pyrethrin + PBO", "0.1–10 µM pyrethrin (100 µM high)", "0.4–40 µM PBO (400 µM high)",
                    "Nominal molar concentration 1:4; rat cerebral synaptosomes, in vitro; total ATPase activity. Same 1:4 number as C-083, but molar concentration, not product mass or human exposure."],
               ],
               col_widths=[Cm(2.1), Cm(2.9), Cm(2.4), Cm(2.4), Cm(6.2)])
    note(doc,
         "Two ratios in axis B share the same 1:4 number for different reasons: C-083 is a product mass-percentage ratio "
         "(0.1% pyrethrins to 0.4% PBO); Kakko 2000 is a nominal molar concentration ratio in rat synaptosomes. They are "
         "not the same exposure metric. Norris 2021's tested condition is about a 1:1250 applied-mass ratio at 2 µg PBO, "
         "far from the product's 1:4 ratio.")

    # ---- 3. Axis A ----
    heading(doc, "3. Axis A — Deltamethrin or permethrin + fipronil", 1)

    heading(doc, "3.1 Why this pair was selected", 2)
    para(doc,
         "The selected axis A pair is deltamethrin + fipronil or permethrin + fipronil as literature-derived cell-"
         "neurotoxicity pairs. Fipronil is not in the supplied class ingredient sheet, so axis A is not a class product "
         "mixture. Hirano et al. 2023 designed 1:1 nominal molar pairs in mouse Neuro-2a cells and reported a combination "
         "index (CI) below 1 at most measured effect levels for 24-hour WST-8 cell viability. The report therefore follows "
         "the outcome-first chain: observed binary result, possible target pathway, biological and human-health relevance, "
         "and a conditional decision.")

    heading(doc, "3.2 Directly measured binary result and interaction measure", 2)
    numbered(doc, "Model and endpoint — ",
             "Mouse Neuro-2a neuroblastoma cells; 24-hour exposure; WST-8 cell-viability endpoint (Methods 2.1, 2.5, "
             "Fig. 5). At least three independent experiments are stated for the study's quantitative data (Methods 2.8).")
    numbered(doc, "Doses and ratio — ",
             "Each chemical alone and equal amounts of permethrin+fipronil or deltamethrin+fipronil; Methods 2.5 lists "
             "1, 3, 10, 30, and 100 µM of each test compound or equal amounts of the pair. This is a 1:1 nominal molar "
             "pair design, not a class-product formulation or a measured internal dose.")
    numbered(doc, "Interaction measure — ",
             "The authors calculated CI with CompuSym (Methods 2.7; Fig. 5C-D) and report CI < 1 at most plotted effect "
             "levels, with apparently stronger synergy at lower concentrations. Exact numeric CI values and CI uncertainty "
             "intervals are not tabulated in the accessible text, so they are not reproduced here. The Fig. 5 significance "
             "marks compare treatments with vehicle control, not an independent statistical test of CI < 1.")
    numbered(doc, "BMD10 — ",
             "Table 2 reports BMD10, BMDL10, and BMDU10 (µM). The mixture BMD10 values are lower than fipronil alone, "
             "but their 95% confidence limits overlap fipronil alone. BMD ranking alone is therefore insufficient to claim "
             "mixture superiority over fipronil; the CI analysis is the basis cited for the cell-endpoint interaction claim.")
    numbered(doc, "Comparator system — ",
             "Khan et al. 2013 provides a different-system comparison: deltamethrin+fipronil in laboratory-susceptible "
             "houseflies gave CI 3.88 at one 1:1 mortality condition but CI 0.39 at the tested fipronil:deltamethrin "
             "1:6.79 ratio (Table 2 of that study). That result does not contradict the cell data; it shows that the "
             "interaction direction depends on model, endpoint, and ratio, so a blanket 'always synergistic' claim is not "
             "supported.")

    image_block(doc, FIG_A, 15.0,
                "Figure 1. Mouse Neuro-2a 24 h cell-viability BMD10 and BMDL10–BMDU10 (µM). "
                "Single chemicals: permethrin 9.20 [1.03–25.06], deltamethrin 5.62 [0.83–24.43], "
                "fipronil 0.47 [0.35–3.10]. Pairs (equal amounts): permethrin+fipronil 0.41 [0.31–0.90]; "
                "deltamethrin+fipronil 0.38 [0.29–0.96]. "
                "Source: Hirano et al. 2023 Table 2, DOI 10.1016/j.tox.2023.153687. "
                "Limit: the BMD interval plot does not by itself test CI < 1 or establish human hazard; CI is the basis "
                "cited for the cell-endpoint interaction claim, and fipronil-alone confidence limits overlap the pair "
                "estimates.")

    heading(doc, "3.3 Possible target pathway with its evidence level", 2)
    dot_lead(doc, "Distinct single-chemical pathways — ",
             "Pyrethroids are described by voltage-gated sodium channel (NaV) actions and fipronil by GABA receptor "
             "actions. These are plausible neural-pathway descriptions drawn from PubChem structural context and ChEMBL "
             "target context (SCN1A/SCN8A; GABRA1/GABRB3), not from a demonstrated mediator within this binary assay.")
    dot_lead(doc, "Single-chemical key-event assays — ",
             "Hirano 2023 measured mitochondrial membrane potential, autophagy markers, and proteasome activity after "
             "single-chemical exposure (Table 1; Figs. 2-4; generally 100 µM for 24 h). The authors used overlapping "
             "key-event patterns to select pairs for the later viability experiment. The key events were not measured as "
             "mediators of the binary CI, and pair-specific rescue or target perturbation was not shown.")
    dot_lead(doc, "Assay identity corrections — ",
             "Fipronil's 2.3 nM ChEMBL result is a housefly membrane EBOB binding assay despite a human target mapping "
             "and is excluded from the human potency range. Fipronil's 33 nM IC50 is a recombinant human GABA-A α1β3γ2 "
             "EBOB binding displacement assay; it is single-chemical binding context and does not prove a mixture "
             "mechanism.")
    dot_lead(doc, "Functional groups — ",
             "Claim-ledger structural statements (deltamethrin: cyclopropanecarboxylate ester, nitrile, aromatic ether, "
             "dibromovinyl; permethrin: cyclopropanecarboxylate ester, aromatic ether, dichlorovinyl; fipronil: "
             "phenylpyrazole, nitrile, sulfoxide, primary amino, trifluoromethyl) are PubChem-linked descriptions. A "
             "functional group does not itself prove target engagement, and no single group was shown to cause the mixture "
             "CI.")

    heading(doc, "3.4 Biological effect and human-health relevance", 2)
    dot_lead(doc, "Measured biological effect — ",
             "The directly measured result is cell viability interaction under specified in-vitro conditions (CI < 1 at "
             "most effect levels). This is a cell-model research finding, not a clinical symptom, disease, or mutation.")
    dot_lead(doc, "Single-chemical human context — ",
             "The California DPR fipronil review describes acute human exposure symptoms such as headache, dizziness, "
             "tremor, and seizure reports. These are fipronil-alone human-exposure context and must not be assigned to a "
             "deltamethrin or permethrin + fipronil outcome.")
    dot_lead(doc, "Class context — ",
             "The ATSDR pyrethrins and pyrethroids profile describes nerve sodium-channel effects and acute exposure "
             "neurological signs. It is mechanistic and health context, not pair-specific or dose-matched.")
    dot_lead(doc, "Evidence gaps — ",
             "A human psychiatric diagnosis or induced-mutation endpoint was not measured for this binary combination in "
             "the audited records. Cell viability cannot establish clinical disease, and gene-disease annotations describe "
             "inherited variants or protein function, not mutation caused by the mixture.")

    heading(doc, "3.5 Conditional decision", 2)
    para(doc,
         "Decision target: cell-model research priority and, where real combined use is found, cautious review of human "
         "neural effects. For the Hirano 2023 conditions, the directly measured Neuro-2a 24-hour viability CI below 1 "
         "supports prioritizing pair-specific neural testing. The stronger priority is to test the actual interaction at "
         "defined doses in a system that measures neural function, with target or rescue manipulation where feasible, and "
         "to compare realistic external and internal exposure. Because the supplied class sheet contains no fipronil, a "
         "real class product in these exact axes does not exist in this repository, so the present data do not support "
         "barring a classroom product. A restriction or exclusion decision would require real combined-exposure data, "
         "comparison with single agents, and an explicit neural-endpoint or exposure assessment. The human acute-exposure "
         "symptoms and gene-disease annotations are context only and are not asserted as binary-mixture outcomes.")
    note(doc,
         "Missing evidence: product or combined-use exposure data; internal dose; pair-versus-single neural function and "
         "concentration-response; target or rescue evidence for NaV/GABA mediation; confirmation that the "
         "mitochondrial/autophagy/proteasome key events mediate the CI. BMD ordering alone does not settle the question; "
         "interaction-model estimates and their uncertainty should be reported.")

    # ---- 4. Axis B ----
    heading(doc, "4. Axis B — Pyrethrins + piperonyl butoxide (PBO)", 1)

    heading(doc, "4.1 Why this pair was selected", 2)
    para(doc,
         "The selected axis B pair is pyrethrins + PBO, an exact co-listed ingredient pair in the supplied class cases "
         "C-082–C-090. Case C-083 records 0.1% pyrethrins and 0.4% PBO, a 1:4 product mass-percentage ratio. The exact "
         "eight rows are in data/source/selected_class_cases.csv. Norris and Bloomquist 2021 measured endpoint-dependent "
         "binary effects in adult female Aedes aegypti at 2 µg PBO per insect, with clearly opposite directions for two "
         "endpoints. Pyrethrins is a botanical multi-ester extract; it is not represented as one exact molecular "
         "structure.")

    heading(doc, "4.2 Directly measured binary results and interaction measure", 2)
    numbered(doc, "Model and endpoints — ",
             "Adult female Aedes aegypti; endpoints are 24-hour mortality and 1-hour knockdown, which are distinct and "
             "must not be merged into a single 'synergy' statement.")
    numbered(doc, "24-hour mortality at 2 µg PBO — ",
             "LD50 by Table 3: pyrethrins 1.53 ng/mg insect (95% CI 1.0–3.3; N=290) and pyrethrins+2 µg PBO 0.30 "
             "ng/mg insect (95% CI 0.19–0.44; N=210), a 5.1-fold ratio. At the configured endpoint, 24-h mortality was "
             "26.7% for the mixture versus expected 15.6% and a co-toxicity factor of +71.2, classified as synergistic "
             "by the study's screening threshold.")
    numbered(doc, "1-hour knockdown at 2 µg PBO — ",
             "Knockdown was 10.0% for the mixture versus 46.7% for pyrethrins alone and expected 53.4%, a co-toxicity "
             "factor of -81.2, classified as antagonistic by the same threshold. The same PBO dose increased later "
             "mortality but decreased early knockdown; the two outcomes are endpoint-specific.")
    numbered(doc, "10 µg PBO discrepancy — ",
             "The paper prints a co-toxicity factor of -115 for 1-hour knockdown at 10 µg PBO, but the published means "
             "and stated formula give -68.3. Both values indicate antagonism under the study threshold, but the printed "
             "and recomputed values differ, and the discrepancy is retained here. At 10 µg PBO, PBO alone is strongly "
             "toxic and the mortality co-toxicity factor is small (+8.2 printed, +8.3 recomputed).")
    numbered(doc, "Interaction metric caveat — ",
             "The co-toxicity factor is an author-defined screening threshold (greater than +20 synergistic, less than "
             "-20 antagonistic). It is not a pair-specific p value against the expected sum. Endpoint-specific p values "
             "against an additive prediction are not reported.")
    numbered(doc, "Separate rat neural evidence — ",
             "Kakko et al. 2000 reported greater total ATPase inhibition in rat cerebral synaptosomes for pyrethrin+PBO "
             "than for pyrethrin alone at a nominal 1:4 pair (approximately 15–60% inhibition with the combination versus "
             "approximately 15% with pyrethrin alone at lower concentrations; 85% versus 50% at 100 µM pyrethrin). The "
             "current record does not establish a formal pair-versus-additive statistical test, does not demonstrate that "
             "CYP inhibition caused the neural endpoint, and does not apply directly to the insect mortality endpoints.")

    image_block(doc, FIG_B, 15.0,
                "Figure 2. Adult female Aedes aegypti, pyrethrins ≈1.6 ng/insect plus 2 µg PBO per insect, "
                "topical application. Means ± reported SE. (a) 1-hour knockdown: pyrethrins 46.7%, PBO 6.7%, "
                "mixture 10.0%; expected simple sum 53.4%; co-toxicity factor -81.2 (antagonistic by the "
                "study threshold). (b) 24-hour mortality: pyrethrins 8.9%, PBO 6.7%, mixture 26.7%; expected "
                "simple sum 15.6%; co-toxicity factor +71.2 (synergistic by the study threshold). "
                "Source: Norris and Bloomquist 2021 Table 1, DOI 10.3390/insects12020154. "
                "Limit: the charts show endpoint-specific means and do not by themselves establish additivity "
                "significance or human neurotoxicity; the co-toxicity factor is a screening threshold, not a "
                "pair-specific p value, and the LD50 ratio is reported separately in the text.")

    heading(doc, "4.3 Possible target pathway with its evidence level", 2)
    dot_lead(doc, "Pyrethrins — ",
             "A multi-ester botanical extract with variable composition; constituent pyrethrins include cyclopropane-"
             "carboxylate ester groups. The extract is not one molecule; constituent proportions in class products and "
             "experiments differ.")
    dot_lead(doc, "PBO — ",
             "A structural inhibitor candidate with a 1,3-benzodioxole ring and ether chain. Human CYP3A4 assay results "
             "are qualified in the focus assay audit: 501.2 nM Potency is active in an inhibitors-and-substrates screen, "
             "but the same value is Not Active in a separate activators screen; 3000 nM IC50 comes from a patent assay "
             "context. This is single-chemical screening context and does not demonstrate that CYP inhibition caused either "
             "binary endpoint in mosquitoes or rats.")
    dot_lead(doc, "Separate mammalian neural context — ",
             "Kakko 2000's rat synaptosome ATPase result is separate neural evidence at a nominal 1:4 pair. It does not "
             "include a demonstrated additive-reference test and does not link CYP inhibition to the insect endpoints. "
             "Product formulations may differ.")
    dot_lead(doc, "Functional groups and target mediation — ",
             "PBO's methylenedioxy ring and ether chain and pyrethrins' ester groups are structural descriptions from "
             "PubChem-linked records. They do not by themselves prove target engagement or mediation of the measured "
             "binary outcomes.")

    heading(doc, "4.4 Biological effect and human-health relevance", 2)
    dot_lead(doc, "Measured biological effect — ",
             "The directly measured binary effects are increased 24-hour mosquito mortality and decreased 1-hour knockdown "
             "at 2 µg PBO, both endpoint-specific and both at the study's approximately 1:1250 applied-mass ratio. LD50 "
             "shift and the two co-toxicity factors are reported for mosquito efficacy under the tested conditions.")
    dot_lead(doc, "Human developmental context — ",
             "Horton et al. 2011 reported an association between prenatal airborne PBO exposure and lower 36-month mental "
             "development scores in a birth cohort. This is human observational context for PBO exposure; it is not a "
             "pyrethrins+PBO causal experiment and does not test the exact binary pair, so it is mentioned only as context, "
             "not as pair causation.")
    dot_lead(doc, "Evidence gaps — ",
             "No selected binary mixture outcome directly measures a human diagnosis or induced mutation. Insect mortality "
             "and rat ATPase results cannot be promoted to a human disease outcome. The class product's 1:4 ratio was not "
             "tested in the mosquito assay, and the mosquito assay's 1:1250 ratio is far from the product ratio.")

    heading(doc, "4.5 Conditional decision", 2)
    para(doc,
         "Decision target: mosquito efficacy testing versus human safety. For mosquito efficacy, the exact ingredient names "
         "co-occur in class cases and the 24-hour mortality increase at the studied ratio is a reasonable basis to consider "
         "testing the pair for mosquito efficacy. The 1-hour knockdown decrease at the same dose, however, means a single "
         "'synergy' label would be misleading; both endpoints must be evaluated for the intended purpose. If the goal is "
         "the class product's 1:4 formulation, the tested ratio does not match, so the priority is to retest C-083's "
         "actual formulation at 1:4 for both 1-hour knockdown and 24-hour mortality, ideally with PBO-alone and "
         "pyrethrins-alone controls and a predefined interaction criterion.")
    para(doc,
         "For human safety, the present data do not establish a class-product human disease outcome. A precautionary "
         "research or exposure priority can be justified when the evidence and uncertainty are stated, but a blanket "
         "exclusion of the class product is not supported by the current sources. Missing evidence includes the actual "
         "delivered dose and ratios for C-083, paired 1-hour and 24-hour results at the real formulation, PBO-alone "
         "effects, mosquito or rat pair-specific metabolic evidence and rescue, and human-relevant exposure and neural "
         "endpoints. The co-toxicity-factor discrepancy at 10 µg PBO should be resolved against the primary source.")
    note(doc,
         "Separate conclusions: insect efficacy is not a demonstrated human disease risk; rat ATPase and mosquito mortality "
         "are not human diagnoses. The Horton 2011 association and UniProt gene-disease annotations are susceptibility or "
         "context material, not binary-outcome evidence.")

    # ---- 5. Side-by-side decision table (3 columns, fits portrait) ----
    heading(doc, "5. Side-by-side decisions against the decision criteria", 1)
    para(doc,
         "The table applies the decision criteria to both axes. Each cell states the decision that the current evidence "
         "can support, not one beyond it.")
    make_table(doc,
               ["Decision", "Axis A: deltamethrin or permethrin + fipronil", "Axis B: pyrethrins + PBO"],
               [
                   ["Follow-up testing priority",
                    "Yes. Neuro-2a viability CI < 1 is reported, but real product/human exposure and mediating mechanism "
                    "are unconfirmed. Priority: pair-specific neural testing, concentration-response, target/rescue, and "
                    "realistic exposure comparison.",
                    "Yes. Both 24 h mortality increase and 1 h knockdown decrease were observed at the studied ratio, so "
                    "a formulation- and endpoint-specific retest is needed."],
                   ["Conditional selection for mosquito efficacy",
                    "Not assessable. No class product containing fipronil exists in the supplied sheet for this axis.",
                    "Reviewable. 24 h mosquito mortality increase is a reasonable basis to consider efficacy testing, but "
                    "C-083's 1:4 formulation must be retested. If early knockdown is the goal, the 1 h decrease is "
                    "unfavorable and must be assessed together."],
                   ["Restrict or exclude for human safety",
                    "Currently insufficient. Cell CI and single-chemical fipronil human symptoms do not establish real "
                    "combined-product hazard.",
                    "Currently insufficient. Mosquito mortality, rat ATPase, and a PBO observational study do not establish "
                    "a human disease outcome for the class formulation. Do not exclude on current data alone; data absence "
                    "is not automatic safety or automatic hazard."],
                   ["Strong disease or genetic claim",
                    "Currently insufficient. Gene-function annotations are context; a gene-mutation outcome was not caused "
                    "or measured for this mixture.",
                    "Currently insufficient. The human developmental association is PBO observational context, not a "
                    "pyrethrins+PBO causal test."],
               ],
               col_widths=[Cm(3.0), Cm(6.7), Cm(6.7)])
    note(doc,
         "Decision boundary reminder: follow-up testing priority, conditional selection for efficacy, and restriction/"
         "exclusion are distinct decisions. Restriction or exclusion requires the relevant formulation, exposure route, "
         "internal dose, and health endpoint evidence. Data gaps do not automatically mean safe or unsafe.")

    # ---- 6. Causal-validation checklist (3 columns) ----
    heading(doc, "6. Causal-validation questions still open", 1)
    para(doc,
         "The items below are open questions, not completed experiments. They mark the boundaries between observed results "
         "and untested transfer.")
    make_table(doc,
               ["Axis", "Open question", "What would be needed to strengthen the claim"],
               [
                   ["A", "Do NaV and GABA-A changes mediate the observed Neuro-2a CI?",
                    "Same concentration, single-agent, mixture, and vehicle groups with neural electrophysiology and "
                    "viability together; target perturbation or rescue before and after to compare interaction estimates."],
                   ["A", "Do mitochondrial/autophagy/proteasome key events occur in the mixture and precede the viability "
                    "effect?",
                    "Time- and concentration-matched single and mixture measurements of cell function and viability; "
                    "pathway rescue with re-evaluation of the mixture effect."],
                   ["B", "Does PBO metabolic inhibition explain the opposite directions of 24 h mortality and 1 h knockdown?",
                    "At the actual 1:4 formulation and the study applied-mass ratio, single-agent, mixture, and vehicle "
                    "groups with 1 h and 24 h results, metabolic activity, and pyrethrin internal levels."],
                   ["B", "Does the class 1:4 product behave like the tested ≈1:1250 ratio?",
                    "Bioassay of C-083 or equivalent formulation at 1:4 with both 1 h knockdown and 24 h mortality, "
                    "matched internal doses, and PBO-alone control. Resolve the 10 µg co-toxicity-factor discrepancy."],
               ],
               col_widths=[Cm(0.9), Cm(6.6), Cm(8.9)])
    note(doc,
         "Design principle: comparison groups, endpoints, time, ratio, interaction criterion, and uncertainty estimation "
         "must be predefined. External applied dose and internal dose must not be conflated. Gene expression changes, DNA "
         "damage, germline mutation, and heritable mutation are distinct endpoints and should not be reported as one.")

    # ---- 7. References ----
    heading(doc, "7. References", 1)
    refs = [
        "Hirano et al. 2023. An adverse-outcome-pathway-based approach to assess the neurotoxicity by combined "
        "exposure to current-use pesticides. Toxicology 500:153687. DOI 10.1016/j.tox.2023.153687. "
        "Primary source for axis A: Neuro-2a 24 h viability, CI, BMD10. "
        "Author-posted CC BY full text checked 2026-12-19.",
        "Norris and Bloomquist 2021. Co-Toxicity Factor Analysis Reveals Numerous Plant Essential Oils Are Synergists "
        "of Natural Pyrethrins against Aedes aegypti Mosquitoes. Insects 12:154. DOI 10.3390/insects12020154. "
        "Primary source for axis B: mosquito 24 h mortality and 1 h knockdown; LD50 and co-toxicity factors.",
        "Khan et al. 2013. Insecticide Mixtures Could Enhance the Toxicity of Insecticides in a Resistant Dairy "
        "Population of Musca domestica L. PLOS ONE 8:e60929. DOI 10.1371/journal.pone.0060929. "
        "Comparator system for axis A: different CI direction by ratio and model.",
        "Kakko, Toimela, and Tähti 2000. Piperonyl butoxide potentiates the synaptosome ATPase inhibiting effect of "
        "pyrethrin. Chemosphere 40(3):301–305. DOI 10.1016/S0045-6535(99)00264-7. "
        "Separate mammalian neural evidence for axis B; no formal additive-reference test for the pair.",
        "Horton et al. 2011. Impact of prenatal exposure to piperonyl butoxide and permethrin on 36-month "
        "neurodevelopment. Pediatrics 127:e699–e706. DOI 10.1542/peds.2010-0133. "
        "Observational human PBO/permethrin context, not a pyrethrins+PBO causal test.",
        "California Department of Pesticide Regulation. Fipronil risk characterization document (2024). "
        "Single-chemical human-exposure context for fipronil; not a deltamethrin/permethrin + fipronil outcome. "
        "https://www.cdpr.ca.gov/wp-content/uploads/2024/10/fipronil_rcd.pdf",
        "Agency for Toxic Substances and Disease Registry. Toxicological profile for pyrethrins and pyrethroids. "
        "Class/mechanistic human context; not pair-specific or dose-matched. "
        "https://www.atsdr.cdc.gov/ToxProfiles/tp155.pdf",
        "PubChem compound records: deltamethrin CID 40585; permethrin CID 40326; fipronil CID 3352; "
        "pyrethrins CID 60202781 (extract); piperonyl butoxide CID 5794. Used for identity and structural "
        "descriptions only.",
        "ChEMBL records used through the focus assay audit: fipronil activity 1448338 (housefly membrane, excluded "
        "from human range), activity 12563718 (recombinant human GABA-A binding); PBO activity 5066653 "
        "(CYP3A4 inhibitors-and-substrates screen), 5001792 (activators screen, Not Active), 17706609 (patent IC50 "
        "context). Summary in data/database/focus_assay_audit.csv.",
        "UniProt entries: P35498 (SCN1A), Q9UQD0 (SCN8A), P14867 (GABRA1), P28472 (GABRB3), P23141 (CES1), "
        "O00748 (CES2), P08684 (CYP3A4). Used as protein/gene context, not as mixture outcomes.",
    ]
    for i, r in enumerate(refs, 1):
        numbered(doc, f"[R{i}]", r, size=MONO_PT)
    note(doc,
         "Repository data files backing this report: experiment/analysis/effect_to_decision.csv; experiment/analysis/decision_framework.md; "
         "experiment/analysis/selected_pair_evidence_map.md; data/claim_ledger.csv; experiment/analysis/exposure_comparison.csv; "
         "experiment/analysis/decision_criteria.md; experiment/analysis/mechanism_validation_plan.md; experiment/analysis/cross_database_link_map.csv; "
         "data/database/selected_chemical_crosswalk.csv; data/database/focus_assay_audit.csv; "
         "data/database/selected_target_context.csv; data/literature/hirano_2023_fulltext_audit.md; "
         "data/literature/hirano_2023_bmd10.csv; data/literature/pyrethrins_pbo_evidence_audit.md; "
         "experiment/input/pyrethrins_pbo_primary_endpoints.csv; data/source/selected_class_cases.csv; "
         "experiment/figures/figure_a_bmd10.png; experiment/figures/figure_b_mosquito_endpoints.png.")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT))
    print("Saved:", OUT)
    print("Size (bytes):", OUT.stat().st_size)


if __name__ == "__main__":
    main()
