#!/usr/bin/env python3
"""The heroes by the fire (CampScene): one sheet per hero from the takes in frames/<id>/sit and frames/<id>/rest (heroes_rest.json).

Writes Assets/Resources/Game/Heroes/<id>_rest.png: 96 px cells, native pixels, row 0 sits down, row 1 breathes in a loop.
Usage: python Tools/PixelLab/pixellab_rest.py [--check]
"""
import io
import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'Assets', 'Resources', 'Game', 'Heroes')
CELL, COLUMNS = 96, 13


def sheet(hero, rows):
    im = Image.new('RGBA', (CELL * COLUMNS, CELL * 2))
    for r, take in enumerate(('sit', 'rest')):
        for i in range(rows[take]['frames']):
            im.paste(Image.open(os.path.join(HERE, 'frames', hero, take, f'{i:02d}.png')).convert('RGBA'), (i * CELL, r * CELL))
    return im


def main():
    bad = []
    for hero, rows in json.load(open(os.path.join(HERE, 'heroes_rest.json'), encoding='utf-8'))['heroes'].items():
        path = os.path.join(OUT, hero + '_rest.png'); new = sheet(hero, rows)
        if '--check' in sys.argv:
            if not os.path.exists(path) or Image.open(path).convert('RGBA').tobytes() != new.tobytes(): bad.append(hero)
            continue
        b = io.BytesIO(); new.save(b, 'PNG', optimize=True); open(path, 'wb').write(b.getvalue())
    print('differ: ' + ', '.join(bad) if bad else 'ok'); sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
