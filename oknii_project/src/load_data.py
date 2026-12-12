import csv
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "data" / "source.csv"


def load_rows(path=SOURCE):
    rows = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            rows.append(row)
    return rows
