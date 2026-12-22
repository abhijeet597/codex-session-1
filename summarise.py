"""Summarise the units and revenue columns in a sales CSV file."""
import argparse
import csv
import statistics
import sys
from typing import Dict, List, Sequence, Tuple

Number = float
Stats = Dict[str, Number]

def read_file(csv_path: str) -> List[Dict[str, str]]:
    """Read rows from a CSV file."""
    with open(csv_path, newline="", encoding="utf-8") as csv_file:
        return list(csv.DictReader(csv_file))

def pick_numeric_columns(rows: Sequence[Dict[str, str]]) -> Tuple[Dict[str, List[Number]], Dict[str, int]]:
    """Extract numeric units and revenue values and count blanks."""
    if not rows or not {"units", "revenue"}.issubset(rows[0]):
        raise ValueError("CSV must contain units and revenue columns")
    values: Dict[str, List[Number]] = {"units": [], "revenue": []}
    missing = {"units": 0, "revenue": 0}
    for row in rows:
        for column in values:
            raw_value = (row.get(column) or "").strip()
            if not raw_value:
                missing[column] += 1
            else:
                try:
                    values[column].append(float(raw_value))
                except ValueError as error:
                    raise ValueError(f"invalid {column} value: {raw_value!r}") from error
    return values, missing

def compute_statistics(values: Sequence[Number]) -> Stats:
    """Compute the requested statistics for numeric values."""
    return {"count": len(values), "mean": statistics.mean(values), "standard deviation": statistics.stdev(values) if len(values) > 1 else 0.0, "minimum": min(values), "median": statistics.median(values), "maximum": max(values)}

def print_table(values: Dict[str, List[Number]], missing: Dict[str, int]) -> None:
    """Print the units and revenue summary table."""
    for column in ("units", "revenue"):
        summary = compute_statistics(values[column])
        print(f"{column}:")
        for name, value in summary.items():
            print(f"  {name}: {value:.6f}" if isinstance(value, float) else f"  {name}: {value}")
        print(f"  missing values: {missing[column]}")

def main() -> int:
    """Parse arguments, summarise the CSV, and report errors."""
    parser = argparse.ArgumentParser(description="Summarise units and revenue in a sales CSV.")
    parser.add_argument("csv_path", help="path to the CSV file")
    args = parser.parse_args()
    try:
        values, missing = pick_numeric_columns(read_file(args.csv_path))
        print_table(values, missing)
    except (OSError, csv.Error, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
