"""A meeting with a written question has a finish line; one without just runs out of time."""
from redgreen.draw import *

TITLE = "Bring the question"
CAPTION = "A meeting without a question ends without an answer."
THEME = "work"
ALT = ("Two meeting tables seen from above, five people at each. Left: a blank sheet in dashed red on the table and a "
       "timer full at 60 min with a cross. Right: a sheet with one large question mark, a green timer at 15 min and a tick.")


def table(cx, cy):
    b = rect(cx - 150, cy - 90, 300, 180, W, MID, r=24)
    seats = [(cx - 70, cy - 135), (cx + 70, cy - 135), (cx - 70, cy + 135), (cx + 70, cy + 135), (cx - 195, cy)]
    return b + "".join(dot(x, y, 26, W) for x, y in seats)


def timer(cx, cy, minutes, color, dash):
    b = circle(cx, cy, 52, MUTE, HAIR)
    b += arc(cx, cy, 52, 0, 359.9 if minutes == 60 else minutes * 6, color, BOLD, dash)
    return b + line(cx, cy, cx, cy - 30, W, MID) + dot(cx, cy, 7, W)


def draw():
    # the trap: nobody wrote down what the meeting is for
    lx, rx, y = 300, 770, 600
    b = table(lx, y)
    b += rect(lx - 50, y - 60, 100, 120, R, MID, dash=True)
    b += timer(lx, 290, 60, R, True)
    b += label(lx + 75, 302, "60 min", R, anchor="start")
    b += cross(lx + 60, 365, 44, R, MID)
    # what works: one question on the sheet
    b += table(rx, y)
    b += rect(rx - 50, y - 60, 100, 120, G, MID, fill=BG)
    b += arc(rx, y - 18, 20, -90, 180, G, MID) + line(rx, y + 2, rx, y + 22, G, MID) + dot(rx, y + 44, 6, G)
    b += timer(rx, 290, 15, G, False)
    b += label(rx + 75, 302, "15 min", G, anchor="start")
    b += check(rx + 60, 365, 50, G, MID)
    return b
