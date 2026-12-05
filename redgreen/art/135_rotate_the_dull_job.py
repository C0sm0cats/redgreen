"""The chore nobody wants should belong to everybody in turn."""
from redgreen.draw import *

TITLE = "Rotate the dull job"
CAPTION = "The one on the rota every week is the next to quit."
THEME = "teams"
ALT = ("Two rotas of five people by eight weeks. Top: one person's row is filled every week with dashed red cells. "
       "Bottom: one solid green cell per week, stepping down through all five people in turn.")

CW, CH, LEFT = 100, 46, 190


def grid(top):
    b = ""
    for r in range(5):
        b += dot(LEFT - 50, top + r * CH + CH / 2, 13, W)
        for c in range(8):
            b += rect(LEFT + c * CW, top + r * CH, CW, CH, DIM, HAIR)
    return b


def draw():
    top = 220
    b = grid(top)
    for c in range(8):
        b += rect(LEFT + c * CW + 10, top + 2 * CH + 8, CW - 20, CH - 16, R, MID, dash=True)
    b += label(LEFT, top + 5 * CH + 50, "same person, 8 of 8", R, anchor="start")
    b += label(990, top + 5 * CH + 50, "8 weeks", MUTE, anchor="end")
    top = 560
    b += grid(top)
    for c in range(8):
        r = c % 5
        b += rect(LEFT + c * CW + 10, top + r * CH + 8, CW - 20, CH - 16, G, MID, fill=G)
    b += label(LEFT, top + 5 * CH + 50, "everyone, 1 week in 5", G, anchor="start")
    return b
