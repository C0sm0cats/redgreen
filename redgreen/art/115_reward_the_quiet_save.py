"""Teams praise the rescue they can see and ignore the prevention that made it unnecessary."""
from redgreen.draw import *

TITLE = "Reward the quiet save"
CAPTION = "The team that prevents the fire never gets the medal."
THEME = "teams"
ALT = ("Left: a building with dashed red flames from its roof, a firefighter standing beside it wearing a large red "
       "medal. Right: an intact building with a green smoke alarm and a tick, a person beside it with only a grey ghost medal.")


def building(x, top):
    b = rect(x, top, 260, 830 - top, W, MID)
    for r in range(3):
        for c in range(2):
            b += rect(x + 40 + c * 120, top + 85 + r * 95, 60, 60, W, HAIR)
    return b


def flame(x, y, w, h):
    return path(f"M{x - w / 2} {y} C{x - w / 2} {y - h / 2} {x - w / 6} {y - h / 2} {x} {y - h} "
                f"C{x + w / 6} {y - h / 2} {x + w / 2} {y - h / 2} {x + w / 2} {y}", R, MID, dash=True)


def medal(x, y, color, ghost=False):
    """A medal on a V ribbon hung from the neck at (x, y)."""
    rib = poly([(x - 22, y + 6), (x, y + 44), (x + 22, y + 6)], DIM if ghost else color, HAIR if ghost else MID)
    disc = circle(x, y + 64, 22, DIM, HAIR) if ghost else dot(x, y + 64, 22, color)
    return rib + disc


def draw():
    # the trap: the visible rescue gets the medal
    lx, top = 120, 470
    b = building(lx, top)
    b += flame(lx + 70, top - 6, 90, 140) + flame(lx + 170, top - 6, 110, 190)
    b += fig(470, 830, "stand", 240, flip=True)
    b += medal(*joints(470, 830, "stand", 240, flip=True)["neck"], R)
    b += label(250, 250, "fire · 1 medal", R)
    # what works: the alarm that was fitted before anything burned
    rx = 620
    b += building(rx, top)
    b += circle(rx + 130, top + 34, 26, G, BOLD) + dot(rx + 130, top + 34, 8, G)
    b += check(rx + 130, top - 70, 70, G)
    b += fig(940, 830, "stand", 240, flip=True)
    b += medal(*joints(940, 830, "stand", 240, flip=True)["neck"], DIM, ghost=True)
    b += label(780, 250, "no fire · 0 medals", G)
    return b
