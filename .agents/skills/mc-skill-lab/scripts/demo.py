"""Tiny package smoke test; this is not a complete YAML parser."""
from pathlib import Path
base = Path(__file__).resolve().parents[1]
entry = (base / "SKILL.md").read_text(encoding="utf-8")
def matches(folder_name, text):
    parts = text.split("---", 2)
    return len(parts) == 3 and "name: " + folder_name in parts[1].splitlines()
assert matches(base.name, entry)
assert not matches("wrong-name", entry)
for name in ["references/guide.md", "references/prompts.md", "scripts/demo.py"]:
    assert (base / name).is_file() and name in entry
print("PASS", base.name, "package paths present, incorrect name rejected")
