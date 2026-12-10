"""Report per-tick duration statistics for one or more CSV files."""
import argparse
import csv
import math
import statistics
from pathlib import Path


def read_ticks(path):
    values = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, None) != ["mspt"]:
            raise ValueError(f"{path}: expected a single mspt column")
        for row in rows:
            try:
                if len(row) != 1:
                    raise ValueError
                value = float(row[0])
                if not math.isfinite(value) or value < 0:
                    raise ValueError
            except ValueError:
                raise ValueError(f"{path}:{rows.line_num}: invalid tick time") from None
            values.append(value)
    if not values:
        raise ValueError(f"{path}: empty sample")
    return sorted(values)


def report(path):
    samples = read_ticks(path)
    n = len(samples)
    p95 = samples[math.ceil(n * 0.95) - 1]
    p99 = samples[math.ceil(n * 0.99) - 1]
    over = sum(ms > 50 for ms in samples)
    return (f"{path.name}  n={n}  mean={statistics.mean(samples):.2f}  "
            f"median={statistics.median(samples):.2f}  p95={p95:.2f}  "
            f"p99={p99:.2f}  max={samples[-1]:.2f}  >50ms={over/n:.1%}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        for file in args.files:
            print(report(file))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
