"""Recount literal two-ingredient pairings in the supplied class workbook."""

import csv
from collections import defaultdict
from pathlib import Path

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/source/class_pesticide_ingredients.xlsx"
OUTPUT = ROOT / "experiment/analysis/class_pair_screen.csv"


def main() -> None:
    sheet = load_workbook(SOURCE, read_only=True, data_only=True).active
    rows = list(sheet.values)
    assert rows[0][:5] == (
        "Case ID", "Ingredient 1", "CAS No. 1", "Concentration 1 (%)", "Ingredient 2"
    )
    pairs: dict[tuple[str, str], list[str]] = defaultdict(list)
    for row in rows[1:]:
        if row[1] and row[4]:
            pair = tuple(sorted((str(row[1]).strip(), str(row[4]).strip())))
            pairs[pair].append(str(row[0]))

    with OUTPUT.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(("ingredient_1", "ingredient_2", "co_listed_cases", "case_ids", "source_file"))
        for pair, case_ids in sorted(pairs.items(), key=lambda item: (-len(item[1]), item[0])):
            writer.writerow((*pair, len(case_ids), ";".join(case_ids), SOURCE.name))
    print(f"{len(rows)-1} cases; {sum(map(len, pairs.values()))} two-ingredient cases; {len(pairs)} literal pairs")


if __name__ == "__main__":
    main()
