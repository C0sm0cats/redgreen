"""Change one variable per try, or the result cannot tell you anything."""
import math

from redgreen.draw import *

TITLE = "One change at a time"
CAPTION = "Three changes, one result, and no idea which one did it."
THEME = "thinking"
ALT = ("Two columns of three knobs. Left: all three knobs turned, dashed red arrows from each meet at one result box "
       "with a red question mark. Right: only the top knob turned, one solid green arrow to a result box with a "
       "green tick.")


def knob(cx, cy, angle, color=None, dash=False):
    """A dial seen from the front; `angle` turns its pointer, `color` draws the turn."""
    b = circle(cx, cy, 46, W, MID)
    a = math.radians(angle)
    b += line(cx, cy, cx + 30 * math.sin(a), cy - 30 * math.cos(a), W, BOLD)
    if color:
        b += arc(cx, cy, 66, 0, angle, color, MID, dash=dash)
    return b


def qmark(cx, cy):
    return (path(f"M{cx - 26} {cy - 30} C{cx - 26} {cy - 66} {cx + 28} {cy - 66} {cx + 28} {cy - 32} "
                 f"C{cx + 28} {cy - 8} {cx} {cy - 6} {cx} {cy + 16}", R, BOLD)
            + dot(cx, cy + 48, 9, R))


def draw():
    ys = (340, 490, 640)
    b = line(CX, 260, CX, 800, DIM, HAIR)
    # The trap: three knobs turned together, one muddled result.
    kx, bx = 150, 405
    for y in ys:
        b += knob(kx, y, 60, R, dash=True)
        b += arrow(kx + 98, y, bx - 92, 490 + (y - 490) / 4, R, MID, dash=True)
    b += rect(bx - 75, 415, 150, 150, W, MID)
    b += qmark(bx, 490)
    b += label(275, 790, "3 changes", R)
    # What works: one knob, one cause.
    kx, bx = 620, 875
    b += knob(kx, ys[0], 60, G)
    for y in ys[1:]:
        b += knob(kx, y, 0)
    b += arrow(kx + 98, ys[0], bx - 92, 465, G, BOLD)
    b += rect(bx - 75, 415, 150, 150, W, MID)
    b += check(bx, 490, 80, G)
    b += label(745, 790, "1 change", G)
    return b
