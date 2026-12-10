"""2D footprint preflight only. The game must still rotate block states."""
w, d, x, z = 9, 13, 4, 0
for i in range(4):
    w, d, x, z = d, w, d - 1 - z, x
    if i == 0:
        assert (w, d, x, z) == (13, 9, 12, 4)
assert (w, d, x, z) == (9, 13, 4, 0)
cells = {(i, j) for i in range(-4, -4 + w) for j in range(12, 12 + d)}
chunks = {(i // 16, j // 16) for i, j in cells}
protected = {(-1, 17)}
assert len(chunks) == 4 and cells & protected
assert not cells & {(5, 17)}
print("PASS chunks", sorted(chunks), "skip", sorted(cells & protected))
