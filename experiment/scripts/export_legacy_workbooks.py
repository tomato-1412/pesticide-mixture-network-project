"""Extract normalized English CSVs from the supplied class and audited Excel workbooks.

Runs completely offline using openpyxl so downstream scripts and report generation
do not depend on Korean worksheet names or broken legacy workbook references.
"""
from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
DB_OUT = DATA / "database"
DB_OUT.mkdir(parents=True, exist_ok=True)

NAME_MAP = {
    "PBO": "Piperonyl butoxide (PBO)",
    "Piperonyl butoxide (PBO)": "Piperonyl butoxide (PBO)",
    "Methofluthrin": "Metofluthrin",
    "Metofluthrin": "Metofluthrin",
    "Zeta cypermethrin": "Zeta-cypermethrin",
    "Zeta-Cypermethrin": "Zeta-cypermethrin",
    "α-Cypermethrin": "alpha-Cypermethrin",
    "페퍼민트오일": "Peppermint oil",
}

ROLE_MAP = {
    "Piperonyl butoxide (PBO)": "synergist",
    "Peppermint oil": "botanical_oil",
}

REVIEW_STATUS_MAP = {
    "개별 성분 선별 신호; 원문 재검증 필요": "screening_signal",
    "판정 불확실; 숫자만으로 양성 처리 금지": "inconclusive",
    "시험 상한보다 큰 값; 양성 반응 아님": "above_top_conc",
    "비활성/음성 기록": "inactive",
}


def norm_name(val: object) -> str:
    if val is None:
        return ""
    s = re.sub(r"\s+", " ", str(val).strip())
    return NAME_MAP.get(s, s)


def export_class_inventory() -> tuple[int, int]:
    wb = load_workbook(DATA / "source" / "class_pesticide_ingredients.xlsx", read_only=True)
    rows = list(wb.active.iter_rows(values_only=True))
    wb.close()
    out_rows = []
    pair_counts: Counter[str] = Counter()
    for r in rows[1:]:
        case_id = str(r[0]).strip() if r[0] is not None else ""
        ing1 = norm_name(r[1])
        cas1 = str(r[2]).strip() if r[2] is not None else ""
        conc1 = "" if r[3] is None else str(r[3]).strip()
        ing2 = norm_name(r[4])
        cas2 = str(r[5]).strip() if r[5] is not None else ""
        conc2 = "" if r[6] is None else str(r[6]).strip()
        surf = str(r[7]).strip() if r[7] is not None else ""
        cas3 = str(r[8]).strip() if r[8] is not None else ""
        conc3 = "" if r[9] is None else str(r[9]).strip()
        pair_key = " + ".join(sorted([ing1, ing2])) if ing1 and ing2 else ""
        if pair_key:
            pair_counts[pair_key] += 1
        out_rows.append({
            "case_id": case_id,
            "ingredient_1_norm": ing1,
            "cas_1": cas1,
            "conc_1_pct": conc1,
            "role_1": ROLE_MAP.get(ing1, "active_ingredient") if ing1 else "",
            "ingredient_2_norm": ing2,
            "cas_2": cas2,
            "conc_2_pct": conc2,
            "role_2": ROLE_MAP.get(ing2, "active_ingredient") if ing2 else "",
            "normalized_pair": pair_key,
            "surfactant": surf,
            "cas_3": cas3,
            "conc_3_pct": conc3,
        })
    out_path = DB_OUT / "class_inventory_normalized.csv"
    with out_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)
    return len(out_rows), len(pair_counts)


def export_chembl_reviewed_95() -> int:
    wb = load_workbook(DATA / "database" / "human_bioactivity_exposure_review.xlsx", read_only=True)
    rows = list(wb["사람 표적 활동 95건"].iter_rows(values_only=True))
    wb.close()
    out_rows = []
    for r in rows[1:]:
        raw_status = str(r[14]).strip() if r[14] is not None else ""
        status_en = REVIEW_STATUS_MAP.get(raw_status, "unclassified")
        out_rows.append({
            "ingredient": norm_name(r[0]),
            "activity_id": "" if r[1] is None else str(r[1]).strip(),
            "chembl_id": "" if r[2] is None else str(r[2]).strip(),
            "target_name": "" if r[3] is None else str(r[3]).strip(),
            "target_chembl_id": "" if r[4] is None else str(r[4]).strip(),
            "target_organism": "" if r[5] is None else str(r[5]).strip(),
            "assay_description": "" if r[6] is None else str(r[6]).strip().replace("\n", " "),
            "standard_type": "" if r[7] is None else str(r[7]).strip(),
            "standard_relation": "" if r[8] is None else str(r[8]).strip(),
            "standard_value": "" if r[9] is None else str(r[9]).strip(),
            "standard_units": "" if r[10] is None else str(r[10]).strip(),
            "activity_comment": "" if r[11] is None else str(r[11]).strip(),
            "data_validity_comment": "" if r[12] is None else str(r[12]).strip(),
            "review_status": status_en,
            "activity_url": "" if r[15] is None else str(r[15]).strip(),
            "document_chembl_id": "" if r[16] is None else str(r[16]).strip(),
        })
    out_path = DB_OUT / "chembl_human_activities_reviewed.csv"
    with out_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)
    return len(out_rows)


def export_nhanes_and_exposure() -> tuple[int, int]:
    # Clean, English-standardized transcription matching the audited workbook sheets
    nhanes_rows = [
        {"category": "Both detected (cis-DBCA & trans-DCCA)", "count": 7, "pct_of_paired": round(7 / 2571 * 100, 2),
         "metabolite_note": "Deltamethrin-linked (cis-DBCA) + shared pyrethroid metabolite (trans-DCCA)",
         "source_url": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/UPHOPM_E.xpt"},
        {"category": "cis-DBCA only", "count": 31, "pct_of_paired": round(31 / 2571 * 100, 2),
         "metabolite_note": "URDCB3LC=0, URDTCCLC=1 (trans-DCCA < LOD)",
         "source_url": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/UPHOPM_E.xpt"},
        {"category": "trans-DCCA only", "count": 403, "pct_of_paired": round(403 / 2571 * 100, 2),
         "metabolite_note": "URDTCCLC=0 (shared by permethrin, cypermethrin, cyfluthrin)",
         "source_url": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/UPHOPM_E.xpt"},
        {"category": "Neither detected (< LOD)", "count": 2130, "pct_of_paired": round(2130 / 2571 * 100, 2),
         "metabolite_note": "Below detection limit does not prove zero exposure",
         "source_url": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/UPHOPM_E.xpt"},
    ]
    with (DB_OUT / "nhanes_2007_2008_pyrethroids.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(nhanes_rows[0].keys()))
        w.writeheader()
        w.writerows(nhanes_rows)

    exposure_rows = [
        {"study": "Thepaut et al. 2024", "compounds": "Deltamethrin; Permethrin; Cypermethrin",
         "data_type": "Pregnancy cohort biomarkers + PBPK", "population_or_model": "French Elfe cohort (maternal/fetal brain prediction)",
         "key_finding": "Model estimates cis-permethrin dominates maternal brain burden; deltamethrin dominates fetal brain burden",
         "mixture_limit": "3-chemical PBPK estimate; brain levels not directly measured; no observed adverse outcome",
         "source_url": "https://pubmed.ncbi.nlm.nih.gov/38460660/"},
        {"study": "Saavedra et al. 2021", "compounds": "Deltamethrin; Permethrin",
         "data_type": "Human iPSC neuron/astrocyte MEA", "population_or_model": "Single-chemical human-derived neuronal network",
         "key_finding": "Each compound altered firing and burst metrics independently",
         "mixture_limit": "No binary A+B group; nominal media concentration not directly comparable to fetal free brain level",
         "source_url": "https://doi.org/10.1093/toxsci/kfab008"},
        {"study": "Quindroit et al. 2021", "compounds": "Deltamethrin; Permethrin; Cypermethrin; Cyfluthrin",
         "data_type": "Urine biomarkers + reverse-dosimetry PBPK", "population_or_model": "French ENNS cohort (4-compound mixture)",
         "key_finding": "Median estimated daily intake: permethrin 8.1 ng/kg/day; deltamethrin 34.3 ng/kg/day",
         "mixture_limit": "External intake estimate; does not resolve internal brain concentration or binary interaction",
         "source_url": "https://pubmed.ncbi.nlm.nih.gov/33031810/"},
        {"study": "Corcellas et al. 2012", "compounds": "Lambda-cyhalothrin; Permethrin; Bifenthrin",
         "data_type": "Human breast milk monitoring", "population_or_model": "Brazil, Colombia, Spain milk samples",
         "key_finding": "Lambda-cyhalothrin and permethrin detected in all analyzed samples (abstract); bifenthrin also detected",
         "mixture_limit": "Infant exposure indicator; does not measure neurotoxicity or exact pair synergy",
         "source_url": "https://pubmed.ncbi.nlm.nih.gov/22717642/"},
        {"study": "HBM4EU 2022", "compounds": "Deltamethrin; Lambda-cyhalothrin; Permethrin; Bifenthrin",
         "data_type": "Multi-cohort urinary metabolite assessment", "population_or_model": "Europe and Israel cohorts (3-PBA, DCCA, DBCA, ClF3CA)",
         "key_finding": "Shared metabolites (e.g., ClF3CA for lambda-cyhalothrin/bifenthrin; DCCA for permethrin/cypermethrin) prevent unique parent attribution",
         "mixture_limit": "Guidance values are benchmarks, not measured internal mixture concentrations",
         "source_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9416723/"},
        {"study": "Maass et al. 2023", "compounds": "Deltamethrin",
         "data_type": "Fetal brain PBK model vs DNT battery", "population_or_model": "ADI-assumed single compound vs 0.5 uM in-vitro threshold",
         "key_finding": "Model predicted fetal brain levels below in-vitro DNT test threshold",
         "mixture_limit": "Single-chemical model; EFSA/OECD 2025 noted high overall model uncertainty and did not adopt conclusion",
         "source_url": "https://pubmed.ncbi.nlm.nih.gov/36637193/"},
    ]
    with (DB_OUT / "human_exposure_studies.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(exposure_rows[0].keys()))
        w.writeheader()
        w.writerows(exposure_rows)
    return len(nhanes_rows), len(exposure_rows)


def main() -> None:
    n_cases, n_pairs = export_class_inventory()
    n_acts = export_chembl_reviewed_95()
    n_nhanes, n_exp = export_nhanes_and_exposure()
    print(f"Exported class inventory ({n_cases} cases, {n_pairs} normalized pairs), "
          f"{n_acts} reviewed ChEMBL human activities, {n_nhanes} NHANES rows, {n_exp} exposure studies.")


if __name__ == "__main__":
    main()
