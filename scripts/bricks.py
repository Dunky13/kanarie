#!/usr/bin/env python3
"""Writes site/bricks-light.svg and site/bricks-dark.svg: the wall behind the homepage.

Wildverband: long and short bricks in random order. Odd rows are a quarter brick over, so no
joint sits above another. The seed is fixed, so a second run writes the same wall.
Run: python3 scripts/bricks.py
"""
import random
from pathlib import Path

HALF, ROW = 30, 32          # a short brick and a row, joint included
COLS, ROWS = 64, 46         # the tile, in short bricks and rows: 1920 x 1472
# Mortar, then how many bricks in a hundred get which colour. Odd colours stay close to the rest:
# a brick that stands out is what the eye finds again in the next tile.
THEMES = {
    "light": ("0.885 0.014 70", [(30, "0.945 0.013 82"), (26, "0.935 0.016 76"), (16, "0.955 0.011 88"),
                                 (14, "0.926 0.018 70"), (8, "0.916 0.02 64"), (6, "0.922 0.008 120")]),
    "dark": ("0.25 0.02 255", [(30, "0.31 0.025 255"), (26, "0.3 0.028 250"), (16, "0.322 0.022 258"),
                               (14, "0.289 0.026 262"), (8, "0.306 0.012 285"), (6, "0.275 0.02 255")]),
}


def row(rng):
    """Lengths in short bricks that fill one row: never three of one length in a row, also around the edge."""
    while True:
        out = []
        while sum(out) < COLS:
            out.append(3 - out[-1] if out[-2:] in ([1, 1], [2, 2]) else rng.choice((1, 2)))
        around = out + out[:2]
        if sum(out) == COLS and all(len(set(around[i:i + 3])) > 1 for i in range(len(out))):
            return out


def wall(mortar, tones):
    rng = random.Random(22)
    paths = [""] * len(tones)
    width, height = COLS * HALF, ROWS * ROW
    for r in range(ROWS):
        # a random start: otherwise every second row has a joint on the tile's edge, and the line shows
        x = HALF // 2 * (r % 2) + HALF * rng.randrange(COLS)
        for length in row(rng):
            tone = rng.choices(range(len(tones)), [share for share, _ in tones])[0]
            x %= width
            # the brick is drawn 3px in, and a 6px stroke with round joins gives it round corners
            starts = [x] + ([x - width] if x + length * HALF > width else [])
            for start in starts:
                paths[tone] += f"M{start + 4} {r * ROW + 4}h{length * HALF - 8}v{ROW - 8}h{8 - length * HALF}z"
            x += length * HALF
    body = "".join(f'<path fill="oklch({c})" stroke="oklch({c})" d="{d}"/>' for (_, c), d in zip(tones, paths))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">'
            f'<rect width="{width}" height="{height}" fill="oklch({mortar})"/>'
            f'<g stroke-width="6" stroke-linejoin="round">{body}</g></svg>\n')


for name, theme in THEMES.items():
    (Path(__file__).parent.parent / f"site/bricks-{name}.svg").write_text(wall(*theme))
