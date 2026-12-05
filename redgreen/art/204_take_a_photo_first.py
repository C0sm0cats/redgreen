"""Before taking something apart, a photo records where each part goes; memory does not."""
from redgreen.draw import *

TITLE = "Take a photo first"
CAPTION = "Taking it apart is easy. The photo is how it goes back."
THEME = "craft"
ALT = ("Two plates with five holes. Left: five screws of different lengths lie scattered below, joined to the "
       "holes by crossing dashed red lines, labelled which hole. Right: the same screws in a row, each joined "
       "to its hole by a solid green line, above a green phone.")

LENGTHS = (18, 30, 42, 54, 66)


def screw(x, y, length, angle=0, color=W):
    """A screw: round head on (x, y), shank `length` px long pointing `angle` degrees from straight down."""
    a = math.radians(angle)
    ex, ey = x + (length + 14) * math.sin(a), y + (length + 14) * math.cos(a)
    return line(x, y, ex, ey, color, MID) + dot(x, y, 14, color)


def plate(left, top=270):
    holes = [left + 50 + 70 * i for i in range(5)]
    b = rect(left, top, 380, 140, W, MID, r=8)
    for hx in holes:
        b += circle(hx, top + 70, 16, W, MID)
    return b, holes, top + 70


def draw():
    # The trap: parts off, the order gone.
    b, holes, hy = plate(110)
    loose = [(150, 580, 4, 30), (240, 700, 1, -50), (320, 550, 0, 70), (400, 680, 3, -20), (460, 560, 2, 45)]
    for sx, sy, i, ang in loose:
        b += line(sx, sy, holes[i], hy + 16, R, MID, dash=True)
    for sx, sy, i, ang in loose:
        b += screw(sx, sy, LENGTHS[i], ang)
    b += label(300, 830, "which hole?", R)
    # What works: one photo first, then each part goes back where it was.
    p, holes, hy = plate(590)
    b += p
    for hx, ln in zip(holes, LENGTHS):
        b += line(hx, hy + 16, hx, 545, G, MID)
        b += screw(hx, 560, ln)
    b += rect(735, 660, 90, 130, G, MID, r=14)
    b += circle(780, 715, 22, G, MID) + dot(780, 768, 6, G)
    b += label(780, 830, "as photographed", G)
    return b
