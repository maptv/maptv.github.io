# Add the short stroke overlay U+0335 to asset/FreeMono-om.woff2 (the FreeMonoSym
# subset of ॐ), so the stroked om ॐ̵ (the general om, a ten-millionth of a turn)
# comes from one font.
# Usage: python3 stroke_om_font.py asset/FreeMono-om.woff2   (needs fonttools + brotli)
# Browsers draw a letter and its combining mark from one font, so the mark must be in
# this subset. It is a zero-width bar across the 0.6 em cell, as thick as the
# emboldened ॐ strokes and centered on its height; running the script again redraws it.
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen

PATH = sys.argv[1]
CELL, MARGIN, THICK = 600, 15, 64
f = TTFont(PATH); G = f["glyf"]
om = G[f.getBestCmap()[0x950]]
mid = (om.yMin + om.yMax) / 2
y0, y1 = round(mid - THICK / 2), round(mid + THICK / 2)
x0, x1 = MARGIN - CELL, -MARGIN          # drawn back over the preceding cell
pen = TTGlyphPen(f.getGlyphSet())
pen.moveTo((x0, y0)); pen.lineTo((x0, y1)); pen.lineTo((x1, y1)); pen.lineTo((x1, y0)); pen.closePath()
name = "uni0335"
if name not in f.getGlyphOrder():
    f.getGlyphOrder().append(name)
G[name] = pen.glyph(); G[name].recalcBounds(G)
f["hmtx"][name] = (0, G[name].xMin)
for t in f["cmap"].tables:
    if t.isUnicode(): t.cmap[0x335] = name
f.flavor = "woff2"; f.save(PATH)
print(PATH, f.getGlyphOrder())
