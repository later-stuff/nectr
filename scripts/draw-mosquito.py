#!/usr/bin/env python3
"""Draws the nectr mosquito from shapes and prints it as the braille text in src/mosquito.blood.

A braille character holds 2 by 4 dots, so the picture is W by H dots. Run it with --show to look.
"""
import math
import sys

COLS, ROWS = 32, 9
W, H = COLS * 2, ROWS * 4


def line(dots, *points):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for i in range(n + 1):
            dots.add((round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)))


def inside(x, y, cx, cy, rx, ry, turn=0.0, taper=0.0):
    """Whether a dot is in an ellipse turned by `turn` degrees and pointed towards its far end."""
    a = math.radians(turn)
    u = ((x - cx) * math.cos(a) + (y - cy) * math.sin(a)) / rx
    v = (-(x - cx) * math.sin(a) + (y - cy) * math.cos(a)) / (ry * (1 - taper * u))
    return u * u + v * v <= 1


def blob(dots, *shape, **more):
    dots |= {(x, y) for x in range(W) for y in range(H) if inside(x, y, *shape, **more)}


def outline(dots, *shape, **more):
    full = set()
    blob(full, *shape, **more)
    dots |= {(x, y) for x, y in full if not {(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)} <= full}


def picture(wings_up):
    body, belly = set(), set()
    # Head, with an eye, two feelers and the long straw.
    blob(body, 15, 17, 4, 4)
    eye = {(x, y) for x in (14, 15) for y in (15, 16, 17)}
    line(body, (12, 19), (2, 33))
    line(body, (13, 13), (9, 9), (4, 8))
    line(body, (15, 13), (12, 7), (8, 4))
    # The humped back.
    blob(body, 24, 14, 7, 6)
    body -= eye
    # Long legs with high knees.
    line(body, (21, 19), (14, 24), (11, 35))
    line(body, (25, 20), (24, 27), (20, 35))
    line(body, (28, 19), (36, 29), (38, 35))
    line(body, (30, 17), (46, 32), (52, 34))
    if wings_up:
        outline(body, 38, 5, 14, 3.6, turn=-14)
        outline(body, 29, 4, 9, 2.8, turn=-62)
    else:
        outline(body, 43, 9, 14, 3.2, turn=4)
        outline(body, 40, 4, 12, 2.6, turn=-8)
    # The belly hangs down a little and has stripes.
    blob(belly, 44, 19, 15, 5, turn=14, taper=0.35)
    belly -= body
    return body, belly


def cell(dots, col, row):
    bits = [(0, 0, 1), (0, 1, 2), (0, 2, 4), (1, 0, 8), (1, 1, 16), (1, 2, 32), (0, 3, 64), (1, 3, 128)]
    return sum(b for dx, dy, b in bits if (col * 2 + dx, row * 4 + dy) in dots)


def rows(wings_up):
    """Each line as the text before the belly, the belly, and the text after it."""
    body, belly = picture(wings_up)
    out = []
    for r in range(ROWS):
        text = [chr(0x2800 + cell(body | belly, c, r)) if cell(body | belly, c, r) else " " for c in range(COLS)]
        # A character has one colour: the belly's where it has more dots than the rest.
        mine = [c for c in range(COLS) if bin(cell(belly, c, r)).count("1") > bin(cell(body, c, r)).count("1")]
        a, b = (mine[0], mine[-1] + 1) if mine else (COLS, COLS)
        out.append(("".join(text[:a]), "".join(text[a:b]), "".join(text[b:]).rstrip()))
    return out


if __name__ == "__main__":
    for up in (True, False):
        if "--show" in sys.argv:
            print("\n".join(a + b + c for a, b, c in rows(up)), end="\n\n")
        else:
            print("wings up" if up else "wings down")
            for a, b, c in rows(up):
                print(f'        ("{a.rstrip() if not b and not c else a}", "{b}", "{c}"),')
