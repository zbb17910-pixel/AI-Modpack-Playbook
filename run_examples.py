"""Run the twelve portable demos and the cross-chapter scenario."""
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
demos = sorted((root / ".agents/skills").glob("mc-*/scripts/demo.py"))
if len(demos) != 12:
    raise SystemExit("Expected 12 demos. Check the .agents folder was extracted.")
with tempfile.TemporaryDirectory(prefix="playbook test ") as other:
    for script in demos + [root / "examples/station.py"]:
        print("\n" + script.relative_to(root).as_posix(), flush=True)
        subprocess.run([sys.executable, "-B", "-E", str(script)], cwd=other, check=True, timeout=20)
print("\nPASS 12 independent exercises + 1 station replay. No live game tests.")
