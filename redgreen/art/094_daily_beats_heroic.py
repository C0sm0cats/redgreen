"""Small daily practice goes further than one big weekly session, and never has to be heroic."""
from redgreen.draw import *

TITLE = "Daily beats heroic"
CAPTION = "Twenty minutes a day outruns one heroic Sunday."
THEME = "craft"
ALT = ("Two tracks starting at the same point. On the top one, seven small solid green hops land at 140 minutes. "
       "On the bottom one, a single huge dashed red leap lands at 120 minutes, short of the line the hops reached.")

START, K = 104, 6.1  # left end of both tracks, px per minute


def hops(base, minutes, height, color, dash):
    """A track with one arc per session, each as long as its minutes, and a dot where each one lands."""
    b = line(START, base, X1 - 6, base, W, MID)
    d, x = f"M{START} {base}", START
    for m in minutes:
        d += f" Q{n(x + m * K / 2)} {n(base - 2 * height)} {n(x + m * K)} {base}"
        x += m * K
        b += dot(x, base, 13, color)
    return b + path(d, color, BOLD, dash) + dot(START, base, 13, W)


def draw():
    top, bottom = 420, 770
    daily, sunday = START + 140 * K, START + 120 * K
    b = line(daily, top - 110, daily, bottom + 30, MUTE, HAIR)  # how far the small hops got
    b += hops(top, [20] * 7, 70, G, False)
    b += label(START, top - 150, "20 min a day", G, anchor="start")
    b += label(daily, top - 150, "140 min", G, anchor="end")
    b += hops(bottom, [120], 190, R, True)
    b += label((START + sunday) / 2, bottom - 70, "2 h on sunday", R)
    b += label(sunday, bottom + 68, "120 min", R)
    return b
