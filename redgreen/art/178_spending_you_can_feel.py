"""Payment friction is information: cash shows the balance shrinking, a card does not."""
from redgreen.draw import *

TITLE = "Spending you can feel"
CAPTION = "A tap weighs nothing, so it is easy to tap again."
THEME = "money"
ALT = ("Two rows of five days. Top: the same payment card every day, outlined in dashed red, with a faint grey "
       "outline bar beneath it that grows. Bottom: a stack of green notes, five on day 1 down to one on day 5.")

LEFT, STEP, CW = 115, 180, 130


def draw():
    b = ""
    for d in range(5):
        x = LEFT + d * STEP
        # the trap: the card looks the same on day 5 as on day 1, the total hides behind it
        b += rect(x, 262, CW, 84, R, MID, dash=True, r=10) + rect(x + 18, 284, 30, 22, W, HAIR)
        b += rect(x, 366, CW, 20 + d * 20, DIM, HAIR)
        # what works: notes you watch leave
        for k in range(5 - d):
            b += rect(x, 738 - k * 32, CW, 22, G, HAIR, fill=G)
    b += label(LEFT + CW / 2, 232, "day 1", MUTE)
    b += label(LEFT + 4 * STEP + CW / 2, 232, "day 5", MUTE)
    b += label(LEFT, 530, "card · same every day", R, anchor="start")
    b += label(LEFT + 4 * STEP + CW, 820, "cash · 1 note left", G, anchor="end")
    return b
