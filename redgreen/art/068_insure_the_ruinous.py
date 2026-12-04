"""Insurance is for the losses you could not survive, not the ones you could pay out of pocket."""
from redgreen.draw import *

TITLE = "Insure the ruinous"
CAPTION = "Cover what would sink you. Pay for what only stings."
THEME = "money"
ALT = ("A sea line with four small ripples on the left, each under its own small dashed red umbrella, and one "
       "giant curling wave on the right with a large solid green shield standing in front of it.")

SEA = 760


def umbrella(x, y, r):
    """A dashed umbrella whose handle tip is at (x, y), canopy radius r."""
    top = y - 2.2 * r
    return (arc(x, top + r * 0.9, r, -90, 90, R, MID, dash=True)
            + line(x - r, top + r * 0.9, x + r, top + r * 0.9, R, MID, dash=True)
            + line(x, top + r * 0.9, x, y, R, MID, dash=True))


def shield(cx, cy, w, h):
    x0, x1, y0 = cx - w / 2, cx + w / 2, cy - h / 2
    d = (f"M{n(x0)} {n(y0)} L{n(x1)} {n(y0)} L{n(x1)} {n(cy)} "
         f"C{n(x1)} {n(cy + h * 0.32)} {n(cx + w * 0.2)} {n(cy + h * 0.45)} {n(cx)} {n(cy + h / 2)} "
         f"C{n(cx - w * 0.2)} {n(cy + h * 0.45)} {n(x0)} {n(cy + h * 0.32)} {n(x0)} {n(cy)} Z")
    return path(d, G, MID, fill=G) + check(cx, cy, w * 0.45, BG, BOLD)


def draw():
    b = ""
    for x in (135, 230, 325, 420):
        b += arc(x, SEA + 20, 36, -56, 56, W, MID)
        b += umbrella(x, SEA - 34, 32)
    # The giant wave: a long back slope, a lip curling over towards the left.
    b += path(f"M990 {SEA} C975 560 925 330 800 305 C700 288 628 350 648 418 C660 458 712 456 722 420 "
              f"C734 384 770 410 776 470 C784 570 768 690 730 {SEA}", W, MID)
    b += line(X0 + 5, SEA, X1 - 5, SEA, W, MID)
    b += shield(560, 660, 150, 190)
    b += label(278, 590, "4 premiums", R)
    b += label(278, 818, "stings", MUTE)
    b += label(860, 818, "sinks you", MUTE)
    b += label(560, 522, "covered", G)
    return b
