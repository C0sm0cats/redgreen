"""A relative risk without the base rate is a headline, not a number."""
from redgreen.draw import *

TITLE = "Fifty percent of what?"
CAPTION = "Risk up 50 percent: two in ten thousand became three."
THEME = "thinking"
ALT = ("Left: a huge red +50% headline over a dashed red underline. Right: a grey grid standing for ten thousand "
       "people, with two white dots and one solid green dot ringed in green, labelled +1 in 10,000.")

GX, GY, GS = 560, 270, 420  # grid origin and size


def draw():
    b = label(300, 520, "+50%", R, size=150)
    b += line(110, 570, 490, 570, R, BOLD, dash=True)
    b += label(300, 640, "headline", MUTE)
    b += rect(GX, GY, GS, GS, W, MID)
    for i in range(1, 10):
        b += line(GX + i * GS / 10, GY, GX + i * GS / 10, GY + GS, DIM, HAIR)
        b += line(GX, GY + i * GS / 10, GX + GS, GY + i * GS / 10, DIM, HAIR)
    b += dot(GX + 2.5 * GS / 10, GY + 3.5 * GS / 10, 9, W)
    b += dot(GX + 7.5 * GS / 10, GY + 6.5 * GS / 10, 9, W)
    b += dot(GX + 4.5 * GS / 10, GY + 8.5 * GS / 10, 11, G)
    b += circle(GX + 4.5 * GS / 10, GY + 8.5 * GS / 10, 24, G, MID)
    b += label(GX + GS / 2, GY + GS + 50, "10,000 people", MUTE)
    b += label(GX + GS / 2, GY + GS + 100, "2 → 3: +1 in 10,000", G)
    return b
