"""Rebuild one named modifier and deduplicate completion and cast events."""
from fractions import Fraction
events = {"p1", "p2", "p3"}
events.add("p1")
mods = {"other": 4}
hp = Fraction(12)
def cap():
    return 20 + sum(mods.values())

def form(enabled):
    global hp
    ratio = hp / cap()
    if enabled:
        mods["demo:stone"] = 12
    else:
        mods.pop("demo:stone", None)
    hp = ratio * cap()

for _ in range(10):
    form(True)
    form(True)
    assert (hp, cap()) == (18, 36)
    form(False)
assert (hp, cap()) == (12, 24) and len(events) == 3
spent, energy, ready = set(), 100, 0
for request, time in [("a", 10), ("a", 10), ("b", 11)]:
    if request not in spent and time >= ready and energy >= 25:
        spent.add(request)
        energy -= 25
        ready = time + 5
assert energy == 75
print("PASS restored", hp, cap(), "energy", energy)
