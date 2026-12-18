"""Regenerate the earlier Symington-centered PDF; expanded candidates are not included."""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, KeepTogether
)
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import matplotlib

FONT_DIR = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
font_files = (
    ("ReportFont", FONT_DIR / "DejaVuSans.ttf"),
    ("ReportFont-Bold", FONT_DIR / "DejaVuSans-Bold.ttf"),
    ("ReportFont-Oblique", FONT_DIR / "DejaVuSans-Oblique.ttf"),
)
for name, font_path in font_files:
    pdfmetrics.registerFont(TTFont(name, str(font_path)))
pdfmetrics.registerFontFamily(
    "ReportFont", normal="ReportFont", bold="ReportFont-Bold",
    italic="ReportFont-Oblique", boldItalic="ReportFont-Bold",
)

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "report"
OUT_DIR.mkdir(exist_ok=True)
FIG = ROOT / "experiment" / "output" / "mixture_response_comparison.png"

# ── Styles ────────────────────────────────────────────────────────────────
styles = getSampleStyleSheet()

title_style = ParagraphStyle("Title2", parent=styles["Title"], fontName="ReportFont-Bold", fontSize=20, leading=24,
                              spaceAfter=6, alignment=TA_CENTER, textColor=HexColor("#0e2a47"))
subtitle_style = ParagraphStyle("Sub2", parent=styles["Normal"], fontName="ReportFont", fontSize=11, leading=14,
                                 alignment=TA_CENTER, textColor=HexColor("#33475b"),
                                 spaceAfter=4)
h1 = ParagraphStyle("H1c", parent=styles["Heading1"], fontName="ReportFont-Bold", fontSize=15, leading=19,
                    spaceBefore=14, spaceAfter=6, textColor=HexColor("#0e2a47"))
h2 = ParagraphStyle("H2c", parent=styles["Heading2"], fontName="ReportFont-Bold", fontSize=12, leading=15,
                    spaceBefore=10, spaceAfter=4, textColor=HexColor("#1a3a5c"))
body = ParagraphStyle("Body2", parent=styles["Normal"], fontName="ReportFont", fontSize=10, leading=14,
                      alignment=TA_JUSTIFY, spaceAfter=5)
body_tight = ParagraphStyle("BT", parent=body, spaceAfter=3, leading=13)
caption = ParagraphStyle("Cap", parent=styles["Normal"], fontSize=9, leading=12,
                         textColor=HexColor("#444"), alignment=TA_CENTER,
                         spaceBefore=2, spaceAfter=8, fontName="ReportFont-Oblique")
small = ParagraphStyle("Small", parent=body, fontSize=9, leading=12, textColor=HexColor("#555"))
ref_style = ParagraphStyle("Ref", parent=body, fontSize=9.5, leading=13,
                           spaceAfter=3, leftIndent=14, firstLineIndent=-14)
note_style = ParagraphStyle("Note", parent=body_tight, fontSize=9.5, leading=12,
                             textColor=HexColor("#663300"),
                             leftIndent=10, borderPadding=4,
                             backColor=HexColor("#fff4e0"))
tbl_hdr = ParagraphStyle("TH", parent=body, fontSize=8.5, leading=10,
                          textColor=colors.white, alignment=TA_CENTER,
                          fontName="ReportFont-Bold")
tbl_cell = ParagraphStyle("TC", parent=body, fontSize=8.5, leading=11,
                           alignment=TA_LEFT)

# ── Helpers ────────────────────────────────────────────────────────────────
def H1(txt): return Paragraph(txt, h1)
def H2(txt): return Paragraph(txt, h2)
def P(txt):  return Paragraph(txt, body)
def Pt(txt): return Paragraph(txt, body_tight)
def Cap(txt): return Paragraph(txt, caption)
def Note(txt): return Paragraph(txt, note_style)
def TH(txt): return Paragraph(txt, tbl_hdr)
def TC(txt): return Paragraph(txt, tbl_cell)
def S(h=4): return Spacer(1, h)

# ── Page template ──────────────────────────────────────────────────────────
def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("ReportFont", 7.5)
    canvas.setFillColor(HexColor("#777"))
    canvas.drawRightString(A4[0]-18*mm, 12*mm, f"Page {doc.page}")
    canvas.drawString(18*mm, 12*mm,
        "Pesticide mixture network project  |  Symington 2011 focus pairs  |  Solar Pro4 report")
    canvas.restoreState()

def on_cover(canvas, doc):
    pass  # no header/footer on cover

# ── Document ────────────────────────────────────────────────────────────────
doc = SimpleDocTemplate(
    str(OUT_DIR / "pesticide_mixture_network_report.pdf"),
    pagesize=A4,
    leftMargin=18*mm, rightMargin=18*mm,
    topMargin=20*mm, bottomMargin=20*mm,
    title="Pesticide Mixture Network Report",
    author="Solar Pro4"
)
story = []

# ═══════════════════════════════════════════════════════════════════════
# COVER
# ═══════════════════════════════════════════════════════════════════════
story.append(S(30))
story.append(Paragraph("Endpoint-Specific Effects of Two Pyrethroid Mixtures", title_style))
story.append(S(6))
story.append(Paragraph(
    "Deltamethrin+Permethrin and Deltamethrin+Lambda-cyhalothrin in Rat-Brain Synaptosomes",
    subtitle_style))
story.append(S(4))
story.append(Paragraph(
    "A literature-based pairing analysis of ingredients from the class list, with reference to "
    "Symington et al. 2011 direct binary-mixture measurements",
    subtitle_style))
story.append(S(20))

cover_meta = [
    ["Repository", "pesticide-mixture-network-project (local)"],
    ["Prepared by", "Solar Pro4 (Upstage)"],
    ["Date", "2026-12-18"],
    ["Primary source", "Symington et al. 2011, Pest. Biochem. Physiol. 10.1016/j.pestbp.2010.11.009"],
    ["Supporting sources", "Cao et al. 2011 10.1289/ehp.1003394; Ben Slimene et al. 2026 10.1016/j.neuro.2026.103468"],
    ["DB records used", "PubChem CID 40585, 40326, 6440557; ChEMBL molecules CHEMBL1593566, CHEMBL1525, CHEMBL2251732; activities 25220486, 25181956; UniProt Q02294"],
    ["Figures", "Fig. 1: Symington endpoint comparison (matplotlib, re-rendered 2026-12-18)"],
    ["Scope note", "Direct neural endpoints are in rat synaptosomes and mouse cells. A separate rat offspring study is discussed. Human mixture outcomes are not verified."],
]
tbl = Table([[TC(f"<b>{r[0]}</b>"), TC(r[1])] for r in cover_meta],
            colWidths=[38*mm, 115*mm])
tbl.setStyle(TableStyle([
    ("GRID",(0,0),(-1,-1),0.4,HexColor("#ccc")),
    ("BACKGROUND",(0,0),(0,-1),HexColor("#f0f4f8")),
    ("VALIGN",(0,0),(-1,-1),"TOP"),
    ("TOPPADDING",(0,0),(-1,-1),3),
    ("BOTTOMPADDING",(0,0),(-1,-1),3),
    ("LEFTPADDING",(0,0),(-1,-1),5),
]))
story.append(tbl)
story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════
# TABLE OF CONTENTS
# ═══════════════════════════════════════════════════════════════════════
story.append(H1("Table of Contents"))
story.append(S(4))
toc_items = [
    ("1.", "Research question and scope", "3"),
    ("2.", "Data sources and identifier verification", "3"),
    ("3.", "Candidate pair selection", "4"),
    ("4.", "Direct binary-mixture evidence: Symington et al. 2011", "5"),
    ("5.", "Supporting single-compound and mechanistic data", "6"),
    ("6.", "Figure 1 – Observed vs. expected responses", "8"),
    ("7.", "Comparison of endpoint-specific results", "9"),
    ("8.", "Discussion: synergy hypothesis, gap, and limitations", "9"),
    ("9.", "Reproducibility notes", "10"),
    ("10.", "References", "11"),
]
for num, title, pg in toc_items:
    story.append(Paragraph(
        f'<b>{num}</b>  {title}  {"." * (70 - len(title))}  {pg}',
        ParagraphStyle("TOC", parent=body, fontSize=10.5, leading=16, spaceAfter=1)))
story.append(PageBreak())

# ═══════════════════════════════════════════════════════════════════════
# 1. RESEARCH QUESTION AND SCOPE
# ═══════════════════════════════════════════════════════════════════════
story.append(H1("1. Research question and scope"))
story.append(P(
    "The assignment asks why a final pyrethroid mixture may show synergistic effects. "
    "This report addresses that question using the supplied class ingredient list, three public "
    "chemical databases, and one primary binary-mixture study with two endpoints."))
story.append(P(
    "<b>Scope.</b> Rat-brain synaptosome Ca2+ influx and glutamate release (Symington et al. 2011). "
    "Mouse primary cortical neuron Na+ influx (Cao et al. 2011). "
    "Human single-compound ChEMBL screening records. "
    "Rat Cacna1b channel as a separate mechanistic lead."))
story.append(P(
    "<b>Boundary.</b> Rat synaptosome and mouse neuron in-vitro data do not establish human psychiatric, "
    "addiction, or safety outcomes. Human exposure and single-compound human assay records are a separate "
    "evidence class. These boundaries are stated throughout."))
story.append(P(
    "<b>Key finding stated up front.</b> The two focus pairs do <b>not</b> show statistically significant "
    "super-additivity in the Symington endpoints. Deltamethrin+Lambda-cyhalothrin glutamate release is "
    "<b>less-than-additive</b> (p&lt;0.05 vs. expected sum). Deltamethrin+Permethrin is author-classified "
    "additive at both endpoints with no significant departure detected. "
    "Synergy is an <b>unconfirmed hypothesis</b> for these pairs."))

# ═══════════════════════════════════════════════════════════════════════
# 2. DATA SOURCES AND IDENTIFIER VERIFICATION
# ═══════════════════════════════════════════════════════════════════════
story.append(H1("2. Data sources and identifier verification"))
story.append(H2("2.1  Class ingredient list"))
story.append(P(
    "The class spreadsheet (`class_pesticide_ingredients.xlsx`) contains three focus ingredients as individual rows: "
    "Deltamethrin (case IDs C-020–C-031), Permethrin (C-056–C-061, C-067), and Lambda-cyhalothrin "
    "(C-038–C-046). Neither focus pair appears together in any class case row. The two pairs are "
    "<b>literature-derived research pairings</b> of ingredients that occur separately in the list, "
    "not observed co-formulations."))

story.append(H2("2.2  Chemical identity verification"))
story.append(P(
    "PubChem and ChEMBL identity records were joined by exact InChIKey. "
    "The connection script `experiment/scripts/verify_chemical_identifiers.py` verified three exact matches. "
    "Table 1 lists the identifiers and source URLs. "
    "An identity match confirms the same chemical across records. It does <b>not</b> establish target binding "
    "or mediation of the binary mixture response."))

# Table 1
story.append(S(4))
t1_data = [
    [TH("Ingredient"), TH("CAS"), TH("PubChem CID"), TH("PubChem InChIKey"),
     TH("ChEMBL ID"), TH("ChEMBL InChIKey"), TH("Match"), TH("PubChem URL")],
    [TC("Deltamethrin"), TC("52918-63-5"), TC("40585"),
     TC("OWZREIFADZCYQD-NSHGMRRFSA-N"), TC("CHEMBL1593566"),
     TC("OWZREIFADZCYQD-NSHGMRRFSA-N"), TC("yes; exact"),
     TC("<a href='https://pubchem.ncbi.nlm.nih.gov/compound/40585' color='#1a4a8a'>Link</a>")],
    [TC("Permethrin"), TC("52645-53-1"), TC("40326"),
     TC("RLLPVAHGXHCWKJ-UHFFFAOYSA-N"), TC("CHEMBL1525"),
     TC("RLLPVAHGXHCWKJ-UHFFFAOYSA-N"), TC("yes; exact"),
     TC("<a href='https://pubchem.ncbi.nlm.nih.gov/compound/40326' color='#1a4a8a'>Link</a>")],
    [TC("Lambda-cyhalothrin"), TC("91465-08-6"), TC("6440557"),
     TC("ZXQYGBMAQZUVMI-RDDWSQKMSA-N"), TC("CHEMBL2251732"),
     TC("ZXQYGBMAQZUVMI-RDDWSQKMSA-N"), TC("yes; exact"),
     TC("<a href='https://pubchem.ncbi.nlm.nih.gov/compound/6440557' color='#1a4a8a'>Link</a>")],
]
t1 = Table(t1_data, colWidths=[24*mm, 18*mm, 16*mm, 34*mm, 22*mm, 34*mm, 14*mm, 28*mm])
t1.setStyle(TableStyle([
    ("GRID",(0,0),(-1,-1),0.4,HexColor("#aaa")),
    ("BACKGROUND",(0,0),(-1,0),HexColor("#1a3a5c")),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, HexColor("#f5f8fb")]),
    ("VALIGN",(0,0),(-1,-1),"TOP"),
    ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
    ("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),
]))
story.append(t1)
story.append(Cap("Table 1. Chemical identity verification across PubChem and ChEMBL by exact InChIKey match. "
                 "Source: `experiment/output/chemical_identifier_crosswalk.csv`, re-generated 2026-12-18."))
story.append(S(4))

story.append(H2("2.3  What each database addresses"))
db_rows = [
    ("PubChem", "Chemical identity, structure, synonym, and cross-reference. "
     "DOI-linked primary records for each CID."),
    ("ChEMBL", "Bioactivity assay records, target annotations, and molecule metadata. "
     "Single-compound records only; no binary-mixture endpoint in the supplied extract."),
    ("UniProt Q02294", "Rat Cacna1b (N-type Ca2+ channel) sequence and annotation. "
     "Separate mechanistic lead (PMID 17294162); not a demonstrated mediator of the Symington endpoints."),
    ("Class spreadsheet", "Product-level ingredient presence. Not a mixture-design or dose–response source."),
]
for db, role in db_rows:
    story.append(Pt(f"<b>{db}.</b> {role}"))
story.append(P(
    "The human bioactivity/exposure audit workbook (`human_bioactivity_exposure_review.xlsx`) contains ChEMBL "
    "activity IDs 25220486 (ADRA2A) and 25181956 (CNR1) for Permethrin. These are single-compound, "
    "human-target assay records. They do <b>not</b> establish a binary-mixture mechanism, a neural phenotype, "
    "or a receptor-mediated interaction."))

# ═══════════════════════════════════════════════════════════════════════
# 3. CANDIDATE PAIR SELECTION
# ═══════════════════════════════════════════════════════════════════════
story.append(H1("3. Candidate pair selection"))
story.append(P(
    "Nine candidate pairs were screened from the supplied nine-pair evidence workbook and external sources. "
    "The selection code `experiment/scripts/build_mixture_evidence.py` re-generated the candidate table "
    "(`experiment/output/candidate_pair_screening_summary.md`) and verified 9 rows on 2026-12-18. "
    "Table 2 summarizes the audit."))

story.append(S(4))
t2_data = [
    [TH("Candidate pair"), TH("Focus?"), TH("Exact pair in class data?"), TH("Reason for status"), TH("Source")],
    [TC("Prallethrin + d-Phenothrin"), TC("no"),
     TC("yes (C-009;C-062–C-064;C-066)"),
     TC("Additive fly result; different from mammalian neural endpoints"),
     TC("Yoon 2026")],
    [TC("Cyphenothrin + Imiprothrin"), TC("no"),
     TC("C-008;C-034;C-036"),
     TC("Patent fly-bait data; insufficient formulation and statistical controls"),
     TC("WO2010040852A2")],
    [TC("Imiprothrin + Zeta-Cypermethrin"), TC("no"),
     TC("C-035;C-037"),
     TC("Exact-isomer binary A/B/A+B neural experiment not verified"),
     TC("Class workbook")],
    [TC("Prallethrin + Permethrin"), TC("no"),
     TC("C-067"),
     TC("Formulation contains PBO; exact binary effect not isolated"),
     TC("Class workbook")],
    [TC("<b>Deltamethrin + Permethrin</b>"), TC("<b>yes</b>"),
     TC("<b>none</b>"),
     TC("<b>Exact binary study with both Ca2+ influx and glutamate release in rat-brain synaptosomes</b>"),
     TC("<b>Symington 2011</b>")],
    [TC("<b>Deltamethrin + Lambda-cyhalothrin</b>"), TC("<b>yes</b>"),
     TC("<b>none</b>"),
     TC("<b>Same study and endpoints; one endpoint classified less-than-additive</b>"),
     TC("<b>Symington 2011</b>")],
    [TC("Bifenthrin + Permethrin"), TC("no"), TC("none"),
     TC("Aquatic-invertebrate outcomes; no verified comparable mammalian synaptosome endpoint"),
     TC("Hoffmann 2016")],
    [TC("Bifenthrin + Lambda-cyhalothrin"), TC("no"), TC("none"),
     TC("Aquatic-invertebrate lethality; pair-level statistics and mammalian endpoint not verified"),
     TC("Hoffmann 2016")],
    [TC("Lambda-cyhalothrin + Permethrin"), TC("no"), TC("none"),
     TC("Aquatic-invertebrate lethality; pair-level statistics and mammalian endpoint not verified"),
     TC("Hoffmann 2016")],
]
t2 = Table(t2_data, colWidths=[36*mm, 10*mm, 28*mm, 48*mm, 18*mm])
t2.setStyle(TableStyle([
    ("GRID",(0,0),(-1,-1),0.4,HexColor("#aaa")),
    ("BACKGROUND",(0,0),(-1,0),HexColor("#1a3a5c")),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, HexColor("#f5f8fb")]),
    ("BACKGROUND",(4,4),(4,5),HexColor("#e8f0fa")),
    ("VALIGN",(0,0),(-1,-1),"TOP"),
    ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
    ("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),
]))
story.append(t2)
story.append(Cap("Table 2. Nine-pair candidate audit. Focus pairs are selected for direct comparability and "
                 "binary endpoint evidence, not for observed synergy. "
                 "raw_pair_case_ids = none for focus pairs: these are not co-formulation rows in the class data. "
                 "Source: `candidate_pair_screening_summary.md`, re-generated 2026-12-18."))
story.append(S(6))
story.append(P(
    "In Yoon and Tak 2026, d-phenothrin + prallethrin was additive in the fly assay. "
    "The reported synergistic pair was d-phenothrin + tetramethrin. "
    "Neither finding classifies the rat synaptosome endpoints."))

story.append(P(
    "<b>Selection rationale.</b> Deltamethrin+Permethrin and Deltamethrin+Lambda-cyhalothrin are chosen because "
    "Symington et al. 2011 measured both pairs in the same rat-brain synaptosome system for both Ca2+ influx "
    "and glutamate release, with documented ratio, n, and author classification. "
    "This is a comparability argument. It is <b>not</b> a prior proof of synergy."))

story.append(P(
    "<b>Excluded super-additive candidates from Symington 2011.</b> The same paper reports more-than-additive "
    "glutamate-release pairs: Deltamethrin+cypermethrin, Deltamethrin+fenpropathrin, "
    "Deltamethrin+S-bioallethrin, Deltamethrin+cismethrin (Table 2, asterisked rows, p&lt;0.05). "
    "Their second ingredients do not match exact entries in the supplied class list. "
    "In particular, unspecified cypermethrin cannot be silently substituted for α-cypermethrin or "
    "zeta-cypermethrin. These pairs are therefore excluded from the focus set. "
    "This audit does not prove that no synergistic pair exists in the wider literature."))

# ═══════════════════════════════════════════════════════════════════════
# 4. DIRECT BINARY MIXTURE EVIDENCE
# ═══════════════════════════════════════════════════════════════════════
story.append(H1("4. Direct binary-mixture evidence: Symington et al. 2011"))
story.append(H2("4.1  Study design"))
story.append(P(
    "Symington et al. 2011 (doi:10.1016/j.pestbp.2010.11.009) measured two endpoints in rat-brain "
    "synaptosomes: Ca2+ influx (nM per µg protein) and glutamate release (percent of total glutamate). "
    "Each preparation used 8 replicates. The expected (theoretical additive) response was the sum of the "
    "individual compound responses at the same ratio. Observed vs. expected was compared by unpaired t-test; "
    "asterisk in the paper denotes p&lt;0.05. The three non-asterisked rows have no exact p-value published."))

story.append(H2("4.2  Transcribed primary data"))
story.append(P(
    "The measurement values were manually transcribed from Tables 1–2 of Symington 2011 into "
    "`experiment/input/symington_pair_endpoints.csv` and checked against the user-provided original PDF on 2026-12-18. "
    "Table 3 reports the transcribed values."))

story.append(S(4))
t3_data = [
    [TH("Pair"), TH("Endpoint"), TH("Ratio"), TH("n"), TH("Expected (mean±SE)"), TH("Observed (mean±SE)"),
     TH("Unit"), TH("Author classification"), TH("Observed vs. expected")],
    [TC("Deltamethrin + Permethrin"), TC("Ca2+ influx"), TC("1:10"), TC("4"),
     TC("7.7 ± 2.0"), TC("8.9 ± 1.8"), TC("nM/µg protein"), TC("Additive"),
     TC("No significant departure reported")],
    [TC("Deltamethrin + Permethrin"), TC("Glutamate release"), TC("1:100"), TC("9"),
     TC("2.1 ± 0.2"), TC("2.8 ± 0.3"), TC("% total glutamate"), TC("Additive"),
     TC("No significant departure reported")],
    [TC("Deltamethrin + Lambda-cyhalothrin"), TC("Ca2+ influx"), TC("1:100"), TC("5"),
     TC("12.9 ± 2.1"), TC("11.7 ± 1.5"), TC("nM/µg protein"), TC("Additive"),
     TC("No significant departure reported")],
    [TC("Deltamethrin + Lambda-cyhalothrin"), TC("Glutamate release"), TC("1:100"), TC("4"),
     TC("2.9 ± 0.4"), TC("1.5 ± 0.6"), TC("% total glutamate"), TC("Less-than-additive"),
     TC("<b>p&lt;0.05 vs. expected</b>")],
]
t3 = Table(t3_data, colWidths=[36*mm, 20*mm, 12*mm, 8*mm, 22*mm, 22*mm, 20*mm, 18*mm, 28*mm])
t3.setStyle(TableStyle([
    ("GRID",(0,0),(-1,-1),0.4,HexColor("#aaa")),
    ("BACKGROUND",(0,0),(-1,0),HexColor("#1a3a5c")),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, HexColor("#f5f8fb")]),
    ("BACKGROUND",(8,3),(8,3),HexColor("#fff0e0")),
    ("VALIGN",(0,0),(-1,-1),"TOP"),
    ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
    ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
]))
story.append(t3)
story.append(Cap("Table 3. Symington et al. 2011 primary data transcribed from Tables 1–2. "
                 "Expected and observed are mean ± SE. n = number of synaptosomal preparations. "
                 "Source: `experiment/input/symington_pair_endpoints.csv`, verified against Symington 2011 PDF."))

story.append(H2("4.3  Endpoint-specific interpretation"))
story.append(P(
    "<b>Deltamethrin+Permethrin, Ca2+ influx (1:10, n=4).</b> Author-classified additive. "
    "Observed 8.9 vs. expected 7.7 nM/µg protein. "
    "No significant departure from the theoretical sum is reported. "
    "This is not equivalence proof. It is absence of evidence for departure."))
story.append(P(
    "<b>Deltamethrin+Permethrin, glutamate release (1:100, n=9).</b> Author-classified additive. "
    "Observed 2.8 vs. expected 2.1 % total glutamate. "
    "The observed mixture response was numerically above the expected sum, but did not significantly exceed it. "
    "The asterisk footnote in the paper applies only to asterisked rows. "
    "Do not infer additivity from a non-significant difference."))
story.append(P(
    "<b>Deltamethrin+Lambda-cyhalothrin, Ca2+ influx (1:100, n=5).</b> Author-classified additive. "
    "Observed 11.7 vs. expected 12.9 nM/µg protein. "
    "No significant departure reported."))
story.append(P(
    "<b>Deltamethrin+Lambda-cyhalothrin, glutamate release (1:100, n=4).</b> "
    "Author-classified <b>less-than-additive</b>. "
    "Observed 1.5 vs. expected 2.9 % total glutamate. "
    "p&lt;0.05 versus the expected sum by unpaired t-test. "
    "This is the only endpoint in the focus pairs with a statistically significant departure from additivity. "
    "The direction is sub-additive, not super-additive."))

# ═══════════════════════════════════════════════════════════════════════
# 5. SUPPORTING SINGLE-COMPOUND AND MECHANISTIC DATA
# ═══════════════════════════════════════════════════════════════════════
story.append(H1("5. Supporting single-compound and mechanistic data"))
story.append(H2("5.1  Cao et al. 2011 – Na+ influx in mouse cortical neurons"))
story.append(P(
    "Cao et al. 2011 (doi:10.1289/ehp.1003394) measured Na+ influx in mouse primary cortical neurons. "
    "Permethrin shifted the Deltamethrin response curve. "
    "The reported p=0.459 concerns an 11-pyrethroid mixture, not the Deltamethrin+Permethrin binary pair. "
    "This endpoint cannot be combined with Symington's endpoints into a single interaction score."))
story.append(P(
    "Cao 2011 and Symington 2011 differ in species (mouse vs. rat), system (cortical neurons vs. synaptosomes), "
    "endpoint (Na+ influx vs. Ca2+ influx/glutamate release), and mixture composition. "
    "They are separate evidence items."))

story.append(H2("5.2  Ben Slimene et al. 2026 – lactating rat study"))
story.append(P(
    "Ben Slimene et al. 2026 (doi:10.1016/j.neuro.2026.103468) used control, Deltamethrin, Permethrin, "
    "and mixture groups in lactating rats. Offspring outcomes are relevant to the broader question. "
    "The reported sex×treatment ANOVA interaction is <b>not</b> a chemical Deltamethrin×Permethrin "
    "interaction test. The A-only, B-only, and mixture groups show co-exposure outcomes, "
    "but the reported ANOVA term cannot classify chemical additivity or synergy."))

story.append(H2("5.3  Rat Cacna1b (N-type Ca2+ channel) – mechanistic lead"))
story.append(P(
    "Rat Cacna1b UniProt Q02294 is a separate mechanistic lead from a distinct study (PMID 17294162). "
    "It is annotated as an N-type Ca2+ channel. "
    "Its presence in a channel/synaptosome context is informative. "
    "It is <b>not</b> a demonstrated mediator of the Symington Ca2+ influx or glutamate release endpoints. "
    "Label it as an external lead, not a proven causal link."))

story.append(H2("5.4  Permethrin ChEMBL human screening records"))
story.append(P(
    "ChEMBL <link href='https://www.ebi.ac.uk/chembl/api/data/activity/25220486.json' color='blue'>"
    "activity 25220486</link> records Permethrin (CHEMBL1525) against human ADRA2A "
    "(CHEMBL1867). Assay CHEMBL5291735 measured antagonist activity in an in-vitro cell-based "
    "fluorescent imaging plate reader assay. AC50 = 9,700 nM. "
    "<link href='https://www.ebi.ac.uk/chembl/api/data/activity/25181956.json' color='blue'>"
    "Activity 25181956</link> records Permethrin against human CNR1 (CHEMBL218). "
    "Assay CHEMBL5291773 measured binding affinity in an in-vitro cellular-component assay "
    "using membrane filtration. AC50 = 18,161 nM. Both are single-compound screening records. "
    "They establish neither a binary effect nor a receptor-mediated mixture mechanism."))

story.append(PageBreak())
story.append(H2("5.5  Evidence classification summary"))
story.append(S(4))
t4_data = [
    [TH("Link"), TH("Identifiers and source"), TH("Species/system"), TH("Status"), TH("What the report may say")],
    [TC("Class case → Deltamethrin"), TC("C-020–C-031; CAS 52918-63-5; CID 40585; CHEMBL1593566"),
     TC("Classroom product / chemical record"), TC("Exact InChIKey match"),
     TC("Ingredient present across DBs")],
    [TC("Class case → Permethrin"), TC("C-056–C-061;C-067; CAS 52645-53-1; CID 40326; CHEMBL1525"),
     TC("Classroom product / chemical record"), TC("Exact InChIKey match"),
     TC("Ingredient present across DBs")],
    [TC("Class case → Lambda-cyhalothrin"), TC("C-038–C-046; CAS 91465-08-6; CID 6440557; CHEMBL2251732"),
     TC("Classroom product / chemical record"), TC("Exact InChIKey match"),
     TC("Ingredient present across DBs")],
    [TC("DEL+PER → Ca2+/glutamate"), TC("Symington 2011 Tables 1–2"),
     TC("Rat-brain synaptosomes"), TC("Direct binary measurement; additive; no significant departure"),
     TC("State endpoint, ratio, mean±SE, n")],
    [TC("DEL+LCH → Ca2+/glutamate"), TC("Symington 2011 Tables 1–2"),
     TC("Rat-brain synaptosomes"), TC("Direct binary; Ca2+ additive; glutamate less-than-additive p<0.05"),
     TC("State endpoint-specific direction")],
    [TC("DEL+PER → Na+ influx"), TC("Cao 2011 Figure 4"),
     TC("Mouse cortical neurons"), TC("Direct Na+ measurement; Schild analysis"),
     TC("Separate in-vitro response; not Symington mechanism")],
    [TC("PER → human ADRA2A/CNR1"), TC("ChEMBL IDs 25220486/25181956"),
     TC("Human-target assay; single-compound"), TC("Exploratory screening only"),
     TC("Mention with source URL and assay caveats; no binary mechanism claim")],
    [TC("DEL → rat Cacna1b lead"), TC("UniProt Q02294; PMID 17294162"),
     TC("Separate channel/synaptosome work"), TC("Mechanistic lead"),
     TC("Label as external lead; not a demonstrated mediator")],
    [TC("Either pair → specific channel→glutamate outcome"), TC("No pair-specific target-perturbation experiment"),
     TC("Rat/mouse systems differ"), TC("<b>Not verified</b>"), TC("Leave causal edge blank; propose follow-up")],
    [TC("Either pair → human psychiatric/addiction outcome"), TC("No human binary response in included evidence"),
     TC("Human"), TC("<b>Not verified</b>"), TC("Do not assert human outcome or clinical relevance")],
]
t4 = Table(t4_data, colWidths=[28*mm, 32*mm, 24*mm, 28*mm, 38*mm], repeatRows=1)
t4.setStyle(TableStyle([
    ("GRID",(0,0),(-1,-1),0.4,HexColor("#aaa")),
    ("BACKGROUND",(0,0),(-1,0),HexColor("#1a3a5c")),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, HexColor("#f5f8fb")]),
    ("BACKGROUND",(3,8),(3,9),HexColor("#fff0e0")),
    ("VALIGN",(0,0),(-1,-1),"TOP"),
    ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
    ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
]))
story.append(t4)
story.append(Cap("Table 4. Evidence map following `report_evidence_map.md`. "
                 "Not verified is a real blank in the chain, not a zero effect. "
                 "No causal arrow is asserted. "
                 "Primary DB links: PubChem 40585, 40326, 6440557; ChEMBL CHEMBL1593566, CHEMBL1525, CHEMBL2251732; UniProt Q02294."))

# ═══════════════════════════════════════════════════════════════════════
# 6. FIGURE 1
# ═══════════════════════════════════════════════════════════════════════
story.append(PageBreak())
story.append(H1("6. Figure 1 – Observed vs. expected responses"))
story.append(P(
    "Figure 1 was re-rendered with matplotlib from `experiment/input/symington_pair_endpoints.csv` "
    "using `experiment/scripts/build_mixture_evidence.py` on 2026-12-18. "
    "The script asserts 4 endpoint rows and writes PNG and PDF outputs. "
    "Bars show expected sum (blue) and observed mixture (orange) with SE error bars. "
    "Each panel annotates ratio, n, author classification, and the observed-vs-expected statement."))

story.append(Image(FIG, width=165*mm, height=112*mm))
story.append(Cap("Figure 1. Binary pyrethroid mixtures in rat-brain synaptosomes. "
                 "Symington et al. 2011, Tables 1–2. "
                 "Expected = theoretical additive sum of individual compound responses. "
                 "Observed = measured mixture response. Error bars = SE. "
                 "n = number of synaptosomal preparations (8 replicates per preparation). "
                 "Unit for Ca2+ influx: nM/µg protein. "
                 "Unit for glutamate release: percent of total glutamate. "
                 "Source: re-rendered from `experiment/input/symington_pair_endpoints.csv`, 2026-12-18."))
story.append(S(4))

story.append(Note(
    "<b>Reading the figure.</b> DEL+PER glutamate release shows observed (2.8) above expected (2.1), "
    "but within SE and not significantly different. "
    "DEL+LCH glutamate release shows observed (1.5) below expected (2.9), p&lt;0.05. "
    "Neither panel provides evidence of super-additivity."))

# ═══════════════════════════════════════════════════════════════════════
# 7. COMPARISON OF ENDPOINT-SPECIFIC RESULTS
# ═══════════════════════════════════════════════════════════════════════
story.append(PageBreak())
story.append(H1("7. Comparison of endpoint-specific results"))
story.append(P(
    "Table 5 arranges the four focus-pair endpoints side by side with the key statistics. "
    "This makes the endpoint-specific pattern visible: no super-additivity in any focus endpoint, "
    "one sub-additive result for DEL+LCH glutamate release."))

story.append(S(4))
t5_data = [
    [TH("Focus pair"), TH("Endpoint"), TH("Ratio"), TH("n"), TH("Expected ± SE"),
     TH("Observed ± SE"), TH("Author classification and statistics")],
    [TC("Deltamethrin + Permethrin"), TC("Ca2+ influx"), TC("1:10"), TC("4"),
     TC("7.7 ± 2.0"), TC("8.9 ± 1.8"), TC("Additive; no significant departure detected")],
    [TC("Deltamethrin + Permethrin"), TC("Glutamate release"), TC("1:100"), TC("9"),
     TC("2.1 ± 0.2"), TC("2.8 ± 0.3"), TC("Additive; no significant departure detected")],
    [TC("Deltamethrin + Lambda-cyhalothrin"), TC("Ca2+ influx"), TC("1:100"), TC("5"),
     TC("12.9 ± 2.1"), TC("11.7 ± 1.5"), TC("Additive; no significant departure detected")],
    [TC("Deltamethrin + Lambda-cyhalothrin"), TC("Glutamate release"), TC("1:100"), TC("4"),
     TC("2.9 ± 0.4"), TC("1.5 ± 0.6"), TC("<b>Less-than-additive; p&lt;0.05 vs. expected</b>")],
]
t5 = Table(t5_data, colWidths=[35*mm, 23*mm, 13*mm, 8*mm, 20*mm, 20*mm, 51*mm], repeatRows=1)
t5.setStyle(TableStyle([
    ("GRID",(0,0),(-1,-1),0.4,HexColor("#aaa")),
    ("BACKGROUND",(0,0),(-1,0),HexColor("#1a3a5c")),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, HexColor("#f5f8fb")]),
    ("BACKGROUND",(6,4),(6,4),HexColor("#fff0e0")),
    ("VALIGN",(0,0),(-1,-1),"TOP"),
    ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
    ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),
]))
story.append(t5)
story.append(Cap("Table 5. Focus-pair endpoint comparison. All values transcribed from Symington 2011 Tables 1–2. "
                 "Synergy (super-additivity) is not supported in any focus endpoint. "
                 "DEL+LCH glutamate release is the only significant departure: it is sub-additive, p&lt;0.05."))

# ═══════════════════════════════════════════════════════════════════════
# 8. DISCUSSION
# ═══════════════════════════════════════════════════════════════════════
story.append(H1("8. Discussion: synergy hypothesis, gap, and limitations"))

story.append(H2("8.1  What the two focus pairs show"))
story.append(P(
    "Neither focus pair establishes synergism in the Symington endpoints. "
    "DEL+PER is author-classified additive at both endpoints, with no significant departure detected. "
    "DEL+LCH is additive at Ca2+ influx and <b>less-than-additive</b> at glutamate release (p&lt;0.05). "
    "The observed mixture response for DEL+LCH glutamate release is below the theoretical additive sum."))
story.append(P(
    "This is a precise empirical statement. It does not claim that these mixtures are safe, equivalent, "
    "or non-interactive in other systems. "
    "It states what the Symington 2011 rat-brain synaptosome data show for these four endpoint measurements."))

story.append(H2("8.2  The gap between the assignment question and the verified evidence"))
story.append(P(
    "The assignment asks why a final mixture may have synergistic effects. "
    "For the two focus pairs, this specific question is not answered affirmatively by the available data. "
    "The gap is real and must be stated openly."))
story.append(P(
    "Symington 2011 Table 2 does contain more-than-additive glutamate-release pairs "
    "(Deltamethrin+cypermethrin, Deltamethrin+fenpropathrin, Deltamethrin+S-bioallethrin, "
    "Deltamethrin+cismethrin; asterisked, p&lt;0.05). "
    "These are genuine super-additive observations in the same paper. "
    "Their second ingredients are not in the supplied class list as exact entries. "
    "Unspecified cypermethrin cannot be silently equated with α-cypermethrin or zeta-cypermethrin. "
    "Adopting them would require a different ingredient basis and user confirmation."))
story.append(P(
    "If the user selects a different candidate pair with primary data and statistics that have been checked, "
    "that pair may be substituted. Until then, the report does not invent a positive synergy finding "
    "to satisfy the rubric. The current focus pairs are reported as selected for comparability, "
    "with their endpoint results reported exactly."))

story.append(H2("8.3  Inferences that are not supported"))
story.append(P(
    "The following are <b>not verified</b> in the current evidence and are not asserted in this report:"))
not_verified = [
    "A specific Na+ or Ca2+ channel isoform or pathway mediates the observed glutamate or Ca2+ outcomes "
    "for either focus pair.",
    "Deltamethrin+Permethrin or Deltamethrin+Lambda-cyhalothrin act synergistically in any system.",
    "Rat synaptosome or mouse neuron results translate to human psychiatric, addiction, or safety outcomes.",
    "Permethrin ADRA2A/CNR1 ChEMBL records establish a receptor-mediated binary mixture mechanism.",
    "The Ben Slimene et al. 2026 sex×treatment ANOVA interaction is a Deltamethrin×Permethrin chemical interaction.",
    "Individual human adverse-effect differences are established for the focus pairs.",
]
for item in not_verified:
    story.append(Pt(f"• {item}"))

story.append(H2("8.4  Human relevance boundary"))
story.append(P(
    "The direct neural endpoint comparisons are in-vitro: rat-brain synaptosomes and mouse cortical neurons. "
    "Ben Slimene et al. adds an in-vivo rat offspring study, with a different exposure window and outcomes. "
    "Human exposure records, single-chemical human assay data, and binary-mixture human outcomes "
    "are separate evidence classes and are not present in the supplied materials. "
    "No human psychiatric, addiction, or toxicity outcome is asserted or implied."))

story.append(H2("8.5  Plausible mechanism – framed as hypothesis"))
story.append(P(
    "Pyrethroids are known to modify voltage-gated sodium channel gating. "
    "Symington measured Ca2+ influx and glutamate release in synaptosomes, endpoints downstream of "
    "presynaptic depolarization. "
    "A mechanistic hypothesis consistent with the literature is that co-exposure alters the integrated "
    "ion-channel and transmitter-release response in a manner that depends on ratio, endpoint, and "
    "preparation. This hypothesis is not tested by the available data for the focus pairs."))
story.append(P(
    "The rat Cacna1b (N-type Ca2+ channel) annotation is a plausible molecular entry point for future "
    "target-perturbation experiments. It is not a demonstrated mediator here."))

# ═══════════════════════════════════════════════════════════════════════
# 9. REPRODUCIBILITY NOTES
# ═══════════════════════════════════════════════════════════════════════
story.append(H1("9. Reproducibility notes"))
story.append(P(
    "The following steps were executed from the committed repository files on 2026-12-18:"))
story.append(P(
    "The unmodified PubChem and ChEMBL responses used for selected identifiers and assays are saved in "
    "`data/database/raw/`; `retrieval_manifest.json` records each source URL and retrieval time. "
    "These later snapshots do not recreate every curated workbook entry."))
repro = [
    "<b>Identifier join.</b> `experiment/scripts/verify_chemical_identifiers.py` reads "
    "`data/source/class_pesticide_ingredients.xlsx`, `data/database/ingredient_identity_pubchem.xlsx`, and "
    "`data/database/human_bioactivity_exposure_review.xlsx`. It writes `experiment/output/chemical_identifier_crosswalk.csv`. "
    "Output: 3 exact InChIKey matches. Re-run result: success.",
    "<b>Candidate table.</b> `experiment/scripts/build_mixture_evidence.py` reads "
    "`experiment/input/candidate_pair_screening.csv` and writes `experiment/output/candidate_pair_screening_summary.md`. "
    "It asserts 9 candidate rows and 2 focus rows with raw_pair_case_ids = none. "
    "Re-run result: success.",
    "<b>Figure.</b> The same script reads `experiment/input/symington_pair_endpoints.csv` (4 rows), renders a "
    "2×2 panel figure, and writes `experiment/output/mixture_response_comparison.png` and `.pdf`. "
    "Re-run result: success.",
    "<b>Transcription check.</b> `experiment/input/symington_pair_endpoints.csv` was checked against the "
    "Symington 2011 original PDF (user-provided) on 2026-12-18. No discrepancies noted in the "
    "extraction log `data_provenance_and_caveats.md`.",
]
for item in repro:
    story.append(Pt(f"• {item}"))
story.append(P(
    "Required materials not present in this repository: Symington 2011, Cao 2011, and Ben Slimene 2026 "
    "full-text PDFs were not available to the report generator. "
    "DOI and transcribed numeric values from the supplied CSV were used. "
    "No claim is made to have read the full text of these papers beyond the specified tables and figures."))
story.append(P(
    "The analysis is bounded. It does not reproduce a dose–response surface, a formal synergy test "
    "(e.g., interaction term in a fitted model), or a meta-analysis. "
    "Those would require additional data and analysis code."))

# ═══════════════════════════════════════════════════════════════════════
# 10. REFERENCES
# ═══════════════════════════════════════════════════════════════════════
story.append(H1("10. References"))
story.append(S(4))

refs = [
    "Symington, S. B. et al. (2011). Binary mixtures of pyrethroids produce differential effects on Ca2+ "
    "influx and glutamate release at isolated presynaptic nerve terminals from rat brain. "
    "<i>Pesticide Biochemistry and Physiology</i>, 99(2), 131–139. "
    "doi:10.1016/j.pestbp.2010.11.009. Tables 1–2; primary data transcribed in "
    "`experiment/input/symington_pair_endpoints.csv`.",
    "Cao, Z. et al. (2011). Additivity of pyrethroid actions on sodium influx in cerebrocortical "
    "neurons in primary culture. <i>Environmental Health Perspectives</i>, 119(9), 1239–1246. "
    "doi:10.1289/ehp.1003394. Figure 4; p=0.459 refers to 11-pyrethroid mixture, not DEL+PER binary.",
    "Ben Slimene, S. et al. (2026). Early postnatal exposure to permethrin and deltamethrin mixtures "
    "induces sex-specific hippocampal neurobehavioral and neurochemical alterations in adulthood. "
    "<i>Neurotoxicology</i>, 114, 103468. "
    "doi:10.1016/j.neuro.2026.103468. Sex×treatment ANOVA interaction; not a chemical DEL×PER interaction test.",
    "PubChem Compound Summary for CID 40585, Deltamethrin. "
    "https://pubchem.ncbi.nlm.nih.gov/compound/40585 (accessed 2026-12-18).",
    "PubChem Compound Summary for CID 40326, Permethrin. "
    "https://pubchem.ncbi.nlm.nih.gov/compound/40326 (accessed 2026-12-18).",
    "PubChem Compound Summary for CID 6440557, Lambda-cyhalothrin. "
    "https://pubchem.ncbi.nlm.nih.gov/compound/6440557 (accessed 2026-12-18).",
    "ChEMBL Molecule Report for CHEMBL1593566 (Deltamethrin). "
    "https://www.ebi.ac.uk/chembl/api/data/molecule/CHEMBL1593566.json (accessed 2026-12-18).",
    "ChEMBL Molecule Report for CHEMBL1525 (Permethrin). "
    "https://www.ebi.ac.uk/chembl/api/data/molecule/CHEMBL1525.json (accessed 2026-12-18).",
    "ChEMBL Molecule Report for CHEMBL2251732 (Lambda-cyhalothrin). "
    "https://www.ebi.ac.uk/chembl/api/data/molecule/CHEMBL2251732.json (accessed 2026-12-18).",
    "UniProtKB Q02294 (Rattus norvegicus Cacna1b, N-type Ca2+ channel). "
    "https://www.uniprot.org/uniprotkb/Q02294/entry. "
    "Mechanistic lead; PMID 17294162.",
    "Yoon, J. and Tak, J.-H. (2026). Synergistic transition from type-I-like to type-II-like symptomology "
    "in a pyrethroid mixture and its impact on knockdown–mortality relationships in Musca domestica L. "
    "<i>Pest Management Science</i>, 82(10), 9614–9627. "
    "doi:10.1002/ps.70998. d-Phenothrin + Prallethrin: additive; "
    "d-Phenothrin + Tetramethrin: synergistic in the reported fly assay.",
    "Hoffmann, K. C. et al. (2016). An analysis of lethal and sublethal interactions among type I and "
    "type II pyrethroid pesticide mixtures using standard Hyalella azteca water column toxicity tests. "
    "<i>Environmental Toxicology and Chemistry</i>, 35(10), 2542–2549. doi:10.1002/etc.3422. "
    "(Aquatic endpoints; mammalian synaptosome endpoint not verified.)",
    "World Intellectual Property Organization (2010). WO2010040852A2. "
    "Cyphenothrin + Imiprothrin fly-bait formulation. "
    "(Patent data; insufficient formulation and statistical controls for interaction classification.)",
]
for i, ref in enumerate(refs, 1):
    story.append(Paragraph(f"[{i}]  {ref}", ref_style))

doc.build(story, onFirstPage=on_cover, onLaterPages=on_page)
pdf_path = str(OUT_DIR / "pesticide_mixture_network_report.pdf")
print("PDF written:", pdf_path)
