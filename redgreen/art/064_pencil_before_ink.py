"""Settle the shape while mistakes are free; commit only once it is right."""
from redgreen.draw import *

TITLE = "Pencil before ink"
CAPTION = "Do the erasable steps first, the permanent ones last."
THEME = "craft"
ALT = ("Two vases. Left: drawn straight in white ink, its right side bulging out too far in dashed red, "
       "the intended side a faint ghost inside it, and a red cross. Right: grey construction lines under a clean, symmetric solid green outline.")

H = 470  # vase height
TOP = 280


def side(cx, s, belly=1.0, neck=True):
    """Path data for one side of a vase (s = +1 right, -1 left), from lip to base."""
    y = lambda u: TOP + u * H
    x = lambda u: cx + s * u * H
    top = f"M{n(x(0.15))} {n(y(0))} C{n(x(0.10))} {n(y(0.10))} {n(x(0.09))} {n(y(0.18))} " if neck else "M"
    return (top + f"{n(x(0.11))} {n(y(0.26))} C{n(x(0.14 + 0.25 * belly))} {n(y(0.42))} {n(x(0.30 * belly))} "
            f"{n(y(0.92))} {n(x(0.15))} {n(y(1))}")


def neck(cx, s=1):
    """Path data for the neck on one side, lip to shoulder."""
    y = lambda u: TOP + u * H
    x = lambda u: cx + s * u * H
    return (f"M{n(x(0.15))} {n(y(0))} C{n(x(0.10))} {n(y(0.10))} {n(x(0.09))} {n(y(0.18))} "
            f"{n(x(0.11))} {n(y(0.26))}")


def vase(cx, color, w, belly_l=1.0, belly_r=1.0, dash=False):
    rim = line(cx - 0.15 * H, TOP, cx + 0.15 * H, TOP, color, w, dash)
    base = line(cx - 0.15 * H, TOP + H, cx + 0.15 * H, TOP + H, color, w, dash)
    return path(side(cx, -1, belly_l), color, w, dash) + path(side(cx, 1, belly_r), color, w, dash) + rim + base


def draw():
    a, b_ = 290, 760
    b = line(CX, 250, CX, 800, DIM, HAIR)
    # The trap: straight to ink, one side wrong, a second try that cannot erase the first.
    b += path(side(a, 1, 1.0, neck=False), DIM, HAIR)
    b += path(neck(a), W, MID)
    b += path(side(a, -1), W, MID) + line(a - 0.15 * H, TOP, a + 0.15 * H, TOP, W, MID)
    b += line(a - 0.15 * H, TOP + H, a + 0.15 * H, TOP + H, W, MID)
    b += path(side(a, 1, 1.55, neck=False), R, BOLD, dash=True)
    b += cross(a + 195, 330, 50, R, BOLD)
    # What works: cheap guides first, then one confident line.
    for u in (0, 0.26, 0.62, 1):
        y = TOP + u * H
        b += line(b_ - 165, y, b_ + 165, y, MUTE, HAIR)
    b += line(b_, TOP - 30, b_, TOP + H + 30, MUTE, HAIR)
    b += circle(b_, TOP + 0.62 * H, 0.295 * H, MUTE, HAIR)
    b += vase(b_, G, BOLD)
    b += label(a, 820, "ink first", R)
    b += label(b_, 820, "pencil, then ink", G)
    return b
