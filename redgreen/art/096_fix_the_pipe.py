"""Workarounds are recurring costs; a root-cause fix is paid once."""
from redgreen.draw import *

TITLE = "Fix the pipe"
CAPTION = "A bucket under the leak is a subscription."
THEME = "engineering"
ALT = ("Two white pipes crossing the picture. The top one drips, above a row of five dashed red buckets: one "
       "bucket a day. The bottom one has a solid green patch wrapped round the same spot, over a dry, empty floor.")

LEAK = 300


def pipe(y):
    return line(X0 + 5, y - 22, X1 - 5, y - 22, W, MID) + line(X0 + 5, y + 22, X1 - 5, y + 22, W, MID)


def bucket(x, base):
    """A pail with its handle up, standing on `base`."""
    top = base - 96
    return (poly([(x - 52, top), (x - 39, base), (x + 39, base), (x + 52, top)], R, MID, True, close=True)
            + path(f"M{x - 52} {top} C{x - 43} {top - 66} {x + 43} {top - 66} {x + 52} {top}", R, HAIR, True))


def drop(x, y, r=13):
    return poly([(x, y - 2.2 * r), (x + r * 0.9, y - 0.3 * r), (x - r * 0.9, y - 0.3 * r)], W, HAIR,
                close=True, fill=W) + dot(x, y, r, W)


def floor(y):
    return line(X0 + 5, y, X1 - 5, y, MUTE, HAIR)


def draw():
    # The trap: catch the water, every day, forever.
    b = pipe(245) + line(LEAK - 11, 267, LEAK + 11, 267, BG, MID + 2) + drop(LEAK, 318)
    b += floor(520)
    for i in range(5):
        b += bucket(LEAK + i * 158, 514)
    b += label(X0, 580, "1 bucket a day", R, anchor="start")
    # What works: fix it once.
    b += pipe(690) + rect(LEAK - 46, 650, 92, 80, G, MID, fill=G, r=6)
    b += floor(780)
    b += label(X0, 838, "1 patch, once", G, anchor="start")
    return b
