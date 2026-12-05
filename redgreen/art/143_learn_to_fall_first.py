"""Once falling is safe, the fear stops steering the body."""
from redgreen.draw import *

TITLE = "Learn to fall first"
CAPTION = "Skaters who can fall safely stop skating like statues."
THEME = "learning"
ALT = ("Skaters on an ice line. Left: a stiff red figure standing bolt upright, arms locked, under a cross. "
       "Right: a green figure sitting down on a mat in a practised fall, then the same figure gliding, with a tick.")

ICE = 700


def blade(x, y, w=60):
    return line(x - w / 2, y + 12, x + w / 2, y + 12, W, MID)


def limb(pts, h, color):
    return poly(pts, color, h / 20)


def fallen(x, y, h, color):
    """Sitting on the mat after a controlled fall: legs forward, hands behind."""
    hip, neck = (x, y - h * 0.05), (x - h * 0.10, y - h * 0.38)
    b = limb([hip, (x + h * 0.20, y - h * 0.08), (x + h * 0.42, y - h * 0.04)], h, color)
    b += limb([hip, (x + h * 0.19, y - h * 0.15), (x + h * 0.40, y - h * 0.12)], h, color)
    b += limb([hip, neck], h, color)
    b += limb([neck, (x - h * 0.20, y - h * 0.20), (x - h * 0.26, y - h * 0.02)], h, color)
    b += dot(x - h * 0.15, y - h * 0.50, h * 0.105, color)
    return b


def glide(x, y, h, color):
    """Leaning forward on one skate, the other leg and both arms out."""
    hip, neck = (x - h * 0.04, y - h * 0.40), (x + h * 0.12, y - h * 0.72)
    sh = (neck[0] - h * 0.015, neck[1] + h * 0.03)
    b = limb([hip, (x + h * 0.06, y - h * 0.20), (x, y)], h, color)
    b += limb([hip, (x - h * 0.22, y - h * 0.30), (x - h * 0.42, y - h * 0.26)], h, color)
    b += limb([hip, neck], h, color)
    b += limb([sh, (x - h * 0.06, y - h * 0.62), (x - h * 0.22, y - h * 0.60)], h, color)
    b += limb([sh, (x + h * 0.28, y - h * 0.66), (x + h * 0.42, y - h * 0.62)], h, color)
    b += dot(x + h * 0.18, y - h * 0.84, h * 0.105, color)
    return b + blade(x, y, 70)


def draw():
    b = line(X0 + 10, ICE + 30, X1 - 10, ICE + 30, MUTE, HAIR)
    # The trap: never fell, so never relaxes.
    h = 290
    b += fig(210, ICE, "stand", h, R) + blade(210, ICE, 70)
    b += cross(210, ICE - h - 60, 64)
    b += label(X0 + 10, 805, "0 falls practised", R, anchor="start")
    # What works: fall on purpose, then skate loose.
    b += rect(445, ICE - 2, 260, 26, W, MID, r=6)
    b += fallen(530, ICE - 4, 240, G)
    b += arrow(650, 560, 730, 560, W, MID)
    b += glide(870, ICE, h, G)
    b += check(880, ICE - h - 60, 64)
    b += label(730, 805, "50 falls, then glide", G)
    return b
