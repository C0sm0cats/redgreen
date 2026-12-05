"""Balance training fits into the minutes you already spend waiting."""
from redgreen.draw import *

TITLE = "One leg, one kettle"
CAPTION = "Two kettles a day on one leg is a balance class."
THEME = "health"
ALT = ("A kitchen counter with a kettle and a wall clock marked 3 min. On the left, a red figure leans "
       "forward with both hands on the counter. On the right, a green figure stands on one leg, the other foot "
       "against the standing knee, arms out.")


def one_leg(x, y, h, color, flip):
    """A standing figure on one leg, the other knee out and its foot at the standing knee."""
    s = -1 if flip else 1
    at = lambda u, v: (x + s * u * h, y + v * h)
    w = h / 20
    hip, neck = at(0, -.42), at(0, -.77)
    shoulder = at(0, -.735)
    b = poly([hip, neck], color, w)
    b += poly([hip, at(0, -.21), at(0, 0)], color, w)
    b += poly([hip, at(-.17, -.33), at(-.02, -.22)], color, w)
    b += poly([shoulder, at(.15, -.66), at(.29, -.70)], color, w)
    b += poly([shoulder, at(-.15, -.66), at(-.29, -.70)], color, w)
    return b + dot(*at(0, -.88), .105 * h, color)


def draw():
    floor, top = 830, 670
    # Counter, kettle, and the clock on the wall.
    b = rect(360, top, 380, floor - top, W, MID)
    b += poly([(495, top), (510, top - 95), (590, top - 95), (605, top)], W, MID, close=True)
    b += line(530, top - 107, 570, top - 107, W, MID)
    b += line(505, top - 45, 465, top - 80, W, MID)
    b += path(f"M600 {top - 75} C650 {top - 75} 650 {top - 20} 602 {top - 20}", W, MID)
    b += circle(550, 330, 70, W, MID)
    b += line(550, 330, 550, 285, W, MID) + line(550, 330, 582, 346, W, MID)
    b += label(550, 230, "3 min", MUTE)
    # The trap: three minutes leaning on the counter.
    h = 250
    hx = joints(0, floor, "push", h)["hand_front"][0]
    b += fig(368 - hx, floor, "push", h, R)
    b += label(200, 530, "leaning", R)
    # What works: the same three minutes on one leg.
    b += one_leg(870, floor, h, G, True)
    b += label(880, 530, "one leg", G)
    return b
