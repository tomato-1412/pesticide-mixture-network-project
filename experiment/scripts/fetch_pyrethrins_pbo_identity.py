"""Retrieve bounded PubChem and ChEMBL identity records for the new pair audit."""

from datetime import datetime, timezone
import json
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "database" / "raw"
OUT.mkdir(parents=True, exist_ok=True)

RECORDS = {
    "pubchem_compound_5794.json": "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/5794/property/IUPACName,InChIKey,MolecularFormula/JSON",
    "pubchem_compound_60202781.json": "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/60202781/property/IUPACName,InChIKey,MolecularFormula/JSON",
    "chembl_molecule_CHEMBL1201131.json": "https://www.ebi.ac.uk/chembl/api/data/molecule/CHEMBL1201131.json",
    "chembl_molecule_CHEMBL2108766.json": "https://www.ebi.ac.uk/chembl/api/data/molecule/CHEMBL2108766.json",
}

manifest = []
for filename, url in RECORDS.items():
    entry = {"file": filename, "url": url, "retrieved_utc": datetime.now(timezone.utc).isoformat()}
    try:
        request = Request(url, headers={"User-Agent": "PesticideMixtureCourseProject/1.0", "Accept": "application/json"})
        with urlopen(request, timeout=25) as response:
            content = response.read()
        payload = json.loads(content)
        if not isinstance(payload, dict) or not payload:
            raise ValueError("empty or invalid JSON object")
        (OUT / filename).write_bytes(content)
        entry["status"] = "retrieved"
        print("saved", filename)
    except Exception as exc:
        entry["status"] = f"failed: {type(exc).__name__}: {exc}"
        print("failed", filename, type(exc).__name__, exc)
    manifest.append(entry)

(OUT / "retrieval_manifest_pyrethrins_pbo.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
if any(entry["status"] != "retrieved" for entry in manifest):
    raise SystemExit("One or more records failed; see retrieval_manifest_pyrethrins_pbo.json")
