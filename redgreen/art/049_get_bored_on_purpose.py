"""Ideas need idle minutes to surface; a screen in every gap leaves them none."""
from redgreen.draw import *

TITLE = "Get bored on purpose"
CAPTION = "Ideas arrive in the gaps you keep filling with a screen."
THEME = "creativity"
ALT = ("The same day drawn twice as a row of white task blocks. Top row: every gap between tasks is plugged with a "
       "dashed red phone. Bottom row: the gaps stay empty, and a solid green dot rises out of one.")

TASKS = [(9, 10.75), (11.75, 13), (14, 15.25), (16.25, 18)]
GAPS = [(10.75, 11.75), (13, 14), (15.25, 16.25)]
BH = 80


def hx(h):
    return 120 + (h - 9) * (980 - 120) / 9


def row(y):
    return "".join(rect(hx(a), y, hx(b) - hx(a) - 0, BH, W, MID, r=6) for a, b in TASKS)


def draw():
    top, low = 300, 660
    b = row(top) + row(low)
    # The trap: every gap filled with the same phone.
    for a, e in GAPS:
        cx = (hx(a) + hx(e)) / 2
        b += rect(cx - 22, top + 6, 44, 68, R, MID, dash=True, r=8) + dot(cx, top + 62, 4, R)
    b += label(CX, top - 32, "3 gaps · 3 screens", R)
    # What works: the gaps left empty, and something comes up through one.
    gx = (hx(13) + hx(14)) / 2
    b += path(f"M{n(gx)} {low + BH / 2} C{n(gx)} {low - 50} {n(gx + 45)} {low - 70} {n(gx + 40)} {low - 140}", G, BOLD)
    b += dot(gx + 40, low - 162, 30, G)
    b += label(gx + 90, low - 150, "3 gaps · 1 idea", G, anchor="start")
    for h, anchor in ((9, "start"), (18, "end")):
        b += label(hx(h), low + BH + 60, f"{h}:00", MUTE, anchor=anchor)
    return b
