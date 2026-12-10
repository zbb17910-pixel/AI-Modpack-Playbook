"""Logical GUI rectangles, not physical display pixels."""
def layout(w, h):
    usable = w - 24
    bottom = h - 54 - 8
    if usable < 100 or bottom < 96:
        return "compact", None
    box = (w - 112, bottom - 22, w - 12, bottom)
    return ("split" if usable >= 340 else "single"), box

modes = []
for w, h in [(640, 360), (480, 270), (300, 200), (160, 120)]:
    mode, box = layout(w, h)
    modes.append(mode)
    if box:
        left, top, right, bottom = box
        assert 0 <= left < right <= w and 0 <= top < bottom <= h - 54
assert modes == ["split", "split", "single", "compact"]
screen = ("order-B", 3)
responses = [("order-A", 5), ("order-B", 2), ("order-B", 4)]
for order, version in responses:
    if order == screen[0] and version > screen[1]:
        screen = (order, version)
assert screen == ("order-B", 4)
print("PASS", modes, screen)
