"""A problem that loops in one medium often comes loose in another."""
from redgreen.draw import *

TITLE = "Switch the medium"
CAPTION = "The paragraph that would not come was a diagram."
THEME = "creativity"
ALT = ("Two sheets of paper, a grey arrow between them labelled same problem. Left: eight dashed red lines of text, "
       "the last one stopping short, labelled words: draft 6. Right: three solid green boxes joined by green "
       "arrows, labelled sketch: 2 min.")


def draw():
    # The trap: the sixth draft of the same paragraph.
    b = rect(100, 250, 300, 510, W, MID)
    for i in range(8):
        end = 200 if i == 7 else (360 if i % 2 == 0 else 310)
        b += line(140, 310 + i * 52, end, 310 + i * 52, R, MID, dash=True)
    b += label(250, 818, "words: draft 6", R)
    b += arrow(440, 505, 640, 505, MUTE, MID)
    b += label(540, 470, "same problem", MUTE)
    # What works: the same thing as three boxes and three arrows.
    b += rect(680, 250, 300, 510, W, MID)
    for x, y in ((710, 300), (860, 300), (785, 600)):
        b += rect(x, y, 90, 80, G, BOLD)
    b += arrow(806, 340, 854, 340, G, MID)
    b += arrow(755, 386, 815, 594, G, MID)
    b += arrow(905, 386, 845, 594, G, MID)
    b += label(830, 818, "sketch: 2 min", G)
    return b
