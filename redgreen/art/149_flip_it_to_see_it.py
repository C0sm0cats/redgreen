"""The eye gets used to its own mistakes; a mirror makes the drawing new again."""
import math
from redgreen.draw import *

TITLE = "Flip it to see it"
CAPTION = "Flipped, the drawing shows what you stopped seeing."
THEME = "creativity"
ALT = ("Two sheets with the same face drawing, the second mirrored. Under the original, a red label: looks fine. "
       "On the flipped copy the jaw leans clearly to the right, circled in solid green.")

TOP, H = 250, 450


def face(cx, cy, s):
    """The drawing: a face whose jaw drifts sideways. `s` = 1 original, -1 mirrored."""
    pts = []
    for k in range(73):
        t = math.radians(k * 5)
        x, y = 112 * math.sin(t), -150 * math.cos(t)
        if y > 0:  # lower half: the jaw drifts to the left and the chin narrows
            x = x * (1 - 0.25 * (y / 150) ** 2) - 28 * (y / 150) ** 2
        pts.append((cx + s * x, cy + y))
    b = poly(pts, W, MID, close=True)
    b += dot(cx - 42 * s, cy - 30, 10, W) + dot(cx + 42 * s, cy - 30, 10, W)
    b += poly([(cx + 2 * s, cy - 18), (cx - 10 * s, cy + 38), (cx + 6 * s, cy + 40)], W, HAIR)
    b += line(cx - 44 * s, cy + 86, cx + 30 * s, cy + 80, W, HAIR)
    return b


def draw():
    lx, rx = 90, 640
    b = rect(lx, TOP, 350, H, MUTE, HAIR) + rect(rx, TOP, 350, H, MUTE, HAIR)
    b += face(lx + 175, TOP + 205, 1)
    b += label(lx + 175, TOP + H + 75, "looks fine", R)
    b += arrow(lx + 375, TOP + H / 2, rx - 25, TOP + H / 2, W, MID)
    b += label((lx + 350 + rx) / 2, TOP + H / 2 - 40, "flip", MUTE)
    b += face(rx + 175, TOP + 205, -1)
    b += circle(rx + 175 + 50, TOP + 205 + 172, 60, G, BOLD)
    b += label(rx + 175, TOP + H + 75, "jaw leans right", G)
    return b
