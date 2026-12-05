"""When learning stalls, the missing piece is usually far below where it shows."""
from redgreen.draw import *

TITLE = "The gap is earlier"
CAPTION = "Stuck in chapter nine? The hole is in chapter three."
THEME = "learning"
ALT = ("A stack of nine solid white blocks with the top one tilted and wobbling. Block three is a hollow dashed red outline. "
       "A solid green arrow labelled fix here points at block three, not at the top.")


def draw():
    left, w, h, gap, base = 350, 390, 48, 14, 800
    b = line(160, base, 960, base, W, MID)
    ys = [base - (i + 1) * (h + gap) + gap for i in range(9)]
    for i, y in enumerate(ys[:8]):
        if i == 2:
            b += rect(left, y, w, h, R, MID, dash=True)
        else:
            b += rect(left, y, w, h, W, MID, fill=W)
    # Chapter nine, tilted.
    b += group(rect(-w / 2, -h, w, h, W, MID, fill=W), left + w / 2 + 14, ys[8] + h, rotate=-6)
    b += label(left - 30, ys[8] + h - 14, "ch 9 · stuck", MUTE, anchor="end")
    b += label(left - 30, ys[2] + h - 14, "ch 3", R, anchor="end")
    b += arrow(940, ys[2] + h / 2, left + w + 30, ys[2] + h / 2, G, BOLD)
    b += label(870, ys[2] - 26, "fix here", G)
    return b
