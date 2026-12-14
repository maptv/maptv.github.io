# Add the short stroke overlay U+0335 to asset/NotoSansKR-binary.woff2 (the Baekil
# subset of ㎅ ㎆ ㎇), so the stroked binary prefixes ㎅̵ ㎆̵ ㎇̵ come from one font.
# Usage: python3 stroke_binary_font.py asset/NotoSansKR-binary.woff2   (needs fonttools + brotli)
# Browsers draw a letter and its combining mark from one font, so the mark must be in
# this subset. It is a zero-width bar across the 0.6 em cell, as thick as the B's middle
# bar and centered on the letters' height; running the script again redraws it.
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen

PATH = sys.argv[1]
CELL, MARGIN, THICK = 600, 15, 48
f = TTFont(PATH); G = f["glyf"]
ys = [(G[n].yMin, G[n].yMax) for n in ("uni3385", "uni3386", "uni3387")]
mid = (min(a for a, _ in ys) + max(b for _, b in ys)) / 2
y0, y1 = round(mid - THICK / 2), round(mid + THICK / 2)
x0, x1 = MARGIN - CELL, -MARGIN          # drawn back over the preceding cell
pen = TTGlyphPen(f.getGlyphSet())
pen.moveTo((x0, y0)); pen.lineTo((x0, y1)); pen.lineTo((x1, y1)); pen.lineTo((x1, y0)); pen.closePath()
name = "uni0335"
if name not in f.getGlyphOrder():
    f.getGlyphOrder().append(name)
G[name] = pen.glyph(); G[name].recalcBounds(G)
f["hmtx"][name] = (0, G[name].xMin)
f["vmtx"][name] = (1000, 880 - G[name].yMax)   # the font also has vertical metrics
for t in f["cmap"].tables:
    if t.isUnicode(): t.cmap[0x335] = name
f.flavor = "woff2"; f.save(PATH)
print(PATH, f.getGlyphOrder())
