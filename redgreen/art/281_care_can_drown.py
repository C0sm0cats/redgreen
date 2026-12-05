"""Overwatering kills more houseplants than neglect: roots need air as much as water."""
from redgreen.draw import *

TITLE = "Care can drown"
CAPTION = "More houseplants are killed by water than by neglect."
THEME = "life"
ALT = ("Two potted plants. Left: seven red drops a week, the pot full to the brim with dashed red water and the "
       "plant drooping. Right: one green drop a week, dry soil and an upright solid green plant.")


def pot(cx, top=520, bottom=790, wt=260, wb=180):
    return poly([(cx - wt / 2, top), (cx + wt / 2, top), (cx + wb / 2, bottom), (cx - wb / 2, bottom)],
                W, MID, close=True)


def drop(cx, cy, s, color):
    return path(f"M{cx} {cy - s} C{cx + s * 0.2} {cy - s * 0.45} {cx + s * 0.62} {cy - s * 0.1} {cx + s * 0.62} "
                f"{cy + s * 0.28} A{s * 0.62} {s * 0.62} 0 0 1 {cx - s * 0.62} {cy + s * 0.28} "
                f"C{cx - s * 0.62} {cy - s * 0.1} {cx - s * 0.2} {cy - s * 0.45} {cx} {cy - s}Z", color, HAIR, fill=color)


def week(cx, y, wet, color):
    b = ""
    for i in range(7):
        x = cx - 168 + i * 56
        b += drop(x, y, 24, color) if i < wet else circle(x, y + 4, 9, DIM, HAIR)
    return b


def draw():
    lx, rx = 290, 790
    # Left: watered every day. Water up to the brim, the plant gives up.
    b = week(lx, 250, 7, R)
    b += label(lx, 330, "7 a week", R)
    b += pot(lx)
    b += poly([(lx - 118, 545), (lx + 118, 545), (lx + 84, 770), (lx - 84, 770)], R, MID, dash=True, close=True)
    for dx in (-50, 0, 50):
        b += poly([(lx, 560), (lx + dx * 0.4, 640), (lx + dx, 720)], W, HAIR)
    b += path(f"M{lx} 520 C{lx} 420 {lx + 30} 395 {lx + 70} 405 C{lx + 100} 413 {lx + 110} 440 {lx + 108} 445", W, BOLD)
    for x0, y0, side in ((lx + 108, 445, 1), (lx + 40, 400, -1)):
        b += path(f"M{x0} {y0} C{x0 + side * 22} {y0 + 20} {x0 + side * 28} {y0 + 42} {x0 + side * 14} {y0 + 62} "
                  f"C{x0 - side * 6} {y0 + 42} {x0 - side * 6} {y0 + 25} {x0} {y0}Z", W, HAIR, fill=W)
    # Right: watered once a week. Soil, air, an upright plant.
    b += week(rx, 250, 1, G)
    b += label(rx, 330, "1 a week", G)
    b += pot(rx)
    b += line(rx - 120, 545, rx + 120, 545, W, HAIR)
    for dx in (-50, 0, 50):
        b += poly([(rx, 560), (rx + dx * 0.4, 640), (rx + dx, 720)], W, HAIR)
    b += line(rx, 520, rx, 385, G, BOLD)
    for side, y in ((-1, 470), (1, 440), (-1, 410)):
        b += path(f"M{rx} {y} C{rx + side * 30} {y - 40} {rx + side * 80} {y - 40} {rx + side * 95} {y - 25} "
                  f"C{rx + side * 70} {y + 5} {rx + side * 30} {y + 5} {rx} {y}Z", G, MID, fill=G)
    return b
