#!/usr/bin/env python3
"""Generate the pesticide mixture decision report DOCX - corrected version."""

import os
import urllib.request
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

# Configuration
REPORT_DIR = "report"
FIGURES_DIR = os.path.join(REPORT_DIR, "figures_cache")
os.makedirs(FIGURES_DIR, exist_ok=True)

# Figure URLs and local paths
FIGURES = {
    "FIG_B": {
        "url": "https://raw.githubusercontent.com/tomato-1412/pesticide-mixture-network-project/main/experiment/figures/figure_b_mosquito_endpoints.png",
        "caption": "Figure 1. Norris and Bloomquist (2021) measured early knockdown and 24-hour mortality in Aedes aegypti mosquitoes exposed to pyrethrins alone or pyrethrins plus 2 \u00b5g piperonyl butoxide (PBO) per insect. Bars show means with standard errors from the fixed-dose screening experiment. The co-toxicity factor for 1-hour knockdown at this dose was \u221281.3 (antagonism by the screening rule), while 24-hour mortality gave +71.2 (synergism). Knockdown and mortality are separate endpoints; the LD50 experiment used a different design.",
    },
    "FIG_E": {
        "url": "https://raw.githubusercontent.com/tomato-1412/pesticide-mixture-network-project/main/experiment/figures/figure_e_gene_pathway.png",
        "caption": "Figure 2. Gene and pathway context for the deltamethrin/permethrin + fipronil line. Sodium channel (NaV: SCN1A, SCN8A) and GABA-A receptor (GABRA1, GABRB3) annotations from UniProt and Reactome/QuickGO are shown as background biological context. Hollow markers indicate the selected insecticide targets; dashed links indicate hypothesized mechanistic connections, not measured pair-specific pathway changes from the mixture experiments. Human phenotype associations for GABRA1 and GABRB3 are included as separate observational context.",
    },
    "FIG_F": {
        "url": "https://raw.githubusercontent.com/tomato-1412/pesticide-mixture-network-project/main/experiment/figures/figure_f_interaction_conditions.png",
        "caption": "Figure 3. Interaction outcomes vary with ratio, strain, dose, and observation time. Left panels: Khan et al. (2013) combination index (CI) for deltamethrin + fipronil in housefly mortality at 48 hours. CI > 1 indicates antagonism; CI < 1 indicates synergism. Right panels: Norris and Bloomquist (2021) co-toxicity factors (F) for pyrethrins + PBO in Aedes aegypti. The screening rule classifies F > 20 as synergism, F < \u221220 as antagonism, and \u221220 \u2264 F \u2264 20 as additive. The two models use different scales and endpoints. The printed value of \u2212115 for the 10 \u00b5g/1 h condition conflicts with the recalculated \u221268.3 from the reported means.",
    },
    "FIG_G": {
        "url": "https://raw.githubusercontent.com/tomato-1412/pesticide-mixture-network-project/main/experiment/figures/figure_g_rat_atpase.png",
        "caption": "Figure 4. Kakko et al. (2000) measured total ATPase inhibition in rat cerebral synaptosomes. Bars show approximate percent inhibition for pyrethrin alone (about 40\u201350% at the cited condition) and pyrethrin plus PBO (about 85%). The 40% versus 50% wording difference between the Results section and abstract reflects source wording, not a confidence interval. This is a paired mammalian neural-tissue observation, not a formal additivity test, and is not a human seizure measurement.",
    },
}

# Download figures
for fig_id, fig_info in FIGURES.items():
    local_path = os.path.join(FIGURES_DIR, f"{fig_id}.png")
    if not os.path.exists(local_path):
        print(f"Downloading {fig_id}...")
        urllib.request.urlretrieve(fig_info["url"], local_path)
    fig_info["local_path"] = local_path

# Create document
doc = Document()

# Set default style to Batang 11pt
style = doc.styles['Normal']
style.font.name = 'Batang'
style.font.size = Pt(11)
style._element.rPr.rFonts.set(qn('w:eastAsia'), 'Batang')

# Set margins for A4
for section in doc.sections:
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)

def add_heading_styled(doc, text, level=1):
    """Add a heading with Batang font."""
    heading = doc.add_heading(text, level=level)
    for run in heading.runs:
        run.font.name = 'Batang'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Batang')
    return heading

def add_paragraph_styled(doc, text, bold=False, italic=False, alignment=None):
    """Add a paragraph with Batang font."""
    para = doc.add_paragraph()
    run = para.add_run(text)
    run.font.name = 'Batang'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Batang')
    run.font.size = Pt(11)
    run.bold = bold
    run.italic = italic
    if alignment is not None:
        para.alignment = alignment
    return para

def add_figure_with_caption(doc, fig_info):
    """Add a figure image with its caption, keeping them together."""
    # Add image paragraph - keep with next
    img_para = doc.add_paragraph()
    img_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    img_para.paragraph_format.keep_with_next = True
    run = img_para.add_run()
    run.add_picture(fig_info["local_path"], width=Inches(5.2))
    run.font.name = 'Batang'
    
    # Add caption paragraph
    caption_para = doc.add_paragraph()
    caption_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption_para.paragraph_format.keep_together = True
    caption_run = caption_para.add_run(fig_info["caption"])
    caption_run.font.name = 'Batang'
    caption_run.font.size = Pt(9)
    caption_run.italic = True
    return caption_para

def add_page_break(doc):
    """Add a page break with w:type="page" attribute."""
    para = doc.add_paragraph()
    run = para.add_run()
    br = parse_xml(f'<w:br {nsdecls("w")} w:type="page"/>')
    run._r.append(br)

# ============================================================
# TITLE PAGE
# ============================================================

# Add empty paragraphs for spacing
for _ in range(8):
    doc.add_paragraph()

# Title
title_para = doc.add_paragraph()
title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
title_run = title_para.add_run("How Do Selected Insecticide Mixtures\nAlter Measured Toxicity and\nWhat Neural Health Effects Are Plausible?")
title_run.font.name = 'Batang'
title_run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Batang')
title_run.font.size = Pt(20)
title_run.bold = True

# Add spacing
for _ in range(3):
    doc.add_paragraph()

# Author
author_para = doc.add_paragraph()
author_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
author_run = author_para.add_run("Author: Solar Pro4")
author_run.font.name = 'Batang'
author_run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Batang')
author_run.font.size = Pt(14)

# Date
date_para = doc.add_paragraph()
date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
date_run = date_para.add_run("Date: 2026-12-21")
date_run.font.name = 'Batang'
date_run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Batang')
date_run.font.size = Pt(12)

# Page break after title page
add_page_break(doc)

# ============================================================
# EXECUTIVE SUMMARY
# ============================================================

add_heading_styled(doc, "Executive Summary", level=1)

exec_summary = (
    "This report examines whether two selected insecticide combinations\u2014deltamethrin or permethrin "
    "combined with fipronil, and pyrethrins combined with piperonyl butoxide (PBO)\u2014alter measured "
    "toxicity relative to the individual ingredients, and what neural-health effects are plausible from "
    "the available evidence. The first pair showed mixture-toxicity changes in mouse neural cells "
    "(combination index below 1 at most tested effect levels in 24-hour viability) and in housefly "
    "mortality that depended strongly on the mixing ratio, with CI values ranging from 0.38 (synergism) "
    "to 3.88 (antagonism). The second pair altered mosquito knockdown and mortality in a dose-dependent "
    "manner, with co-toxicity factors spanning antagonism, synergism, and additivity across the tested "
    "conditions, and reduced the pyrethrins LD50 for mosquitoes from 1.53 to 0.30 ng/mg insect. "
    "Rat synaptosome ATPase data and human self-poisoning observations provide separate neural-context "
    "information but do not establish a human mixture diagnosis. Product-level human outcome comparisons "
    "available from U.S. poison-center data carry unresolved denominator conflicts and cannot be read as "
    "verified mixture-effect rates."
)
add_paragraph_styled(doc, exec_summary)

# ============================================================
# RESEARCH QUESTION AND PAIR SELECTION
# ============================================================

add_heading_styled(doc, "Research Question and Pair Selection", level=1)

add_paragraph_styled(doc, 
    "The central question is whether selected insecticide combinations change an observed biological "
    "response relative to the individual ingredients, how that interaction might arise, and which "
    "neural-health effect is consequently possible. Two research lines were selected from a class "
    "pesticide ingredient workbook containing 111 two-ingredient cases."
)

add_heading_styled(doc, "Line A: Deltamethrin or Permethrin + Fipronil", level=2)

add_paragraph_styled(doc,
    "This line was selected because the literature contains direct binary-outcome experiments on "
    "neural-cell and insect-mortality endpoints for pyrethroid\u2013fipronil combinations. The "
    "workbook listed deltamethrin co-formulated with PBO in two cases but did not list deltamethrin "
    "or permethrin directly paired with fipronil as a workbook entry; the pair is therefore "
    "literature-derived rather than a workbook co-listed product. The selected experimental evidence "
    "is the direct binary outcome: mouse Neuro-2a cell viability (Hirano et al., 2023) and housefly "
    "mortality (Khan et al., 2013)."
)

add_heading_styled(doc, "Line B: Pyrethrins + Piperonyl Butoxide (PBO)", level=2)

add_paragraph_styled(doc,
    "Pyrethrins and PBO were co-listed in eight of the 29 two-ingredient cases in the workbook "
    "(27.6% of all pair cases), the most frequent PBO-containing pairing. PBO appeared as a "
    "co-listed ingredient in 15 of the 29 cases overall, connecting four different partner "
    "ingredients. This pair was selected both for its workbook frequency and for the availability "
    "of mosquito endpoint data (Norris and Bloomquist, 2021) and mammalian synaptosome data "
    "(Kakko et al., 2000). Co-listing in a class inventory is a selection signal, not evidence of "
    "population exposure or risk."
)

# ============================================================
# DATA SOURCES AND ANALYSIS
# ============================================================

add_heading_styled(doc, "Data Sources and Analysis", level=1)

add_paragraph_styled(doc,
    "The evidence base draws on several distinct sources: a supplied class pesticide ingredient "
    "workbook, original peer-reviewed studies, and public bioactivity and pathway databases. Each "
    "source contributes a different kind of information, and the report keeps source identity "
    "separate from biological inference throughout."
)

add_heading_styled(doc, "Database Contributions", level=2)

add_paragraph_styled(doc,
    "PubChem supplied chemical identity records for the selected ingredients. ChEMBL contributed "
    "qualified single-chemical assay records, including fipronil\u2019s 33 nM displacement of the "
    "GABA-A chloride channel modulator EBOB and PBO\u2019s 501.2 nM CYP3A4 screening record; these "
    "are different assay types and neither measures the selected binary mixture outcome. UniProt "
    "provided protein context for sodium channel subunits (SCN1A, SCN8A) and GABA-A receptor "
    "subunits (GABRA1, GABRB3). Reactome and QuickGO supplied pathway and Gene Ontology annotations "
    "linking these targets to neural processes. The cross-database join produced five qualified "
    "chemical-to-pathway mapping entries with seven protein annotations and 21 Reactome mapping rows. "
    "These joins establish identity and biological context; they do not measure mixture-specific "
    "pathway changes."
)

add_heading_styled(doc, "Workbook and Interaction Calculations", level=2)

add_paragraph_styled(doc,
    "The class workbook provided 111 two-ingredient cases. Pair frequency was counted directly from "
    "the active sheet; PBO co-listed in 15 cases and paired with pyrethrins in eight. These are "
    "listing frequencies, not exposure estimates. The combination index (CI) values for the "
    "deltamethrin + fipronil line were taken directly from Khan et al. (2013) Tables 2 and 4; "
    "CI values above 1 indicate antagonism and below 1 indicate synergism under the Chou-Talalay "
    "framework. The co-toxicity factors for the pyrethrins + PBO line were recalculated from the "
    "Norris and Bloomquist (2021) means using the paper\u2019s own formula; the screening rule "
    "classifies F > 20 as synergism, F < \u221220 as antagonism, and \u221220 \u2264 F \u2264 20 as "
    "additive. The paper\u2019s printed value of \u2212115 for the 10 \u00b5g/1 h knockdown condition "
    "disagrees with the recalculated \u221268.3 and is noted as a source discrepancy."
)

add_paragraph_styled(doc,
    "Hirano et al. (2023) reported 24-hour Neuro-2a viability combination indices below 1 at most "
    "tested effect levels for the mixtures of permethrin + fipronil and deltamethrin + fipronil, "
    "and also reported BMD10 dose estimates. The BMD10 point estimates for the mixtures (0.41 \u00b5M "
    "for permethrin + fipronil and 0.38 \u00b5M for deltamethrin + fipronil) are numerically below "
    "the fipronil-alone BMD10 of 0.47 \u00b5M, but their confidence intervals (BMDL10\u2013BMDU10 "
    "of 0.35\u20133.10 \u00b5M for fipronil) overlap the mixture estimates. CI and BMD10 answer "
    "different questions and are not interchangeable."
)

# ============================================================
# RESULTS
# ============================================================

add_heading_styled(doc, "Results", level=1)

# --- Results A ---
add_heading_styled(doc, "A. Deltamethrin or Permethrin + Fipronil", level=2)

add_heading_styled(doc, "A1. Mouse Neuro-2a Cell Viability (Hirano et al., 2023)", level=3)

add_paragraph_styled(doc,
    "Hirano et al. (2023) tested permethrin + fipronil and deltamethrin + fipronil mixtures in "
    "mouse Neuro-2a neuroblastoma cells using a 24-hour viability assay. The reported combination "
    "index was below 1 at most tested effect levels for both mixtures, indicating that the "
    "combination reduced the concentration required for a given effect level relative to the "
    "individual components\u2014that is, the mixtures showed greater potency than would be expected "
    "from simple additivity under the Chou-Talalay model. This is a direct binary mixture outcome "
    "in a neural-cell model."
)

add_paragraph_styled(doc,
    "The BMD10 point estimates for the mixtures were 0.41 \u00b5M for permethrin + fipronil and "
    "0.38 \u00b5M for deltamethrin + fipronil, compared with 0.47 \u00b5M for fipronil alone "
    "(BMDL10 0.35 \u00b5M; BMDU10 3.10 \u00b5M). The mixture point estimates fall below the "
    "fipronil-alone point estimate, but the fipronil-alone interval is wide and overlaps both "
    "mixture estimates. The BMD10 comparison therefore suggests a direction of change without "
    "establishing a statistically separable difference. CI and BMD10 are distinct measures and "
    "should not be conflated."
)

add_paragraph_styled(doc,
    "This mouse neural-cell result is a component-relevant observation under the selected Line A "
    "question. It does not by itself indicate a human health outcome; it measures cell viability "
    "in a cultured cell line under defined laboratory exposure conditions."
)

add_heading_styled(doc, "A2. Gene and Pathway Context", level=3)

# Insert FIG_E here - gene and pathway context for Line A
add_figure_with_caption(doc, FIGURES["FIG_E"])

add_paragraph_styled(doc,
    "Figure 2 shows the sodium channel (NaV: SCN1A, SCN8A) and GABA-A receptor (GABRA1, GABRB3) "
    "annotations that provide biological context for the Line A question. These annotations come from "
    "UniProt protein records and Reactome/QuickGO pathway and Gene Ontology data. The hollow markers "
    "indicate the selected insecticide targets, and the dashed links indicate hypothesized mechanistic "
    "connections\u2014not measured pair-specific pathway changes. Human phenotype associations for "
    "GABRA1 and GABRB3 are included as separate observational context. Fipronil acts on the GABA-A "
    "chloride channel, while pyrethroids act on sodium channels; the two ingredients therefore target "
    "different but related neural proteins. These database connections establish identity and biological "
    "context but do not by themselves demonstrate a shared mixture pathway."
)

add_heading_styled(doc, "A3. Housefly Mortality and Ratio Dependence (Khan et al., 2013)", level=3)

add_paragraph_styled(doc,
    "Khan et al. (2013) tested deltamethrin + fipronil mixtures in housefly (Musca domestica) "
    "mortality at 48 hours, using two strains (laboratory-susceptible and field-collected) and "
    "several mixing ratios. The combination index was strongly ratio-dependent:"
)

# Create table for Khan CI data
table_khan = doc.add_table(rows=6, cols=4)
table_khan.style = 'Table Grid'

header_cells = table_khan.rows[0].cells
headers = ["Strain", "Ratio (fipronil:deltamethrin)", "CI", "Interaction category"]
for i, header in enumerate(headers):
    header_cells[i].text = header
    for para in header_cells[i].paragraphs:
        for run in para.runs:
            run.font.name = 'Batang'
            run.font.size = Pt(10)
            run.bold = True

khan_data = [
    ["Laboratory-susceptible", "1:1", "3.88", "Antagonistic"],
    ["Laboratory-susceptible", "1:6.79", "0.39", "Synergistic"],
    ["Field strain", "1:1", "1.11", "Antagonistic"],
    ["Field strain", "1:4.84", "0.38", "Synergistic"],
    ["Note", "Ratios 1:6.79 and 1:4.84 are deltamethrin-heavy", "", ""],
]

for row_idx, row_data in enumerate(khan_data):
    row_cells = table_khan.rows[row_idx + 1].cells
    for col_idx, cell_text in enumerate(row_data):
        row_cells[col_idx].text = cell_text
        for para in row_cells[col_idx].paragraphs:
            for run in para.runs:
                run.font.name = 'Batang'
                run.font.size = Pt(10)

table_caption = doc.add_paragraph()
table_caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
table_caption.paragraph_format.keep_together = True
table_caption_run = table_caption.add_run(
    "Table 1. Khan et al. (2013) combination index (CI) values for deltamethrin + fipronil in "
    "housefly 48-hour mortality. CI > 1 indicates antagonism; CI < 1 indicates synergism. "
    "The 1:6.79 and 1:4.84 ratios are deltamethrin-heavy when ordered fipronil:deltamethrin. "
    "These are source-reported CIs, not mass-verified product ratios."
)
table_caption_run.font.name = 'Batang'
table_caption_run.font.size = Pt(9)
table_caption_run.italic = True

add_paragraph_styled(doc,
    "The ratio dependence is striking: the same two ingredients produced antagonistic interactions "
    "(CI 3.88 and 1.11) at the 1:1 ratio and synergistic interactions (CI 0.39 and 0.38) at the "
    "deltamethrin-heavy ratios. This means that the direction of the mixture effect cannot be "
    "stated without specifying the ratio. Neither the 1:1 antagonistic outcome nor the "
    "deltamethrin-heavy synergistic outcome can be generalized to a single mixture class conclusion."
)

add_paragraph_styled(doc,
    "The Khan study measured insect mortality, not neural-cell viability. Its results are relevant "
    "to the insecticide-mixture question for insects but are a different endpoint and model from "
    "the Hirano Neuro-2a data. The two should not be combined on one effect scale."
)

# --- Results B ---
add_heading_styled(doc, "B. Pyrethrins + Piperonyl Butoxide (PBO)", level=2)

add_heading_styled(doc, "B1. Mosquito Knockdown and Mortality (Norris and Bloomquist, 2021)", level=3)

add_paragraph_styled(doc,
    "Norris and Bloomquist (2021) tested pyrethrins alone and pyrethrins plus PBO in Aedes aegypti "
    "mosquitoes using two separate experimental designs: a fixed-dose screening experiment and a "
    "dose-response LD50 experiment. The two designs measured different endpoints and are reported "
    "separately."
)

# Insert FIG_B
add_figure_with_caption(doc, FIGURES["FIG_B"])

add_paragraph_styled(doc,
    "In the fixed-dose screen at 2 \u00b5g per insect, the 1-hour knockdown co-toxicity factor was "
    "\u221281.3 (antagonism by the screening rule), while the 24-hour mortality co-toxicity factor was "
    "+71.2 (synergism). At 10 \u00b5g per insect, the 1-hour knockdown factor was \u221268.3 "
    "(antagonism) and the 24-hour mortality factor was +8.3 (additive under the inclusive \u00b120 "
    "band). The pattern shows that knockdown and mortality give opposite interaction directions at "
    "the same dose, and that the interaction classification depends on the observation time and dose. "
    "Co-toxicity factors are a screening tool, not a significance test."
)

add_paragraph_styled(doc,
    "The LD50 experiment measured a different endpoint under a dose-response design. The reported "
    "LD50 for pyrethrins alone was 1.53 ng pyrethrins/mg insect (reported interval 1.0\u20133.3), "
    "and for pyrethrins plus 2 \u00b5g PBO it was 0.30 ng pyrethrins/mg insect (reported interval "
    "0.19\u20130.44). This approximately fivefold reduction in the LD50 indicates greater "
    "insecticidal potency when PBO is present in that assay, but the LD50 comparison uses a "
    "different experimental design from the fixed-dose co-toxicity factor analysis."
)

add_paragraph_styled(doc,
    "There is a source discrepancy in the Norris and Bloomquist paper: the printed value of \u2212115 "
    "for the 10 \u00b5g/1 h knockdown condition does not match the recalculated value of \u221268.3 "
    "from the reported means and formula. The recalculated value is used here; the discrepancy is "
    "noted for transparency."
)

add_heading_styled(doc, "B2. Amphipod Toxicity (Giddings et al., 2016)", level=3)

add_paragraph_styled(doc,
    "Giddings et al. (2016) tested pyrethrins with PBO in the freshwater amphipod Hyalella azteca "
    "and reported a 1.4- to 1.6-fold decrease in the pyrethrins LC50 at PBO concentrations of "
    "4\u201315 \u00b5g/L. Below 4 \u00b5g/L PBO, no enhancement was observed. PBO itself has direct "
    "toxicity in this model, contributing up to an additional 3.2-fold effect at higher PBO "
    "concentrations; the interaction fold and the direct PBO toxicity fold should not be added or "
    "multiplied. This waterborne aquatic model is a separate line of evidence from the mosquito "
    "assays and illustrates that PBO enhancement is not limited to insect models, while also "
    "reminding that PBO is not an inert carrier in all test systems."
)

# --- Results C ---
add_heading_styled(doc, "C. Neural, Human, and Individual-Difference Context", level=2)

add_heading_styled(doc, "C1. Mammalian Neural-Tissue ATPase (Kakko et al., 2000)", level=3)

# Insert FIG_G
add_figure_with_caption(doc, FIGURES["FIG_G"])

add_paragraph_styled(doc,
    "Kakko et al. (2000) measured total ATPase inhibition in rat cerebral synaptosomes exposed to "
    "pyrethrin alone and pyrethrin plus PBO. At the cited condition, the mixture produced "
    "approximately 85% inhibition, compared with roughly 40\u201350% for pyrethrin alone. The "
    "40% versus 50% wording difference between the Results section and the abstract reflects source "
    "wording, not a confidence interval. This is a paired mammalian neural-tissue observation and "
    "provides a mechanistic context consistent with PBO enhancing pyrethrin effect at the "
    "synaptosome level. It is not a formal additivity test, it does not measure a behavioral or "
    "clinical endpoint, and it is not a human seizure measurement. PBO alone also had an effect in "
    "this system, which complicates any simple additivity interpretation."
)

add_heading_styled(doc, "C2. Human Self-Poisoning Observation (Mohamed et al., 2004)", level=3)

add_paragraph_styled(doc,
    "Mohamed et al. (2004) reported a prospective case series of seven patients with acute "
    "fipronil-only self-poisoning. Two of the seven patients experienced non-sustained generalized "
    "seizures. This observation places fipronil\u2019s GABA-A chloride channel blockade in a human "
    "clinical context and provides a reason to consider seizure as a plausible neural-health endpoint "
    "for fipronil-containing exposures. It is a fipronil-only case series, not a paired-exposure "
    "study, and it does not establish a population risk or a mixture-specific diagnosis. The case "
    "series is retained here as clinical context for the fipronil component, not as evidence of a "
    "deltamethrin/permethrin + fipronil mixture effect in humans."
)

add_heading_styled(doc, "C3. U.S. Poison-Center Product-Group Comparisons (EPA, 2004)", level=3)

add_paragraph_styled(doc,
    "U.S. poison-center data comparing pyrethrins + PBO product exposures with pyrethrins-only "
    "product exposures were reviewed. The unadjusted product-group comparisons showed differences in "
    "reported outcome percentages across population subgroups:"
)

# EPA subgroup table
table_epa = doc.add_table(rows=4, cols=3)
table_epa.style = 'Table Grid'

epa_headers = ["Population subgroup", "% with PBO", "% without PBO"]
epa_data = [
    ["Occupational adults / older children", "25.3", "15.2"],
    ["Nonoccupational adults / older children", "13.5", "13.0"],
    ["Children under six", "5.93", "4.56"],
]

for i, header in enumerate(epa_headers):
    cell = table_epa.rows[0].cells[i]
    cell.text = header
    for para in cell.paragraphs:
        for run in para.runs:
            run.font.name = 'Batang'
            run.font.size = Pt(10)
            run.bold = True

for row_idx, row_data in enumerate(epa_data):
    for col_idx, cell_text in enumerate(row_data):
        cell = table_epa.rows[row_idx + 1].cells[col_idx]
        cell.text = cell_text
        for para in cell.paragraphs:
            for run in para.runs:
                run.font.name = 'Batang'
                run.font.size = Pt(10)

epa_caption = doc.add_paragraph()
epa_caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
epa_caption.paragraph_format.keep_together = True
epa_caption_run = epa_caption.add_run(
    "Table 2. Unadjusted product-group outcome percentages from U.S. poison-center data. These are "
    "product-report comparisons, not verified pooled rates. The product-group denominators conflict "
    "across source tables, so a pooled ratio cannot be verified from the available documentation. "
    "Population and exposure setting differ across rows; these are not individual-susceptibility "
    "measurements or causal mixture-effect estimates."
)
epa_caption_run.font.name = 'Batang'
epa_caption_run.font.size = Pt(9)
epa_caption_run.italic = True

add_paragraph_styled(doc,
    "The product-group denominator conflict means these percentages cannot be combined into a single "
    "verified rate ratio. They are retained as source-labelled subgroup and symptom context only. "
    "The differences observed are unadjusted product-group comparisons and should not be read as "
    "evidence of a causal mixture effect or as individual-susceptibility measurements."
)

add_heading_styled(doc, "C4. Individual-Difference and Genetic Context", level=3)

add_paragraph_styled(doc,
    "Two separate lines of evidence inform the plausibility of neural-health effects without "
    "measuring the selected mixture outcomes. First, human genetic variation in GABA-A receptor "
    "subunits (GABRA1 and GABRB3) has been associated with mood and anxiety disorders in "
    "observational genetic studies (Horiuchi et al., 2004; Hodges et al., 2014). This provides "
    "reason to examine behavioral and seizure endpoints in the context of GABA-A-acting compounds, "
    "but these studies measured inherited genetic variation, not chemical exposure and not induced "
    "mutation. Second, an observational study of 6,455 U.S. adults reported a weighted odds ratio of "
    "1.28 for depressive symptoms in the top versus bottom urinary 3-PBA (a pyrethroid metabolite) "
    "tertile, with a 95% confidence interval of 1.00\u20131.63. The lower bound rounding to 1.00 "
    "does not support a statistical significance claim, and 3-PBA is a nonspecific pyrethroid "
    "metabolite, not a measure of the selected pairs. Neither study is a mixture study; both are "
    "retained as background context for the neural-health question."
)

# Interaction conditions figure - FIG_F placed at end of Results
add_heading_styled(doc, "C5. Summary of Interaction Conditions", level=3)

# Insert FIG_F
add_figure_with_caption(doc, FIGURES["FIG_F"])

add_paragraph_styled(doc,
    "Figure 3 summarizes how the interaction outcomes for both research lines vary with ratio, strain, "
    "dose, and observation time. The left panels show Khan et al. (2013) combination indices for "
    "deltamethrin + fipronil in housefly mortality, where CI values above 1 indicate antagonism and "
    "below 1 indicate synergism. The right panels show Norris and Bloomquist (2021) co-toxicity "
    "factors for pyrethrins + PBO in Aedes aegypti, where the screening rule classifies F > 20 as "
    "synergism, F < \u221220 as antagonism, and \u221220 \u2264 F \u2264 20 as additive. The two "
    "models use different scales and endpoints and cannot be placed on a single effect scale. The "
    "printed value of \u2212115 for the 10 \u00b5g/1 h knockdown condition conflicts with the "
    "recalculated \u221268.3 and is noted as a source discrepancy."
)

# ============================================================
# INTEGRATED DISCUSSION AND LIMITATIONS
# ============================================================

add_heading_styled(doc, "Integrated Discussion and Limitations", level=1)

add_paragraph_styled(doc,
    "The two selected research lines offer complementary but non-interchangeable evidence. Line A "
    "(deltamethrin or permethrin + fipronil) provides direct neural-cell viability data from a "
    "mammalian cell line and insect mortality data that are ratio-dependent. The mouse Neuro-2a "
    "result is the most direct measured mixture outcome for the neural-health question among the "
    "selected pairs, showing combination indices below 1 at most tested levels. The Khan housefly "
    "data demonstrate that the direction of the insecticidal interaction for the same two ingredients "
    "can reverse between antagonism and synergism depending on the mixing ratio, which cautions "
    "against making a single qualitative statement about this combination."
)

add_paragraph_styled(doc,
    "Line B (pyrethrins + PBO) provides mosquito endpoint data and mammalian synaptosome data. The "
    "mosquito data show that the same mixture can be antagonistic for knockdown and synergistic for "
    "mortality at the same dose, and that the interaction classification also depends on dose and "
    "observation time. The rat synaptosome ATPase data offer a mammalian neural-tissue observation "
    "consistent with PBO enhancing pyrethrin effect, but this is not a formal additivity test, not "
    "a behavioral endpoint, and not a human measurement. The LD50 reduction in mosquitoes and the "
    "amphipod LC50 decrease both indicate greater potency with PBO in those models, while the "
    "amphipod data also caution that PBO itself has direct toxicity."
)

add_paragraph_styled(doc,
    "The database connections established through PubChem, ChEMBL, UniProt, and Reactome provide "
    "identity and biological context for the selected ingredients. Fipronil\u2019s 33 nM EBOB "
    "displacement and PBO\u2019s 501.2 nM CYP3A4 screening record are real assay data, but they are "
    "different assay types from the binary mixture outcomes and do not measure the selected "
    "endpoints. The NaV and GABA-A pathway annotations and human phenotype associations are "
    "background context for the neural-health question; the dashed links in Figure 2 are hypotheses, "
    "not measured pair-specific pathway changes."
)

add_heading_styled(doc, "Shared Limitations", level=2)

add_paragraph_styled(doc,
    "Several limitations apply across the evidence base and should be kept in view:"
)

limitations = [
    "The mixture outcomes come from different models, endpoints, and exposure conditions. "
    "Combination indices, co-toxicity factors, BMD10 intervals, means with standard errors, and "
    "product-report percentages cannot be placed on one effect scale or combined into a single conclusion.",
    
    "The Hirano CI classification and BMD10 point estimates answer different questions; the BMD10 "
    "intervals overlap the fipronil-alone interval, so the BMD10 comparison does not establish a "
    "statistically separable difference.",
    
    "The Khan CI values are ratio-dependent; neither the antagonistic 1:1 outcome nor the "
    "synergistic deltamethrin-heavy outcome generalizes to all ratios.",
    
    "The Norris and Bloomquist co-toxicity factor for the 10 \u00b5g/1 h knockdown condition has a "
    "source discrepancy between the printed and recalculated values; the recalculated value is used here.",
    
    "The Kakko ATPase data reflect source wording differences (40% versus 50%) that are not "
    "confidence intervals. PBO alone had an effect in that system.",
    
    "The EPA product-group denominators conflict across source tables, so pooled rates cannot be "
    "verified; the subgroup percentages are unadjusted product-report comparisons.",
    
    "The human self-poisoning observation is a fipronil-only case series of seven patients and does "
    "not establish a population risk or a mixture-specific diagnosis.",
    
    "The genetic association and pyrethroid metabolite studies are observational and do not measure "
    "the selected pairs; they provide background context, not pair-specific human conclusions.",
    
    "Workbook co-listing is a selection signal, not evidence of population exposure or risk. "
    "Pyrethrins extract is not a single molecule, which limits direct molecular-identity comparisons.",
]

for limit in limitations:
    p = doc.add_paragraph(style='List Bullet')
    run = p.add_run(limit)
    run.font.name = 'Batang'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Batang')
    run.font.size = Pt(11)

# ============================================================
# CONCLUSION
# ============================================================

add_heading_styled(doc, "Conclusion", level=1)

add_paragraph_styled(doc,
    "The selected insecticide mixtures do alter measured toxicity relative to the individual "
    "ingredients, but the direction and magnitude of the alteration depend on the specific "
    "combination, ratio, dose, endpoint, and model."
)

add_paragraph_styled(doc,
    "For the deltamethrin or permethrin + fipronil line, the most direct measured mixture outcome "
    "for the neural-health question is the Hirano et al. (2023) mouse Neuro-2a 24-hour viability "
    "data, which showed combination indices below 1 at most tested effect levels. The BMD10 point "
    "estimates for the mixtures fall below the fipronil-alone estimate, but the intervals overlap "
    "and do not establish a separable difference. The Khan et al. (2013) housefly data show that "
    "the same two ingredients can produce antagonistic or synergistic interactions depending on the "
    "mixing ratio, so no single qualitative statement about this combination is justified without "
    "specifying the ratio."
)

add_paragraph_styled(doc,
    "For the pyrethrins + PBO line, the mosquito data show dose- and time-dependent interaction "
    "patterns that can be antagonistic, synergistic, or additive across different endpoints and "
    "doses. The LD50 reduction and the amphipod data indicate greater potency with PBO in those "
    "models. The rat synaptosome ATPase data provide mammalian neural-tissue context consistent with "
    "PBO enhancing pyrethrin effect, but this is not a behavioral endpoint, not a formal additivity "
    "test, and not a human measurement."
)

add_paragraph_styled(doc,
    "What remains a possibility rather than a demonstrated human effect is a neural-health impact "
    "from these mixtures at realistic human exposure levels. The seizure phenotype observed in two "
    "of seven fipronil-only self-poisoning patients provides clinical context for fipronil\u2019s "
    "GABA-A action and makes seizure a plausible neural-health endpoint to consider, but this is a "
    "fipronil-only case series, not a mixture study, and does not establish population risk. The "
    "observational human studies of pyrethroid metabolites and GABA-A genetic variation provide "
    "background rationale for examining behavioral and seizure endpoints but do not measure the "
    "selected pairs and do not constitute mixture diagnoses. Product-level U.S. poison-center "
    "comparisons carry unresolved denominator conflicts and cannot be read as verified mixture-effect rates."
)

add_paragraph_styled(doc,
    "In summary, the selected mixtures change measured toxicity in the tested models, often in "
    "directions that depend on ratio, dose, endpoint, and observation time. The neural-health "
    "implication is bounded: the available evidence supports further examination of seizure and "
    "related neural endpoints for fipronil-containing and pyrethrin-containing exposures, but it "
    "does not demonstrate a human mixture effect, an induced mutation, or a proved mechanism for "
    "the selected binary combinations at human-relevant exposures."
)

# ============================================================
# REFERENCES
# ============================================================

add_heading_styled(doc, "References", level=1)

references = [
    "Giddings, J., Gagne, J., & Sharp, J. (2016). Synergistic effect of piperonyl butoxide on "
    "acute toxicity of pyrethrins to Hyalella azteca. Environmental Toxicology and Chemistry, "
    "35(8), 2111\u20132116. https://doi.org/10.1002/etc.3373",
    
    "Hirano, T., Ikenaka, Y., Nomiyama, K., Honda, M., Suzuki, N., Hoshi, N., & Tabuchi, Y. (2023). "
    "An adverse outcome pathway-based approach to assess the neurotoxicity by combined exposure to "
    "current-use pesticides. Toxicology, 500, 153687. https://doi.org/10.1016/j.tox.2023.153687",
    
    "Hodges, L. M., Fyer, A. J., Weissman, M. M., Logue, M. W., Haghighi, F., Evgrafov, O., "
    "Rotondo, A., Knowles, J. A., & Hamilton, S. P. (2014). Evidence for linkage and association "
    "of GABRB3 and GABRA5 to panic disorder. Neuropsychopharmacology, 39(10), 2423\u20132431. "
    "https://doi.org/10.1038/npp.2014.92",
    
    "Horiuchi, Y., Nakayama, J., Ishiguro, H., Ohtsuki, T., Detera-Wadleigh, S. D., Toyota, T., "
    "Yamada, K., Nankai, M., Shibuya, H., Yoshikawa, T., & Arinami, T. (2004). Possible "
    "association between a haplotype of the GABA-A receptor alpha 1 subunit gene (GABRA1) and mood "
    "disorders. Biological Psychiatry, 55(1), 40\u201345. https://doi.org/10.1016/s0006-3223(03)00689-9",
    
    "Kakko, I., Toimela, T., & T\u00e4hti, H. (2000). Piperonyl butoxide potentiates the synaptosome "
    "ATPase inhibiting effect of pyrethrin. Chemosphere, 40(3), 301\u2013305. "
    "https://doi.org/10.1016/S0045-6535(99)00264-7",
    
    "Khan, H. A., Akram, W., Shad, S. A., & Lee, J.-J. (2013). Insecticide mixtures could enhance "
    "the toxicity of insecticides in a resistant dairy population of Musca domestica L. PLoS ONE, "
    "8(4), e60929. https://doi.org/10.1371/journal.pone.0060929",
    
    "Li, H.-r., Fu, X.-h., Song, L.-l., Cen, M.-q., & Wu, J. (2023). Association between pyrethroid "
    "exposure and risk of depressive symptoms in the general US adults. Environmental Science and "
    "Pollution Research, 30(1), 685\u2013698. https://doi.org/10.1007/s11356-022-22203-9",
    
    "Mohamed, F., Senarathna, L., Percy, A., Abeyewardene, M., Eaglesham, G., Cheng, R., Azher, S., "
    "Hittarage, A., Dissanayake, W., Sheriff, M. H. R., Davies, W., Buckley, N. A., & Eddleston, M. "
    "(2004). Acute human self-poisoning with the N-phenylpyrazole insecticide fipronil\u2014a GABA-A-"
    "gated chloride channel blocker. Journal of Toxicology: Clinical Toxicology, 42(7), 955\u2013963. "
    "https://doi.org/10.1081/clt-200041784",
    
    "Norris, E. J., & Bloomquist, J. R. (2021). Co-toxicity factor analysis reveals numerous plant "
    "essential oils are synergists of natural pyrethrins against Aedes aegypti mosquitoes. Insects, "
    "12(2), 154. https://doi.org/10.3390/insects12020154",
    
    "Su, M., Zhang, Y., Feng, Z., Li, W., Liu, Y., Xu, C., Zhao, C., Kwan, P., Tian, X., & Li, L. "
    "(2025). Permethrin induces epileptic susceptibility via activation of Na+ channels and rise in "
    "glutamate. Communications Biology, 8(1), 1644. https://doi.org/10.1038/s42003-025-09037-0",
]

for ref in references:
    p = doc.add_paragraph()
    run = p.add_run(ref)
    run.font.name = 'Batang'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Batang')
    run.font.size = Pt(10)

# Save DOCX
docx_path = os.path.join(REPORT_DIR, "selected_mixture_decision_report.docx")
doc.save(docx_path)
print(f"DOCX saved to: {docx_path}")
print(f"Figures embedded: 4 (FIG_B, FIG_E, FIG_F, FIG_G)")
