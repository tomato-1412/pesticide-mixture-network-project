"""Join supplied case rows to bounded PubChem and ChEMBL identity extracts."""
from pathlib import Path
import csv
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT = ROOT / "data", ROOT / "experiment" / "output"
OUT.mkdir(exist_ok=True)
FOCUS = {"Deltamethrin", "Permethrin", "Lambda-cyhalothrin"}

raw = load_workbook(DATA / "Insecticide_Ingredient_Combinations_Classroom.xlsx", read_only=True).active
cases = {n: [] for n in FOCUS}
for row in list(raw)[1:]:
    for idx in (1, 4):
        if row[idx].value in FOCUS:
            cases[row[idx].value].append(str(row[0].value))

identity_sheet = load_workbook(DATA / "Pesticide_Active_Identity_Audit_20261218.xlsx", read_only=True)["성분 식별 감사"]
identity = {r[0].value: r for r in list(identity_sheet)[1:] if r[0].value in FOCUS}
chembl_sheet = load_workbook(DATA / "Pesticide_9_Pair_Human_Bioactivity_Exposure_DB_Audit_20261218.xlsx", read_only=True)["ChEMBL 식별 감사"]
chembl = {r[0].value: r for r in list(chembl_sheet)[1:] if r[0].value in FOCUS}

cols = ["ingredient", "class_case_ids", "class_CAS", "PubChem_CID", "PubChem_InChIKey", "ChEMBL_ID", "ChEMBL_InChIKey", "identity_match", "PubChem_URL", "ChEMBL_URL", "evidence_scope"]
with (OUT / "focus_cross_db_identity_links.csv").open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=cols)
    writer.writeheader()
    for name in sorted(FOCUS):
        a, b = identity[name], chembl[name]
        cas, cid, pubkey = str(a[1].value), str(a[2].value), str(a[3].value)
        chembl_id, chembl_key = str(b[1].value), str(b[3].value)
        assert pubkey == chembl_key and str(b[5].value) == "예", name
        writer.writerow(dict(ingredient=name, class_case_ids=";".join(cases[name]), class_CAS=cas,
            PubChem_CID=cid, PubChem_InChIKey=pubkey, ChEMBL_ID=chembl_id,
            ChEMBL_InChIKey=chembl_key, identity_match="yes; exact InChIKey",
            PubChem_URL=f"https://pubchem.ncbi.nlm.nih.gov/compound/{cid}", ChEMBL_URL=str(b[7].value),
            evidence_scope="chemical identity only; no binary target or pathway mediation established"))
print("Verified 3 class ingredient → PubChem → ChEMBL identity links by exact InChIKey.")
