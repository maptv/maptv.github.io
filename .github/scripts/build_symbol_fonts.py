# Rebuild asset/NotoSansKR-FFB5.woff2 and asset/NotoSansSymbols-alchemy.woff2.
# Usage: python3 build_symbol_fonts.py NotoSansKR[wght].ttf NotoSansSymbols[wght].ttf asset
#   (needs fonttools + brotli; both fonts are SIL OFL 1.1, from github.com/google/fonts)
# ﾵ (U+FFB5, halfwidth Hangul sios) is the tricennium symbol. Like the ﾲ subset
# (NotoSansKR-FFB2.woff2), it is Noto Sans KR at weight 400, narrowed (to 85%, ﾲ to 90%) and
# centered in a 0.6 em cell, so it is monospaced wherever it appears.
# 🝮 🝰 🝱 🝲 🝳 (U+1F76E, U+1F770-1F773, the alchemical symbols for hour, day-night,
# month, half dram, and half ounce) come from Noto Sans Symbols at weight 400, unchanged.
# 🝰 is the day and 🝮 the 24-per-day hour (a 24th of a turn).
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools import subset

KR, SYM, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
CELL = 600   # 0.6 em at 1000 units per em, as in the other Baekil subsets


def cut(src, chars):
    f = instancer.instantiateVariableFont(TTFont(src), {"wght": 400})
    opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = []
    opts.hinting = False; opts.name_IDs = [0, 1, 2, 3, 4, 5, 6]
    s = subset.Subsetter(opts); s.populate(unicodes=[ord(c) for c in chars]); s.subset(f)
    return f


def save(f, out):
    f.flavor = "woff2"; f.save(out)
    print(out, f.getGlyphOrder())


# ﾵ: squeeze and center its outline in the cell, like ﾲ
f = cut(KR, " ﾵ")
gs = f.getGlyphSet(); G = f["glyf"]
name = f.getBestCmap()[0xFFB5]
bp = BoundsPen(gs); gs[name].draw(bp); x0, _, x1, _ = bp.bounds
k = 0.85   # ㅅ is wider than ㅂ, so it gets a little more squeeze to keep side bearings
dx = CELL / 2 - (x0 + x1) / 2 * k
pen = TTGlyphPen(gs); gs[name].draw(TransformPen(pen, (k, 0, 0, 1, dx, 0)))
G[name] = pen.glyph(); G[name].recalcBounds(G)
f["hmtx"][name] = (CELL, G[name].xMin)
f["hmtx"][f.getBestCmap()[0x20]] = (CELL, 0)
save(f, OUT + "/NotoSansKR-FFB5.woff2")

# 🝮 and 🝰 are monospaced like ॐ: each is scaled evenly (a squeeze in width alone would
# distort their loops) to fit the 0.6 em cell with side bearings, centered in it, and
# centered vertically on MID, the middle of the cap height. 🝱 🝲 🝳 stay as they are.
f = cut(SYM, "🝮🝰🝱🝲🝳")
gs = f.getGlyphSet(); G = f["glyf"]; MID, FILL = 357, 560
for cp in (0x1F76E, 0x1F770):
    name = f.getBestCmap()[cp]
    bp = BoundsPen(gs); gs[name].draw(bp); x0, y0, x1, y1 = bp.bounds
    k = FILL / (x1 - x0)
    dx = CELL / 2 - (x0 + x1) / 2 * k
    dy = MID - (y0 + y1) / 2 * k
    pen = TTGlyphPen(gs); gs[name].draw(TransformPen(pen, (k, 0, 0, k, dx, dy)))
    G[name] = pen.glyph(); G[name].recalcBounds(G)
    f["hmtx"][name] = (CELL, G[name].xMin)
save(f, OUT + "/NotoSansSymbols-alchemy.woff2")
