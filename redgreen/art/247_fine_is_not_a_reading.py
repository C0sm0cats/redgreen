"""High blood pressure has no symptom: two people who feel the same can read very differently."""
from redgreen.draw import *

TITLE = "Fine is not a reading"
CAPTION = "High blood pressure feels exactly like normal."
THEME = "health"
ALT = ("Two identical white figures stand on one ground line, each labelled feels fine. Above each, a half-dial gauge. "
       "The left needle points into a solid green low zone, 120 / 80. The right needle points into a dashed red high "
       "zone, 160 / 100.")

GROUND = 780
DIAL_Y = 445
DIAL_R = 165


def gauge(cx, needle, zone, color, dash):
    b = arc(cx, DIAL_Y, DIAL_R, -90, 90, MUTE, HAIR)
    b += arc(cx, DIAL_Y, DIAL_R, *zone, color, BOLD, dash)
    a = math.radians(needle)
    b += line(cx, DIAL_Y, cx + 135 * math.sin(a), DIAL_Y - 135 * math.cos(a), W, BOLD)
    b += dot(cx, DIAL_Y, 16, W)
    return b


def draw():
    b = line(100, GROUND, 980, GROUND, W, MID)
    for x in (290, 790):
        b += fig(x, GROUND, "stand", 230)
        b += label(x, GROUND + 48, "feels fine", MUTE)
    b += gauge(290, -60, (-90, -30), G, False)
    b += label(290, DIAL_Y + 60, "120 / 80", G)
    b += gauge(790, 60, (30, 90), R, True)
    b += label(790, DIAL_Y + 60, "160 / 100", R)
    return b
