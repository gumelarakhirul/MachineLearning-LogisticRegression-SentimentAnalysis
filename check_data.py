"""Check the input data without fitting models or changing files."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_rows(filename, required):
    with (ROOT / filename).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = set(required).difference(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{filename}: missing columns {sorted(missing)}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{filename}: empty dataset")
    for number, row in enumerate(rows, 2):
        if None in row or any(not (row[key] or "").strip() for key in required):
            raise ValueError(f"{filename}: incomplete record {number}")
    return rows


def main():
    rows = read_rows("dataset_review_restoran.csv", ["review", "sentiment"])
    groups = {}
    for row in rows:
        text = " ".join(row["review"].casefold().split())
        label = row["sentiment"].strip()
        if label not in {"positive", "negative"}:
            raise ValueError("Unexpected sentiment label")
        groups.setdefault(text, set()).add(label)
    print(f"Reviews: {len(rows)}, distinct normalized texts: {len(groups)}")
    print("Repeated rows:", len(rows) - len(groups))
    print("Texts with conflicting labels:", sum(len(v) > 1 for v in groups.values()))


if __name__ == "__main__":
    main()
