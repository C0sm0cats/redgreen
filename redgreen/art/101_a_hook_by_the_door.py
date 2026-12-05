"""Keys get lost because they have no home: one fixed place ends the search."""
from redgreen.draw import *

TITLE = "A hook by the door"
CAPTION = "Every lost key was put down somewhere new."
THEME = "life"
ALT = ("Floor plan of a flat. From the front door, four dashed red paths wander to crosses at the sofa, the desk, "
       "the bed and the kitchen. Beside the door, a solid green hook holds the keys, with a green tick.")

DOOR = (218, 800)


def smooth(pts):
    """Path data for a Catmull-Rom curve through pts."""
    d = f"M{pts[0][0]} {pts[0][1]}"
    p = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(p) - 2):
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p[i - 1], p[i], p[i + 1], p[i + 2]
        d += (f" C{n(x1 + (x2 - x0) / 6)} {n(y1 + (y2 - y0) / 6)} "
              f"{n(x2 - (x3 - x1) / 6)} {n(y2 - (y3 - y1) / 6)} {x2} {y2}")
    return d


def search(via, end, name, lx, ly):
    b = path(smooth([DOOR] + via + [end]), R, MID, dash=True)
    b += cross(*end, 44, R, MID + 2)
    return b + label(lx, ly, name, R)


def draw():
    # walls, with gaps for the front door and inner doorways
    b = poly([(150, 830), (100, 830), (100, 230), (980, 230), (980, 830), (250, 830)], W, BOLD)
    b += line(560, 230, 560, 450, W, MID) + line(560, 560, 560, 830, W, MID)
    b += line(100, 540, 330, 540, W, MID) + line(680, 540, 980, 540, W, MID)
    # furniture
    b += rect(140, 270, 260, 50, DIM, HAIR, r=10)              # sofa
    b += rect(780, 270, 160, 230, DIM, HAIR, r=8)              # bed
    b += rect(600, 270, 120, 50, DIM, HAIR)                    # desk
    b += rect(610, 760, 330, 50, DIM, HAIR)                    # kitchen counter
    # the hook and the keys, right by the door
    b += line(100, 620, 170, 620, G, BOLD) + path("M170 620 L170 668 Q170 694 144 694", G, BOLD)
    b += circle(170, 730, 30, G, BOLD) + line(170, 760, 170, 815, G, BOLD) + line(170, 795, 146, 795, G, BOLD)
    b += check(250, 610, 56, G)
    b += label(122, 575, "hook", G, anchor="start")
    # four searches, four different places
    b += search([(250, 680), (380, 610), (440, 500)], (260, 415), "sofa", 260, 362)
    b += search([(300, 710), (450, 600), (560, 500)], (660, 415), "desk", 660, 362)
    b += search([(330, 750), (470, 610), (620, 490), (760, 430)], (860, 390), "bed", 860, 330)
    b += search([(345, 795), (480, 680), (600, 520), (690, 620)], (820, 680), "kitchen", 820, 630)
    return b
