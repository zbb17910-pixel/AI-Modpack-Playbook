"""Seat and pose replay; no live world collision checks."""
seats = {}
def board(name, seat):
    if seat in seats or name in seats.values():
        return False
    seats[seat] = name
    return True

first = board("Ada", "pilot")
conflict = board("Bo", "pilot")
second = board("Bo", "cargo")
assert first and not conflict and second
pose = (0, 10, 20, 0)
for update in [(2, 30, 50, 90), (1, 12, 22, 0)]:
    if update[0] > pose[0]:
        pose = update
_, x, z, degrees = pose
dx, dz = 2, 0
for _ in range(degrees // 90):
    dx, dz = -dz, dx
exit_point = (x + dx, z + dz)
seats.pop("pilot")
assert exit_point == (30, 52) and seats == {"cargo": "Bo"}
print("PASS", exit_point, seats)
