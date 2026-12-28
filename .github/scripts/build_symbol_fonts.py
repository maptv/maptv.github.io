# Rebuild asset/NotoSansKR-FFB5.woff2, asset/NotoSansSymbols-alchemy.woff2 (with the 🝮̵ stroke),
# asset/NotoSansEgyptianHieroglyphs-cubit.woff2, and asset/NotoSansSymbols2-semuncia.woff2.
# It also draws asset/AlchemyCube.woff2, which needs no source font.
# Usage: python3 build_symbol_fonts.py NotoSansKR[wght].ttf NotoSansSymbols[wght].ttf asset \
#            [NotoSansEgyptianHieroglyphs-Regular.ttf] [NotoSansSymbols2-Regular.ttf]
#   (needs fonttools + brotli; all four fonts are SIL OFL 1.1, from github.com/google/fonts;
#   macOS also ships the hieroglyph font in /System/Library/Fonts/Supplemental). Pass - for
#   any of the fonts to skip that subset.
# ﾵ (U+FFB5, halfwidth Hangul sios) is the tricennium symbol. Like the ﾲ subset
# (NotoSansKR-FFB2.woff2), it is Noto Sans KR at weight 400, narrowed (to 85%, ﾲ to 90%) and
# centered in a 0.6 em cell, so it is monospaced wherever it appears.
# 🝮 🝯 🝰 🝱 🝲 🝳 (U+1F76E-1F773, the alchemical symbols for hour, night, day-night,
# month, half dram, and half ounce) come from Noto Sans Symbols at weight 400, unchanged.
# 🝮 is the Dec hour (1/25 day); 🝰 is the day; 🝯 is the night (naw, nah).
# ⚖ (U+2696, scales) marks a mass, as in "⚖︎: 500 g"; it comes from Noto Sans Symbols,
# unchanged, so that VS15 (U+FE0E) gets a text glyph instead of the emoji.
# 🟶 (U+1F7F6, transparent cube, Unicode 18) marks a volume, as in "🟶: 500 g". No Noto font
# has it yet, so it is drawn here: two squares joined at their corners, sized like 🝰.
# 𐆒 (U+10192, the Roman semuncia sign, 1/24) is the semuncia, the 24-per-day hour; it comes
# from Noto Sans Symbols 2 and is scaled into the cell like 🝰.
# 🜃 (U+1F703, the alchemical symbol for earth) is the grav, the Earth-based unit of
# acceleration (18.3 mv per beat); it is scaled into the cell like 🝰.
# 𓂣 (U+130A3, a forearm with the palm down) is the cubit. Its glyph is 1.4 em wide, so it
# is narrowed to fill the 0.6 em cell and kept at 80% of its height (an even scale would
# leave it a quarter em tall), then centered on MID like 🝮.
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.fontBuilder import FontBuilder
from fontTools import subset

KR, SYM, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
EGY = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "-" else None
SYM2 = sys.argv[5] if len(sys.argv) > 5 and sys.argv[5] != "-" else None
CELL = 600   # 0.6 em at 1000 units per em, as in the other Baekil subsets


def cut(src, chars):
    f = TTFont(src)
    if "fvar" in f:
        f = instancer.instantiateVariableFont(f, {"wght": 400})
    opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = []
    opts.hinting = False; opts.name_IDs = [0, 1, 2, 3, 4, 5, 6]
    s = subset.Subsetter(opts); s.populate(unicodes=[ord(c) for c in chars]); s.subset(f)
    return f


def save(f, out):
    f.flavor = "woff2"; f.save(out)
    print(out, f.getGlyphOrder())


# ﾵ: squeeze and center its outline in the cell, like ﾲ
f = cut(KR, " ﾵ") if KR != "-" else None
if f:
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

if SYM != "-":
    # 🝮, 🝯, 🝰, and 🜃 are monospaced like ॐ: each is scaled evenly (a squeeze in width alone would
    # distort their loops) to fit the 0.6 em cell with side bearings, centered in it, and
    # centered vertically on MID, the middle of the cap height. 🝱 🝲 🝳 stay as they are.
    f = cut(SYM, "⚖🜃🝮🝯🝰🝱🝲🝳")
    gs = f.getGlyphSet(); G = f["glyf"]; MID, FILL = 357, 560
    for cp in (0x1F703, 0x1F76E, 0x1F76F, 0x1F770):
        name = f.getBestCmap()[cp]
        bp = BoundsPen(gs); gs[name].draw(bp); x0, y0, x1, y1 = bp.bounds
        k = FILL / (x1 - x0)
        dx = CELL / 2 - (x0 + x1) / 2 * k
        dy = MID - (y0 + y1) / 2 * k
        pen = TTGlyphPen(gs); gs[name].draw(TransformPen(pen, (k, 0, 0, k, dx, dy)))
        G[name] = pen.glyph(); G[name].recalcBounds(G)
        f["hmtx"][name] = (CELL, G[name].xMin)
    # 🝮̵ (the hour as a general turn, 1/25 t) is 🝮 + U+0335. Browsers draw a letter and its
    # combining mark from one font, so the stroke lives here, as a zero-width mark drawn
    # back over the preceding 0.6 em cell. 🝮 already has a bar through its middle, so the
    # stroke is a second bar through the upper loop, as Ħ adds a bar above H.
    name = f.getBestCmap()[0x1F76E]
    y0, y1 = G[name].yMin, G[name].yMax
    mid, half, reach = y0 + 0.77 * (y1 - y0), 22, 217   # bar as thick as 🝮's own (43 units)
    pen = TTGlyphPen(None)
    L, R = round(CELL / 2 - reach) - CELL, round(CELL / 2 + reach) - CELL
    B, T = round(mid - half), round(mid + half)
    pen.moveTo((L, B)); pen.lineTo((L, T)); pen.lineTo((R, T)); pen.lineTo((R, B)); pen.closePath()
    G["uni0335"] = pen.glyph(); G["uni0335"].recalcBounds(G)
    f["hmtx"]["uni0335"] = (0, L)
    if "vmtx" in f: f["vmtx"]["uni0335"] = (f["vmtx"][name][0], f["vmtx"][name][1] + G[name].yMax - T)
    if "uni0335" not in f.getGlyphOrder(): f.getGlyphOrder().append("uni0335")
    for t in f["cmap"].tables:
        if t.isUnicode(): t.cmap[0x335] = "uni0335"
    save(f, OUT + "/NotoSansSymbols-alchemy.woff2")

# 𓂣: narrowed to the cell, 80% of its height, centered on MID (the cap-height middle)
if EGY:
    MID = 357
    f = cut(EGY, " \U000130A3")
    gs = f.getGlyphSet(); G = f["glyf"]
    name = f.getBestCmap()[0x130A3]
    bp = BoundsPen(gs); gs[name].draw(bp); x0, y0, x1, y1 = bp.bounds
    kx, ky = 560 / (x1 - x0), 0.8
    dx = CELL / 2 - (x0 + x1) / 2 * kx
    dy = MID - (y0 + y1) / 2 * ky
    pen = TTGlyphPen(gs); gs[name].draw(TransformPen(pen, (kx, 0, 0, ky, dx, dy)))
    G[name] = pen.glyph(); G[name].recalcBounds(G)
    f["hmtx"][name] = (CELL, G[name].xMin)
    f["hmtx"][f.getBestCmap()[0x20]] = (CELL, 0)
    save(f, OUT + "/NotoSansEgyptianHieroglyphs-cubit.woff2")

# 𐆒: scaled evenly to fit the cell (560 wide, at most 640 tall), centered on MID like 🝰
if SYM2:
    MID = 357
    f = cut(SYM2, " \U00010192")
    gs = f.getGlyphSet(); G = f["glyf"]
    name = f.getBestCmap()[0x10192]
    bp = BoundsPen(gs); gs[name].draw(bp); x0, y0, x1, y1 = bp.bounds
    k = min(560 / (x1 - x0), 640 / (y1 - y0))
    dx = CELL / 2 - (x0 + x1) / 2 * k
    dy = MID - (y0 + y1) / 2 * k
    pen = TTGlyphPen(gs); gs[name].draw(TransformPen(pen, (k, 0, 0, k, dx, dy)))
    G[name] = pen.glyph(); G[name].recalcBounds(G)
    f["hmtx"][name] = (CELL, G[name].xMin)
    f["hmtx"][f.getBestCmap()[0x20]] = (CELL, 0)
    save(f, OUT + "/NotoSansSymbols2-semuncia.woff2")

# 🟶: a front square (lower left) and a back square (upper right) joined at their corners,
# FILL units wide and tall, centered in the cell and on MID
MID, FILL, SIDE, HALF = 357, 560, 380, 21   # HALF is half the stroke
x0, y0, D = (CELL - FILL) / 2 + HALF, MID - FILL / 2 + HALF, FILL - SIDE
SPAN = SIDE - 2 * HALF
pen = TTGlyphPen(None)


def poly(points):
    pen.moveTo(points[0])
    for p in points[1:]: pen.lineTo(p)
    pen.closePath()


def box(l, b, r, t):
    return [(l, b), (l, t), (r, t), (r, b)]


for d in (0, D):
    l, b, r, t = x0 + d, y0 + d, x0 + d + SPAN, y0 + d + SPAN
    poly(box(l - HALF, b - HALF, r + HALF, t + HALF))
    poly(box(l + HALF, b + HALF, r - HALF, t - HALF)[::-1])   # the hole
h = HALF / 2 ** 0.5
for cx, cy in box(x0, y0, x0 + SPAN, y0 + SPAN):
    poly([(cx - h, cy + h), (cx + D - h, cy + D + h), (cx + D + h, cy + D - h), (cx + h, cy - h)])
fb = FontBuilder(1000, isTTF=True)
fb.setupGlyphOrder([".notdef", "space", "u1F7F6"])
fb.setupCharacterMap({0x20: "space", 0x1F7F6: "u1F7F6"})
blank = TTGlyphPen(None).glyph
fb.setupGlyf({".notdef": blank(), "space": blank(), "u1F7F6": pen.glyph()})
G = fb.font["glyf"]
fb.setupHorizontalMetrics({n: (CELL, getattr(G[n], "xMin", 0)) for n in fb.font.getGlyphOrder()})
fb.setupHorizontalHeader(ascent=1069, descent=-293)
fb.setupNameTable({"familyName": "Alchemy Cube", "styleName": "Regular"})
fb.setupOS2(sTypoAscender=1069, sTypoDescender=-293, usWinAscent=1069, usWinDescent=293)
fb.setupPost()
save(fb.font, OUT + "/AlchemyCube.woff2")
