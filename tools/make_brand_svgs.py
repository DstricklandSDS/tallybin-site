"""Write the TallyBin mark and wordmark SVGs into assets/brand/.

The wordmark text is converted to outlines from Inter (wght 700), so the SVGs
need no font. Needs fontTools:  python3 -m pip install fonttools
Run from the repo root:  python3 tools/make_brand_svgs.py path/to/InterVariable.ttf
"""
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

GREEN, LAUNCH, WHITE = "#1F6F5C", "#14453A", "#FFFFFF"
# Geometry traced from the app icon (1024 px) and scaled to a 64-unit grid.
STROKES = "M17.28 19.13V44.75M26.25 19.13V44.75M35.19 19.13V44.75M44.13 19.13V44.75M12.81 43.56 48.63 20.44"
SW = 4.8

def glyph(color):
    return f'<path d="{STROKES}" fill="none" stroke="{color}" stroke-width="{SW}" stroke-linecap="round"/>'

def tile(fill, ink, r=14):
    return f'<rect width="64" height="64" rx="{r}" fill="{fill}"/>' + glyph(ink)

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')

def text_path(font_path, text, size, x, baseline):
    font = TTFont(font_path)
    if "fvar" in font:
        font = instantiateVariableFont(font, {"wght": 700, "opsz": 32} if any(a.axisTag == "opsz" for a in font["fvar"].axes) else {"wght": 700})
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    scale = size / font["head"].unitsPerEm
    pen, cursor = SVGPathPen(gs), 0
    for ch in text:
        name = cmap[ord(ch)]
        gs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x + cursor, baseline)))
        cursor += hmtx[name][0] * scale - size * 0.01  # slight negative tracking
    return pen.getCommands(), cursor

if __name__ == "__main__":
    font_path = sys.argv[1]
    out = "assets/brand/"
    files = {
        "tallybin-mark.svg": svg(64, 64, tile(GREEN, WHITE), "TallyBin"),
        "tallybin-mark-launch.svg": svg(64, 64, tile(LAUNCH, WHITE), "TallyBin"),
        "tallybin-mark-white.svg": svg(64, 64, glyph(WHITE), "TallyBin"),
        "tallybin-mark-dark.svg": svg(64, 64, glyph(LAUNCH), "TallyBin"),
        "tallybin-mark-green.svg": svg(64, 64, glyph(GREEN), "TallyBin"),
    }
    d, width = text_path(font_path, "TallyBin", 40, 80, 46)
    W = int(80 + width + 4)
    word = lambda tile_fill, tile_ink, text_fill: svg(W, 64, (tile(tile_fill, tile_ink) if tile_fill else glyph(tile_ink)) + f'<path d="{d}" fill="{text_fill}"/>', "TallyBin")
    files["tallybin-wordmark.svg"] = word(GREEN, WHITE, LAUNCH)          # on light backgrounds
    files["tallybin-wordmark-white.svg"] = word(None, WHITE, WHITE)      # on green or dark photos
    files["tallybin-wordmark-reverse.svg"] = word(GREEN, WHITE, WHITE)   # tile + white text on dark
    files["tallybin-wordmark-dark.svg"] = word(None, LAUNCH, LAUNCH)     # one colour, print
    for name, data in files.items():
        open(out + name, "w").write(data)
        print(name, len(data), "bytes")
