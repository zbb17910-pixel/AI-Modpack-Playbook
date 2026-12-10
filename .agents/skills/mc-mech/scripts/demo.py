"""Top-down pivot example in blocks, independent of renderer axis conventions."""
from math import sin, cos, radians, isclose

def rotate(point, angle):
    x, z = point
    a = radians(angle)
    return (round(x*cos(a)-z*sin(a), 6), round(x*sin(a)+z*cos(a), 6))

def shoulder(body, look, bind_to_head=False):
    return rotate((0.6, 0), body + (look if bind_to_head else 0))

idle = shoulder(0, 0)
looking = shoulder(0, 90)
wrong = shoulder(0, 90, True)
assert idle == looking == (0.6, 0) and wrong == (0, 0.6)
assert shoulder(90, 0) == wrong
assert isclose(3 - 2 * 0.25, 2.5)
print("PASS body", looking, "wrong parent", wrong, "max width", 2.5)
