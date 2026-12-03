#!/usr/bin/env python3
"""Measure notebook-page title lines in Anton and say what size fits.

Default notebook page: charcoal setup line = 78 px; orange emphasis line = 96 px.
Title starts around x = 88 px and uses a 900 px text box. Only the orange emphasis
line is shrunk (never below 78 px); if the first line is too long, reword it.

Usage:
  python3 fit_titles.py "KHANE KE BAAD|GARAM CHAI?" "AAPKE PET MEIN|ROZ KYA KARTI?"
  python3 fit_titles.py --file titles.txt        (one "line1|line2" per line)
Needs: Pillow.
"""
import os, sys
from PIL import ImageFont

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts", "Anton-Regular.ttf")
MAX_W = 900                  # title box width in the notebook-page starter
L1 = (78, 0.012)
L2 = (96, 0.012)
L2_MIN = 78


def width(text, size, ls):
    f = ImageFont.truetype(FONT, size)
    return f.getlength(text) + ls * size * max(len(text) - 1, 0)


def fit(l1, l2):
    w1 = width(l1, *L1)
    s = L2[0]
    while s > L2_MIN and width(l2, s, L2[1]) > MAX_W:
        s -= 2
    w2 = width(l2, s, L2[1])
    note = []
    if w1 > MAX_W: note.append("LINE 1 TOO LONG: reword (2-4 words)")
    if w2 > MAX_W: note.append(f"LINE 2 TOO LONG even at {L2_MIN}px: reword")
    size = "" if s == L2[0] else f'  -> style="font-size:{s}px" on .l2'
    print(f"{l1!r:28} {w1:5.0f}px | {l2!r:22} {w2:5.0f}px @ {s}px{size}  {' / '.join(note)}")
    return not note


def main(a):
    if not a:
        print(__doc__); return 2
    pairs = open(a[1]).read().splitlines() if a[0] == "--file" else a
    ok = all(fit(*(p.split("|") + [""])[:2]) for p in pairs if p.strip())
    print("ALL FIT" if ok else "SOME TITLES NEED REWORDING")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
