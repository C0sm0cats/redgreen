"""Pain reports a problem; muting the report leaves the problem where it was."""
from redgreen.draw import *

TITLE = "Pain is a message"
CAPTION = "Silencing the alarm does not put out the fire."
THEME = "health"
ALT = ("Left: a white alarm bell struck through with a red cross, and below it a dashed red flame still burning. "
       "Right: the same bell ringing in green, a green arrow down to the flame, now a grey outline under a tick.")

LX, RX = 300, 780
FLAME_Y = 770


def bell(cx, y):
    """An alarm bell, top of the knob at (cx, y)."""
    body = (f"M{cx - 72} {y + 140} C{cx - 60} {y + 110} {cx - 62} {y + 40} {cx} {y + 30} "
            f"C{cx + 62} {y + 40} {cx + 60} {y + 110} {cx + 72} {y + 140} Z")
    return (dot(cx, y + 30, 12, W) + path(body, W, MID, fill=W) + line(cx - 88, y + 140, cx + 88, y + 140, W, MID)
            + dot(cx, y + 162, 15, W))


FLAME = ((-72, 0), (-84, -62), (-52, -112), (-36, -138), (-22, -160), (-8, -205), (26, -165), (36, -142),
         (30, -112), (46, -122), (56, -136), (58, -156), (90, -112), (78, 0), (0, 0))
CORE = ((-34, 0), (-40, -40), (-6, -86), (2, -54), (14, -50), (22, -66), (44, -36), (36, 0), (0, 0))


def flame(cx, b, color, dash=False, w=MID, pts=FLAME, fill=None):
    d = f"M{cx} {b} " + " ".join(
        "C" + " ".join(f"{n(cx + x)} {n(b + y)}" for x, y in pts[i:i + 3])
        for i in range(0, len(pts), 3))
    return path(d + " Z", color, w, dash, fill)


def draw():
    b = line(CX, 250, CX, 800, DIM, HAIR)
    # Muted: the bell is quiet, the fire is not.
    b += bell(LX, 250)
    b += cross(LX, 335, 210, R, BOLD)
    b += flame(LX, FLAME_Y, R, dash=True, w=BOLD)
    b += flame(LX, FLAME_Y - 14, R, pts=CORE, fill=R)
    b += label(LX, 842, "still burning", R)
    # Heard: the bell rings, someone follows it down to the fire.
    b += bell(RX, 250)
    for k in (1, 2):
        b += arc(RX, 330, 90 + 34 * k, -125, -70, G, MID) + arc(RX, 330, 90 + 34 * k, 70, 125, G, MID)
    b += arrow(RX, 462, RX, 538, G, BOLD)
    b += flame(RX, FLAME_Y, DIM, w=HAIR)
    b += check(RX, 690, 110, G, BOLD)
    b += label(RX, 842, "put out", G)
    return b
