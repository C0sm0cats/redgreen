"""Breathing out for longer than you breathe in slows the heart; short even breaths keep it racing."""
from redgreen.draw import *

TITLE = "Longer out than in"
CAPTION = "A slow exhale is the brake pedal you were born with."
THEME = "health"
ALT = ("Two breathing traces over the same 24 seconds. Top: a dashed red zigzag of six short, even breaths. "
       "Bottom: a solid green wave of two breaths, each a short rise labelled in 4 and a long fall labelled out 8.")

XA, XB = 214, 980
U = (XB - XA) / 24  # px per second


def draw():
    # The trap: 2 in, 2 out, six times.
    hi, lo = 300, 420
    pts = [(XA, lo)]
    for i in range(6):
        x = XA + i * 4 * U
        pts += [(x + 2 * U, hi), (x + 4 * U, lo)]
    b = poly(pts, R, BOLD, dash=True)
    b += label(XA, 255, "in 2 · out 2", R, anchor="start")
    # What works: 4 in, 8 out, twice.
    hi, lo = 520, 740
    d = f"M{n(XA)} {lo}"
    for i in range(2):
        x = XA + i * 12 * U
        top, end = x + 4 * U, x + 12 * U
        d += f" C{n(x + 2 * U)} {lo} {n(x + 2 * U)} {hi} {n(top)} {hi}"
        d += f" C{n(top + 4 * U)} {hi} {n(end - 4 * U)} {lo} {n(end)} {lo}"
    b += path(d, G, BOLD)
    b += label(XA + 2 * U - 44, 640, "in 4", G, anchor="end")
    b += label(XA + 8.5 * U, 580, "out 8", G, anchor="start")
    b += dim(XA, 800, XB, 800)
    b += label((XA + XB) / 2, 814, "24 seconds", MUTE)
    return b
