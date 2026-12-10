"""Detect overlapping ownership and stale evidence using fictitious build IDs."""
from collections import defaultdict
assignments = {"one": ["seats", "registry"], "two": ["hud", "registry"]}
writers = defaultdict(list)
for author, files in assignments.items():
    for file in files:
        writers[file].append(author)
clashes = sorted(k for k, v in writers.items() if len(v) > 1)
build = "demo-04"
facts = [("demo-04", "server"), ("demo-03", "observer"), ("demo-04", "driver")]
needed = {"server", "observer", "driver"}
missing = needed - {kind for version, kind in facts if version == build}
assert clashes == ["registry"] and missing == {"observer"}
print("PASS conflicts", clashes, "missing evidence", sorted(missing))
