"""Reachability with all/any groups; names represent knowledge, not inventory."""
graph = {
    "frame": ({"bench"}, set()),
    "fold": ({"frame"}, set()), "low": ({"frame"}, set()),
    "alley": ({"fold"}, set()), "mine": ({"low"}, set()),
    "swap": ({"frame"}, {"alley", "mine"}),
    "loop1": ({"loop2"}, set()), "loop2": ({"loop1"}, set()),
}
def reach(disabled):
    known = {"bench"}
    while True:
        new = {k for k, (all_of, any_of) in graph.items()
               if all_of <= known and (not any_of or any_of & known)}
        new -= disabled | known
        if not new:
            return known
        known.update(new)

assert all("swap" in reach({branch}) for branch in ("fold", "low"))
assert "swap" not in reach({"fold", "low"})
missing = set(graph) - reach(set())
assert missing == {"loop1", "loop2"}
units = min(64 // 4, 1600 // (5 * 20))
assert units == 16
print("PASS unreachable", sorted(missing), "ideal output", units)
