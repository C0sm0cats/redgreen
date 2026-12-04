"""Ideas need idle minutes to surface; a screen in every gap leaves them none."""
from redgreen.draw import *

TITLE = "Get bored on purpose"
CAPTION = "Ideas arrive in the gaps you keep filling with a screen."
THEME = "creativity"
ALT = ("The same day drawn twice as a row of white task blocks. Top row: every gap between tasks is plugged with a "
       "dashed red screen. Bottom row: the gaps stay empty, and a solid green dot rises out of one.")

TASKS = [(9, 10.5), (11.25, 12.5), (13.5, 15), (15.75, 17.25)]
GAPS = [(10.5, 11.25), (12.5, 13.5), (15, 15.75), (17.25, 18)]
BH = 80


def hx(h):
    return 120 + (h - 9) * (980 - 120) / 9


def row(y):
    return "".join(rect(hx(a), y, hx(b) - hx(a) - 0, BH, W, MID, r=6) for a, b in TASKS)


def draw():
    top, low = 280, 640
    b = row(top) + row(low)
    # The trap: every gap filled.
    for a, e in GAPS:
        b += rect(hx(a) + 14, top + 8, hx(e) - hx(a) - 28, BH - 16, R, MID, dash=True, r=6)
    b += label((hx(12.5) + hx(13.5)) / 2, top - 32, "screen", R)
    # What works: the gaps left empty, and something comes up through one.
    gx = (hx(12.5) + hx(13.5)) / 2
    b += path(f"M{n(gx)} {low + BH / 2} C{n(gx)} {low - 50} {n(gx + 45)} {low - 70} {n(gx + 40)} {low - 140}", G, MID)
    b += dot(gx + 40, low - 162, 26, G)
    b += label(gx + 90, low - 150, "idea", G, anchor="start")
    for h, anchor in ((9, "start"), (18, "end")):
        b += label(hx(h), low + BH + 60, f"{h}:00", MUTE, anchor=anchor)
    return b
