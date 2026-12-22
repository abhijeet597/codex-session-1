"""Tests for summarise.py."""
import subprocess
import sys
from pathlib import Path
import summarise

ROOT = Path(__file__).parents[1]

def test_compute_statistics() -> None:
    """Compute correct statistics for a small sequence."""
    result = summarise.compute_statistics([1.0, 2.0, 3.0])
    assert result["count"] == 3
    assert result["mean"] == 2.0
    assert result["minimum"] == 1.0
    assert result["median"] == 2.0
    assert result["maximum"] == 3.0

def test_sales_output_is_unchanged() -> None:
    """Preserve the sales summary output."""
    result = subprocess.run([sys.executable, "summarise.py", "sales.csv"], cwd=ROOT, capture_output=True, text=True)
    expected = (ROOT / "before_refactor_output.txt").read_text(encoding="utf-8").split("--- missing.csv ---")[0].rstrip() + "\n"
    assert result.returncode == 0
    assert result.stdout == expected

def test_missing_file_is_a_clear_error() -> None:
    """Report a missing input without a traceback."""
    result = subprocess.run([sys.executable, "summarise.py", "missing.csv"], cwd=ROOT, capture_output=True, text=True)
    assert result.returncode != 0
    assert result.stderr.startswith("Error: ")
    assert "Traceback" not in result.stderr
