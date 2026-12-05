"""Two time zones share only a few working hours; anything scheduled outside them lands in someone's evening."""
from redgreen.draw import *

TITLE = "Three shared hours"
CAPTION = "A meeting outside the overlap is someone’s 22:00."
THEME = "teams"
ALT = ("Two day timelines, one per team, with workdays as white bars offset by six hours. A solid green window "
       "marks their 3-hour overlap. A dashed red meeting block sits outside it, at 22:00 for team B.")

XL, XR = 90, 990


def tx(h):
    return XL + h * (XR - XL) / 18


def draw():
    ya, yb = 400, 640
    b = ""
    for y, start, name in ((ya, 8, "team a"), (yb, 2, "team b")):
        b += line(XL, y, XR, y, DIM, HAIR)
        b += rect(tx(start), y - 25, tx(start + 9) - tx(start), 50, W, MID, fill=W)
        b += label(XL, y - 50, name, MUTE, anchor="start") if name == "team a" else label(XL, y + 70, name, MUTE, anchor="start")
    # The overlap.
    b += rect(tx(8), ya - 70, tx(11) - tx(8), yb - ya + 140, G, BOLD)
    b += label((tx(8) + tx(11)) / 2, ya - 100, "3 h overlap", G)
    # A meeting outside it: 16:00 for A, 22:00 for B.
    b += rect(tx(16), ya - 70, tx(17) - tx(16), yb - ya + 140, R, BOLD, dash=True)
    b += label(tx(17) + 10, ya - 100, "16:00 for a", MUTE, anchor="end")
    b += label(tx(17) + 10, yb + 130, "22:00 for b", R, anchor="end")
    return b
