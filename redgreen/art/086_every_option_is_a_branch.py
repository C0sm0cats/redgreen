"""Every configuration flag doubles the number of distinct products that ship."""
from redgreen.draw import *

TITLE = "Every option is a branch"
CAPTION = "Each flag doubles the versions you have to test."
THEME = "engineering"
ALT = ("Left: a dashed red binary tree that splits four times, from one root into sixteen leaves. "
       "Right: one straight solid green line ending in a single dot.")


def draw():
    b = ""
    cy = 500
    xs = [110, 230, 350, 470, 590]
    spread = [0, 148, 74, 37, 18.5]
    nodes = [(xs[0], cy)]
    for lvl in range(1, 5):
        nxt = []
        for x, y in nodes:
            for s in (-1, 1):
                p = (xs[lvl], y + s * spread[lvl])
                b += poly([(x, y), (x + 40, y), p], R, MID, dash=True)
                nxt.append(p)
        nodes = nxt
    for x, y in nodes:
        b += dot(x, y, 8, R)
    b += dot(xs[0], cy, 14, W)
    for x in xs[:4]:
        b += line(x, 790, x, 770, MUTE, HAIR)
    b += line(xs[0], 790, xs[3], 790, MUTE, HAIR)
    b += label((xs[0] + xs[3]) / 2 - 40, 836, "4 flags", MUTE)
    b += label(590, 836, "16 products", R)
    # One product.
    b += line(690, 250, 690, 800, DIM, HAIR)
    b += dot(750, cy, 14, W)
    b += line(750, cy, 970, cy, G, BOLD) + dot(970, cy, 16, G)
    b += label(860, cy - 50, "1 product", G)
    b += label(860, cy + 80, "0 flags", MUTE)
    return b
