"""Exact copies teach the hand; a copy with one deliberate change starts a voice."""
from redgreen.draw import *

TITLE = "Copy, then change one"
CAPTION = "Every style starts as a copy with one thing wrong."
THEME = "creativity"
ALT = ("A white house shape on the left, labelled master. Top right: three exact copies of it in dashed red. "
       "Bottom right: one copy in solid green whose pointed roof is replaced by a round dome.")


def house(x, y, s, color, w, dash=False, dome=False):
    """A house standing on y, left edge x, s px wide."""
    b = rect(x, y - s, s, s, color, w, dash)
    if dome:
        b += path(f"M{x} {y - s} A{s / 2} {s / 2} 0 0 1 {x + s} {y - s}", color, w, dash)
    else:
        b += poly([(x, y - s), (x + s / 2, y - 1.6 * s), (x + s, y - s)], color, w, dash)
    b += rect(x + s * 0.38, y - s * 0.45, s * 0.24, s * 0.45, color, w, dash)
    return b


def draw():
    b = house(100, 640, 200, W, BOLD)
    b += label(200, 710, "master", MUTE)
    b += arrow(330, 450, 470, 350, W, MID)
    b += arrow(330, 600, 520, 690, W, MID)
    for i in range(3):
        b += house(500 + i * 165, 400, 105, R, MID, dash=True)
    b += label(717, 450, "3 exact copies", R)
    b += house(560, 800, 200, G, BOLD, dome=True)
    b += line(788, 552, 748, 562, MUTE, HAIR)
    b += label(798, 566, "1 change", G, anchor="start")
    return b
