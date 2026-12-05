"""Repeating a manual procedure invites the slip; a script repeats exactly."""
from redgreen.draw import *

TITLE = "The fourth time by hand"
CAPTION = "The fourth manual deploy is the one with the typo."
THEME = "engineering"
ALT = ("Top: four hand-ticked checklists in a row; the fourth is outlined in dashed red with a red cross on "
       "line seven. Bottom: one solid green script box with four green ticks beside it, one per run.")


def checklist(x, y, w, h, bad):
    color = R if bad else W
    b = rect(x, y, w, h, color, MID, bad, r=8)
    for i in range(8):
        ly = y + 34 + i * 36
        if bad and i == 6:
            b += cross(x + 34, ly, 26, R, MID)
        else:
            b += rect(x + 22, ly - 12, 24, 24, MUTE, HAIR, r=2) + check(x + 34, ly, 16, W, HAIR)
        b += line(x + 62, ly, x + w - 26 - (40 if i % 3 == 1 else 0), ly, MUTE, HAIR)
    return b


def draw():
    w, h, top = 196, 312, 250
    b = ""
    for k in range(4):
        b += checklist(95 + k * 230, top, w, h, k == 3)
    b += label(95 + 3 * 230 + w / 2, top + h + 58, "line 7: typo", R)
    b += label(95 + (2 * 230 + w) / 2, top + h + 58, "by hand ×4", MUTE)
    # What works: one script, run four times.
    y = 750
    b += rect(95, y - 50, 300, 100, G, BOLD, r=10)
    b += label(245, y + 11, "deploy.sh", G, bg=False)
    for k in range(4):
        b += check(505 + k * 140, y, 70)
    return b
