"""A morning alarm fixes when sleep ends; nothing fixes when it starts, so the night shrinks from the front."""
from redgreen.draw import *

TITLE = "Set a bedtime alarm"
CAPTION = "The alarm guards the morning. Nothing guards bed."
THEME = "health"
ALT = ("Two sets of five night bars ending at a 07:00 bell. Top: the start of each night drifts later along a dashed "
       "red line, 23:00 to 00:30, and the bars shrink. Bottom: a solid green bell at 22:30 holds every start in line.")

XL, XR = 140, 900  # 22:00 to 07:00


def tx(h):
    return XL + (h - 22) * (XR - XL) / 9


def bell(x, y, color=W):
    """A bell, its rim centred on (x, y)."""
    return (path(f"M{n(x - 26)} {n(y)} C{n(x - 26)} {n(y - 60)} {n(x + 26)} {n(y - 60)} {n(x + 26)} {n(y)} Z",
                 color, MID, fill=color) + line(x - 32, y, x + 32, y, color, MID) + dot(x, y + 12, 8, color))


def draw():
    b = ""
    starts = [23, 23.33, 23.75, 24.08, 24.5]
    y0, gap, h = 300, 46, 26
    for i, s in enumerate(starts):
        y = y0 + i * gap
        b += rect(tx(s), y, XR - tx(s), h, W, MID, fill=W)
    b += poly([(tx(s) - 14, y0 + i * gap + h / 2) for i, s in enumerate(starts)], R, BOLD, dash=True)
    b += label(tx(24.5) - 40, y0 + 4 * gap + 24, "00:30", R, anchor="end")
    y1 = 630
    for i in range(5):
        b += rect(tx(22.5), y1 + i * gap, XR - tx(22.5), h, W, MID, fill=W)
    b += line(tx(22.5) - 14, y1 - 10, tx(22.5) - 14, y1 + 4 * gap + h + 4, G, BOLD)
    b += bell(tx(22.5) - 14, y1 - 40, G)
    b += label(tx(22.5) + 30, y1 - 44, "22:30", G, anchor="start")
    for y in (y0, y1):
        b += bell(XR + 50, y + 2 * gap + 20)
    b += label(XR + 50, y0 - 40, "07:00", MUTE)
    b += label(XL, y0 - 40, "5 nights", MUTE, anchor="start")
    return b
