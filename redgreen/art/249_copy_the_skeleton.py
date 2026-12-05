"""Borrowing a structure makes new work; borrowing the visible details makes an obvious copy."""
from redgreen.draw import *

TITLE = "Copy the skeleton"
CAPTION = "A borrowed frame goes unseen. Borrowed trim shows."
THEME = "creativity"
ALT = ("Three houses. A white original with round window, zigzag trim and door. In the middle, only a grey ghost "
       "outline with the same window, trim and door copied in dashed red. Right: the same outline in solid green with "
       "new white square windows and an arched door.")


BASE, WALL, ROOF = 720, 470, 300


def frame_pts(cx, w=250):
    l, r = cx - w / 2, cx + w / 2
    return [(l, BASE), (l, WALL), (cx, ROOF), (r, WALL), (r, BASE)]


def trim(cx, y, color, dash=False, w=250):
    n_ = 8
    step = (w - 40) / n_
    pts = [(cx - w / 2 + 20 + i * step, y + (18 if i % 2 else 0)) for i in range(n_ + 1)]
    return poly(pts, color, MID, dash)


def draw():
    b = ""
    # Original.
    cx = 210
    b += poly(frame_pts(cx), W, BOLD, close=True)
    b += circle(cx, 420, 32, W, MID)
    b += trim(cx, 520, W)
    b += rect(cx - 30, 600, 60, BASE - 600, W, MID)
    b += label(cx, 790, "original", MUTE)
    # Red: the trim copied onto nothing of its own.
    cx = 530
    b += poly(frame_pts(cx), DIM, HAIR, close=True)
    b += circle(cx, 420, 32, R, MID, dash=True)
    b += trim(cx, 520, R, dash=True)
    b += rect(cx - 30, 600, 60, BASE - 600, R, MID, dash=True)
    b += label(cx, 790, "trim copied", R)
    # Green: the frame copied, with new fittings.
    cx = 850
    b += poly(frame_pts(cx), G, BOLD, close=True)
    b += rect(cx - 85, 500, 50, 50, W, MID) + rect(cx + 35, 500, 50, 50, W, MID)
    b += path(f"M{cx - 32} {BASE} L{cx - 32} 625 A32 32 0 0 1 {cx + 32} 625 L{cx + 32} {BASE}", W, MID)
    b += label(cx, 790, "frame copied", G)
    return b
