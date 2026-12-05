"""Paint goes on in thin layers; a thick one sags before it dries."""
from redgreen.draw import *

TITLE = "Thin coats"
CAPTION = "Three thin coats dry in a day. One thick one sags."
THEME = "craft"
ALT = ("Two white wall panels, front view. Left: a dashed red paint edge sags across the panel and drips in "
       "three runs ending in red drops, labelled 1 thick coat. Right: three straight solid green paint edges, "
       "stacked close and numbered 1 to 3, labelled 3 thin coats.")

TOP, H = 250, 480


def draw():
    b = rect(110, TOP, 380, H, W, MID) + rect(590, TOP, 380, H, W, MID)
    # Left: one thick coat sags into runs.
    y = 430
    b += path(f"M140 {y} C220 {y + 18} 260 {y - 10} 300 {y + 6} S400 {y + 16} 460 {y}", R, BOLD, dash=True)
    for x, end in ((190, 560), (300, 650), (400, 600)):
        b += path(f"M{x - 16} {y + 10} Q{x - 6} {end - 40} {x} {end - 18} Q{x + 6} {end - 40} {x + 16} {y + 10}",
                  R, MID, dash=True)
        b += dot(x, end, 14, R)
    b += label(300, 790, "1 thick coat", R)
    # Right: three thin coats, each flat.
    for k, yy in enumerate((380, 430, 480), 1):
        b += line(620, yy, 900, yy, G, BOLD)
        b += label(940, yy + 11, str(k), MUTE, bg=False)
    b += label(780, 790, "3 thin coats", G)
    return b
