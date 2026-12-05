"""A tax refund is money withheld from your own pay, returned later without interest."""
from redgreen.draw import *

TITLE = "Refunds are not gifts"
CAPTION = "A tax refund is your pay, a year late, no interest."
THEME = "money"
ALT = ("Two rows of twelve monthly pay columns. Top: each month's top slice is a dashed red empty outline, and all twelve "
       "come back as a solid red stack the next April, labelled refund. Bottom: each month keeps its solid green "
       "slice.")


def draw():
    left, step, cw = 100, 58, 42
    xs = [left + i * step for i in range(12)]
    body, slice_h = 90, 36
    # The trap: a slice held back every month, returned as one block next spring.
    base1 = 530
    b = ""
    for x in xs:
        b += rect(x, base1 - body, cw, body, W, MID, fill=W)
        b += rect(x, base1 - body - slice_h - 10, cw, slice_h, R, HAIR, dash=True)
    ax = xs[-1] + cw + 70
    b += arrow(xs[-1] + cw + 16, base1 - 60, ax - 16, base1 - 60, MUTE, MID)
    for k in range(12):
        col, row = k % 2, k // 2
        b += rect(ax + col * (cw + 10), base1 - (row + 1) * (slice_h + 10) + 10, cw, slice_h, R, HAIR, fill=R)
    top = base1 - 6 * (slice_h + 10) + 10
    mid = ax + cw + 5
    b += label(mid, top - 30, "refund", R)
    b += label(mid, base1 + 50, "next april", MUTE)
    b += label((xs[0] + xs[-1] + cw) / 2, base1 + 50, "12 months", MUTE)
    # What works: each month keeps its own slice.
    base2 = 790
    for x in xs:
        b += rect(x, base2 - body, cw, body, W, MID, fill=W)
        b += rect(x, base2 - body - slice_h - 10, cw, slice_h, G, MID, fill=G)
    b += label((xs[0] + xs[-1] + cw) / 2, base2 + 52, "kept in its month", G)
    return b
