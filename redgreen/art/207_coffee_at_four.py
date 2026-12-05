"""Caffeine has a half-life of about five hours, so an afternoon cup is still there at bedtime."""
from redgreen.draw import *
import math

TITLE = "Coffee at four"
CAPTION = "At eleven, over a third of the 16:00 coffee is still in you."
THEME = "health"
ALT = ("A chart of caffeine over the day with a grey bedtime line at 23:00. A solid green curve from an 08:00 "
       "coffee is down to 12% at bedtime; a dashed red curve from a 16:00 coffee still holds 38% there.")

T0, T1, XL, XR, BASE, TOP = 6, 24, 130, 980, 780, 300


def tx(t):
    return XL + (t - T0) * (XR - XL) / (T1 - T0)


def curve(start):
    pts = []
    t = start
    while t <= 23.5 + 1e-6:
        dt = t - start
        rise = 1 - math.exp(-dt / 0.25)
        level = rise * 0.5 ** (dt / 5)
        pts.append((tx(t), BASE - level * (BASE - TOP)))
        t += 0.1
    return pts


def draw():
    b = poly([(XL, 250), (XL, BASE), (XR, BASE)], MUTE, HAIR)
    b += label(XL + 20, 262, "caffeine", MUTE, anchor="start", bg=False)
    bed = tx(23)
    b += line(bed, 250, bed, BASE, MUTE, HAIR)
    b += label(bed + 10, 238, "bed 23:00", MUTE, anchor="end")
    b += poly(curve(8), G, BOLD)
    b += poly(curve(16), R, BOLD, dash=True)
    lv = lambda start: BASE - 0.5 ** ((23 - start) / 5) * (BASE - TOP)
    b += dot(bed, lv(16), 16, R) + label(bed - 25, lv(16) + 45, "38%", R, anchor="end")
    b += dot(bed, lv(8), 16, G) + label(bed - 30, lv(8) + 45, "12%", G, anchor="end")
    b += label(tx(8), BASE + 50, "08:00", G)
    b += label(tx(16), BASE + 50, "16:00", R)
    return b
