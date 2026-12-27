#!/usr/bin/env python3
"""Status icons for the third lot (Domain LegendContent: what she becomes, the second gear, asleep, the libero, an enemy that obeys), drawn by code at 14x14 like the small icons of the UI kit and added
to Assets/Resources/Game/Ui/icons.png + icons.json. Run it after breaker_status_icons.py.
Usage:
  python Tools/VfxLab/legend_status_icons.py                 # add (or redraw) the icons
  python Tools/VfxLab/legend_status_icons.py --check         # exit 1 if the atlas does not hold the current icons
  python Tools/VfxLab/legend_status_icons.py --preview DIR   # also a x12 sheet of the icons
Needs Python 3.10+, numpy and Pillow.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import unique_status_icons as strip  # noqa: E402
import legend_kit as kit  # noqa: E402

A = {
    'form': 'A purple 16,16 6 20,150 1; A purple 16,16 6 200,330 1; p purple 21,11 24,16 19,16; p purple 11,21 8,16 13,16; S gold 16,16 4.2; e yellow 15.4,15.4 1',
    'second_gear': 'O steel 16,16 4 1.4; L steel 16,9.6 16,11 .9; L steel 16,21 16,22.4 .9; L steel 9.6,16 11,16 .9; L steel 21,16 22.4,16 .9; l steel 11.6,11.6 12.4,12.4 .8; l steel 20.4,11.6 19.6,12.4 .8; l steel 11.6,20.4 12.4,19.6 .8; l steel 20.4,20.4 19.6,19.6 .8; e fire 16,16 2.4; e yellow 16,16.6 1.1',
    'asleep': 'A yellow 13.6,17.4 4 80,340 1.5; r white 18,9 22,9; r white 18,14 22,14; r white 21,10 21,10; r white 20,11 20,11; r white 20,12 20,12; r white 19,13 19,13',
    'libero': 'P blue 10,10 22,10 22,16 16,22.4 10,16; l white 16,19 16,13 .7; l white 13.4,15.4 16,12.6 18.6,15.4 .7',
    'obeying': 'P gold 9.6,16 9,10 12.6,13 16,9 19.4,13 23,10 22.4,16; r red 10,16 21,17; l white 12,18 12,22 .4; l white 16,18 16,22 .4; l white 20,18 20,22 .4; e red 16,12.6 .9',
}
ICONS = {name: (lambda c, text=text: kit.draw(c, text, 7, 7)) for name, text in A.items()}

if __name__ == '__main__':
    strip.ICONS = ICONS                                               # the same strip, writer and --check, with these icons
    strip.PREVIEW, strip.SCRIPT = 'legend_status.png', 'legend_status_icons.py'
    sys.exit(strip.main(__doc__))
