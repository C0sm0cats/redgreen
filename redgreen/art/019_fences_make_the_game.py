"""Constraints give a creative problem edges to push against; an open field gives nothing."""
from redgreen.draw import *

TITLE = "Fences make the game"
CAPTION = "A blank page is harder than three rules and a deadline."
THEME = "creativity"
ALT = ("Left: no walls; a dashed red path arcs once and drops, and the white ball lies "
       "dead on the ground. Right: the ball inside a white walled court, a solid green path bouncing wall to wall five times.")


def draw():
    # The trap: no walls, so the first shot is also the last.
    b = line(110, 690, 520, 690, MUTE, HAIR)
    b += path("M170 430 C300 400 380 470 425 550 C440 590 450 625 458 648", R, BOLD, dash=True)
    b += dot(470, 672, 16, W)
    b += label(315, 790, "no walls · 0 bounces", R)
    # What works: four walls, and every shot comes back.
    cx, cy, cw, ch = 600, 260, 380, 440
    b += rect(cx, cy, cw, ch, W, MID)
    pts = [(650, 680), (cx + cw - 9, 590), (cx + 9, 500), (cx + cw - 9, 410), (cx + 9, 320), (720, cy + 9), (830, 340)]
    b += poly(pts, G, BOLD)
    b += dot(*pts[-1], 16, W)
    b += label(cx + cw / 2, 790, "4 walls · 5 bounces", G)
    return b
