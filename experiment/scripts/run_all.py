"""Run the complete offline reproduction pipeline and verify generated outputs."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = [
    "experiment/scripts/export_legacy_workbooks.py",
    "experiment/scripts/verify_chemical_identifiers.py",
    "experiment/scripts/build_neural_candidate_review.py",
    "experiment/scripts/build_mixture_evidence.py",
    "experiment/scripts/check_pyrethrins_pbo_factors.py",
    "experiment/scripts/build_network_analysis.py",
    "report/generate_report.py",
]


def main() -> None:
    for script in SCRIPTS:
        print(f"==> Running {script}")
        result = subprocess.run([sys.executable, script], cwd=ROOT, check=False)
        if result.returncode != 0:
            raise SystemExit(f"Failed: {script} (exit code {result.returncode})")
    print("All offline pipeline steps completed cleanly.")


if __name__ == "__main__":
    main()
