import csv
import json
import pathlib


def csv_to_json(csv_path: str | pathlib.Path, json_path: str | pathlib.Path) -> list[dict]:
    with open(csv_path, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    for row in rows:
        row["age"] = int(row["age"])
        row["grade"] = int(row["grade"])

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(rows, file, ensure_ascii=False, indent=2)

    return rows