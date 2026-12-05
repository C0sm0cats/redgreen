"""What people say about your work is politeness; where they stop is data."""
from redgreen.draw import *

TITLE = "Watch them read"
CAPTION = "They said they loved it. They stopped on page two."
THEME = "creativity"
ALT = ("A reader with a dashed red speech bubble saying loved it. Below, five pages in a row; solid green "
       "strokes trace every line of page one and the first three lines of page two, ending in a green dot.")

TOP, PW, PH, STEP, LEFT = 510, 150, 230, 180, 100
LINES = [TOP + 42 + i * 30 for i in range(6)]


def page(x, color):
    b = rect(x, TOP, PW, PH, color, MID, r=6)
    for y in LINES:
        b += line(x + 24, y, x + PW - 24, y, DIM, HAIR)
    return b


def draw():
    # The trap: what they say.
    b = fig(325, 440, "stand", 210, W)
    b += rect(425, 228, 330, 100, R, MID, True, r=30)
    b += poly([(425, 268), (385, 292), (425, 300)], R, MID, True)
    b += label(590, 291, "loved it", R, size=40, bg=False)
    # What works: where their eyes actually stop.
    b2 = ""
    for k in range(5):
        b2 += page(LEFT + k * STEP, W if k < 2 else MUTE)
    b += b2
    for p, n_lines in ((0, 6), (1, 3)):
        x0, x1 = LEFT + p * STEP + 24, LEFT + p * STEP + PW - 24
        for i in range(n_lines):
            b += line(x0, LINES[i], x1, LINES[i], G, MID)
    b += dot(LEFT + STEP + PW - 24, LINES[2], 16, G)
    b += label(LEFT + STEP + PW / 2, TOP + PH + 62, "page 2 · line 3", G)
    return b
