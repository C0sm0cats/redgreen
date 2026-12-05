"""A very expensive item on a list exists to make the next one down look reasonable."""
from redgreen.draw import *

TITLE = "The 900 on the wine list"
CAPTION = "Nobody orders it. It is there so 60 looks modest."
THEME = "money"
ALT = ("Two price rulers with wine bottles standing on them. Top: a dashed red bottle at 900 makes the white 60 "
       "bottle look tiny, a dashed red arrow: 60 feels cheap. Bottom: the same 60 bottle next to a 15 everyday bottle, a solid green bracket: 4 times.")

XL, XR = 130, 960


def bottle(x, base, color=W, dash=False, h=150):
    w = h * 0.3
    pts = [(x - w / 2, base), (x - w / 2, base - h * 0.6), (x - w / 6, base - h * 0.78), (x - w / 6, base - h),
           (x + w / 6, base - h), (x + w / 6, base - h * 0.78), (x + w / 2, base - h * 0.6), (x + w / 2, base)]
    return poly(pts, color, MID, dash, close=True)


def ruler(y, top):
    b = line(XL, y, XR, y, MUTE, HAIR)
    for i in range(10):
        x = XL + i * (XR - XL) / 9
        b += line(x, y, x, y + 14, MUTE, HAIR)
    return b + label(XL, y + 52, f"0–{top}", MUTE, anchor="start", bg=False)


def draw():
    # Top: next to 900, 60 is a rounding error.
    y = 470
    b = ruler(y, 900)
    p = lambda v: XL + v * (XR - XL) / 900
    b += bottle(p(60), y - 8)
    b += label(p(60), y - 180, "60", W)
    b += bottle(XR - 40, y - 8, R, dash=True)
    b += label(XR - 40, y - 180, "900", R)
    b += arrow(XR - 100, 340, p(60) + 50, 340, R, MID, dash=True)
    b += label((XR - 100 + p(60) + 50) / 2, 300, "60 feels cheap", R)
    # Bottom: next to what you usually drink, 60 is four bottles.
    y = 770
    b += ruler(y, 90)
    q = lambda v: XL + v * (XR - XL) / 90
    b += bottle(q(15), y - 8)
    b += label(q(15), y - 180, "15", W)
    b += bottle(q(60), y - 8)
    b += label(q(60), y - 180, "60", W)
    b += dim(q(15) + 40, y - 80, q(60) - 40, y - 80, G, MID)
    b += label((q(15) + q(60)) / 2, y - 106, "4 × usual", G)
    return b
