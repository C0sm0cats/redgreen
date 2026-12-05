"""Interruptions shared by everyone stop everyone; one person catching them frees the rest."""
from redgreen.draw import *

TITLE = "One person on the door"
CAPTION = "One person takes the questions. Five get work done."
THEME = "teams"
ALT = ("Top: six seated figures at desks, each hit by a dashed red arrow from above. "
       "Bottom: a solid green figure stands at a counter and stops three dashed red arrows; "
       "five white figures work undisturbed at their desks.")


def worker(x, floor, h=150):
    """A seated figure facing right with a desk in front."""
    j = joints(x, floor, "sit", h)
    desk_y = j["hand_front"][1] + 6
    return (fig(x, floor, "sit", h) + line(x + 0.12 * h, desk_y, x + 0.55 * h, desk_y, W, MID)
            + line(x + 0.5 * h, desk_y, x + 0.5 * h, floor, W, MID))


def draw():
    b = ""
    floor1, floor2 = 440, 770
    for x in [330 + 115 * i for i in range(6)]:
        b += worker(x, floor1)
        hx, hy = joints(x, floor1, "sit", 150)["top"]
        b += arrow(hx - 40, 250, hx - 4, hy - 12, R, MID, dash=True)
    b += label(90, 235, "6 interrupted", R, anchor="start")
    b += line(300, floor1, 1000, floor1, MUTE, HAIR)
    # The one person on the door, and a counter in front of them.
    g = 250
    b += fig(g, floor2, "stand", 210, G, flip=True)
    b += line(120, 690, 200, 690, W, MID) + line(160, 690, 160, floor2, W, MID)
    for y in (560, 610, 660):
        b += arrow(95, y, 205, y, R, MID, dash=True)
    for x in [430 + 115 * i for i in range(5)]:
        b += worker(x, floor2)
    b += label(720, 560, "5 at work", MUTE)
    b += label(g, 818, "1 on the door", G)
    b += line(80, floor2, 1000, floor2, MUTE, HAIR)
    return b
