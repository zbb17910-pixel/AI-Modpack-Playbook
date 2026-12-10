"""Rows are eligible, online team IDs inside the zone at each scoring point."""
def points(rows):
    result = {"A": 0, "B": 0}
    for row in rows:
        present = set(row) & set(result)
        if len(present) == 1:
            result[present.pop()] += 1
    return result

awards = {}
def settle(match, rows):
    score = points(rows)
    if score["A"] != score["B"]:
        awards.setdefault(match, max(score, key=score.get))
    return score

events = ["AAAAA"] * 6 + ["B"] * 5 + ["AB"] * 4
score = settle("demo", events)
settle("demo", events)
settle("tie", ["A", "B"] + [""] * 13)
assert score == {"A": 6, "B": 5} and awards == {"demo": "A"}
assert points(["", "AB", "spectator"]) == {"A": 0, "B": 0}
print("PASS", score, awards)
