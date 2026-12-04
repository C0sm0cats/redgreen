"""Training breaks you down; the gain only arrives during the recovery that follows."""
import math

from redgreen.draw import *

TITLE = "Rest is where it grows"
CAPTION = "Training is the request. Recovery is the delivery."
THEME = "health"
ALT = ("A fitness-over-time chart. A solid green line dips after each of four sessions, then recovers each time "
       "above where it started, climbing. A dashed red line drops a step at every session, with no recovery between, and stairs steadily down.")

LEFT, RIGHT, START, DROP = 150, 970, 520, 32


def cycles(width, drop, gain, count):
    """A dip at each session, then an eased recovery to `gain` above the previous level."""
    pts, level, x0 = [(LEFT, START)], START, LEFT
    for _ in range(count):
        fall = width * 0.14
        low = level + drop
        pts.append((x0 + fall, low))
        top = level - gain
        for i in range(1, 13):
            t = i / 12
            pts.append((x0 + fall + (width - fall) * t, low + (top - low) * (0.5 - 0.5 * math.cos(math.pi * t))))
        level, x0 = top, x0 + width
    return pts


def draw():
    b = poly([(130, 240), (130, 790), (990, 790)], MUTE, HAIR)
    b += label(150, 262, "fitness", MUTE, anchor="start", bg=False)
    b += label(990, 838, "time", MUTE, anchor="end", bg=False)
    # Session after session: each one takes a little, nothing gives it back.
    stairs, step = [(LEFT, START)], (RIGHT - LEFT) / 6
    for i in range(1, 7):
        stairs += [(LEFT + i * step, START + (i - 1) * DROP), (LEFT + i * step, START + i * DROP)]
    b += poly(stairs[:-1], R, BOLD, dash=True)
    b += poly(cycles((RIGHT - LEFT) / 4, 80, 50, 4), G, BOLD)
    b += label(RIGHT, START + 6 * DROP + 56, "no rest", R, anchor="end")
    b += label(RIGHT, 300, "train, then rest", G, anchor="end")
    return b
