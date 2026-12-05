"""A hybrid meeting is a room meeting with a spectator; all on screens, everyone is equal."""
from redgreen.draw import *

TITLE = "Everyone on a laptop"
CAPTION = "Five in a room and one on a screen is five."
THEME = "teams"
ALT = ("Top: five heads around a meeting table seen from above, and a small person on a screen at the far "
       "end, cut off by a dashed red line, labelled 1 remote. Bottom: six equal screens in a row, each with "
       "one person, framed in solid green.")


def person(cx, cy, s=1.0, color=W):
    return dot(cx, cy - 14 * s, 15 * s, color) + arc(cx, cy + 30 * s, 26 * s, -70, 70, color, MID)


def draw():
    # The trap: five share the room, one watches through a window.
    b = rect(140, 270, 480, 170, W, MID, r=80)
    for x, y in ((230, 235), (380, 235), (530, 235), (305, 485), (455, 485)):
        b += dot(x, y, 24, W)
    b += line(700, 225, 700, 485, R, BOLD, dash=True)
    b += rect(760, 290, 200, 130, W, MID, r=8)
    b += person(860, 355, 0.9)
    b += label(860, 475, "1 remote", R)
    # What works: everyone in the same small window.
    w, gap = 128, 18
    for i in range(6):
        x = 111 + i * (w + gap)
        b += rect(x, 600, w, 100, G, MID, r=8)
        b += person(x + w / 2, 650)
    b += label(CX, 790, "6 equal tiles", G)
    return b
