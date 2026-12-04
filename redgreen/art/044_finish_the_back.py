"""Quality you only apply where it will be seen is not quality, it is presentation."""
from redgreen.draw import *

TITLE = "Finish the back"
CAPTION = "Care shows most where nobody is supposed to look."
THEME = "craft"
ALT = ("Two identical white cabinets seen from the front, each beside its back. One back is a dashed red jumble of "
       "crooked offcuts with gaps; the other is as clean as the front, four even solid green boards.")

TOP, BOT, CW = 290, 730, 180


def front(x):
    b = rect(x, TOP, CW, BOT - TOP, W, MID)
    b += line(x + CW / 2, TOP, x + CW / 2, BOT, W, MID)
    b += dot(x + CW / 2 - 18, (TOP + BOT) / 2, 8, W) + dot(x + CW / 2 + 18, (TOP + BOT) / 2, 8, W)
    return b + legs(x, W)


def legs(x, c, dash=False):
    return line(x + 20, BOT, x + 20, BOT + 34, c, MID, dash) + line(x + CW - 20, BOT, x + CW - 20, BOT + 34, c, MID, dash)


def rough(x):
    b = rect(x, TOP, CW, BOT - TOP, R, MID, dash=True)
    boards = [(x + 28, TOP + 20, x + 62, BOT - 150), (x + 82, TOP + 60, x + 100, BOT - 20),
              (x + 130, TOP + 15, x + 150, TOP + 210), (x + 120, TOP + 270, x + 160, BOT - 40),
              (x + 20, BOT - 110, x + 160, BOT - 70)]
    for x1, y1, x2, y2 in boards:
        b += line(x1, y1, x2, y2, R, MID, dash=True)
    return b + legs(x, R, True)


def clean(x):
    b = rect(x, TOP, CW, BOT - TOP, G, MID)
    for k in (1, 2, 3):
        b += line(x + CW * k / 4, TOP, x + CW * k / 4, BOT, G, MID)
    return b + legs(x, G)


def draw():
    a, c = 88, 590
    b = front(a) + rough(a + CW + 40) + front(c) + clean(c + CW + 40)
    b += line(CX, 260, CX, 800, DIM, HAIR)
    for x in (a, c):
        b += label(x + CW / 2, TOP - 34, "front", MUTE)
        b += label(x + 3 * CW / 2 + 40, TOP - 34, "back", MUTE)
    b += label(a + 3 * CW / 2 + 40, BOT + 98, "offcuts", R)
    b += label(c + 3 * CW / 2 + 40, BOT + 98, "finished", G)
    return b
