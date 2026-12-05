"""Training load that grows by small steps lets the body adapt; a sudden jump injures."""
from redgreen.draw import *

TITLE = "Ten percent a week"
CAPTION = "Double the distance in a week, meet the physio."
THEME = "health"
ALT = ("Weekly distance bars on one baseline. Left: four flat white weeks, then one dashed red bar twice as tall "
       "with a red cross on top. Right: eight solid green bars, each a little taller than the last, reaching the same height.")

BASE, H0 = 790, 220


def draw():
    b = line(110, BASE, 990, BASE, MUTE, HAIR)
    b += line(110, BASE - 2 * H0, 990, BASE - 2 * H0, DIM, HAIR)
    # Left: flat, then double.
    for i in range(4):
        b += rect(130 + i * 66, BASE - H0, 40, H0, W, MID, fill=W)
    x = 130 + 4 * 66
    b += rect(x, BASE - 2 * H0, 40, 2 * H0, R, MID, dash=True)
    b += cross(x + 20, BASE - 2 * H0 - 60, 50, R, BOLD)
    b += label(x + 20, BASE + 50, "×2 in 1 week", R, anchor="end")
    # Right: +10% each week.
    for i in range(8):
        h = H0 * 1.1 ** i
        b += rect(530 + i * 58, BASE - h, 36, h, G, MID, fill=G)
    b += label(990, BASE + 50, "+10% a week", G, anchor="end")
    b += label(110, 240, "km per week", MUTE, anchor="start")
    return b
