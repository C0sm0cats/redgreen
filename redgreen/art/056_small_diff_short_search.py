"""When a change breaks something, the size of the change is the size of the search."""
from redgreen.draw import *

TITLE = "Small diff, short search"
CAPTION = "When ten lines break, you know where to look."
THEME = "engineering"
ALT = ("Top: one wide dashed red block of grey code lines, a small red cross hidden among them, 120 lines "
       "to search. Bottom: twelve small solid green blocks in a row; one is dashed red with a cross, 10 lines to search.")

L, RT = 92, 988


def code(x, y, w, rows, seed):
    """Grey lines of code inside a block, ragged like the real thing."""
    b = ""
    for i in range(rows):
        k = (i * 7 + seed) % 5
        b += line(x, y + 30 * i, x + w * (0.35 + 0.13 * k), y + 30 * i, MUTE, HAIR)
    return b


def draw():
    # One big change: the bug could be anywhere in it.
    top, h = 280, 210
    b = label(L, 246, "1 big change", R, anchor="start")
    b += rect(L, top, RT - L, h, R, MID, dash=True)
    half = (RT - L - 120) / 2
    b += code(L + 40, top + 37, half, 6, 1) + code(L + 80 + half, top + 37, half, 6, 3)
    b += cross(L + 80 + half + 0.55 * half + 30, top + 37 + 30 * 3, 36, R, BOLD)
    b += dim(L, top + h + 34, RT, top + h + 34)
    b += label(CX, top + h + 46, "search 120 lines", MUTE)
    # Twelve small changes: the bug is in the one that went red.
    y, bw, gap = 648, 62, 12.18
    b += label(L, 612, "12 small changes", G, anchor="start")
    bad = 7
    for i in range(12):
        x = L + i * (bw + gap)
        if i == bad:
            b += rect(x, y, bw, 100, R, MID, dash=True) + cross(x + bw / 2, y + 50, 30, R, MID)
        else:
            b += rect(x, y, bw, 100, G, MID, fill=G)
    bx = L + bad * (bw + gap)
    b += dim(bx, y + 134, bx + bw, y + 134)
    b += label(bx + bw / 2, y + 176, "search 10 lines", MUTE)
    return b
