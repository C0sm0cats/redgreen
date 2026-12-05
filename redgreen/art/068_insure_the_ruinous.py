"""Insurance is for the losses you could not survive, not the ones you could pay out of pocket."""
from redgreen.draw import *

TITLE = "Insure the ruinous"
CAPTION = "Cover what would sink you. Pay for what only stings."
THEME = "money"
ALT = ("A sea line with four small ripples on the left, each under its own small red umbrella. On the right a "
       "giant curling wave, and a solid green shield standing between it and a small white house.")

SEA = 760


def umbrella(x, y, r):
    """A small solid umbrella whose handle hook is at (x, y), canopy radius r."""
    rim = y - 1.3 * r
    canopy = path(f"M{n(x - r)} {n(rim)} A{n(r)} {n(r)} 0 0 1 {n(x + r)} {n(rim)} Z", R, MID, fill=R)
    return canopy + line(x, rim, x, y, R, MID) + arc(x - 9, y, 9, 90, 270, R, MID)


def house(x0, x1, y, h):
    """A small white house on the line y, walls from x0 to x1, `h` tall to the roof peak."""
    wall = y - h * 0.55
    body = [(x0, y), (x0, wall), ((x0 + x1) / 2, y - h), (x1, wall), (x1, y)]
    door = rect((x0 + x1) / 2 - 12, y - 42, 24, 42, BG, MID, fill=BG)
    return poly(body, W, MID, close=True, fill=W) + door


def shield(cx, cy, w, h):
    x0, x1, y0 = cx - w / 2, cx + w / 2, cy - h / 2
    d = (f"M{n(x0)} {n(y0)} L{n(x1)} {n(y0)} L{n(x1)} {n(cy)} "
         f"C{n(x1)} {n(cy + h * 0.32)} {n(cx + w * 0.2)} {n(cy + h * 0.45)} {n(cx)} {n(cy + h / 2)} "
         f"C{n(cx - w * 0.2)} {n(cy + h * 0.45)} {n(x0)} {n(cy + h * 0.32)} {n(x0)} {n(cy)} Z")
    return path(d, G, MID, fill=G) + check(cx, cy, w * 0.45, BG, BOLD)


def draw():
    b = ""
    for x in (122, 218, 314, 410):
        b += arc(x, SEA + 20, 36, -56, 56, W, MID)
        b += umbrella(x, SEA - 40, 38)
    # The giant wave: a long back slope, a lip curling over towards the left.
    b += path(f"M990 {SEA} C975 560 925 330 800 305 C700 288 628 350 648 418 C660 458 712 456 722 420 "
              f"C734 384 770 410 776 470 C784 570 768 690 730 {SEA}", W, MID)
    b += line(X0 + 5, SEA, X1 - 5, SEA, W, MID)
    b += house(475, 565, SEA, 120)
    b += shield(658, 655, 140, 180)
    b += label(266, 585, "4 premiums", R)
    b += label(268, 818, "stings", MUTE)
    b += label(860, 818, "sinks you", MUTE)
    b += label(658, 525, "covered", G)
    return b
