"""Read the fixed report layout and project its editable tables from sources."""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LAYOUT_PATH = ROOT / "experiment/report_input/report_layout.json"


def load_layout():
    return json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))


def read_rows(relative_path):
    with (ROOT / relative_path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def table_rows(block):
    rows = read_rows(block["source"])
    match block["id"]:
        case "TAB_KHAN":
            return (
                ("Strain", "Ordered ingredient ratio", "CI", "Interpretation"),
                *(
                    (
                        row["strain"].replace("_", " ").capitalize(),
                        f'{row["mixture_order"]}: {row["active_ingredient_ratio"]}',
                        row["combination_index"],
                        row["interaction_category"].capitalize(),
                    )
                    for row in rows
                ),
            )
        case "TAB_EPA":
            return (
                ("Population", "With PBO (n, %)", "Without PBO (n, %)"),
                *(
                    (
                        row["population"],
                        f'{row["with_pbo_determined"]}, {row["with_pbo_moderate_percent"]}%',
                        f'{row["without_pbo_determined"]}, {row["without_pbo_moderate_percent"]}%',
                    )
                    for row in rows
                ),
            )
        case _:
            raise ValueError(f'Unknown table ID: {block["id"]}')
