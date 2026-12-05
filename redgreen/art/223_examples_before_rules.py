"""A rule is the summary of examples; it only makes sense once you have the examples it summarises."""
from redgreen.draw import *

TITLE = "Examples before rules"
CAPTION = "A rule read cold is noise. After examples, obvious."
THEME = "learning"
ALT = ("Top: four grey ghost cards, then a thinking figure facing a large rule card, a dashed red question mark by its head. "
       "Bottom: four small example cards, each holding one solid shape, lead by a solid green arrow to the same rule card, with a green tick.")


def card(x, y, w, h, lines=3, color=W):
    b = rect(x, y, w, h, color, MID, r=8)
    for i in range(lines):
        lw = (w - 36) * (1 if i < lines - 1 else 0.6)
        b += line(x + 18, y + 30 + i * (h - 50) / max(lines - 1, 1), x + 18 + lw, y + 30 + i * (h - 50) / max(lines - 1, 1),
                  color, HAIR)
    return b


def question(x, y, s=1.0, color=R):
    d = (f"M{n(x - 30 * s)} {n(y - 40 * s)} C{n(x - 30 * s)} {n(y - 80 * s)} {n(x + 34 * s)} {n(y - 82 * s)} "
         f"{n(x + 34 * s)} {n(y - 40 * s)} C{n(x + 34 * s)} {n(y - 10 * s)} {n(x)} {n(y - 8 * s)} {n(x)} {n(y + 22 * s)}")
    return path(d, color, BOLD, dash=True) + dot(x, y + 58 * s, 9, color)


def example(i, x, y):
    """One concrete case per card: a dot, a square, a triangle, a bar."""
    if i == 0:
        return dot(x, y, 22, W)
    if i == 1:
        return rect(x - 20, y - 20, 40, 40, W, MID, fill=W)
    if i == 2:
        return poly([(x, y - 24), (x + 24, y + 18), (x - 24, y + 18)], W, MID, close=True, fill=W)
    return rect(x - 26, y - 9, 52, 18, W, MID, fill=W)


CARD = (720, 175, 225)  # x, width, height


def draw():
    cx, cw, ch = CARD
    # Top: the rule alone.
    top = 220
    b = card(cx, top, cw, ch, 4)
    for i in range(4):  # the examples nobody showed
        b += rect(120 + i * 112, top + 115, 88, 115, DIM, HAIR, r=8)
    b += fig(640, top + ch, "think", 200)
    b += question(558, 300, 0.7)
    b += label(120, 240, "rule first", R, anchor="start")
    # Bottom: examples, then the rule.
    top = 600
    for i in range(4):
        x, y = 120 + i * 112, top + 60
        b += rect(x, y, 88, 115, W, MID, r=8)
        b += example(i, x + 44, y + 57)
    b += arrow(572, top + 117, 690, top + 117, G, BOLD)
    b += card(cx, top - 25, cw, ch, 4)
    b += check(cx + cw + 50, top + 90, 60, G, BOLD)
    b += label(120, top + 25, "examples first", G, anchor="start")
    return b
