"""Dynamically generate the final English PDF report from committed CSV/JSON/PNG outputs.

Uses ReportLab BaseDocTemplate + TableOfContents + multiBuild() so all TOC page numbers
automatically match the final rendered PDF. Runs completely offline.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

import matplotlib
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    Image,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "database"
INP = ROOT / "experiment" / "input"
OUT = ROOT / "experiment" / "output"
REPORT_DIR = ROOT / "report"
REPORT_DIR.mkdir(exist_ok=True)
PDF_PATH = REPORT_DIR / "pesticide_mixture_network_report.pdf"

# ── Fonts ──────────────────────────────────────────────────────────────────
FONT_DIR = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
pdfmetrics.registerFont(TTFont("Sans", str(FONT_DIR / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("Sans-Bold", str(FONT_DIR / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("Sans-Oblique", str(FONT_DIR / "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("Mono", str(FONT_DIR / "DejaVuSansMono.ttf")))
pdfmetrics.registerFontFamily(
    "Sans", normal="Sans", bold="Sans-Bold", italic="Sans-Oblique", boldItalic="Sans-Bold"
)

# ── Palette & Page Geometry ────────────────────────────────────────────────
NAVY = HexColor("#0e2a47")
BLUE = HexColor("#1e4e8c")
SLATE = HexColor("#334155")
MUTED = HexColor("#64748b")
LIGHT_BG = HexColor("#f1f5f9")
ALT_ROW = HexColor("#f8fafc")
WARN_BG = HexColor("#fff7ed")
WARN_BORDER = HexColor("#c2410c")
ACCENT_RED = HexColor("#fee2e2")
ACCENT_GRN = HexColor("#dcfce7")
GRID = HexColor("#cbd5e1")

MARGIN_X = 16 * mm
MARGIN_TOP = 16 * mm
MARGIN_BOT = 15 * mm
CONTENT_W = A4[0] - 2 * MARGIN_X  # 178 mm exact printable width

# ── Styles ─────────────────────────────────────────────────────────────────
base = getSampleStyleSheet()
s_title = ParagraphStyle("CoverTitle", parent=base["Title"], fontName="Sans-Bold", fontSize=21,
                         leading=26, alignment=TA_LEFT, textColor=NAVY, spaceAfter=6)
s_sub = ParagraphStyle("CoverSub", parent=base["Normal"], fontName="Sans", fontSize=11,
                       leading=15, alignment=TA_LEFT, textColor=SLATE, spaceAfter=6)
s_h1 = ParagraphStyle("H1", parent=base["Heading1"], fontName="Sans-Bold", fontSize=13,
                      leading=16.5, textColor=NAVY, spaceBefore=10, spaceAfter=4, keepWithNext=True)
s_h2 = ParagraphStyle("H2", parent=base["Heading2"], fontName="Sans-Bold", fontSize=10.2,
                      leading=13, textColor=BLUE, spaceBefore=7, spaceAfter=2.5, keepWithNext=True)
s_body = ParagraphStyle("Body", parent=base["Normal"], fontName="Sans", fontSize=8.7,
                        leading=12.2, alignment=TA_LEFT, textColor=HexColor("#1e293b"), spaceAfter=4)
s_bullet = ParagraphStyle("Bullet", parent=s_body, leftIndent=11, firstLineIndent=-6, spaceAfter=2.2)
s_cap = ParagraphStyle("Cap", parent=base["Normal"], fontName="Sans-Oblique", fontSize=7.5,
                       leading=10.0, textColor=MUTED, alignment=TA_LEFT, spaceBefore=2, spaceAfter=6)
s_callout = ParagraphStyle("Callout", parent=s_body, fontSize=8.3, leading=11.5,
                           textColor=HexColor("#431407"), spaceAfter=0)
s_th = ParagraphStyle("TH", parent=s_body, fontName="Sans-Bold", fontSize=7.1, leading=8.8,
                      textColor=colors.white, alignment=TA_LEFT, spaceAfter=0)
s_tc = ParagraphStyle("TC", parent=s_body, fontName="Sans", fontSize=6.8, leading=8.5,
                      textColor=HexColor("#1e293b"), alignment=TA_LEFT, spaceAfter=0)
s_tc_b = ParagraphStyle("TCB", parent=s_tc, fontName="Sans-Bold")
s_ref = ParagraphStyle("Ref", parent=s_body, fontSize=7.5, leading=10.2,
                       leftIndent=14, firstLineIndent=-14, spaceAfter=2.2)
s_toc1 = ParagraphStyle("TOC1", fontName="Sans-Bold", fontSize=9.0, leading=14,
                        textColor=NAVY, leftIndent=0, spaceBefore=3)
s_toc2 = ParagraphStyle("TOC2", fontName="Sans", fontSize=8.0, leading=11.5,
                        textColor=SLATE, leftIndent=14)


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def esc(txt: str) -> str:
    return txt.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def P(txt: str, style: ParagraphStyle = s_body) -> Paragraph:
    return Paragraph(txt, style)


def callout(title: str, body: str, bg=WARN_BG, border=WARN_BORDER) -> Table:
    t = Table([[Paragraph(f"<b>{title}</b><br/>{body}", s_callout)]], colWidths=[176 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, border),
        ("BOX", (0, 0), (-1, -1), 0.4, GRID),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return t


def styled_table(rows: list[list], widths_mm: list[float], extra_styles: list | None = None,
                 repeat_rows: int = 1, has_header: bool = True) -> Table:
    total = sum(widths_mm)
    assert total <= 178.0, f"Table width {total:.1f} mm exceeds printable width 178 mm!"
    tbl = Table(rows, colWidths=[w * mm for w in widths_mm], repeatRows=repeat_rows if has_header else 0)
    if has_header:
        ts = [
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, ALT_ROW]),
        ]
    else:
        ts = [
            ("BACKGROUND", (0, 0), (0, -1), LIGHT_BG),
            ("BACKGROUND", (1, 0), (-1, -1), colors.white),
        ]
    ts.extend([
        ("GRID", (0, 0), (-1, -1), 0.35, GRID),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
    ])
    if extra_styles:
        ts.extend(extra_styles)
    tbl.setStyle(TableStyle(ts))
    return tbl


def fitted_img(path: Path, max_w_mm: float = 176.0, max_h_mm: float = 105.0) -> Image:
    from PIL import Image as PILImage
    with PILImage.open(path) as im:
        px_w, px_h = im.size
    ratio = px_h / px_w
    w = max_w_mm * mm
    h = w * ratio
    if h > max_h_mm * mm:
        h = max_h_mm * mm
        w = h / ratio
    img = Image(str(path), width=w, height=h)
    img.hAlign = "CENTER"
    return img


# ── Custom DocTemplate with Auto TOC ───────────────────────────────────────
class ReportDocTemplate(BaseDocTemplate):
    def __init__(self, filename: str, **kw):
        super().__init__(filename, **kw)
        frame_cover = Frame(MARGIN_X, MARGIN_BOT, CONTENT_W, A4[1] - MARGIN_TOP - MARGIN_BOT,
                            id="cover_frame", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        frame_body = Frame(MARGIN_X, MARGIN_BOT, CONTENT_W, A4[1] - MARGIN_TOP - MARGIN_BOT,
                           id="body_frame", leftPadding=0, rightPadding=0, topPadding=6, bottomPadding=4)
        self.addPageTemplates([
            PageTemplate(id="Cover", frames=[frame_cover], onPage=self._draw_cover),
            PageTemplate(id="Body", frames=[frame_body], onPage=self._draw_body),
        ])

    @staticmethod
    def _draw_cover(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(NAVY)
        canvas.rect(0, A4[1] - 10 * mm, A4[0], 10 * mm, stroke=0, fill=1)
        canvas.setFillColor(HexColor("#2b6cb0"))
        canvas.rect(0, A4[1] - 12 * mm, A4[0], 2 * mm, stroke=0, fill=1)
        canvas.setFillColor(LIGHT_BG)
        canvas.rect(0, 0, A4[0], 14 * mm, stroke=0, fill=1)
        canvas.setFont("Sans", 7.5)
        canvas.setFillColor(MUTED)
        canvas.drawString(MARGIN_X, 6 * mm,
                          "Pesticide Mixture Network Project  |  Reproducible Offline Research Report  |  2026-12-18")
        canvas.restoreState()

    @staticmethod
    def _draw_body(canvas, doc):
        canvas.saveState()
        # Running header
        canvas.setStrokeColor(GRID)
        canvas.setLineWidth(0.5)
        canvas.line(MARGIN_X, A4[1] - 11.5 * mm, A4[0] - MARGIN_X, A4[1] - 11.5 * mm)
        canvas.setFont("Sans", 7.0)
        canvas.setFillColor(MUTED)
        canvas.drawString(MARGIN_X, A4[1] - 10 * mm,
                          "Pesticide Mixture Network Analysis: Dual-Target Neurotoxicity, CYP Inhibition & Psychiatric Context")
        canvas.drawRightString(A4[0] - MARGIN_X, A4[1] - 10 * mm, "Final Project Report")
        # Running footer
        canvas.line(MARGIN_X, 11.5 * mm, A4[0] - MARGIN_X, 11.5 * mm)
        canvas.drawString(MARGIN_X, 7 * mm,
                          "Repository: pesticide-mixture-network-project  |  Data: PubChem, ChEMBL, UniProt, Reactome, NHANES 2007–08")
        canvas.drawRightString(A4[0] - MARGIN_X, 7 * mm, f"Page {doc.page}")
        canvas.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style_name = flowable.style.name
            text = flowable.getPlainText()
            if style_name == "H1":
                self.notify("TOCEntry", (0, text, self.page))
            elif style_name == "H2":
                self.notify("TOCEntry", (1, text, self.page))


def build_report() -> None:
    # Load all committed datasets dynamically
    chems = load_csv(DB / "expanded_chemical_crosswalk.csv")
    bio_cross = load_csv(DB / "chembl_cross_class_bioactivity.csv")
    bio_95 = load_csv(DB / "chembl_human_activities_reviewed.csv")
    targets = load_csv(DB / "expanded_target_pathway_panel.csv")
    suscept = load_csv(DB / "individual_susceptibility_factors.csv")
    exposure = load_csv(DB / "human_exposure_studies.csv")
    nhanes = load_csv(DB / "nhanes_2007_2008_pyrethroids.csv")
    pairs_inv = load_csv(OUT / "class_pair_inventory_summary.csv")
    candidates = load_csv(INP / "neural_candidate_evidence.csv")
    symington = load_csv(INP / "symington_pair_endpoints.csv")
    pbo_eps = load_csv(INP / "pyrethrins_pbo_primary_endpoints.csv")
    net_sum = json.loads((OUT / "network_summary.json").read_text(encoding="utf-8"))

    doc = ReportDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        leftMargin=MARGIN_X,
        rightMargin=MARGIN_X,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOT,
        title="Pesticide Mixture Network Analysis Report",
        author="pesticide-mixture-network-project (reproducible skill pipeline)",
    )

    story: list = []

    # ══════════════════════════════════════════════════════════════════
    # PAGE 1: COVER
    # ══════════════════════════════════════════════════════════════════
    story.append(Spacer(1, 24 * mm))
    story.append(Paragraph("FINAL RESEARCH REPORT  •  MULTI-DATABASE NETWORK ANALYSIS",
                           ParagraphStyle("Kicker", fontName="Sans-Bold", fontSize=8.5,
                                          textColor=HexColor("#2b6cb0"), spaceAfter=6)))
    story.append(Paragraph(
        "Integrated Network Analysis of Pesticide Mixture Neurotoxicity, "
        "CYP450 Metabolic Inhibition, and Psychiatric Drug Overlap",
        s_title,
    ))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "Linking classroom pesticide formulations with public chemical, bioactivity, protein, pathway, "
        "and human biomonitoring databases to evaluate synergistic toxicity mechanisms and individual susceptibility",
        s_sub,
    ))
    story.append(Spacer(1, 12 * mm))

    cover_rows = [
        [Paragraph("<b>Final Focus Axis A</b>", s_tc_b),
         Paragraph("Deltamethrin / Permethrin + Fipronil — dual-target NaV + GABA-A neurotoxicity & shared mitochondrial/proteolytic KEs (Hirano 2023, Neuro-2a; abstract-reported CI &lt; 1 pending full text).", s_tc)],
        [Paragraph("<b>Final Focus Axis B</b>", s_tc_b),
         Paragraph("Pyrethrins + Piperonyl butoxide (PBO) — exact classroom product pair (C-082–C-090); CYP3A4 inhibition driving 5.1× 24-h mortality synergism vs 1-h knockdown antagonism & rat ATPase potentiation.", s_tc)],
        [Paragraph("<b>Comparative Context</b>", s_tc_b),
         Paragraph("Deltamethrin + Permethrin (Symington 2011, Cao 2011, Ben Slimene 2026); Fenvalerate + Haloperidol (Mandhane & Chopde 1997); 4 antipsychotics & 3 narcotics/stimulants.", s_tc)],
        [Paragraph("<b>Databases Integrated</b>", s_tc_b),
         Paragraph("PubChem (25 chemicals), ChEMBL (bioactivities + 95 audited human records), UniProtKB (20 human + 1 rat protein), Reactome, OECD AOP 442, CDC NHANES 2007–08, PubMed.", s_tc)],
        [Paragraph("<b>Network Scale</b>", s_tc_b),
         Paragraph(f"{net_sum['total_nodes']} nodes, {net_sum['total_edges']} evidence-typed edges; 6 reproducible matplotlib figures generated offline.", s_tc)],
        [Paragraph("<b>Date & Pipeline</b>", s_tc_b),
         Paragraph("2026-12-18  |  Reproducible offline build via <font name='Mono'>experiment/scripts/run_all.py</font> and <font name='Mono'>report/generate_report.py</font>.", s_tc)],
        [Paragraph("<b>Authorship</b>", s_tc_b),
         Paragraph("Pesticide Mixture Network Project (Skill-governed English PDF; regenerated offline from committed CSV/JSON snapshots).", s_tc)],
    ]
    story.append(styled_table(cover_rows, [40, 136], has_header=False))
    story.append(Spacer(1, 10 * mm))

    # Compact KPI strip on cover
    kpi_data = [[
        Paragraph("<b><font size='15' color='#0e2a47'>25</font></b><br/><font size='7' color='#475569'>Chemicals Verified<br/>(Class + Ext + Drugs)</font>",
                  ParagraphStyle("KPI", alignment=TA_CENTER, leading=11)),
        Paragraph("<b><font size='15' color='#1e4e8c'>21</font></b><br/><font size='7' color='#475569'>UniProt Proteins<br/>(20 Human + 1 Rat)</font>",
                  ParagraphStyle("KPI", alignment=TA_CENTER, leading=11)),
        Paragraph(f"<b><font size='15' color='#2f855a'>{net_sum['total_edges']}</font></b><br/><font size='7' color='#475569'>Network Edges<br/>(Evidence-Typed)</font>",
                  ParagraphStyle("KPI", alignment=TA_CENTER, leading=11)),
        Paragraph("<b><font size='15' color='#b7791f'>10</font></b><br/><font size='7' color='#475569'>Binary Mixture<br/>Study Records</font>",
                  ParagraphStyle("KPI", alignment=TA_CENTER, leading=11)),
        Paragraph("<b><font size='15' color='#9b2c2c'>6</font></b><br/><font size='7' color='#475569'>Matplotlib Figures<br/>(Offline Reproducible)</font>",
                  ParagraphStyle("KPI", alignment=TA_CENTER, leading=11)),
    ]]
    kpi_tbl = Table(kpi_data, colWidths=[35.2 * mm] * 5)
    kpi_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BG),
        ("BOX", (0, 0), (-1, -1), 0.6, GRID),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, GRID),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(kpi_tbl)
    story.append(Spacer(1, 10 * mm))
    story.append(callout(
        "Core Evidence Boundary",
        "No verified study in this repository directly measures a human-participant binary pesticide mixture "
        "causing a psychiatric disorder. Chemical identity joins, single-compound bioactivities, pathway annotations, "
        "abstract-only synergy reports, and direct experimental endpoints are explicitly separated throughout.",
        bg=HexColor("#f0f9ff"), border=BLUE,
    ))

    # Switch to Body template on Page 2
    from reportlab.platypus import NextPageTemplate
    story.append(NextPageTemplate("Body"))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════
    # PAGE 2: TABLE OF CONTENTS
    # ══════════════════════════════════════════════════════════════════
    story.append(Paragraph("Table of Contents", ParagraphStyle("TOCTitle", fontName="Sans-Bold",
                                                               fontSize=14, textColor=NAVY, spaceAfter=8)))
    toc = TableOfContents()
    toc.levelStyles = [s_toc1, s_toc2]
    story.append(toc)
    story.append(Spacer(1, 8))
    story.append(callout(
        "How to Read This Report",
        "Sections 1–3 define the final selected mixture axes, database coverage, and network join pipeline. "
        "Sections 4–6 present cross-class ChEMBL bioactivity, direct binary-mixture comparisons, and mechanistic "
        "convergence explaining why synergy occurs or reverses by endpoint. Sections 7–8 cover psychiatric disease "
        "context, individual adverse-effect susceptibility, limitations, and exact reproduction steps.",
        bg=LIGHT_BG, border=NAVY,
    ))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════
    # 1. EXECUTIVE SUMMARY & FINAL MIXTURE SCOPE
    # ══════════════════════════════════════════════════════════════════
    story.append(P("1. Executive Summary and Final Mixture Scope", s_h1))
    story.append(P(
        "This report investigates how pesticide mixtures—and co-exposure with antipsychotic or controlled psychotropic "
        "drugs—can generate non-additive neurotoxicity through convergent pharmacodynamic (PD) targets and "
        "pharmacokinetic (PK) metabolic bottlenecks. Using 111 supplied classroom formulation cases, six public "
        "databases/biomonitoring sources, and ten study-level binary-mixture records, we organize the findings around "
        "two primary interactive axes rather than an isolated single-pair review:"
    ))
    story.append(P("• <b>Axis A — Dual-Target Neurotoxicity Synergy (Deltamethrin or Permethrin + Fipronil):</b> "
                   "Literature-derived cross-class pairs combining voltage-gated sodium channel (NaV) pyrethroids with "
                   "a potent human GABA-A receptor antagonist (fipronil; ChEMBL IC50 2.3–33 nM). Hirano et al. (2023) "
                   "report shared mitochondrial, proteasome, and autophagy key events and combination index CI &lt; 1 "
                   "in mouse Neuro-2a cells (<i>abstract-verified pending subscription full text</i>).", s_bullet))
    story.append(P("• <b>Axis B — Exact Class-Product PK Inhibition (Pyrethrins + Piperonyl Butoxide [PBO]):</b> "
                   "Present directly in classroom cases C-082–C-090 (1:4 product ratio). PBO inhibits human CYP3A4 "
                   "(ChEMBL potency 501.2 nM; IC50 3,000 nM), producing 5.1-fold 24-h mosquito mortality synergism "
                   "(+71.2 co-toxicity factor) alongside 1-h knockdown antagonism (−81.2 at 2 μg; printed −115 vs "
                   "recalculated −68.3 at 10 μg), plus potentiated rat synaptosome ATPase inhibition (Kakko 2000).", s_bullet))
    story.append(P("• <b>Comparative Neuro-Psychiatric &amp; Drug-Interaction Context:</b> Same-class pyrethroid pairs "
                   "(Deltamethrin + Permethrin; Deltamethrin + Lambda-cyhalothrin) serve as endpoint-specific controls: "
                   "rat synaptosomes show additive or less-than-additive responses (Symington 2011), mouse cortical "
                   "neurons show Na+ influx antagonism (Cao 2011), and lactating rat exposure yields sex-dependent "
                   "offspring behavior without a chemical A×B test (Ben Slimene 2026). Adding four antipsychotics "
                   "(Haloperidol, Chlorpromazine, Risperidone, Clozapine) and three narcotics/stimulants (Cocaine, "
                   "Methamphetamine, Morphine) maps shared PD nodes (NaV, ADRA2A, DRD2, SLC6A3) and PK hubs (CYP3A4, "
                   "CYP2D6, CYP2C19, CES1/CES2).", s_bullet))

    # ══════════════════════════════════════════════════════════════════
    # 2. DATA SOURCES, INVENTORY & IDENTITY VERIFICATION
    # ══════════════════════════════════════════════════════════════════
    story.append(P("2. Data Sources, Chemical Inventory, and Identity Verification", s_h1))
    story.append(P("2.1 Public Databases and Audit Artifacts", s_h2))
    src_rows = [
        [P("Source / Database", s_th), P("Scope Extracted", s_th), P("Role in Network", s_th), P("Key Boundary", s_th)],
        [P("Class Excel (111 cases)", s_tc_b), P("15 normalized active/synergist names; 9 pair types; 22 surfactants", s_tc),
         P("Anchor ingredient inventory", s_tc), P("Co-occurrence in separate rows ≠ co-formulation", s_tc)],
        [P("PubChem PUG REST", s_tc_b), P("25 CIDs, InChIKeys, IUPAC names", s_tc),
         P("Canonical structure verification", s_tc), P("CID may not resolve commercial cis/trans ratio", s_tc)],
        [P("ChEMBL Web Services", s_tc_b), P("25 molecules; cross-class pChEMBL matrix + 95 audited human records", s_tc),
         P("Quantitative PD &amp; CYP bioactivity", s_tc), P("Single-chemical assays ≠ mixture outcomes", s_tc)],
        [P("UniProtKB + Reactome", s_tc_b), P("20 human proteins (12 neural + 8 PK/detox) + rat Cacna1b (Q02294)", s_tc),
         P("Pathways, disease &amp; PGx context", s_tc), P("Gene-variant diseases ≠ chemical causation", s_tc)],
        [P("OECD AOP 442 &amp; PubMed", s_tc_b), P("MIE 1353→AO 402; Hedges 2019, Pitzer 2021, Hirano 2023, Kakko 2000", s_tc),
         P("Mechanistic &amp; clearance linkage", s_tc), P("3 mixture sources verified at abstract level", s_tc)],
        [P("CDC NHANES 2007–08", s_tc_b), P("UPHOPM_E (n=2,571 paired urinary metabolite codes)", s_tc),
         P("Real-world exposure heterogeneity", s_tc), P("Shared metabolites prevent parent attribution", s_tc)],
    ]
    story.append(KeepTogether([
        styled_table(src_rows, [35, 55, 38, 48]),
        P("Table 1. Integrated public databases and course data sources. Normalized English CSVs reside in data/database/.", s_cap),
    ]))

    story.append(P("2.2 Chemical Identity Crosswalk (All 25 Normalized Substances)", s_h2))
    exact_n = sum(1 for r in chems if r["identity_match_level"] == "exact_inchikey")
    story.append(P(
        f"Normalizing spelling variants in the classroom sheet (<font name='Mono'>PBO</font>, "
        f"<font name='Mono'>Methofluthrin</font>, <font name='Mono'>Zeta cypermethrin</font>) yields "
        f"{len(pairs_inv)} exact product pairs across 111 cases (notably Pyrethrins + PBO, d-Phenothrin + Prallethrin, "
        f"Cyphenothrin + Imiprothrin, Deltamethrin + PBO, Lambda-cyhalothrin + PBO). Across all 25 substances, "
        f"<b>{exact_n}/25 achieved exact PubChem–ChEMBL InChIKey matches</b>. Six entries carry explicit join caveats: "
        f"three lack exact ChEMBL hits (Imiprothrin, Metofluthrin, Prallethrin), Pyrethrins is a multi-ester extract, "
        f"and Zeta-cypermethrin (CAS 52315-07-8) conflicts with parent cypermethrin (CID 2912) and must never be "
        f"substituted with alpha-cypermethrin (CHEMBL373204)."
    ))

    t2_rows = [[P("Chemical", s_th), P("Category", s_th), P("Cases", s_th), P("PubChem CID", s_th),
                P("ChEMBL ID", s_th), P("Match Status / Caveat", s_th)]]
    for r in chems:
        cat_short = {
            "class_pesticide": "Class pest.",
            "class_synergist": "Class syn.",
            "external_pesticide": "Ext. pest.",
            "antipsychotic": "Antipsychotic",
            "narcotic_stimulant": "Narcotic/Stim.",
        }.get(r["category"], r["category"])
        status_short = {
            "exact_inchikey": "Exact InChIKey",
            "pubchem_only": "PubChem only",
            "extract_no_exact_join": "Extract (no struct)",
            "cas_stereo_mismatch": "CAS mismatch!",
            "stereo_mismatch_caveat": "Stereo caveat",
        }.get(r["identity_match_level"], r["identity_match_level"])
        t2_rows.append([
            P(esc(r["canonical_name"]), s_tc_b if r["canonical_name"] in {"Deltamethrin", "Permethrin", "Piperonyl butoxide (PBO)", "Pyrethrins", "Fipronil", "Haloperidol"} else s_tc),
            P(cat_short, s_tc),
            P(r["class_case_count"] if "class_case_count" in r else "—", s_tc),
            P(r["pubchem_cid"], s_tc),
            P("not found (stereo)" if r["chembl_id"] == "not_found_exact_stereo" else r["chembl_id"], s_tc),
            P(status_short, s_tc),
        ])
    # Enrich case counts from class_inventory_normalized
    inv = load_csv(DB / "class_inventory_normalized.csv")
    cc: Counter[str] = Counter()
    for row in inv:
        seen = {row["ingredient_1_norm"], row["ingredient_2_norm"]}
        for name in seen:
            if name:
                cc[name] += 1
    for i, r in enumerate(chems, 1):
        t2_rows[i][2] = P(str(cc.get(r["canonical_name"], 0)), s_tc)

    t2_styles = []
    for i, r in enumerate(chems, 1):
        if r["identity_match_level"] in {"cas_stereo_mismatch", "extract_no_exact_join", "stereo_mismatch_caveat"}:
            t2_styles.append(("BACKGROUND", (5, i), (5, i), WARN_BG))
    story.append(KeepTogether([
        styled_table(t2_rows, [38, 25, 13, 21, 31, 48], extra_styles=t2_styles),
        P("Table 2. Complete 25-chemical identity crosswalk (data/database/expanded_chemical_crosswalk.csv). "
          "Highlighted rows require stereochemistry or extract-composition caution. Cases = occurrences across 111 class rows.", s_cap),
    ]))

    # ══════════════════════════════════════════════════════════════════
    # 3. MULTI-LAYER NETWORK LINKAGE & TOPOLOGY
    # ══════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story.append(P("3. Multi-Layer Linkage Methodology and Network Topology", s_h1))
    story.append(P(
        "Rather than pasting database tables side by side, <font name='Mono'>build_network_analysis.py</font> "
        "constructs a directed four-layer graph (<b>Chemicals → Human Targets &amp; Metabolic Enzymes → Reactome/AOP "
        "Pathways → Context Outcomes</b>) using NetworkX. Every edge stores an explicit evidence tag distinguishing "
        "quantitative ChEMBL assays, curated mechanisms of action, literature PD/PK evidence, and database annotations "
        "(Fig. 1). Solid lines represent empirical compound–protein links; dashed lines represent functional or genetic context."
    ))
    story.append(KeepTogether([
        fitted_img(OUT / "mixture_mechanism_network.png", max_w_mm=176, max_h_mm=104),
        P("Figure 1. Four-layer chemical–target/enzyme–pathway–outcome network connecting classroom pyrethroids, "
          "PBO, external pesticide comparators, antipsychotics, and narcotics/stimulants (generated offline via "
          "experiment/scripts/build_network_analysis.py). Context outcomes are not direct human mixture causation claims.", s_cap),
    ]))

    hub_rows = [[P("Hub Node", s_th), P("Role", s_th), P("Graph Degree", s_th), P("Cross-Class Significance", s_th)]]
    hub_notes = {
        "CYP3A4": "Bridges PBO inhibition, pyrethroids, fipronil, antipsychotics (haloperidol/chlorpromazine/clozapine) &amp; cocaine",
        "NaV_brain": "Primary pyrethroid target; also hit by haloperidol (1.2 μM), chlorpromazine (4.3 μM) &amp; cocaine (49 μM)",
        "ADRA2A": "Shared by permethrin (9.7 μM), all 4 antipsychotics (3.6–1,865 nM) &amp; morphine (141 nM)",
        "CYP2C19": "Highest CYP intrinsic clearance for DLM/CPM/TPM (Hedges 2019); hit by 4 antipsychotics",
        "CYP2D6": "Primary haloperidol/risperidone/methamphetamine clearance enzyme; PM/UM phenoconversion risk",
        "SLC6A3": "Cocaine (32 nM), antipsychotics &amp; developmental deltamethrin DAT shift (Richardson 2015)",
        "DRD2": "Core antipsychotic target (0.12–7.1 nM); EPS/catalepsy axis modulated by fenvalerate",
        "HTR2A": "Atypical/typical antipsychotic receptor (0.1–21 nM); mood/psychosis context",
        "CES1": "Primary adult liver hydrolysis (90–99% of DLM/CPM/TPM clearance) and cocaine esterase",
    }
    for h in net_sum["top_shared_hubs"]:
        hub_rows.append([
            P(esc(h["node"]), s_tc_b),
            P(h["type"], s_tc),
            P(str(h["degree"]), s_tc),
            P(hub_notes.get(h["node"], "Shared multi-layer bridge node"), s_tc),
        ])
    ev_summary = ", ".join(f"{k.replace('_', ' ')}: {v}" for k, v in sorted(net_sum["edge_counts_by_evidence"].items()))
    story.append(KeepTogether([
        styled_table(hub_rows, [26, 18, 22, 110]),
        P(f"Table 3. Top shared target and metabolic-enzyme hubs ({net_sum['total_nodes']} nodes, "
          f"{net_sum['total_edges']} edges). Edge counts by evidence level — {esc(ev_summary)}.", s_cap),
    ]))

    # ══════════════════════════════════════════════════════════════════
    # 4. CROSS-CLASS HUMAN TARGET & DRUG-METABOLISM BIOACTIVITY
    # ══════════════════════════════════════════════════════════════════
    story.append(P("4. Cross-Class Human Target and Drug-Metabolism Bioactivity", s_h1))
    story.append(P(
        "Quantitative ChEMBL human-target records reveal why co-exposure across pesticide and psychotropic classes "
        "creates converging risk profiles (Fig. 2A). Simultaneously, auditing all 95 historical human-target ChEMBL "
        "records for Permethrin, Deltamethrin, and d-Phenothrin prevents cherry-picking: <b>70.4% of Permethrin records "
        "(57/81) exceed the top test concentration</b> (AC50 &gt; 10–30 μM) and are non-active negatives (Fig. 2B). "
        "Only 4 Permethrin records and 2 d-Phenothrin records pass as screening signals requiring confirmation "
        "(e.g., Permethrin ADRA2A AC50 = 9,700 nM, activity 25220486; CNR1 AC50 = 18,161 nM, activity 25181956)."
    ))
    story.append(KeepTogether([
        fitted_img(OUT / "chembl_human_bioactivity_profile.png", max_w_mm=176, max_h_mm=80),
        P("Figure 2. (A) Best verified human pChEMBL (−log10 M) heatmap across pesticides, PBO, antipsychotics, "
          "and narcotics/stimulants; dashed vertical line separates PD receptors/channels from CYP enzymes. "
          "(B) Audit classification of 95 previously collected human ChEMBL records for three class pyrethroids.", s_cap),
    ]))

    # Key quantitative highlights table (concise, non-redundant)
    hi_rows = [
        [P("Compound (Class)", s_th), P("Key Human Target / CYP", s_th), P("ChEMBL Metric (nM)", s_th), P("pChEMBL", s_th), P("Mixture Implication", s_th)],
        [P("Fipronil (Ext. pest.)", s_tc_b), P("GABA-A channel / α1β3γ2", s_tc), P("IC50 = 2.3 / 33.0", s_tc), P("8.64 / 7.48", s_tc), P("Opposes inhibitory GABA tone vs NaV activation", s_tc)],
        [P("PBO (Class syn.)", s_tc_b), P("CYP3A4", s_tc), P("Potency = 501.2; IC50 = 3,000", s_tc), P("6.30 / 5.52", s_tc), P("PK bottleneck; slows CYP3A4 clearance", s_tc)],
        [P("Permethrin (Class)", s_tc_b), P("ADRA2A / CNR1", s_tc), P("AC50 = 9,700 / 18,161", s_tc), P("5.01 / 4.74", s_tc), P("Single-compound screening hits (μM range)", s_tc)],
        [P("Imidacloprid (Ext.)", s_tc_b), P("nAChR α4β2", s_tc), P("Ki = 720.0", s_tc), P("6.14", s_tc), P("Distinct cholinergic node (zebrafish lead)", s_tc)],
        [P("Haloperidol (AP)", s_tc_b), P("DRD2 / NaV_brain / CYP2D6", s_tc), P("Ki = 0.12 / IC50 = 1,200 / 3,640", s_tc), P("9.92 / 5.92 / 5.44", s_tc), P("Motor EPS + brain NaV + CYP2D6/3A4 overlap", s_tc)],
        [P("Chlorpromazine (AP)", s_tc_b), P("DRD2 / NaV_brain / CYP2D6", s_tc), P("IC50 = 1.0 / 4,300; Pot. = 158.5", s_tc), P("9.00 / 5.37 / 6.80", s_tc), P("Strong CYP2D6/3A4/1A2 &amp; NaV overlap", s_tc)],
        [P("Cocaine (Stim.)", s_tc_b), P("SLC6A3 (DAT) / NaV_brain", s_tc), P("Ki = 32.0 / IC50 = 49,000", s_tc), P("7.50 / 4.31", s_tc), P("Shared CES1/CYP3A4 + DAT + NaV axis", s_tc)],
        [P("Methamphetamine (Stim.)", s_tc_b), P("TAAR1 / Sigma-1", s_tc), P("EC50 = 1,300 / Ki = 8,320", s_tc), P("5.89 / 5.08", s_tc), P("Monoamine stress; CYP2D6/2B6 lit. link", s_tc)],
        [P("Morphine (Opioid)", s_tc_b), P("OPRM1 / ADRA2A", s_tc), P("Ki = 0.14 / 141.0", s_tc), P("9.85 / 6.85", s_tc), P("Mesolimbic DA reward + ADRA2A overlap", s_tc)],
    ]
    story.append(KeepTogether([
        styled_table(hi_rows, [32, 36, 36, 20, 52]),
        P(f"Table 4. Representative cross-class ChEMBL human bioactivities (data/database/chembl_cross_class_bioactivity.csv). "
          f"AP = antipsychotic; Stim. = stimulant. Complete dataset contains {len(bio_cross)} verified records across "
          f"{len({r['chemical'] for r in bio_cross})} compounds with pChEMBL hits.", s_cap),
    ]))

    # ══════════════════════════════════════════════════════════════════
    # 5. DIRECT BINARY-MIXTURE EVIDENCE & QUANTITATIVE RESULTS
    # ══════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story.append(P("5. Direct Binary-Mixture Evidence and Quantitative Results", s_h1))
    story.append(P("5.1 Expanded Study-Level Screening Matrix (10 Binary Records)", s_h2))
    story.append(P(
        "Direct mixture conclusions depend heavily on endpoint, species, ratio, and statistical test. Figure 3 "
        "summarizes all ten audited binary-mixture study records side by side—separating full-text verifications "
        "from abstract-only records and marking exact classroom product pairs."
    ))
    story.append(KeepTogether([
        fitted_img(OUT / "candidate_evidence_matrix.png", max_w_mm=176, max_h_mm=84),
        P("Figure 3. Study-level evidence matrix comparing source level, exact class-product presence, experimental "
          "model, and reported interaction direction (experiment/input/neural_candidate_evidence.csv).", s_cap),
    ]))

    story.append(P("5.2 Same-Class Pyrethroid Endpoints: Symington et al. (2011)", s_h2))
    story.append(P(
        "Symington et al. (2011) measured K+-stimulated Ca2+ influx and glutamate release in rat-brain synaptosomes "
        "(n = preparations, 8 replicates each). Figure 4 and Table 5 present the single authoritative copy of these "
        "four transcribed endpoints (no duplicate table). Three rows show no statistically significant departure from "
        "the expected sum (author-classified additive—<i>not</i> proof of equivalence). Only Deltamethrin + "
        "Lambda-cyhalothrin glutamate release departs significantly, and in the <b>less-than-additive</b> direction (p &lt; 0.05)."
    ))
    story.append(KeepTogether([
        fitted_img(OUT / "mixture_response_comparison.png", max_w_mm=170, max_h_mm=104),
        P("Figure 4. Symington et al. (2011) Tables 1–2: expected additive sum vs observed binary mixture (mean ± SE). "
          "Error bars represent SE across n preparations. Asterisked paper row (p&lt;0.05) highlighted in red.", s_cap),
    ]))

    # Unified quantitative table combining Symington + Norris/Bloomquist (zero duplication!)
    u_rows = [[P("Pair &amp; Study", s_th), P("Model / Endpoint", s_th), P("Ratio / Dose; n", s_th),
               P("Expected", s_th), P("Observed", s_th), P("Author Call / Statistical Status", s_th)]]
    u_styles = []
    for r in symington:
        is_sig = "p<0.05" in r["expected_vs_observed"]
        u_rows.append([
            P(f"{esc(r['pair'])}<br/><i>Symington 2011</i>", s_tc),
            P(f"Rat synaptosome<br/>{esc(r['endpoint'])}", s_tc),
            P(f"{r['ratio']}; n={r['n_preparations']}", s_tc),
            P(f"{r['expected_mean']} ± {r['expected_se']} {esc(r['unit'])}", s_tc),
            P(f"{r['observed_mean']} ± {r['observed_se']} {esc(r['unit'])}", s_tc),
            P(f"<b>{esc(r['author_classification'])}</b>; {esc(r['expected_vs_observed'])}", s_tc),
        ])
        if is_sig:
            u_styles.append(("BACKGROUND", (5, len(u_rows) - 1), (5, len(u_rows) - 1), HexColor("#dbeafe")))
    for r in pbo_eps:
        flag = " <b>[FLAG: print −115 vs calc −68.3]</b>" if abs(float(r["reported_co_toxicity_factor"]) - float(r["recomputed_co_toxicity_factor"])) > 1 else ""
        u_rows.append([
            P("Pyrethrins + PBO<br/><i>Norris 2021</i>", s_tc),
            P(f"Aedes aegypti<br/>{esc(r['endpoint_time'])} {esc(r['endpoint'])}", s_tc),
            P(f"{esc(r['pbo_dose'])}; ~1:1250*", s_tc),
            P(f"{r['expected_simple_sum']}%", s_tc),
            P(f"{r['mixture_mean']} ± {r['mixture_se']}%", s_tc),
            P(f"{esc(r['author_category'])} (CF {r['recomputed_co_toxicity_factor']}){flag}", s_tc),
        ])
        if "synergistic" in r["author_category"]:
            u_styles.append(("BACKGROUND", (5, len(u_rows) - 1), (5, len(u_rows) - 1), ACCENT_RED))
        elif "antagonistic" in r["author_category"]:
            u_styles.append(("BACKGROUND", (5, len(u_rows) - 1), (5, len(u_rows) - 1), WARN_BG))
    story.append(KeepTogether([
        styled_table(u_rows, [32, 28, 25, 24, 24, 43], extra_styles=u_styles),
        P("Table 5. Unified quantitative binary-mixture endpoints from Symington 2011 (Tables 1–2) and "
          "Norris &amp; Bloomquist 2021 (Tables 1–2; *class product ratio is 1:4; CF = co-toxicity factor).", s_cap),
    ]))

    story.append(P("5.3 Endpoint-Dependent Divergence: Pyrethrins + PBO (Axis B)", s_h2))
    story.append(P(
        "Norris &amp; Bloomquist (2021) directly tested an exact classroom pair (C-082–C-090) in adult female "
        "<i>Aedes aegypti</i> and demonstrated that the <b>same mixture switches sign by endpoint</b> (Fig. 5). "
        "At 2 μg PBO, 24-h mortality increases synergistically (CF +71.2; Table 3 LD50 ratio = <b>5.1-fold</b>, "
        "1.53 vs 0.30 ng/mg, non-overlapping 95% CIs), whereas 1-h knockdown drops sharply (CF −81.2). At 10 μg PBO, "
        "PBO alone causes 65% mortality (additive band +8.3), and the paper's printed knockdown factor of <b>−115</b> "
        "is arithmetically impossible from its own means (recalculated <b>−68.3</b> by "
        "<font name='Mono'>check_pyrethrins_pbo_factors.py</font>). Independently, Kakko et al. (2000; abstract) "
        "report that 1:4 pyrethrin+PBO potentiates rat cerebral synaptosome total ATPase inhibition from ~15% to 15–60% "
        "(0.1–10 μM) and 50% to 85% (100 μM), though PBO alone also inhibits ATPase above 40 μM."
    ))
    story.append(KeepTogether([
        fitted_img(OUT / "pyrethrins_pbo_divergence.png", max_w_mm=176, max_h_mm=78),
        P("Figure 5. Norris &amp; Bloomquist (2021) Pyrethrins + PBO endpoints in <i>Aedes aegypti</i>. "
          "(A) Observed mixture (±SE) vs single-compound responses and expected simple sum. "
          "(B) Co-toxicity factors highlighting the printed −115 vs recalculated −68.3 discrepancy.", s_cap),
    ]))

    # ══════════════════════════════════════════════════════════════════
    # 6. MECHANISTIC CONVERGENCE: WHY SYNERGY OR REVERSAL OCCURS
    # ══════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story.append(P("6. Mechanistic Convergence: Why Synergy and Endpoint Reversal Occur", s_h1))
    mech_rows = [
        [P("Interaction Pattern", s_th), P("Focus Pair / Evidence", s_th), P("Plausible Mechanism (Hypothesis)", s_th), P("Status &amp; Verification Gap", s_th)],
        [P("Dual-target PD synergy<br/>(Super-additive)", s_tc_b),
         P("Deltamethrin / Permethrin + Fipronil<br/>(Hirano 2023, Neuro-2a)", s_tc),
         P("Pyrethroids prolong excitatory NaV opening; fipronil blocks inhibitory GABA-A Cl− channels (IC50 2.3–33 nM). "
           "Both converge on mitochondrial membrane potential loss, proteasome inhibition &amp; autophagy imbalance.", s_tc),
         P("Abstract reports CI &lt; 1. Exact CI values, dose matrix, n &amp; GABA-mediation rescue test remain unverified.", s_tc)],
        [P("PK metabolic blockade<br/>(Endpoint-specific)", s_tc_b),
         P("Pyrethrins + PBO (C-082–C-090)<br/>(Norris 2021; Kakko 2000)", s_tc),
         P("PBO inhibits CYP3A4 (ChEMBL 501 nM–3 μM), preventing Phase I detoxification and sustaining lethality. "
           "Early knockdown antagonism may reflect altered uptake/distribution or receptor competition.", s_tc),
         P("Insect 24-h mortality LD50 5.1× verified. Human internal dose &amp; CYP causation of rat ATPase effect open.", s_tc)],
        [P("Same-target competition<br/>(Sub-additive / antag.)", s_tc_b),
         P("Deltamethrin + Permethrin (Cao 2011)<br/>Deltamethrin + LCH (Symington 2011)", s_tc),
         P("Lower-efficacy Type I permethrin competitively displaces higher-efficacy Type II deltamethrin at NaV "
           "(Schild slope 1.10, 95% CI 0.99–1.21; pA2 4.43 μM), blunting peak Na+ influx.", s_tc),
         P("Direct cell/synaptosome evidence verified. Cao p=0.459 is an 11-pyrethroid mix, not this binary pair.", s_tc)],
        [P("Neuro-drug modulation<br/>(Motor/DA axis)", s_tc_b),
         P("Fenvalerate + Haloperidol<br/>(Mandhane &amp; Chopde 1997)", s_tc),
         P("Pyrethroid effects on NaV, DA release, or adrenergic/motor tone can shift D2-blockade catalepsy "
           "thresholds; haloperidol itself binds human NaV (1.2 μM) and CYP2D6/3A4.", s_tc),
         P("Abstract only (mice). Not evidence of altered schizophrenia efficacy; A×B stats need full text.", s_tc)],
    ]
    story.append(KeepTogether([
        styled_table(mech_rows, [31, 38, 63, 44]),
        P("Table 6. Synthesis of plausible synergistic, antagonistic, and drug-modulating mechanisms across the finalized axes.", s_cap),
    ]))
    story.append(P(
        "<b>Key insight on same-class vs cross-class pairs:</b> Within Symington's own Table 2, four pairs achieved "
        "super-additive glutamate release (Deltamethrin + cypermethrin, fenpropathrin, S-bioallethrin, or cismethrin; "
        "p&lt;0.05), but none match exact class-list chemical identities (generic cypermethrin cannot be substituted for "
        "alpha- or zeta-cypermethrin). In contrast, <b>cross-class dual targeting</b> (Pyrethroid + Fipronil) and "
        "<b>PK enzyme inhibition</b> (Pyrethrins + PBO) offer mechanistically coherent, orthogonal routes to "
        "enhanced toxicity—precisely explaining why simple dose-addition assumptions can underestimate mixture risk."
    ))

    # ══════════════════════════════════════════════════════════════════
    # 7. PSYCHIATRIC DISEASE LINKS & INDIVIDUAL VARIABILITY
    # ══════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story.append(P("7. Psychiatric Disease Context and Individual Adverse-Effect Variability", s_h1))
    story.append(P("7.1 Linking Neural Targets to Psychiatric &amp; Neurological Disease Context", s_h2))
    story.append(P(
        "Across the 20 human UniProt/Reactome proteins profiled, several core targets carry established human "
        "genetic-disease annotations or clinical psychiatric roles: <b>SCN1A</b> (P35498, 6 disease annotations; "
        "Dravet syndrome DI-01023), <b>SCN8A</b> (Q9UQD0, 4 annotations; epilepsy/cognitive impairment DI-03398/03296), "
        "<b>GABRA1</b> (P14867, 4 annotations; absence/myoclonic epilepsy DI-00299/03086), and <b>SLC6A3/DAT</b> "
        "(Q01959, parkinsonism-dystonia DI-02782; ongoing ADHD research). In rodent studies, developmental deltamethrin "
        "exposure reduces DAT and D1 receptor levels (Pitzer 2021; Richardson 2015), and early postnatal DEL+PER "
        "alters sex-specific anxiety-like behavior (Ben Slimene 2026). These converge biologically with antipsychotic "
        "targets (DRD2/HTR2A/ADRA2A) and stimulant/opioid reward nodes (SLC6A3/TAAR1/OPRM1)—but <b>do not prove that "
        "pesticide mixtures cause epilepsy, ADHD, schizophrenia, or addiction in humans</b>."
    ))

    story.append(P("7.2 Why Adverse Effects Vary Across Individuals (PK, Genetics, Age, Sex &amp; Exposure)", s_h2))
    story.append(P(
        "Even at identical external doses, internal neurotoxic burden differs dramatically across individuals. "
        "Hedges et al. (2019; PMID 29779438) scaled human expressed-enzyme clearances to adult liver and showed that "
        "<b>CES1/CES2 dominate adult pyrethroid clearance (90–99%)</b>, whereas CYP450 oxidation accounts for "
        "<b>2% (deltamethrin), 10% (cis-permethrin), and 1% (trans-permethrin)</b> (Fig. 6A)—with <b>CYP2C19</b> "
        "showing the highest intrinsic CYP clearance. Thus, adults with intact CES1 buffer moderate CYP variation, "
        "<i>except</i> under (a) <b>fetal/infant life stages</b> with immature CES1 expression, (b) <b>CYP/CES genetic "
        "polymorphisms</b> (e.g., CYP2C19/CYP2B6/CYP2D6 poor metabolizers, PON1 variants), or (c) <b>co-exposure "
        "phenoconversion</b> (PBO/antipsychotics/cocaine competing for CYP3A4, CYP2D6, and CES1). Real-world "
        "biomonitoring confirms highly skewed exposure: in CDC NHANES 2007–08 (n=2,571 paired codes), only "
        "<b>7 participants (0.27%)</b> co-detected cis-DBCA and trans-DCCA, 403 (15.7%) had trans-DCCA alone, and "
        "2,130 (82.8%) were below detection limits (Fig. 6B)."
    ))
    story.append(KeepTogether([
        fitted_img(OUT / "individual_susceptibility_exposure.png", max_w_mm=176, max_h_mm=74),
        P("Figure 6. (A) Adult human liver clearance share: CES1/CES2 hydrolysis vs CYP450 oxidation (Hedges et al. 2019, "
          "PMID 29779438). (B) CDC NHANES 2007–08 urinary metabolite co-detection (log scale; raw unweighted counts, "
          "not nationally representative prevalence; data/database/nhanes_2007_2008_pyrethroids.csv).", s_cap),
    ]))

    sus_rows = [[P("Driver Domain", s_th), P("Gene / Factor", s_th), P("Affected Compounds", s_th),
                 P("Mechanism of Inter-Individual Shift", s_th), P("Evidence Basis", s_th)]]
    for r in suscept:
        sus_rows.append([
            P(esc(r["factor_domain"]), s_tc_b),
            P(esc(r["factor_or_gene"]), s_tc),
            P(esc(r["affected_compounds"]), s_tc),
            P(esc(r["mechanism_of_variability"]), s_tc),
            P(esc(r["source"]), s_tc),
        ])
    story.append(KeepTogether([
        styled_table(sus_rows, [32, 29, 34, 53, 28]),
        P("Table 7. Structured matrix of individual adverse-effect susceptibility factors (data/database/individual_susceptibility_factors.csv).", s_cap),
    ]))

    # ══════════════════════════════════════════════════════════════════
    # 8. LIMITATIONS, EVIDENCE BOUNDARIES & REPRODUCIBILITY
    # ══════════════════════════════════════════════════════════════════
    story.append(P("8. Limitations, Evidence Boundaries, and Reproducibility", s_h1))
    lim_items = [
        "<b>Abstract-only primary sources:</b> Hirano 2023 (DOI 10.1016/j.tox.2023.153687; subscription paywall), "
        "Mandhane &amp; Chopde 1997 (PMID 9357167), and Kakko 2000 (PMID 10665420) require full-text inspection to "
        "verify exact CI values, dose matrices, confidence intervals, sample sizes, and statistical tests.",
        "<b>Human-outcome gap:</b> Human iPSC MEA data (Saavedra 2021) lack binary A+B groups; cohort PBPK studies "
        "(Thepaut 2024, Quindroit 2021) estimate exposure rather than observed clinical outcomes; EFSA/OECD 2025 "
        "noted high uncertainty in single-chemical fetal PBK predictions (Maass 2023).",
        "<b>Species &amp; endpoint mismatch:</b> Mosquito mortality/knockdown (Norris 2021) and zebrafish assays "
        "(Life 2025, ANOVA/Tukey without additive-sum test) cannot establish mammalian psychiatric outcomes.",
        "<b>Offline snapshot scope:</b> API snapshots in data/database/ reflect targeted queries on 2026-12-18; "
        "missing ChEMBL hits (Imiprothrin, Metofluthrin, Prallethrin) do not imply biological inactivity. "
        "Legacy workbooks retain non-API curation; only normalized English CSV exports feed this report.",
    ]
    for item in lim_items:
        story.append(P(f"• {item}", s_bullet))

    story.append(P("8.1 Priority Follow-Up Experiments", s_h2))
    story.append(P(
        "1) Obtain Hirano 2023 full text and perform dose-matrix synergy validation (Bliss/Loewe + CI 95% bounds) for "
        "<b>Deltamethrin/Permethrin + Fipronil</b> with GABA-A/mitochondrial rescue controls in human iPSC-derived "
        "neurons. 2) Measure hepatic CYP3A4/CYP2C19/CES1 inhibition kinetics for <b>Pyrethrins/Deltamethrin + PBO</b> "
        "and antipsychotic co-exposures (Haloperidol/Clozapine) to test phenoconversion thresholds. 3) Re-analyze "
        "individual-level exposure cohorts with parent-specific biomarkers alongside CYP2C19/CYP2D6/PON1 genotypes.",
    ))

    repro_rows = [
        [P("Step", s_th), P("Script", s_th), P("Primary Output(s)", s_th)],
        [P("1", s_tc_b), P("<font name='Mono'>export_legacy_workbooks.py</font>", s_tc),
         P("class_inventory_normalized.csv, chembl_human_activities_reviewed.csv, nhanes_2007_2008_pyrethroids.csv", s_tc)],
        [P("2", s_tc_b), P("<font name='Mono'>verify_chemical_identifiers.py</font>", s_tc),
         P("chemical_identifier_crosswalk.csv (25 chemicals), class_pair_inventory_summary.csv (9 pairs)", s_tc)],
        [P("3", s_tc_b), P("<font name='Mono'>build_neural_candidate_review.py</font>", s_tc),
         P("neural_candidate_evidence_summary.md (10 study-level rows)", s_tc)],
        [P("4", s_tc_b), P("<font name='Mono'>build_mixture_evidence.py</font>", s_tc),
         P("mixture_response_comparison.png/.pdf (Fig. 4), pyrethrins_pbo_divergence.png (Fig. 5)", s_tc)],
        [P("5", s_tc_b), P("<font name='Mono'>check_pyrethrins_pbo_factors.py</font>", s_tc),
         P("Arithmetic check flagging printed −115 vs recalculated −68.3 co-toxicity factor", s_tc)],
        [P("6", s_tc_b), P("<font name='Mono'>build_network_analysis.py</font>", s_tc),
         P("network_edges.csv, network_summary.json, Figs. 1–3 &amp; Fig. 6 (PNG)", s_tc)],
        [P("7", s_tc_b), P("<font name='Mono'>report/generate_report.py</font>", s_tc),
         P("report/pesticide_mixture_network_report.pdf (auto TOC via multiBuild)", s_tc)],
    ]
    story.append(KeepTogether([
        P("8.2 Offline Reproduction Commands", s_h2),
        styled_table(repro_rows, [12, 60, 104]),
        P("Table 8. One-command offline pipeline: run <font name='Mono'>python experiment/scripts/run_all.py</font> "
          "from repository root (requirements: matplotlib, reportlab, openpyxl, requests, networkx).", s_cap),
    ]))

    # ══════════════════════════════════════════════════════════════════
    # 9. REFERENCES
    # ══════════════════════════════════════════════════════════════════
    story.append(P("9. References", s_h1))
    refs = [
        "Symington, S. B. et al. (2011). Binary mixtures of pyrethroids produce differential effects on Ca2+ influx and glutamate release at isolated presynaptic nerve terminals from rat brain. <i>Pesticide Biochemistry and Physiology</i>, 99(2), 131–139. https://doi.org/10.1016/j.pestbp.2010.11.009",
        "Cao, Z. et al. (2011). Additivity of pyrethroid actions on sodium influx in cerebrocortical neurons in primary culture. <i>Environmental Health Perspectives</i>, 119(9), 1239–1246. https://doi.org/10.1289/ehp.1003394",
        "Hirano, T. et al. (2023). An adverse outcome pathway-based approach to assess the neurotoxicity by combined exposure to current-use pesticides. <i>Toxicology</i>, 500, 153687. https://doi.org/10.1016/j.tox.2023.153687 (abstract/open metadata verified; Neuro-2a cells)",
        "Hirano, T. et al. (2021). Neurotoxicity of a pyrethroid pesticide deltamethrin is associated with the imbalance in proteolytic systems caused by mitophagy activation and proteasome inhibition. <i>Toxicology and Applied Pharmacology</i>, 430, 115723. PMID 34520793.",
        "Norris, E. J., &amp; Bloomquist, J. R. (2021). Co-toxicity factor analysis reveals numerous plant essential oils are synergists of natural pyrethrins against <i>Aedes aegypti</i> mosquitoes. <i>Insects</i>, 12(2), 154. https://doi.org/10.3390/insects12020154 (open-access PDF committed in data/literature/)",
        "Kakko, I., Toimela, T., &amp; Tähti, H. (2000). Piperonyl butoxide potentiates the synaptosome ATPase inhibiting effect of pyrethrin. <i>Chemosphere</i>, 40(3), 301–305. PMID 10665420. https://doi.org/10.1016/S0045-6535(99)00264-7",
        "Ben Slimene, S. et al. (2026). Early postnatal exposure to permethrin and deltamethrin mixtures induces sex-specific hippocampal neurobehavioral and neurochemical alterations in adulthood. <i>Neurotoxicology</i>, 114, 103468. https://doi.org/10.1016/j.neuro.2026.103468",
        "Mandhane, S. N., &amp; Chopde, C. T. (1997). Neurobehavioral effects of low level fenvalerate exposure in mice. <i>Indian Journal of Experimental Biology</i>, 35(6), 623–627. PMID 9357167.",
        "Hedges, L. et al. (2019). Metabolism of deltamethrin and <i>cis</i>- and <i>trans</i>-permethrin by human expressed cytochrome P450 and carboxylesterase enzymes. <i>Xenobiotica</i>, 49(5), 521–527. PMID 29779438. https://doi.org/10.1080/00498254.2018.1474283",
        "Pitzer, E. M. et al. (2021). Effects of pyrethroids on brain development and behavior: Deltamethrin. <i>Neurotoxicology and Teratology</i>, 87, 106983. PMID 33848594. https://doi.org/10.1016/j.ntt.2021.106983",
        "Richardson, J. R. et al. (2015). Developmental pesticide exposure reproduces features of attention deficit hyperactivity disorder. <i>FASEB Journal</i>, 29(5), 1960–1972. https://doi.org/10.1096/fj.14-260901",
        "Yoon, J., &amp; Tak, J.-H. (2026). Synergistic transition from type-I-like to type-II-like symptomology in a pyrethroid mixture in <i>Musca domestica</i> L. <i>Pest Management Science</i>, 82(10), 9614–9627. https://doi.org/10.1002/ps.70998",
        "OECD (2025). Adverse Outcome Pathway 442: Binding to voltage-gated sodium channels during development leading to cognitive impairment. https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/06/adverse-outcome-pathway-on-binding-to-voltage-gate-sodium-channels-during-development-leading-to-cognitive-impairment_13a21ee2/3acd09e8-en.pdf",
        "Thepaut, A. et al. (2024); Quindroit, P. et al. (2021); Saavedra, L. et al. (2021); Maass, C. et al. (2023); Corcellas, C. et al. (2012); HBM4EU (2022). Exposure/PBPK/iPSC records compiled in data/database/human_exposure_studies.csv.",
        "CDC NHANES 2007–2008 Laboratory Data: Pyrethroid Herbicides and Organophosphate Metabolites (UPHOPM_E.xpt). https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/UPHOPM_E.xpt",
        "Public Chemical/Protein/Pathway APIs: PubChem PUG REST (https://pubchem.ncbi.nlm.nih.gov), ChEMBL (https://www.ebi.ac.uk/chembl/), UniProtKB (https://www.uniprot.org), and Reactome (https://reactome.org). Accessed 2026-12-18.",
    ]
    for i, ref in enumerate(refs, 1):
        story.append(Paragraph(f"[{i}]  {ref}", s_ref))

    doc.multiBuild(story)
    print(f"PDF written: {PDF_PATH} ({doc.page} pages)")


if __name__ == "__main__":
    build_report()
