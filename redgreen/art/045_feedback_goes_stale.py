"""Feedback is worth most while the work is still warm; held for a formal review, it only hurts."""
from redgreen.draw import *

TITLE = "Feedback goes stale"
CAPTION = "Same day, it teaches. At the review, it only stings."
THEME = "teams"
ALT = ("A usefulness-over-time chart. A tall solid green bar rises to a dot at the left, labelled same day. A dashed red curve "
       "decays from it down to a red cross just above the axis at the far right, labelled 11 months later.")

AX, AY = 140, 780


def draw():
    b = poly([(AX, 240), (AX, AY), (990, AY)], MUTE, HAIR)
    b += label(AX + 24, 262, "useful", MUTE, anchor="start", bg=False)
    b += label(990, AY + 50, "time", MUTE, anchor="end", bg=False)
    x0, y0, x1, y1 = 210, 320, 920, 720
    b += path(f"M{x0} {y0} C330 600 480 700 {x1} {y1}", R, BOLD, dash=True)
    b += line(x0, AY, x0, y0, G, BOLD)                 # all of its value, delivered the same day
    b += dot(x0, y0, 26, G)
    b += cross(x1, y1, 50, R)
    b += label(x0 + 50, y0 + 11, "same day", G, anchor="start")
    b += label(x1 + 20, y1 - 78, "11 months later", R, anchor="end")
    return b
