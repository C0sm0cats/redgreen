"""Hindsight rewrites the forecast you made; a sealed note keeps it honest."""
from redgreen.draw import *

TITLE = "Seal the forecast"
CAPTION = "Memory edits the forecast to match what happened."
THEME = "thinking"
ALT = ("A timeline to a result, it rained. Top: a thought bubble saying 30 percent drifts along a dashed red line to "
       "a bubble saying 90 percent. Bottom: a sealed green envelope says 30 percent and, opened after the rain, "
       "still says 30, with a tick.")


def bubble(x, y, side=-1):
    """A thought bubble; its tail trails down to the left (side=-1) or the right (side=1)."""
    return (circle(x, y, 62, W, MID) + circle(x + side * 62, y + 70, 13, W, HAIR)
            + circle(x + side * 84, y + 100, 8, W, HAIR))


def envelope(x, y, sealed):
    if sealed:
        return rect(x - 85, y - 55, 170, 110, G, BOLD) + poly([(x - 85, y - 55), (x, y + 5), (x + 85, y - 55)], G, MID) + dot(x, y + 5, 12, G)
    b = poly([(x - 85, y - 55), (x, y - 125), (x + 85, y - 55)], G, MID)
    b += rect(x - 62, y - 150, 124, 120, W, MID, fill=BG)
    return b + rect(x - 85, y - 55, 170, 110, G, BOLD, fill=BG)


def draw():
    result = 760
    b = line(result, 230, result, 830, MUTE, HAIR)
    b += label(result + 20, 830 - 4, "it rained", MUTE, anchor="start")
    # the trap: the forecast kept in memory
    b += bubble(240, 340)
    b += label(240, 351, "30%", W)
    b += path(f"M310 340 C450 340 560 300 {result + 40} 300", R, BOLD, dash=True)
    b += bubble(result + 110, 300, side=1)
    b += label(result + 110, 311, "90%", R)
    # what works: written and sealed before the result
    b += envelope(240, 650, True)
    b += label(240, 765, "30%", G)
    b += line(345, 650, result - 20, 650, G, HAIR)
    b += envelope(result + 120, 650, False)
    b += label(result + 120, 558, "30%", G)
    b += check(result + 120, 655, 56, G)
    return b
