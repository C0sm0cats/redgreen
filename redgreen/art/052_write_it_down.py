"""Every retelling of a spoken decision changes it a little; a written one is passed on unchanged."""
import math

from redgreen.draw import *

TITLE = "Write it down"
CAPTION = "A spoken decision decays by the third retelling."
THEME = "work"
ALT = ("Two rows of the same four people. Top: a straight line enters the first head and leaves each one as a "
       "wilder dashed red squiggle. Bottom: the line passes through a written page and stays solid green.")

HEADS = (360, 520, 680, 840)
H = 190            # figure height; the line runs through the centre of each head
AMPS = (9, 22, 38, 58)


def person(x, y):
    """A standing figure whose head is centred on (x, y)."""
    return fig(x, y + 0.885 * H, "stand", H, W)


def wave(xa, xb, y, amp, tail=False):
    pts = []
    steps = int((xb - xa) / 4)
    for k in range(steps + 1):
        t = k / steps
        x = xa + (xb - xa) * t
        env = math.sin(math.pi * t / 2) if tail else math.sin(math.pi * t)
        u = (x - xa) / 56
        pts.append((x, y + amp * env * (math.sin(2 * math.pi * u) + 0.35 * math.sin(2 * math.pi * 2.3 * u))))
    return poly(pts, R, MID, dash=True)


def draw():
    top, low = 300, 600
    # Said out loud: each head passes on a slightly different line.
    b = line(90, top, HEADS[0], top, W, MID)
    for i, x in enumerate(HEADS):
        end = HEADS[i + 1] if i < 3 else 985
        b += wave(x, end, top, AMPS[i], tail=i == 3)
    b += "".join(person(x, top) for x in HEADS)
    b += label(90, top - 52, "said out loud", R, anchor="start")
    # Written down: the same four people read the same line.
    b += line(90, low, 985, low, G, MID)
    b += line(90, low, 180, low, W, MID)
    b += rect(180, low - 75, 100, 135, W, MID, fill=BG)
    for k, w in enumerate((60, 60, 40)):
        b += line(200, low - 40 + 30 * k, 200 + w, low - 40 + 30 * k, MUTE, HAIR)
    b += "".join(person(x, low) for x in HEADS)
    b += label(90, low + 228, "written down", G, anchor="start")
    return b
