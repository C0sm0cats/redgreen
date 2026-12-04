"""Silence from monitoring only means something if the monitoring is proven to speak."""
from redgreen.draw import *

TITLE = "Quiet proves nothing"
CAPTION = "No alerts can mean no problems, or no alerting."
THEME = "engineering"
ALT = ("Two monitor screens. The top one shows a perfectly flat dashed red line, labelled no alerts. "
       "The bottom one shows a solid green heartbeat trace with regular pulses, labelled still alive.")

L, RT = 90, 990


def screen(top, bottom):
    return rect(L, top, RT - L, bottom - top, W, MID, r=26)


def draw():
    # The trap: a flat line that could be calm or could be dead.
    b = screen(212, 500)
    y = 400
    b += line(140, y, 940, y, R, BOLD, dash=True)
    b += label(140, 290, "no alerts", R, anchor="start")
    b += label(940, 290, "30 days", MUTE, anchor="end")
    # What works: a signal that beats on purpose, so silence would be news.
    b += screen(554, 842)
    y = 760
    pts = [(140, y)]
    for x in range(220, 900, 170):
        pts += [(x, y), (x + 18, y - 22), (x + 34, y + 26), (x + 56, y - 120), (x + 80, y + 40),
                (x + 98, y), ]
    pts.append((940, y))
    b += poly(pts, G, BOLD)
    b += label(140, 632, "still alive", G, anchor="start")
    b += label(940, 632, "every 5 min", MUTE, anchor="end")
    return b
