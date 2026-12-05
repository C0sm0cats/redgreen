"""What you eat is mostly decided by what you see first."""
from redgreen.draw import *

TITLE = "Fruit on the counter"
CAPTION = "Whatever sits on the counter is what gets eaten."
THEME = "health"
ALT = ("Two kitchens. Left: a biscuit tin drawn in dashed red stands on the counter while a faint fruit bowl sits "
       "out of sight in a high cupboard. Right: a solid green fruit bowl on the counter, the biscuit tin out of sight in a high "
       "cupboard.")

COUNTER = 560


def kitchen(ox):
    b = rect(ox + 30, 230, 340, 130, W, MID, r=6) + line(ox + 200, 230, ox + 200, 360, W, MID)
    b += rect(ox, COUNTER, 400, 20, W, MID, fill=W)
    b += rect(ox + 20, COUNTER + 20, 360, 170, W, MID)
    b += rect(ox + 20, COUNTER + 20, 360, 70, W, MID)
    b += line(ox + 290, COUNTER + 55, ox + 340, COUNTER + 55, W, MID)
    return b


def tin(x, y, color, dash, w=170, h=130, stroke=MID):
    """A tin with its lid, standing on y, centred on x."""
    return (rect(x - w / 2, y - h, w, h, color, stroke, dash, r=6)
            + rect(x - w / 2 - 8, y - h - 26, w + 16, 26, color, stroke, dash, r=6))


def bowl(x, y, color, w, k=1.0):
    """A fruit bowl with three fruits, its foot on y, centred on x; solid, or a thin outline ghost."""
    rim = y - 64 * k
    b = path(f"M{x - 110 * k} {rim} C{x - 100 * k} {y} {x + 100 * k} {y} {x + 110 * k} {rim} Z",
             color, w, fill=color if w == BOLD else None)
    for dx, dy in ((-60, -86), (0, -98), (60, -86)):
        if w == BOLD:
            b += dot(x + dx * k, y + dy * k, 30 * k, color)
        else:
            b += circle(x + dx * k, y + dy * k, 30 * k, color, w)
    return b


def draw():
    lx, rx = 95, 585
    b = kitchen(lx) + kitchen(rx)
    # The trap: the tin out front, the fruit in a drawer.
    b += tin(lx + 200, COUNTER - 4, R, True)
    b += bowl(lx + 115, 345, DIM, HAIR, 0.5)
    b += label(lx + 200, 815, "biscuits in sight", R)
    # What works: the bowl out front, the tin up high.
    x = rx + 200
    b += bowl(x, COUNTER - 6, G, BOLD)
    b += tin(rx + 115, 345, DIM, False, 100, 70, HAIR)
    b += label(x, 815, "fruit in sight", G)
    return b
