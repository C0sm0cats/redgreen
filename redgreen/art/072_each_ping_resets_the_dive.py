"""Deep focus takes minutes to reach and one interruption to lose."""
from redgreen.draw import *

TITLE = "Each ping resets the dive"
CAPTION = "Ten minutes to get deep. One second to surface."
THEME = "work"
ALT = ("A focus-over-time chart, depth going down. A shared white start, then a dashed red sawtooth sinks slowly and jumps back to the surface "
       "at each of six bells, never reaching the line marked deep. A solid green line sinks once, past deep, "
       "and stays there.")

LEFT, RIGHT = 120, 990
SURFACE, DEEP = 290, 650
SLOPE = 1.0    # px of depth per px of time: both lines sink at the same speed
PINGS = (215, 350, 470, 625, 740, 885)


def bell(x, y):
    """A small bell, mouth down, centred on x, mouth at y."""
    d = (f"M{x - 17} {y} L{x - 13} {y - 8} C{x - 13} {y - 34} {x - 9} {y - 40} {x} {y - 40} "
         f"C{x + 9} {y - 40} {x + 13} {y - 34} {x + 13} {y - 8} L{x + 17} {y} Z")
    return path(d, W, 5, fill=W) + dot(x, y + 9, 6, W)


def draw():
    b = line(LEFT, SURFACE, RIGHT, SURFACE, MUTE, HAIR) + line(LEFT, DEEP, RIGHT, DEEP, MUTE, HAIR)
    # Left alone: sinks once and stays
    x_deep = LEFT + (DEEP - SURFACE) / SLOPE
    floor = DEEP + 80
    first = (PINGS[0], SURFACE + (PINGS[0] - LEFT) * SLOPE)
    b += path(f"M{first[0]} {first[1]} L{x_deep} {DEEP} C{x_deep + 40} {DEEP + 40} {x_deep + 80} {floor} "
              f"{x_deep + 170} {floor} L{RIGHT - 6} {floor}", G, BOLD)
    # Interrupted: every bell pulls it back to the surface
    pts, x = [first], PINGS[0]
    for p in PINGS:
        if p != PINGS[0]:
            pts += [(p, SURFACE + (p - x) * SLOPE)]
        pts += [(p, SURFACE)]
        b += bell(p, SURFACE - 26)
        x = p
    pts += [(RIGHT - 6, SURFACE + (RIGHT - 6 - x) * SLOPE)]
    b += poly(pts, R, BOLD, dash=True)
    # The shared start, until the first ping.
    b += line(LEFT, SURFACE, *first, W, BOLD)
    b += label(LEFT, DEEP + 50, "deep", MUTE, anchor="start")
    b += label(RIGHT, 492, "6 pings", R, anchor="end")
    b += label(RIGHT, floor + 62, "0 pings", G, anchor="end")
    return b
