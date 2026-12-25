"""Bake the narrow pixel fonts of the cards (Jersey 15 for names and rules, Jersey 10 for what is too long) into the same
kind of atlas as Tools/ExportPixelFonts.py. They are drawn at half size: the cards are rendered at twice their size.

    npm pack @fontsource/jersey-15 @fontsource/jersey-10      (SIL Open Font License 1.1, see THIRD_PARTY_NOTICES.md)
    python Tools/ExportCardFonts.py --font-dir CARPETA_CON_LOS_WOFF2 --output-dir Assets/Resources/Game/Fonts
"""
import argparse, io, json
from pathlib import Path
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

# file, pixels per em (one font pixel = one texel), key, line height (cap height + descender + 1)
FONTS = [("jersey-15-latin-400-normal.woff2", 27, "jersey15", 20), ("jersey-10-latin-400-normal.woff2", 19, "jersey10", 14)]
ALIASES = {0x2212: 0x2013}   # minus sign: the font has the dash

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--font-dir", required=True); parser.add_argument("--output-dir", default="Assets/Resources/Game/Fonts")
    args = parser.parse_args(); out = Path(args.output_dir)
    for file, size, key, line in FONTS:
        ttf = TTFont(str(Path(args.font_dir) / file)); ttf.flavor = None; data = io.BytesIO(); ttf.save(data); data.seek(0)
        font = ImageFont.truetype(data, size, layout_engine=ImageFont.Layout.BASIC); cmap = ttf.getBestCmap()
        codes = sorted([c for c in cmap if 32 <= c < 0x2200] + [a for a, b in ALIASES.items() if b in cmap])
        ascent, descent = font.getmetrics(); height = ascent + descent; cells = []
        for code in codes:
            ch = chr(ALIASES.get(code, code)); advance = round(font.getlength(ch))
            cell = Image.new("1", (max(1, advance + 2), height), 0); draw = ImageDraw.Draw(cell); draw.fontmode = "1"; draw.text((0, 0), ch, font=font, fill=1)
            cells.append((code, advance, cell))
        cell_w = max(c.width for _, _, c in cells) + 1; cols = 32; rows = (len(cells) + cols - 1) // cols
        atlas = Image.new("RGBA", (cols * cell_w, rows * (height + 1)), (255, 255, 255, 0))
        meta = {"base": size, "height": height, "linesizes": [line * k for k in range(1, 13)], "ascent": ascent, "descent": -descent, "glyphs": {}, "kerning": {}}
        for i, (code, advance, cell) in enumerate(cells):
            x, y = (i % cols) * cell_w, (i // cols) * (height + 1)
            atlas.paste((255, 255, 255, 255), (x, y), cell); meta["glyphs"][str(code)] = [x, y, cell.width, height, advance]
        atlas.save(out / f"{key}.png"); (out / f"{key}.json").write_text(json.dumps(meta, separators=(",", ":")), encoding="utf-8")
        print(key, len(cells), "glyphs", atlas.size)

if __name__ == "__main__":
    main()
