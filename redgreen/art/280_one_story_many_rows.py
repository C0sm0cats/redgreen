"""One vivid anecdote outweighs a table of quiet data in most minds."""
import math

from redgreen.draw import *

TITLE = "One story, many rows"
CAPTION = "One vivid story outweighs a thousand quiet rows."
THEME = "thinking"
ALT = ("A balance scale tipped to the left. The low left pan holds one red person with a dashed red speech bubble, labelled one story. The raised "
       "right pan holds a solid green table of rows, labelled 1,000 rows.")


def draw():
    px, py = CX, 540
    tilt = math.radians(12)
    arm = 300
    lx, ly = px - arm * math.cos(tilt), py + arm * math.sin(tilt)
    rx, ry = px + arm * math.cos(tilt), py - arm * math.sin(tilt)
    b = poly([(px - 70, 800), (px, py + 20), (px + 70, 800)], W, MID, close=True)
    b += line(px - 120, 800, px + 120, 800, W, MID)
    b += line(lx, ly, rx, ry, W, BOLD) + dot(px, py, 16, W)
    pw, post = 230, 40
    # The trap: one vivid person, heavy as a crowd.
    pan_l = ly - post
    b += line(lx, ly, lx, pan_l, W, MID) + line(lx - pw / 2, pan_l, lx + pw / 2, pan_l, W, MID)
    b += fig(lx - 20, pan_l - 6, "stand", 170, R)
    bx, by = lx + 20, pan_l - 230
    b += rect(bx, by, 80, 50, R, MID, dash=True, r=12)
    b += line(bx + 10, by + 50, bx - 4, by + 68, R, MID)
    b += label(lx, ly + 70, "one story", R)
    # What works: a thousand rows, which should weigh more.
    pan_r = ry - post
    b += line(rx, ry, rx, pan_r, W, MID) + line(rx - pw / 2, pan_r, rx + pw / 2, pan_r, W, MID)
    tw, th = 200, 130
    tx, ty = rx - tw / 2, pan_r - 6 - th
    b += rect(tx, ty, tw, th, G, MID, fill=BG)
    for i in range(6):
        y = ty + 20 + i * 18
        b += line(tx + 16, y, tx + tw - 16, y, G, HAIR)
    b += line(tx + tw / 3, ty + 12, tx + tw / 3, ty + th - 12, G, HAIR)
    b += label(rx, ry + 70, "1,000 rows", G)
    return b
