"""A raise is not a one-off: it is paid again every month for as long as you stay."""
from redgreen.draw import *

TITLE = "One ask, paid every month"
CAPTION = "Ten awkward minutes, then it is in every payslip."
THEME = "money"
ALT = ("A salary chart over twelve payslips. A dashed red line stays flat, labelled did not ask. A solid green line "
       "steps up once at the ask and runs parallel above it; twelve green blocks fill the gap, one per month.")

LEFT, RIGHT, BASE = 150, 970, 780
STEP_X = 230
FLAT, HIGH = 640, 440


def draw():
    b = poly([(LEFT - 20, 250), (LEFT - 20, BASE), (RIGHT + 20, BASE)], MUTE, HAIR)
    b += label(LEFT, 272, "salary", MUTE, anchor="start", bg=False)
    # the extra pay, year after year
    span = (RIGHT - STEP_X) / 12
    for i in range(12):
        x = STEP_X + (i + 0.5) * span
        b += rect(x - 7, HIGH + 34, 14, FLAT - HIGH - 68, G, MID, fill=G, r=3)
    b += line(LEFT, FLAT, STEP_X, FLAT, W, BOLD)
    b += line(STEP_X, FLAT, RIGHT, FLAT, R, BOLD, dash=True)
    b += poly([(STEP_X, FLAT), (STEP_X, HIGH), (RIGHT, HIGH)], G, BOLD)
    b += dot(STEP_X, FLAT, 17, W)
    b += label(STEP_X, FLAT + 58, "ask", MUTE)
    b += label(RIGHT, HIGH - 36, "asked once", G, anchor="end")
    b += label(RIGHT, FLAT + 58, "did not ask", R, anchor="end")
    b += label(RIGHT + 20, BASE + 50, "12 payslips", MUTE, anchor="end", bg=False)
    return b
