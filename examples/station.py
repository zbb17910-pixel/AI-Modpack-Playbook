"""Model one fictional match, shipment, order and claim. No game runtime required."""
import json


def reload_copy(state):
    return json.loads(json.dumps(state))


def minute(state, index, eligible):
    if not 1 <= index <= 15 or index in state["seen"]:
        return
    state["seen"].append(index)
    sides = set(eligible) & {"A", "B"}
    if len(sides) == 1:
        state["score"][sides.pop()] += 1


def finish(state):
    a, b = state["score"]["A"], state["score"]["B"]
    if len(state["seen"]) == 15 and a != b:
        state["awards"].setdefault("mine-7/round-3", "A" if a > b else "B")


def press(job, power=0, output_free=False):
    job["battery"] += power
    if job["phase"] == "new" and job["raw"] >= 4:
        job["raw"] -= 4
        job["held"] = 4
        job["phase"] = "running"
    while job["phase"] == "running" and job["battery"] >= 20:
        job["battery"] -= 20
        job["steps"] += 1
        if job["steps"] == 5:
            job["held"] = 0
            job["phase"] = "pending"
    if job["phase"] == "pending" and output_free:
        job["delivered"] += 1
        job["phase"] = "done"


def claim(state, who, space):
    if who != state["recipient"] or not space or state["claimed"]:
        return False
    state["claimed"] = True
    state["bag"] += 1
    return True


def main():
    match = {"seen": [], "score": {"A": 0, "B": 0}, "awards": {}}
    rows = ["AA"] * 6 + ["B"] * 5 + ["AB"] * 4
    for i, row in enumerate(rows, 1):
        minute(match, i, row)
    finish(match)
    match = reload_copy(match)
    minute(match, 15, "B")
    finish(match)
    assert match["score"] == {"A": 6, "B": 5}
    assert match["awards"] == {"mine-7/round-3": "A"}
    print("1. score 6:5, one priority slot")

    boat = {"crew": {"pilot": "Alice", "cargo": "Bob"}, "materials": 4, "return": {}}
    rider = boat["crew"].pop("cargo")
    boat["return"][rider] = "dock"
    boat = reload_copy(boat)
    boat["crew"]["cargo"] = "Cam"
    landing = boat["return"].pop("Bob")
    assert landing == "dock" and boat["crew"]["cargo"] == "Cam"
    print("2. Bob returns to dock, Cam keeps seat, four materials")

    job = {"phase": "new", "raw": boat["materials"], "held": 0, "battery": 0,
           "steps": 0, "delivered": 0}
    boat["materials"] = 0
    press(job, 99)
    assert (job["steps"], job["held"], job["battery"], job["delivered"]) == (4, 4, 19, 0)
    press(job, 1)
    assert job["phase"] == "pending" and job["delivered"] == job["battery"] == 0
    job = reload_copy(job)
    for free in (False, False, True, True):
        press(job, output_free=free)
    assert (boat["materials"], job["raw"], job["held"], job["delivered"]) == (0, 0, 0, 1)
    print("3. 99+1 energy, one output after restart")

    order = {"recipient": "Alice", "claimed": False, "bag": 0}
    full = claim(order, "Alice", False)
    order = reload_copy(order)
    denied = claim(order, "Cam", True)
    first = claim(order, "Alice", True)
    repeat = claim(order, "Alice", True)
    assert (full, denied, first, repeat, order["bag"]) == (False, False, True, False, 1)
    print("4. one claim, no duplicate")
    print("PASS station replay (simulated state only)")


if __name__ == "__main__":
    main()
