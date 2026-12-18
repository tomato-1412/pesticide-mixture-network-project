"""Save the unmodified JSON responses behind the report's database identifiers.

Run explicitly when refreshing snapshots; normal report generation is offline.
"""
from datetime import datetime, timezone
import json
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "database" / "raw"
OUT.mkdir(parents=True, exist_ok=True)

records = {
    **{f"chembl_molecule_{identifier}.json": f"https://www.ebi.ac.uk/chembl/api/data/molecule/{identifier}.json"
       for identifier in ("CHEMBL1593566", "CHEMBL1525", "CHEMBL2251732")},
    **{f"chembl_activity_{identifier}.json": f"https://www.ebi.ac.uk/chembl/api/data/activity/{identifier}.json"
       for identifier in ("25220486", "25181956")},
    **{f"pubchem_compound_{cid}.json": f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/property/IUPACName,InChIKey,MolecularFormula/JSON"
       for cid in (40585, 40326, 6440557)},
    "uniprot_protein_Q02294.json": "https://rest.uniprot.org/uniprotkb/Q02294?format=json",
}

manifest = []
for filename, url in records.items():
    request = Request(url, headers={"User-Agent": "PesticideMixtureCourseProject/1.0 (research reproducibility)", "Accept": "application/json"})
    try:
        with urlopen(request, timeout=25) as response:
            content = response.read()
            record = json.loads(content)
            if not isinstance(record, dict) or not record:
                raise ValueError("empty or non-object JSON response")
            (OUT / filename).write_bytes(content)
            manifest.append({"file": filename, "url": url, "retrieved_utc": datetime.now(timezone.utc).isoformat(), "status": "retrieved"})
            print("saved", filename)
    except Exception as exc:
        manifest.append({"file": filename, "url": url, "retrieved_utc": datetime.now(timezone.utc).isoformat(), "status": f"failed: {type(exc).__name__}: {exc}"})
        print("failed", filename, type(exc).__name__, exc)

(OUT / "retrieval_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
