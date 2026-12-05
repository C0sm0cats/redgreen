"""Rereading builds familiarity; only retrieval shows what you can actually produce."""
import math

from redgreen.draw import *

TITLE = "Close the book"
CAPTION = "Rereading feels like knowing. Recalling proves it."
THEME = "learning"
ALT = ("Left: a figure holds an open book at arm's length beside its face, a bold dashed red loop of arrows "
       "circling from eye to page and back. Right: the book lies closed on the floor and a solid green arrow runs from the figure's head "
       "onto a board of writing.")

H = 270
GROUND = 745


def open_book(spine, top, w=70, h=96):
    """An open book seen front-on: two pages sharing a spine at x = spine, three lines of text on each."""
    b = rect(spine - w, top, w, h, W, MID) + rect(spine, top, w, h, W, MID)
    for i in range(3):
        y = top + 26 + i * 22
        b += line(spine - w + 14, y, spine - 14, y, W, HAIR) + line(spine + 14, y, spine + w - 14, y, W, HAIR)
    return b


def loop_head(cx, cy, r, a):
    """A chevron arrowhead on a circle at angle a (degrees, clockwise from 12), pointing clockwise."""
    t = math.radians(a)
    x, y = cx + r * math.sin(t), cy - r * math.cos(t)
    dx, dy = math.cos(t), math.sin(t)
    h = 22
    return poly([(x - h * dx - h * 0.8 * dy, y - h * dy + h * 0.8 * dx), (x, y),
                 (x - h * dx + h * 0.8 * dy, y - h * dy - h * 0.8 * dx)], R, 9)


def reader(fx, j, hand):
    """The "point" figure, its front arm stretched further so that the hand holds the book at arm's length."""
    nx, ny = j["neck"]
    hx, hy = j["hip"]
    shoulder = (nx + (hx - nx) * 0.10, ny + (hy - ny) * 0.10)
    w = H / 20
    b = poly([j["hip"], j["neck"]], W, w) + poly([shoulder, j["elbow_back"], j["hand_back"]], W, w)
    b += poly([shoulder, ((shoulder[0] + hand[0]) / 2, (shoulder[1] + hand[1]) / 2 + 6), hand], W, w)
    for side in ("back", "front"):
        b += poly([j["hip"], j[f"knee_{side}"], j[f"foot_{side}"]], W, w)
    return b + dot(*j["head"], 0.105 * H, W)


def draw():
    b = line(X0 + 3, GROUND, 400, GROUND, MUTE, HAIR) + line(500, GROUND, X1 - 3, GROUND, MUTE, HAIR)
    b += line(450, 230, 450, 830, DIM, HAIR)
    # The trap: the eyes go to the page and come straight back.
    fx = 130
    j = joints(fx, GROUND, "point", H)
    ex, ey = j["head"]
    pw = 60
    spine, top = 360, ey - 36
    hand = (spine - pw, top + 96)
    b += reader(fx, j, hand)
    b += open_book(spine, top, pw)
    # One loop: over the top from eye to page, underneath from page back to eye.
    cx, cy, r = ex + 95, ey - 36, 62
    for a0, a1 in ((300, 410), (120, 230)):
        b += arc(cx, cy, r, a0, a1, R, BOLD, dash=True) + loop_head(cx, cy, r, a1)
    b += label(240, 805, "reread 5 times", R)
    # What works: the book shut, the answer has to come out of the head.
    gx = 610
    b += rect(496, GROUND - 36, 104, 32, W, MID, r=5) + line(508, GROUND - 14, 588, GROUND - 14, W, HAIR)
    b += fig(gx + 50, GROUND, "point", H, W)
    sx, sy, sw, sh = 790, 400, 200, 220
    b += line(sx + 30, sy + sh, sx + 14, GROUND, W, MID) + line(sx + sw - 30, sy + sh, sx + sw - 14, GROUND, W, MID)
    b += rect(sx, sy, sw, sh, W, MID)
    for i, frac in enumerate((0.75, 0.55, 0.8, 0.4)):
        y = sy + 50 + i * 40
        b += line(sx + 30, y, sx + 30 + (sw - 60) * frac, y, G, MID)
    hx, hy = joints(gx + 50, GROUND, "point", H)["head"]
    b += arrow(hx, hy - 50, sx + 50, sy - 30, G, BOLD, bend=-50)
    b += label(725, 805, "written from memory", G)
    return b
