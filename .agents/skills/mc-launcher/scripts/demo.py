"""Byte integrity and activation exercise. No network, signatures or real launcher."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory(prefix="demo update ") as folder:
    root = Path(folder)
    current = root / "active.txt"
    prefs = root / "keys.txt"
    current.write_bytes(b"A")
    prefs.write_bytes(b"custom")
    expected = sha256(b"B").digest()
    def apply(payload, interrupt=False):
        staged = root / "stage.tmp"
        staged.write_bytes(payload)
        if sha256(staged.read_bytes()).digest() != expected or interrupt:
            return False
        staged.replace(current)
        return True

    wrong = apply(b"X")
    stopped = apply(b"B", interrupt=True)
    assert not wrong and not stopped and current.read_bytes() == b"A"
    ok = apply(b"B")
    assert ok and current.read_bytes() == b"B" and prefs.read_bytes() == b"custom"
    print("PASS wrong bytes rejected, interruption preserved A, active B, keys intact")
