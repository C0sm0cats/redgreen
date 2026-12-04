"""Up close you perfect the detail; only from a distance do you see the whole is wrong."""
from redgreen.draw import *

TITLE = "Look up from the work"
CAPTION = "Step back every hour or you polish the wrong thing."
THEME = "craft"
ALT = ("A large lopsided circle drawn on a wall, a grey true circle behind it. A white figure with its face against "
       "the outline works one tiny spot ringed in dashed red. Far back, a green figure takes in the whole shape.")

GROUND = 780
CXS, CYS, RS = 470, 425, 205   # the circle it was meant to be
H = 210


def draw():
    b = line(X0 + 10, GROUND, X1 - 10, GROUND, W, MID)
    b += circle(CXS, CYS, RS, DIM, HAIR)
    # what is actually on the wall: smooth on the left, sagging and bulging on the right
    b += path(f"M{CXS} {CYS - RS} C{CXS + 150} {CYS - RS} {CXS + 230} {CYS - 90} {CXS + 255} {CYS + 40} "
              f"C{CXS + 280} {CYS + 200} {CXS + 220} {CYS + 262} {CXS + 50} {CYS + 250} "
              f"C{CXS - 90} {CYS + 232} {CXS - RS} {CYS + 113} {CXS - RS} {CYS} "
              f"C{CXS - RS} {CYS - 113} {CXS - 113} {CYS - RS} {CXS} {CYS - RS} Z", W, BOLD)
    # up close: face to the wall, working one spot
    near = 300
    head = joints(near, GROUND, "think", H)["head"]
    b += fig(near, GROUND, "think", H, W)
    b += circle(head[0] + 45, head[1] - 8, 34, R, MID, dash=True)
    # far back: the whole shape fits in view
    far = 905
    hx, hy = joints(far, GROUND, "stand", H, flip=True)["head"]
    b += line(hx - 34, hy - 6, CXS + 20, CYS - RS + 2, G, HAIR)
    b += line(hx - 34, hy + 6, CXS + 70, CYS + 247, G, HAIR)
    b += fig(far, GROUND, "stand", H, G, flip=True)
    b += label(near, 836, "5 cm away", R)
    b += label(far - 10, 836, "3 m back", G)
    return b
