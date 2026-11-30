"""Imperium OSS: transparent, local opportunity ranking."""
import argparse
import csv
from pathlib import Path

FIELDS = ("name", "service", "stage", "value", "fit", "source")
STAGES = {"new": 10, "qualified": 20, "quoted": 30, "won": 0, "lost": 0}

def load(path):
    with open(path, newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if not set(FIELDS).issubset(reader.fieldnames or []):
            raise ValueError("Required columns: " + ", ".join(FIELDS))
        rows = []
        for line, row in enumerate(reader, 2):
            try:
                row["value"] = float(row["value"])
                row["fit"] = int(row["fit"])
                if not 0 <= row["fit"] <= 5 or not 0 <= row["value"] < float("inf"):
                    raise ValueError("invalid fit or value")
                if row["stage"] not in STAGES or not row["name"].strip():
                    raise ValueError("invalid stage or missing name")
            except (ValueError, TypeError) as error:
                raise ValueError(f"Row {line}: {error}") from error
            rows.append(row)
        return rows

def score(row):
    if row["stage"] in ("lost", "won"):
        return 0
    return row["fit"] * 10 + STAGES[row["stage"]]

def rank(rows):
    return sorted((r for r in rows if r["stage"] not in ("lost", "won")),
                  key=lambda r: (score(r), r["value"]), reverse=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    try:
        rows = load(args.csv)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    active = rank(rows)
    print(f"Active opportunities: {len(active)} | Pipeline: ${sum(r['value'] for r in active):,.2f}")
    for row in active[:args.limit]:
        print(f"{score(row):3} | {row['name']} | {row['service']} | {row['stage']} | ${row['value']:,.2f} | {row['source']}")

if __name__ == "__main__":
    main()
