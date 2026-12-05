"""Drafting and editing are different jobs; doing both at once does neither."""
from redgreen.draw import *

TITLE = "Finish it, then fix it"
CAPTION = "A polished first sentence is still one sentence."
THEME = "creativity"
ALT = ("Top: a big block of loose, wavy white lines of draft, an arrow, then four neat solid green lines half its "
       "size. Bottom: one short line of words, each crossed out in red, a cursor stuck after the last, an empty grey line beyond.")

DRAFT = (340, 300, 370, 280, 350, 320, 230)
KEEP = (290, 210, 260, 150)


def wavy(x, y, length, amp, seed):
    """A loose handwritten line: a run of shallow humps of varying height."""
    d, step, i = f"M{x} {y}", 28, 0
    while x + step <= x + length and i * step < length:
        a = amp * (0.5 + ((seed * 7 + i * 5) % 6) / 6)
        d += f" q{step / 2} {-a if i % 2 else a} {step} 0"
        i += 1
    return path(d, W, MID)


def draw():
    b = ""
    top = 275
    for i, n_ in enumerate(DRAFT):
        b += wavy(100, top + i * 40, n_ - n_ % 28, 12, i)
    b += arrow(510, 395, 610, 395, W, MID)
    for i, n_ in enumerate(KEEP):
        b += line(670, top + 60 + i * 40, 670 + n_, top + 60 + i * 40, G, BOLD)
    b += label(100, 585, "draft: 1,200 words", MUTE, anchor="start")
    b += label(670, 585, "2 hours, 600 kept", G, anchor="start")
    # Polishing every word on the way: nothing gets past the first line
    y = 715
    x = 100
    for w_ in (90, 60, 120, 70, 100):
        b += line(x, y, x + w_, y, W, BOLD)
        b += cross(x + w_ / 2, y, 40, R, MID)
        x += w_ + 34
    b += line(x + 6, y - 34, x + 6, y + 34, W, MID)
    b += line(x + 50, y, 980, y, DIM, HAIR)                      # the rest of the page, never reached
    b += label(100, 795, "2 hours, 1 sentence", R, anchor="start")
    return b
