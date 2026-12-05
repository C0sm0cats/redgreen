"""Spaced repetition: the same number of reviews, spread out, outlasts reviews crammed together."""
from redgreen.draw import *

TITLE = "Forget, then review"
CAPTION = "Same five reviews. Only the gaps are different."
THEME = "learning"
ALT = ("Two timelines. Top: five red dots crowded into the first evening, then a long dashed red line ending in a "
       "cross. Bottom: five green dots at gaps of 1, 2, 4 and 8 days on a solid green line ending in a tick.")

DAY, X = 50, 130      # px per day, day 0
TOP, BOT = 370, 660   # the two timelines
END = 955             # day 16: the test


def draw():
    # The trap: five reviews in one evening, then nothing.
    b = ""
    for i in range(5):
        b += dot(X + i * 36, TOP, 15, R)
    b += line(310, TOP, 895, TOP, R, BOLD, dash=True)
    b += cross(END, TOP, 64, R, BOLD)
    b += label(110, TOP + 90, "5 reviews · 1 evening", R, anchor="start")
    # What works: the same five, each gap twice the last.
    days = (0, 1, 3, 7, 15)
    b += line(X, BOT, X + 15 * DAY, BOT, G, BOLD)
    for d in days:
        b += dot(X + d * DAY, BOT, 15, G)
    for a, c in zip(days[1:], days[2:]):
        b += label(X + (a + c) / 2 * DAY, BOT - 45, f"{c - a} d", MUTE)
    b += check(END, BOT, 70, G, BOLD)
    b += label(110, BOT + 90, "5 reviews · 16 days", G, anchor="start")
    # The same test for both.
    b += line(END, TOP + 60, END, BOT - 60, MUTE, HAIR)
    b += label(END - 24, (TOP + BOT) / 2 + 11, "day 16", MUTE, anchor="end")
    return b
