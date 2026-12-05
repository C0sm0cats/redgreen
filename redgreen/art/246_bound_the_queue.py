"""An unbounded queue hides overload until memory runs out; a bound turns it into visible rejections."""
from redgreen.draw import *

TITLE = "Bound the queue"
CAPTION = "A queue with no limit is an outage scheduled for later."
THEME = "engineering"
ALT = ("A queue-length-over-time chart. A white line rises, then splits: a dashed red line climbs to the top and ends "
       "in a cross; a solid green line flattens at a limit while small white arrows bounce extra work away.")


def draw():
    b = poly([(130, 230), (130, 790), (990, 790)], MUTE, HAIR)
    b += label(150, 252, "queue", MUTE, anchor="start", bg=False)
    b += label(990, 838, "time", MUTE, anchor="end", bg=False)
    cap = 540
    b += path(f"M130 770 C260 760 360 640 440 {cap}", W, BOLD)
    b += path(f"M440 {cap} C500 460 560 330 650 245", R, BOLD, dash=True)
    b += cross(680, 232, 46, R, BOLD)
    b += label(560, 270, "no limit", R, anchor="end")
    b += line(440, cap, 970, cap, G, BOLD)
    b += label(700, cap + 62, "limit 1000", G)
    for x in (0, 120):
        b += arrow(760 + x, cap - 150, 800 + x, cap - 24, W, MID)
        b += arrow(806 + x, cap - 24, 850 + x, cap - 150, MUTE, MID)
    b += label(865, cap - 190, "rejected", MUTE)
    return b
