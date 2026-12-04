"""Feedback is worth most while the work is still warm; held for a formal review, it only hurts."""
from redgreen.draw import *

TITLE = "Feedback goes stale"
CAPTION = "Same day, it teaches. At the review, it only stings."
THEME = "teams"
ALT = ("A usefulness-over-time chart. A solid green dot sits high at the left, at same day. A dashed red curve "
       "decays from it down to a red cross at the far right, at the annual review.")

AX, AY = 140, 780


def draw():
    b = poly([(AX, 240), (AX, AY), (990, AY)], MUTE, HAIR)
    b += label(AX + 24, 262, "useful", MUTE, anchor="start")
    b += label(990, AY + 50, "time", MUTE, anchor="end", bg=False)
    x0, y0, x1, y1 = 210, 320, 920, 720
    b += path(f"M{x0} {y0} C330 600 480 700 {x1} {y1}", R, BOLD, dash=True)
    b += dot(x0, y0, 26, G)
    b += cross(x1, y1, 50, R)
    b += label(x0 + 50, y0 + 11, "same day", G, anchor="start")
    b += label(x1 + 20, y1 - 52, "annual review", R, anchor="end")
    return b
