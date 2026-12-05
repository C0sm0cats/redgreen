"""Second helpings are mostly a question of distance."""
from redgreen.draw import *

TITLE = "Leave the pot on the stove"
CAPTION = "Second helpings happen when the pot is within reach."
THEME = "health"
ALT = ("Two dinner tables. Top: the pot sits on the table beside the plate, and a dashed red arrow runs from pot "
       "to bowl, marked times two. Bottom: a served bowl on the table, and the pot far off on a stove, a green distance "
       "line between them.")


def table(x0, x1, y):
    return line(x0, y, x1, y, W, MID) + line(x0 + 24, y, x0 + 24, y + 90, W, MID) + line(x1 - 24, y, x1 - 24, y + 90, W, MID)


def diner(x, y):
    """A person on a chair, feet on y, facing right."""
    hip = joints(x, y, "sit", 200)["hip"]
    seat = hip[1] + 8
    return (fig(x, y, "sit", 200) + line(x - 30, seat, x + 40, seat, W, MID)
            + line(x - 30, seat, x - 30, y, W, MID) + line(x + 40, seat, x + 40, y, W, MID)
            + line(x - 30, seat, x - 30, seat - 90, W, MID))


def plate(x, y):
    """A bowl resting on y."""
    return path(f"M{x - 60} {y - 36} L{x + 60} {y - 36} Q{x + 50} {y} {x} {y} Q{x - 50} {y} {x - 60} {y - 36} Z", W, MID) + line(x - 46, y - 22, x + 46, y - 22, W, MID)


def pot(x, y):
    """A pot standing on y, centred on x."""
    return (rect(x - 60, y - 90, 120, 90, W, MID)
            + line(x - 80, y - 70, x - 60, y - 70, W, MID) + line(x + 60, y - 70, x + 80, y - 70, W, MID)
            + line(x - 70, y - 102, x + 70, y - 102, W, MID) + dot(x, y - 116, 9, W))


def draw():
    # Top: the pot on the table, within reach.
    y = 390
    b = diner(140, y + 90)
    b += table(220, 760, y)
    b += plate(330, y)
    b += pot(520, y)
    b += arrow(470, y - 126, 340, y - 60, R, BOLD, dash=True, bend=36)
    b += label(390, y - 150, "×2", R, size=40)
    b += label(880, y - 40, "within reach", R)
    # Bottom: the pot stays on the stove.
    y = 720
    b += diner(140, y + 90)
    b += table(220, 460, y)
    b += plate(330, y)
    b += label(330, y - 80, "×1", MUTE, size=40)
    b += rect(760, y - 10, 220, 110, W, MID)
    b += pot(870, y - 10)
    b += dim(490, y + 60, 730, y + 60, G, MID)
    b += label(610, y + 10, "4 m away", G)
    return b
