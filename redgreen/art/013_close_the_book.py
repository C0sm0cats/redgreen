"""Rereading builds familiarity; only retrieval shows what you can actually produce."""
from redgreen.draw import *

TITLE = "Close the book"
CAPTION = "Rereading feels like knowing. Recalling proves it."
THEME = "learning"
ALT = ("Left: a figure holds an open book up to its face, a dashed red loop of arrows running from page to eye "
       "and back. Right: the book lies closed on the floor and a solid green arrow runs from the figure's head "
       "onto a board of writing.")

H = 270
GROUND = 745


def open_book(x, y, w=62):
    """An open book seen from the end, spine at (x, y), pages up."""
    return (poly([(x - w, y - 30), (x, y), (x + w, y - 30)], W, MID)
            + poly([(x - w, y - 14), (x, y + 16), (x + w, y - 14)], W, MID))


def draw():
    b = line(X0 + 3, GROUND, 400, GROUND, MUTE, HAIR) + line(500, GROUND, X1 - 3, GROUND, MUTE, HAIR)
    b += line(450, 230, 450, 830, DIM, HAIR)
    # The trap: the eyes go to the page and come straight back.
    fx = 125
    j = joints(fx, GROUND, "point", H)
    hx, hy = j["hand_front"]
    bx, by = hx + 52, hy - 12
    ex, ey = j["head"]
    b += fig(fx, GROUND, "point", H, W)
    b += open_book(bx, by)
    b += arrow(ex + 10, ey - 50, bx + 50, by - 62, R, MID, dash=True, bend=-80)
    b += arrow(bx + 4, by - 58, ex + 46, ey - 12, R, MID, dash=True, bend=-26)
    b += label(240, 815, "reread 5 times", R)
    # What works: the book shut, the answer has to come out of the head.
    gx = 610
    b += rect(506, GROUND - 36, 120, 32, W, MID, r=5) + line(520, GROUND - 14, 612, GROUND - 14, W, HAIR)
    b += fig(gx + 50, GROUND, "point", H, W)
    sx, sy, sw, sh = 790, 400, 200, 220
    b += line(sx + 30, sy + sh, sx + 14, GROUND, W, MID) + line(sx + sw - 30, sy + sh, sx + sw - 14, GROUND, W, MID)
    b += rect(sx, sy, sw, sh, W, MID)
    for i, frac in enumerate((0.75, 0.55, 0.8, 0.4)):
        y = sy + 50 + i * 40
        b += line(sx + 30, y, sx + 30 + (sw - 60) * frac, y, G, MID)
    hx, hy = joints(gx + 50, GROUND, "point", H)["head"]
    b += arrow(hx, hy - 50, sx + 50, sy - 30, G, BOLD, bend=-50)
    b += label(725, 815, "written from memory", G)
    return b
