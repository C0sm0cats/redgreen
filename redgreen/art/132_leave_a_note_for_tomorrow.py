"""The last five minutes of today are the cheapest place to start tomorrow."""
from redgreen.draw import *

TITLE = "Leave a note for tomorrow"
CAPTION = "Five lines tonight save forty minutes tomorrow."
THEME = "work"
ALT = ("Two mornings on a time axis from 9:00 to 10:00. Top: a person faces a dashed red block from 9:00 to 9:40 "
       "with a question mark, labelled 40 min searching. Bottom: a person holds a small note card, and a solid green work bar starts at 9:05.")

T0, PX = 300, 11  # 9:00, px per minute


def note(x, y):
    """A small card with five lines, top-left at (x, y), 70 x 90."""
    b = rect(x, y, 70, 90, W, MID, fill=BG)
    for i in range(5):
        b += line(x + 14, y + 17 + i * 14, x + 56 - (i % 2) * 12, y + 17 + i * 14, W, HAIR)
    return b


def draw():
    b = line(T0, 230, T0, 800, MUTE, HAIR)
    b += label(T0, 840, "9:00", MUTE)
    b += label(T0 + 40 * PX, 840, "9:40", MUTE)
    b += label(T0 + 60 * PX, 840, "10:00", MUTE, anchor="end")
    # Red: forty minutes of finding the thread.
    y = 380
    b += fig(140, y + 100, "think", 200)
    b += rect(T0 + 10, y - 60, 40 * PX - 20, 120, R, BOLD, dash=True)
    b += label(T0 + 20 * PX, y + 28, "?", MUTE, size=80)
    b += label(T0 + 20 * PX, y + 110, "40 min searching", R)
    b += line(T0 + 40 * PX + 20, y, T0 + 60 * PX, y, W, BOLD)
    # Green: the note says where to start.
    y = 660
    b += fig(140, y + 100, "carry", 200)
    hx, hy = joints(140, y + 100, "carry", 200)["hand_front"]
    b += note(hx - 6, hy - 45)
    b += line(T0 + 5 * PX, y, T0 + 60 * PX, y, G, BOLD)
    b += label(T0 + 5 * PX, y - 34, "9:05 working", G, anchor="start")
    return b
