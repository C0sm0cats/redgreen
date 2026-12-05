"""Pages wait for their slowest call, so the rare slow call is what users actually feel."""
from redgreen.draw import *

TITLE = "The slow one percent"
CAPTION = "Fifty calls a page: four pages in ten hit the slow 1%."
THEME = "engineering"
ALT = ("Fifty thin white bars, one per call, all starting at the same line. Forty-nine are short; one stretches "
       "across the stage. A dashed red line marks the median at 80 ms; a solid green line marks the end of the long bar.")

LEFT, TOP, PITCH, BH = 130, 300, 10.4, 5


def draw():
    b = line(LEFT, TOP - 20, LEFT, TOP + 50 * PITCH + 10, W, MID)
    slow = 31
    for i in range(50):
        y = TOP + i * PITCH
        length = 930 - LEFT if i == slow else 55 + (i * 37) % 50
        b += rect(LEFT, y, length, BH, W, HAIR, fill=W)
    avg = LEFT + 80
    end = 930
    b += line(avg, TOP - 30, avg, 840, R, MID, dash=True)
    b += line(end, TOP - 30, end, 840, G, BOLD)
    b += label(avg + 20, TOP - 40, "median 80 ms", R, anchor="start")
    b += label(end, 244, "the page waits 2 s", G, anchor="end")
    b += label(end - 30, TOP + slow * PITCH + 52, "1 page = 50 calls", MUTE, anchor="end")
    return b
