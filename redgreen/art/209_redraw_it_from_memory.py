"""Redrawing a subject from memory keeps what mattered and drops the rest."""
from redgreen.draw import *

TITLE = "Redraw it from memory"
CAPTION = "From memory, only what mattered comes back."
THEME = "creativity"
ALT = ("Two white house outlines. Left: twelve fussy details drawn in dashed red, panes, bricks, tiles, "
       "smoke, labelled 12 details. Right: the same house with only a door, one window and a chimney in "
       "solid green, labelled 3 came back.")


def house(cx, base=740, w=320, wall=240, roof=170):
    l, r, t = cx - w / 2, cx + w / 2, base - wall
    return poly([(l, base), (l, t), (cx, t - roof), (r, t), (r, base)], W, MID, close=True), l, r, t


def draw():
    # The trap: copy every detail you can see.
    cx = 300
    b, l, r, t = house(cx)
    b += rect(l + 30, t + 40, 80, 70, R, MID, dash=True)                       # 1 window
    b += line(l + 70, t + 40, l + 70, t + 110, R, HAIR, dash=True)             # 2 panes
    b += rect(r - 110, t + 40, 80, 70, R, MID, dash=True)                      # 3 window
    b += line(r - 70, t + 40, r - 70, t + 110, R, HAIR, dash=True)            # 4 panes
    b += rect(cx - 40, 740 - 120, 80, 120, R, MID, dash=True)                  # 5 door
    b += dot(cx + 22, 740 - 60, 7, R)                                          # 6 knob
    for i, (x, y) in enumerate(((l + 30, t + 150), (l + 60, t + 190), (r - 90, t + 160))):
        b += line(x, y, x + 40, y, R, HAIR, dash=True)                         # 7-9 bricks
    b += line(cx - 60, t - 50, cx + 60, t - 50, R, HAIR, dash=True)            # 10 roof tiles
    b += poly([(r - 90, t - 96), (r - 90, t - 160), (r - 50, t - 160), (r - 50, t - 53)], R, MID, dash=True)  # 11 chimney
    b += path(f"M{r - 70} {t - 180} C{r - 100} {t - 205} {r - 40} {t - 225} {r - 70} {t - 250}", R, HAIR, dash=True)  # 12 smoke
    b += label(cx, 820, "12 details", R)
    # What works: what came back without looking.
    cx = 780
    h, l, r, t = house(cx)
    b += h
    b += rect(cx + 20, 740 - 120, 80, 120, G, BOLD)
    b += rect(l + 40, t + 50, 80, 70, G, BOLD)
    b += poly([(r - 90, t - 96), (r - 90, t - 160), (r - 50, t - 160), (r - 50, t - 53)], G, BOLD)
    b += label(cx, 820, "3 came back", G)
    return b
