"""When alerts are mostly noise, people stop looking, and the real one goes unanswered."""
import math

from redgreen.draw import *

TITLE = "The forty-first alert"
CAPTION = "Forty false alarms a day hide the real one."
THEME = "engineering"
ALT = ("Left: a person turned away inside a cloud of forty small red alert dots; one larger white ringed alert, the "
       "real one, sits among them unanswered, with a cross. Right: a person turned toward a single alert, linked to it by a "
       "solid green line, and a tick.")


def draw():
    b = line(CX + 40, 250, CX + 40, 800, DIM, HAIR)
    # The trap: forty pings, one of them real, nobody looking.
    cx, cy = 300, 470
    pts = []
    k = 0
    for ring, count in ((150, 14), (205, 19), (100, 8)):
        for i in range(count):
            a = math.radians(i * 360 / count + ring)
            pts.append((cx + ring * math.sin(a), cy - ring * 0.78 * math.cos(a)))
    top = min(range(len(pts)), key=lambda i: pts[i][1])
    real = pts[top]
    mark = (real[0] - 64, real[1])
    for i, (x, y) in enumerate(pts):
        clear_of_person = y > 520 and abs(x - cx) < 70
        clear_of_cross = math.hypot(x - mark[0], y - mark[1]) < 44
        if i != top and not clear_of_person and not clear_of_cross:
            b += dot(x, y, 9, R)
    b += cross(*mark, 44)
    b += circle(real[0], real[1], 22, W, MID) + dot(real[0], real[1], 9, W)
    b += fig(cx, 760, "stand", 200, flip=True)
    b += label(cx, 820, "40 false a day", R)
    b += label(real[0] + 40, real[1] - 30, "real", MUTE, anchor="start")
    # What works: two a week, and each one gets an answer.
    ax, ay = 900, 400
    b += circle(ax, ay, 22, W, MID) + dot(ax, ay, 9, W)
    fx = 720
    b += fig(fx, 760, "point", 200)
    hand = joints(fx, 760, "point", 200)["hand_front"]
    b += line(hand[0] + 20, hand[1] - 8, ax - 30, ay + 16, G, BOLD)
    b += check(940, 320, 56, G)
    b += label(800, 820, "2 a week, both real", G)
    return b
