"""Check known final-revision errors; emit source-linked coverage review aids."""
import csv
import hashlib
import re
import sys
from pathlib import Path
from docx import Document
from check_report_content import all_visible_text

ROOT = Path(__file__).resolve().parents[2]

def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def check(path):
    doc = Document(path)
    text = all_visible_text(path)
    failures = []
    if re.search(r"positive values indicate synergy|negative values indicate antagonism", text, re.I):
        failures.append("Norris classification requires the inclusive +/-20 additive band, not sign alone")
    if re.search(r"fipronil[- ]heavy", text, re.I):
        failures.append("Khan 1:6.79 and 1:4.84 fipronil:deltamethrin ratios are deltamethrin-heavy")
    if re.search(r"at least as potent as fipronil alone", text, re.I):
        failures.append("Overlapping BMD10 intervals do not establish equivalence or superiority")
    if re.search(r"potency decrease", text, re.I):
        failures.append("Lower LD50 means increased insecticidal potency in this assay")
    if re.search(r"five public databases", text, re.I) and not re.search(r"\b(?:QuickGO|Gene Ontology)\b", text, re.I):
        failures.append("Five databases claimed but only four named; identify the fifth source or correct the count")
    if re.search(r"single defined activity", text, re.I):
        failures.append("ChEMBL audit contains multiple assays; describe the selected activity record")
    if re.search(r"(?:reduced|decreased)\s+(?:peak\s+)?sodium current\s+from\s*[−-]583\.6.{0,35}(?:to|toward)\s*[−-]316\.2", text, re.I | re.S):
        failures.append("Su 2025 reverses control and permethrin: control -316.2 pA, treated -583.6 pA")
    if re.search(r"seizure(?:s|\s+phenotypes?)\s+in\s+(?:all\s+)?seven\s+(?:cases|patients)", text, re.I):
        failures.append("Mohamed 2004 observed seizures in two of seven prospective patients")
    if re.search(r"\bphenypyrazole\b", text, re.I):
        failures.append("Chemical class typo: phenylpyrazole")
    source_confusions = (
        (r"\bKakko\b.{0,100}\b(?:fipronil|human GABA|insect ATPase)\b", "Kakko 2000 studied pyrethrin + PBO inhibition of rat synaptosome ATPase, not fipronil or human GABA receptors"),
        (r"\bHirano\b.{0,100}\b(?:mosquito|EPA/NOAC)\b", "Hirano 2023 BMD10 is a mouse Neuro-2a cell-viability endpoint, not a mosquito or EPA-class endpoint"),
        (r"\b(?:EPA\s+(?:10|40|50|90)|NOAC|neurogenerative)\b", "Unsupported EPA/NOAC classification or invented endpoint; verify the exact source before using it"),
        (r"\b(?:Norvatis-German|Kim_2013_ratio_ci|Kato 2000)\b", "Unverified or wrong source name; use the repository's verified reference and source ledgers"),
    )
    for pattern, message in source_confusions:
        if re.search(pattern, text, re.I | re.S):
            failures.append(message)
    if re.search(r"\bEPA\s*\(2004\)|Environmental Protection Agency\.\s*\(2004\)", text, re.I):
        if "Review of Piperonyl butoxide Incident Reports".casefold() not in text.casefold():
            failures.append("EPA 2004 poison-center source is titled 'Review of Piperonyl butoxide Incident Reports' in institutional_references.csv; correct the reference")
        if "067501-2004-05-10a.pdf" not in text:
            failures.append("EPA 2004 reference lacks the verified official document URL from institutional_references.csv")
    # A numbered reference without a traceable identifier cannot be reconciled
    # with the verified paper and institutional reference ledgers.
    references = re.search(r"(?:^|\n)\s*(?:\d+[.]\s*)?References\s*\n(?P<entries>.*)", text, re.I | re.S)
    if references:
        for line in references.group("entries").splitlines():
            if re.match(r"^\s*\d+[.]\s+", line) and not re.search(r"(?:10\.\d{4,9}/\S+|https?://\S+|PMID\s*:?\s*\d+)", line, re.I):
                failures.append("Reference lacks DOI, PMID or official source URL: " + line[:85])
    for table in doc.tables:
        for row in table.rows:
            value = " | ".join(c.text for c in row.cells)
            if re.search(r"(?<![\d.])\+?8\.3(?!\d)", value) and re.search(r"\b(?:slightly\s+)?synergistic\b", value, re.I):
                failures.append("Norris +8.3 is additive, not synergistic")
    if re.search(r"\[\s*(?:Figure|Fig\.)\s*\d+\s*:", text, re.I):
        failures.append("Bracketed figure placeholder remains")
    figure_e_hash = hashlib.sha256((ROOT / 'experiment/figures/figure_e_gene_pathway.png').read_bytes()).hexdigest()

    # Inspect caption-local drawing relationships, including paragraphs in tables.
    paragraphs = list(doc.element.body.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'))
    def ptext(p):
        return ''.join(n.text or '' for n in p.iter() if n.tag.endswith('}t'))
    def caption(p):
        return re.match(r'^\s*(?:Figure|Fig\.)\s*(\d+)\s*(?:[:.\u2013-]|\(\s*source\s*:)', ptext(p), re.I)
    def images(p):
        return [n for n in p.iter() if n.tag.endswith('}blip')]
    for i, p in enumerate(paragraphs):
        match = caption(p)
        if not match:
            continue
        nearby = images(p)
        for direction in (-1, 1):
            for distance in range(1, 4):
                j = i + direction * distance
                if not 0 <= j < len(paragraphs) or caption(paragraphs[j]):
                    break
                nearby += images(paragraphs[j])
        if not nearby:
            failures.append(f"Figure {match.group(1)} caption has no nearby image; inspect placement")
        for image in nearby:
            rid = image.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
            if not rid or rid not in doc.part.rels or doc.part.rels[rid].is_external:
                failures.append(f"Figure {match.group(1)} has a missing or external image relationship")
            elif hashlib.sha256(doc.part.rels[rid].target_part.blob).hexdigest() == figure_e_hash:
                if re.search(r'\b(?:PBO|CYP3A4)\b', ptext(p), re.I):
                    failures.append(f"Figure {match.group(1)} caption describes PBO/CYP3A4, absent from the embedded FIG_E plot")
                if re.search(r'\bsolid links?\b|\bPubChem CID\s*(?:→|->)\s*ChEMBL\b', ptext(p), re.I):
                    failures.append(f"Figure {match.group(1)} caption claims solid database-join links absent from FIG_E; the prepared plot shows GO annotations and dashed hypothesis links")

    refs = rows('data/literature/verified_references.csv')
    known = {r['doi'].lower() for r in refs}
    # Reconcile author-year citations in the body with the generated reference list.
    reference_text = references.group('entries') if references else ''
    ledger = {(r['authors_full'].split(';')[0].split()[-1], str(r['publication_year'])): r for r in refs}
    body_text = text[:references.start()] if references else text
    for surname, year in set(re.findall(r'\b([A-Z][A-Za-z-]{2,})\s+(20\d{2})\b', body_text)):
        if (surname, year) in ledger and not re.search(rf'\b{re.escape(surname)}\b.*\b{year}\b', reference_text, re.I | re.S):
            failures.append(f'Body citation {surname} {year} is absent from the generated reference list')
    for surname, year in (('Freeborn', '2015'), ('Alloisio', '2015'), ('Wang', '2024'), ('Gao', '2026'), ('Osimitz', '2009')):
        if re.search(rf'\b{surname}\s+{year}\b', body_text, re.I) and not re.search(rf'\b{surname}\b.*\b{year}\b', reference_text, re.I | re.S):
            failures.append(f'Required cited source {surname} {year} is missing from References')
    for doi in set(re.findall(r'10\.\d{4,9}/[^\s<>"\]]+', text)):
        if doi.rstrip('.,;)').lower() not in known:
            print('REVIEW: DOI not matched to reference master:', doi)
    for row in rows('experiment/report_input/findings.csv'):
        terms = [row['source_id'], row['value']]
        present = any(t not in {'NA', 'reported', '0'} and t.lower() in text.lower() for t in terms)
        print(f"REVIEW {row['finding_id']} ({row['priority']}): {'candidate text match' if present else 'inspect coverage'}; {row['endpoint']}; source {row['source_path']}")
    print('REVIEW: match author-year/numbered citations to references manually; DOI matching alone is incomplete.')
    print('REVIEW: BMD10 display needs all five source conditions and comparator limits; verify FIG_A or table, including fipronil 0.35-3.10.')
    print('REVIEW: match each figure caption to the actual plotted labels; FIG_E covers NaV/GABA-A and GO context, not a PBO/CYP3A4 plot.')
    print('REVIEW: distinguish this report\'s table numbers from cited source table numbers; check every local Table reference, especially Table 3.')
    print('REVIEW: keep EPA table headers together and verify the LD50, ATPase, database and human-health interpretations against revision notes.')
    for failure in failures:
        print('FAIL:', failure)
    return 1 if failures else 0

if __name__ == '__main__':
    raise SystemExit(check(Path(sys.argv[1])))
