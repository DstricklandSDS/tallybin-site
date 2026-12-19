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
# The app icon's geometry on its 100-unit grid, scaled to 64 by glyph().
SOLID = "M14 20H86Q90 20 90 24V26Q90 30 86 30H14Q10 30 10 26V24Q10 20 14 20ZM15 32.5H85L81 74.5Q80.5 80.5 74.5 80.5H25.5Q19.5 80.5 19 74.5ZM31 38H69Q74 38 74 43V68Q74 73 69 73H31Q26 73 26 68V43Q26 38 31 38Z"
TALLY = "M38 43.5V67.5M46 43.5V67.5M54 43.5V67.5M62 43.5V67.5M33.5 63.5L66.5 47.5"

def glyph(color):
    return (f'<g transform="scale(.64)"><path d="{SOLID}" fill="{color}" fill-rule="evenodd"/>'
            f'<path d="{TALLY}" fill="none" stroke="{color}" stroke-width="4.6" stroke-linecap="round"/></g>')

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
