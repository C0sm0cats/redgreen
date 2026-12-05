"""The saw removes a strip of wood; which side of the line it comes from decides the size of the piece."""
from redgreen.draw import *

TITLE = "Cut on the waste side"
CAPTION = "The blade is three millimetres wide. It goes somewhere."
THEME = "craft"
ALT = ("Two boards cut at a pencil line. Top: the saw gap is centred on the line, and the piece measures "
       "a dashed red 498.5 mm, with a red cross. Bottom: the gap sits wholly on the waste side; the piece matches its solid green dimension.")

L, LINE, KERF, END = 110, 680, 60, 990


def board(y, kerf_x, h=90):
    b = rect(L, y, kerf_x - L, h, W, MID)
    b += rect(kerf_x, y, KERF, h, DIM, HAIR, fill=DIM)
    b += rect(kerf_x + KERF, y, END - kerf_x - KERF, h, W, MID)
    b += line(LINE, y - 30, LINE, y + h + 30, MUTE, HAIR)
    return b


def draw():
    y1, y2 = 330, 640
    b = board(y1, LINE - KERF / 2)
    b += dim(L, y1 - 60, LINE - KERF / 2, y1 - 60, R, MID, dash=True)
    b += label((L + LINE - KERF / 2) / 2, y1 - 82, "498.5 mm", R)
    b += cross(LINE - 60, y1 + 160, 50, R, BOLD)
    b += label(850, y1 - 82, "waste", MUTE)
    b += board(y2, LINE)
    b += dim(L, y2 - 60, LINE, y2 - 60, G, MID)
    b += label((L + LINE) / 2, y2 - 82, "500 mm", G)
    b += check(LINE - 60, y2 + 160, 60, G)
    b += label(LINE + 70, y2 + 150, "3 mm kerf", MUTE, anchor="start")
    b += label(850, y2 - 82, "waste", MUTE)
    return b
