import csv
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "data" / "source.csv"
NUMERIC = ("stars", "forks", "open_issues")


def load_rows(path=SOURCE):
    rows = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            for key in NUMERIC:
                row[key] = int(row[key])
            rows.append(row)
    return rows
