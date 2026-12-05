"""Most users never touch their settings, so the default is the setting most of them get."""
from redgreen.draw import *

TITLE = "Defaults ship to everyone"
CAPTION = "Nine in ten people never change a setting."
THEME = "engineering"
ALT = ("Two toggles, each above a grid of a hundred dots. Left: the toggle is a dashed red outline set to public "
       "and ninety dots are red. Right: the toggle is solid green set to private and ninety dots are green.")

CHANGED = {3, 17, 26, 38, 44, 59, 62, 75, 81, 96}
PITCH = 36


def toggle(x, y, color, on_right):
    if color == R:
        b = rect(x, y, 120, 56, R, MID, dash=True, r=28)
    else:
        b = rect(x, y, 120, 56, G, MID, fill=G, r=28)
    knob = x + 92 if on_right else x + 28
    return b + dot(knob, y + 28, 20, W if color == R else BG)


def crowd(x, color):
    b = ""
    for i in range(100):
        cx, cy = x + (i % 10) * PITCH, 440 + (i // 10) * PITCH
        b += dot(cx, cy, 10, W if i in CHANGED else color)
    return b


def draw():
    lx, rx = 120, 640
    b = toggle(lx, 290, R, True)
    b += label(lx + 145, 330, "public", R, anchor="start")
    b += crowd(lx + 10, R)
    b += label(lx + 172, 820, "90 kept it", R)
    b += line(CX + 20, 260, CX + 20, 830, DIM, HAIR)
    b += toggle(rx, 290, G, False)
    b += label(rx + 145, 330, "private", G, anchor="start")
    b += crowd(rx + 10, G)
    b += label(rx + 172, 820, "90 kept it", G)
    return b
