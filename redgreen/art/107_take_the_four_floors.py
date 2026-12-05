"""A small climb repeated daily adds up to more exercise than most planned workouts."""
from redgreen.draw import *

TITLE = "Take the four floors"
CAPTION = "Four floors twice a day is 2,000 floors a year."
THEME = "health"
ALT = ("Cross-section of a five-level building. On the left, a lift shaft outlined in dashed red, a person standing "
       "in the cabin. On the right, a solid green switchback staircase with a person climbing it.")

FLOORS = [830, 710, 590, 470, 350]
SL, SR = 420, 960


def flight(k):
    """Stair steps from floor k to floor k + 1, alternating direction."""
    y0, y1 = FLOORS[k], FLOORS[k + 1]
    xa, xb = (SL + 60, SR - 60) if k % 2 == 0 else (SR - 60, SL + 60)
    steps = 8
    pts = [(xa, y0)]
    for i in range(steps):
        x = xa + (xb - xa) * (i + 1) / steps
        y = y0 - (y0 - y1) * (i + 1) / steps
        pts += [(pts[-1][0], y), (x, y)]
    return poly(pts, G, MID)


def stair_fig(x, y, h):
    """A walking figure, feet on (x, y), front foot one tread (15 px) higher."""
    j = joints(x, y, "walk", h)
    j["knee_front"], j["foot_front"] = (x + 30, y - 45), (x + 28, y - 15)
    nx, ny = j["neck"]
    hx, hy = j["hip"]
    shoulder = (nx + (hx - nx) * 0.10, ny + (hy - ny) * 0.10)
    w = h / 20
    b = poly([j["hip"], j["neck"]], W, w)
    for side in ("back", "front"):
        b += poly([shoulder, j[f"elbow_{side}"], j[f"hand_{side}"]], W, w)
        b += poly([j["hip"], j[f"knee_{side}"], j[f"foot_{side}"]], W, w)
    return b + dot(*j["head"], 0.105 * h, W)


def draw():
    b = poly([(120, 830), (120, 290), (980, 290), (980, 830)], W, MID) + line(100, 830, 980, 830, W, MID)
    # landings, floor slabs
    for y in FLOORS[1:]:
        b += line(120, y, 160, y, W, MID) + line(SL - 50, y, SL + 60, y, W, MID) + line(SR - 60, y, 980, y, W, MID)
    # the trap: the lift
    b += poly([(165, 815), (165, 300), (335, 300), (335, 815)], R, MID, dash=True)
    b += rect(180, 652, 140, 170, W, HAIR) + fig(250, 818, "stand", 140)
    b += label(250, 245, "lift · 0 floors", R)
    # what works: the stairs
    b += "".join(flight(k) for k in range(4))
    b += stair_fig(560, 796, 140)
    b += label(690, 245, "stairs · 2,000 a year", G)
    return b
