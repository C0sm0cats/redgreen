"""Copying a drawing square by square forces you to see proportions the eye glosses over."""
from redgreen.draw import *

TITLE = "Draw what is there"
CAPTION = "A grid makes you copy the shape, not the idea of a jug."
THEME = "craft"
ALT = ("Three jugs side by side. The white original, lopsided at one shoulder; a dashed red copy made by eye, symmetric, with a long neck and a thin body; "
       "a solid green copy drawn over a grey grid that keeps the lopsided shoulder.")

# A jug outline in unit coordinates: x 0..1 across, y 0..1 down.
JUG = [(0.38, 0.0), (0.62, 0.0), (0.6, 0.18), (0.86, 0.38), (0.95, 0.62), (0.86, 0.88), (0.7, 1.0),
       (0.3, 1.0), (0.14, 0.88), (0.04, 0.68), (0.05, 0.5), (0.4, 0.18)]
# By eye: tidied into symmetry, the neck grows, the belly shrinks and rises.
EYE = [(0.4, 0.0), (0.6, 0.0), (0.58, 0.36), (0.76, 0.48), (0.82, 0.66), (0.74, 0.88), (0.64, 1.0),
       (0.36, 1.0), (0.26, 0.88), (0.18, 0.66), (0.24, 0.48), (0.42, 0.36)]
SIZE, TOP = 240, 300


def jug(pts, x, color, dash=False):
    return poly([(x + u * SIZE, TOP + v * SIZE * 1.6) for u, v in pts], color, BOLD, dash, close=True)


def draw():
    b = jug(JUG, 110, W)
    b += label(230, 760, "original", MUTE)
    b += jug(EYE, 420, R, dash=True)
    b += label(540, 760, "by eye", R)
    x = 730
    h = SIZE * 1.6
    for i in range(5):
        b += line(x + i * SIZE / 4, TOP - 10, x + i * SIZE / 4, TOP + h + 10, MUTE, HAIR)
    for i in range(9):
        b += line(x - 10, TOP + i * h / 8, x + SIZE + 10, TOP + i * h / 8, MUTE, HAIR)
    b += jug(JUG, x, G)
    b += label(850, 760, "by grid", G)
    return b
