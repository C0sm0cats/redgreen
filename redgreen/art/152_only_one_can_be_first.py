"""A priority list only works if it has an order."""
from redgreen.draw import *

TITLE = "Only one can be first"
CAPTION = "Twelve priorities is a list with no order."
THEME = "work"
ALT = ("Left: a single-step podium outlined in dashed red, marked 1, with twelve small figures crammed on top. "
       "Right: a three-step podium in solid green, steps 1, 2 and 3 (step 1 as tall as the red one), one figure standing on each.")

BOTTOM = 760


def draw():
    # The trap: everybody on the top step.
    b = rect(95, 470, 400, BOTTOM - 470, R, MID, True)
    b += label(295, 560, "1", R, size=56, bg=False)
    for i in range(12):
        b += fig(118 + i * 32, 470, "stand", 120, W)
    b += label(295, 820, "12 on step 1", R)
    # What works: one per step.
    steps = [(575, 200, 2), (715, 290, 1), (855, 130, 3)]
    for x, h, k in steps:
        b += rect(x, BOTTOM - h, 140, h, G, MID)
        b += label(x + 70, BOTTOM - h + 62, str(k), G, size=48, bg=False)
        b += fig(x + 70, BOTTOM - h, "cheer" if k == 1 else "stand", 170, W)
    b += label(785, 820, "1 on each step", G)
    return b
