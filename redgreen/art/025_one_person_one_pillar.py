"""Knowledge held by one person is a single point of failure for the whole team."""
from redgreen.draw import *

TITLE = "One person, one pillar"
CAPTION = "If only one of you can do it, the team cannot."
THEME = "teams"
ALT = ("Two identical white platforms loaded with boxes. The left one is held up by a single red figure "
       "with arms raised, standing alone on the ground line. The right one rests on the raised hands of three green figures.")

GROUND, H, PW = 770, 245, 390
BOXES = ((110, 92), (84, 140), (124, 70))


REACH = 1.04  # hand height of a holder, in figure heights


def holder(x, color):
    """A standing figure holding something up with both hands, elbows out, clear of the head."""
    j = joints(x, GROUND, "stand", H)
    w = H / 20
    b = poly([j["hip"], j["neck"]], color, w)
    for side in ("back", "front"):
        b += poly([j["hip"], j[f"knee_{side}"], j[f"foot_{side}"]], color, w)
    shoulder = (x, GROUND - 0.715 * H)
    for s in (-1, 1):
        b += poly([shoulder, (x + s * 0.17 * H, GROUND - 0.83 * H), (x + s * 0.12 * H, GROUND - REACH * H)], color, w)
    return b + dot(*j["head"], 0.105 * H, color)


def platform(cx):
    top = GROUND - REACH * H - H / 40
    b = rect(cx - PW / 2, top - 22, PW, 22, W, MID, fill=W)
    x = cx - (sum(w for w, _ in BOXES) + 2 * 14) / 2
    for w, h in BOXES:
        b += rect(x, top - 22 - h - 4, w, h, W, MID)
        x += w + 14
    return b


def draw():
    b = line(X0 + 10, GROUND, X1 - 10, GROUND, W, MID)
    # One pillar: everything rests on one person.
    left = 290
    b += platform(left)
    b += holder(left, R)
    b += label(left, 832, "bus factor 1", R)
    # Three pillars: anyone can step away.
    right = 785
    b += platform(right)
    for dx in (-130, 0, 130):
        b += holder(right + dx, G)
    b += label(right, 832, "bus factor 3", G)
    return b
