"""Mistakes kept and reviewed become a route; mistakes thrown away teach nothing."""
from redgreen.draw import *

TITLE = "Keep the wrong answers"
CAPTION = "Your mistakes are the only syllabus written for you."
THEME = "learning"
ALT = ("Left: a bin with three crumpled dashed red sheets marked with white crosses. Right: three sheets with white crosses "
       "hang from a solid green line that climbs from pin to pin, like steps, to a green flag.")


def crumple(cx, cy, s, rot):
    pts = [(-1, -.7), (-.3, -1), (.4, -.8), (1, -.9), (.8, -.1), (1, .6), (.2, 1), (-.6, .8), (-1, .2)]
    c, si = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    b = poly([(cx + s * (x * c - y * si), cy + s * (x * si + y * c)) for x, y in pts], R, MID, dash=True, close=True)
    return b + cross(cx, cy, s * 0.6, W, MID)


def sheet(cx, top):
    w, h = 100, 130
    b = rect(cx - w / 2, top, w, h, W, MID, fill=BG)
    b += line(cx - 28, top + 32, cx + 28, top + 32, MUTE, HAIR) + line(cx - 28, top + 54, cx + 12, top + 54, MUTE, HAIR)
    b += cross(cx, top + 92, 34, W, MID)
    return b


def draw():
    b = ""
    # The bin.
    bx, rim, by = 250, 580, 820
    b += crumple(170, 530, 46, 10) + crumple(330, 530, 44, -25) + crumple(250, 470, 46, 40)
    b += poly([(bx - 140, rim), (bx + 140, rim), (bx + 110, by), (bx - 110, by)], W, MID, close=True, fill=BG)
    b += line(bx - 160, rim, bx + 160, rim, W, MID)
    for dx in (-60, 0, 60):
        b += line(bx + dx, rim + 50, bx + dx * 0.85, by - 40, MUTE, HAIR)
    b += label(bx, 390, "thrown away", R)
    b += line(480, 250, 480, 820, DIM, HAIR)
    # The wall: every mistake becomes a step.
    pins = [(570, 630), (710, 515), (850, 400)]
    end = (940, 326)
    b += poly(pins + [end], G, BOLD)
    for x, y in pins:
        b += line(x, y, x, y + 34, W, HAIR) + sheet(x, y + 34) + dot(x, y, 13, W)
    b += flag(end[0], end[1], 90, G)
    b += label(640, 830, "pinned up", G, anchor="start")
    return b
