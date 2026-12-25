"""Golden and diamond versions of every relic icon: the same drawing in a ramp of gold (or of diamond), with a little of its own colour.

    python Tools/GildRelics.py          (run it again whenever Relics/relics.png changes)
"""
from pathlib import Path
import numpy as np
from PIL import Image

FOLDER = Path(__file__).resolve().parents[1] / "Assets/Resources/Game/Relics"
RAMPS = {
    "golden": [(0, (18, 8, 10)), (.12, (62, 26, 10)), (.3, (142, 78, 12)), (.5, (218, 144, 24)), (.68, (252, 196, 58)), (.84, (255, 232, 132)), (1, (255, 253, 224))],
    "diamond": [(0, (8, 10, 24)), (.12, (18, 40, 74)), (.3, (38, 96, 150)), (.5, (74, 168, 220)), (.68, (136, 220, 250)), (.84, (204, 246, 255)), (1, (255, 255, 255))],
}
KEEP = .10   # how much of its own colour is left


def gild(sheet, ramp):
    a = np.asarray(sheet.convert("RGBA")).astype(float); rgb = a[..., :3]
    light = .55 * (rgb * [.30, .55, .15]).sum(-1) / 255 + .45 * rgb.max(-1) / 255
    light = np.clip((light - .02) / .93, 0, 1) ** .92
    metal = np.stack([np.interp(light, [s[0] for s in ramp], [s[1][k] for s in ramp]) for k in range(3)], -1)
    out = a.copy(); out[..., :3] = metal * (1 - KEEP) + rgb * KEEP; out[a[..., 3] == 0] = 0
    return Image.fromarray(np.clip(np.rint(out), 0, 255).astype("uint8"), "RGBA")


if __name__ == "__main__":
    sheet = Image.open(FOLDER / "relics.png")
    for name, ramp in RAMPS.items(): gild(sheet, ramp).save(FOLDER / f"relics_{name}.png"); print("relics_" + name)
