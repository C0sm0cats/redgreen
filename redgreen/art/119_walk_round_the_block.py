"""Leaving the desk unsticks a problem that staring at it cannot."""
import math

from redgreen.draw import *

TITLE = "Walk round the block"
CAPTION = "Stuck for an hour, unstuck by the third lamppost."
THEME = "creativity"
ALT = ("Left: a person seated at a desk under a dashed red thought loop that circles back on itself. Right: a person "
       "walking past three lampposts, a solid green spark above their head at the third.")


def spark(x, y, r, color=G, w=MID):
    b = ""
    for k in range(8):
        a = math.radians(k * 45)
        b += line(x + 0.4 * r * math.cos(a), y + 0.4 * r * math.sin(a), x + r * math.cos(a), y + r * math.sin(a), color, w)
    return b


def lamppost(x):
    return line(x, 830, x, 470, W, MID) + path(f"M{x} 470 Q{x} 440 {x + 40} 440", W, MID) + dot(x + 44, 452, 11, W)


def draw():
    b = line(100, 830, 980, 830, W, MID)
    # the trap: going round in circles at the desk
    b += fig(200, 830, "sit", 210)
    b += line(150, 769, 150, 830, W, MID) + line(150, 769, 215, 769, W, MID)              # chair
    b += line(250, 690, 420, 690, W, MID) + line(400, 690, 400, 830, W, MID)              # desk
    b += arc(240, 430, 72, 30, 330, R, BOLD, dash=True)
    b += arrow(240 + 72 * math.sin(math.radians(300)), 430 - 72 * math.cos(math.radians(300)),
               240 + 72 * math.sin(math.radians(330)), 430 - 72 * math.cos(math.radians(330)), R, BOLD)
    b += label(250, 285, "stuck · 60 min", R)
    # what works: three lampposts down the road
    for x in (510, 650, 790):
        b += lamppost(x)
    b += fig(900, 830, "walk", 200)
    b += spark(905, 570, 48)
    b += label(830, 285, "unstuck · 12 min", G)
    return b
