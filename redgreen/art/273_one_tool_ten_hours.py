"""Ten hours spread over ten tools leaves you a beginner ten times over."""
from redgreen.draw import *

TITLE = "One tool, ten hours"
CAPTION = "Ten tools at one hour each never get past the menus."
THEME = "learning"
ALT = ("Hours of practice as bars on a baseline. Left: ten short dashed red bars, one hour each, labelled menus; "
       "grey guides higher up mark shortcuts and own projects. Right: one tall solid green bar, ten hours high.")


def draw():
    base, per_h = 780, 52
    top1 = base - per_h
    b = line(100, base, 980, base, W, MID)
    # What each hour of one tool reaches: past the menus only after the first.
    for hrs, name in ((4, "shortcuts"), (8, "own projects")):
        y = base - hrs * per_h
        b += line(100, y, 790, y, DIM, HAIR)
        b += label(110, y - 24, name, MUTE, anchor="start")
    b += label(110, top1 - 30, "menus", MUTE, anchor="start")
    # The trap: ten tools, one hour each.
    for i in range(10):
        x = 110 + i * 60
        b += poly([(x, base), (x, top1), (x + 44, top1), (x + 44, base)], R, MID, dash=True)
    b += label(400, 838, "10 tools × 1 h", R)
    # What works: one tool, all ten hours.
    b += rect(820, base - 10 * per_h, 80, 10 * per_h, G, BOLD, fill=G)
    b += label(860, 838, "1 tool × 10 h", G)
    b += check(950, 300, 56, G)
    return b
