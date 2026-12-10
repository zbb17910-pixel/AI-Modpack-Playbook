"""Repeatable demo using only this skill's sample files."""
from pathlib import Path
from tick_report import report

base = Path(__file__).resolve().parents[1] / "examples"
before = report(base / "before.csv")
after = report(base / "after.csv")
assert "mean=40.00" in before and "p95=40.00" in before
assert "mean=26.00" in after and "p95=120.00" in after and ">50ms=6.0%" in after
print(before)
print(after)
print("PASS synthetic samples only")
