"""Knowledge moves by working side by side, not by documents dropped in the gap between two people."""
from redgreen.draw import *

TITLE = "Overlap the handover"
CAPTION = "A week side by side beats a forty-page handover."
THEME = "teams"
ALT = ("Two timelines. Top: a white bar for the person leaving ends, a gap holds a dashed red document labelled "
       "40 pages, then the newcomer's bar starts. Bottom: the two bars overlap, and the shared span is solid green, "
       "labelled 1 week together.")

H = 80


def draw():
    # Red: a document in the gap.
    yt = 380
    b = rect(110, yt, 340, H, W, MID, fill=W) + rect(630, yt, 340, H, W, MID, fill=W)
    dx, dy = 495, yt - 20
    b += rect(dx, dy, 90, 120, R, MID, dash=True)
    for k in range(3):
        b += line(dx + 20, dy + 32 + k * 28, dx + 70, dy + 32 + k * 28, R, HAIR, dash=True)
    b += label(540, dy - 30, "40 pages", R)
    b += label(110, yt - 30, "leaving", MUTE, anchor="start")
    b += label(970, yt - 30, "arriving", MUTE, anchor="end")
    # Green: a week of overlap.
    y1, y2 = 590, 690
    b += rect(110, y1, 490, H, W, MID, fill=W) + rect(440, y2, 530, H, W, MID, fill=W)
    b += rect(440, y1, 160, H, G, MID, fill=G) + rect(440, y2, 160, H, G, MID, fill=G)
    b += label(520, y2 + H + 50, "1 week together", G)
    return b
