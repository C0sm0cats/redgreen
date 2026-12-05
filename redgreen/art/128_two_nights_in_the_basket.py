"""Most wants do not survive a short wait; the few that do are worth buying."""
from redgreen.draw import *

TITLE = "Two nights in the basket"
CAPTION = "Eight of ten wants are gone by the second morning."
THEME = "money"
ALT = ("Two shopping baskets. Left, night 0: ten items stacked inside. Right, night 2: the same ten places, "
       "eight of them now dashed red outlines, two still solid green.")

ITEMS = [  # (dx, dy, w, h) relative to the basket's top-left corner, standing on its rim
    (20, -110, 70, 110), (100, -70, 90, 70), (200, -130, 60, 130), (270, -90, 80, 90),
    (360, -60, 50, 60), (30, -200, 90, 80), (130, -170, 60, 90), (210, -200, 110, 60),
    (360, -162, 60, 100), (100, -260, 140, 50),
]
KEEP = (2, 8)


def basket(x, y):
    """A basket 420 wide whose rim runs along y from x."""
    return poly([(x, y), (x + 420, y), (x + 380, y + 200), (x + 40, y + 200)], W, MID, close=True)


def items(x, y, after):
    b = ""
    for i, (dx, dy, w, h) in enumerate(ITEMS):
        if not after:
            b += rect(x + dx, y + dy, w, h - 10, W, MID)
        elif i in KEEP:
            b += rect(x + dx, y + dy, w, h - 10, G, MID, fill=G)
        else:
            b += rect(x + dx, y + dy, w, h - 10, R, HAIR, dash=True)
    return b


def draw():
    y = 520
    b = basket(85, y) + items(85, y, False)
    b += label(295, 635, "night 0", MUTE)
    b += label(295, 790, "10 wants", W)
    b += basket(555, y) + items(555, y, True)
    b += label(765, 635, "night 2", MUTE)
    b += label(665, 790, "8 gone", R)
    b += label(875, 790, "2 kept", G)
    return b
