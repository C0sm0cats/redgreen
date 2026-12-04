"""Without a tolerance set in advance, there is no point at which the work is allowed to be finished."""
import math

from redgreen.draw import *

TITLE = "Good enough has a number"
CAPTION = "Decide the tolerance before you start sanding."
THEME = "craft"
ALT = ("An error-over-time chart with a green tolerance line at 0.5 mm. A white curve falls below it: a solid "
       "green stretch stops there under a tick, a dashed red stretch keeps creeping towards zero to the edge.")

AX, AY = 110, 790          # axes origin: zero error
TOL = AY - 150             # the tolerance, decided up front
STOP = 545


def curve(x):
    return AY - 28 - 452 * math.exp(-(x - 150) / 230)


def pts(a, b):
    return [(x, curve(x)) for x in range(a, b + 1, 5)]


def draw():
    b = line(AX, 250, AX, AY, MUTE, HAIR) + line(AX, AY, 985, AY, MUTE, HAIR)
    b += label(AX + 20, 268, "error", MUTE, anchor="start")
    b += label(985, AY + 50, "time", MUTE, anchor="end")
    b += line(AX, TOL, 985, TOL, G, HAIR)
    b += label(985, TOL - 22, "0.5 mm", G, anchor="end")
    # Same work, two endings: stop at the number, or keep chasing zero.
    b += poly(pts(STOP, 930), R, BOLD, dash=True)
    b += poly([(915, curve(918) - 18), (948, curve(948)), (918, curve(918) + 18)], R, MID)
    b += poly(pts(150, 451), W, BOLD)
    b += poly(pts(451, STOP), G, BOLD)
    b += check(STOP + 6, curve(STOP) - 92, 64, G)
    b += label(STOP + 56, curve(STOP) - 108, "done", G, anchor="start")
    b += label(948, AY - 95, "still sanding", R, anchor="end")
    return b
