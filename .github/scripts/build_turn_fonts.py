# Rebuild asset/DejaVuSans-turn.woff2 and asset/DejaVuSansMono-turn.woff2.
# Usage: python3 build_turn_fonts.py /path/to/DejaVuSans.ttf asset   (needs fonttools + brotli)
# Build the Dec turn-symbol subsets from DejaVu Sans (Bitstream Vera license).
import copy, sys
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools import subset
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

SRC, OUT = sys.argv[1], sys.argv[2]
PROP = "ꝀǤⱣɆƵɎɌꝖӾȼꟍƀƶꞥᵽꞙⱥɍɏꝗꝑȻↂ℥ℨ℈ӿȺɃꝁꞤꭓ\u0335\u2032"   # missing from Verdana; U+0335 for ↂ̵, ′ for ′̵
MONO = "ꝀǤⱣɆɎꝖӾꟍꞥᵽꞙⱥɏꝗꝑↂ℥ℨ℈ӿȺɃꝁꞤꭓ\u0335\u2032"       # missing from Menlo; U+0335 for ↂ̵, ′ for ′̵
CELL = 1233                              # Menlo/DejaVu Sans Mono advance, 2048 upm

def add_glyph(f, name, cp, base, polys):   # cp None: a glyph reached only through GSUB
    gs = f.getGlyphSet(); pen = TTGlyphPen(gs)
    gs[base].draw(pen)
    for poly in polys:                   # clockwise, like TrueType outer contours
        pen.moveTo(poly[0])
        for p in poly[1:]: pen.lineTo(p)
        pen.closePath()
    f["glyf"][name] = pen.glyph(); f["glyf"][name].recalcBounds(f["glyf"])
    f["hmtx"][name] = (f["hmtx"][base][0], f["glyf"][name].xMin)
    if name not in f.getGlyphOrder(): f.getGlyphOrder().append(name)
    for t in f["cmap"].tables:
        if t.isUnicode() and cp: t.cmap[cp] = name

def build(chars, mono, out):
    f = TTFont(SRC)
    # ꟍ: s with a diagonal stroke, angle and overshoot after Iosevka's ꟍ
    w = 170
    add_glyph(f, "uniA7CD", 0xA7CD, "s", [[(168, -149), (915 - w, 1267), (915, 1267), (168 + w, -149)]])
    # ꞙ: f with a bar through the stem below the crossbar, as thick as the crossbar
    add_glyph(f, "uniA799", 0xA799, "f", [[(47, 390), (47, 533), (584, 533), (584, 390)]])
    # ꭓ (octave, Latin small letter chi): DejaVu has no U+AB53, so copy the Greek chi
    add_glyph(f, "uniAB53", 0xAB53, "chi", [])
    opts = subset.Options(); opts.flavor = "woff2"; opts.name_IDs = [0, 1, 2, 3, 4, 5, 6]
    opts.layout_features = []; opts.hinting = False
    s = subset.Subsetter(opts); s.populate(unicodes=[ord(c) for c in chars]); s.subset(f)
    # ′̵ (min, a 1500th of a turn): the prime (U+2032) with a bar through its middle,
    # as thick as DejaVu's U+0335. That mark sits at mid-x-height, below the raised
    # prime, so ccmp (always on) swaps prime + U+0335 for this glyph instead. DejaVu's
    # prime is a small raised wedge, so the stroked one is stretched down from its top
    # (SX wider, SY taller) to reach below the x-height, like the other unit symbols.
    G = f["glyf"]; gs = f.getGlyphSet(); p = G["minute"]
    SX, SY, PAD, HALF = 1.6, 2.6, 60, 82
    cx = (p.xMin + p.xMax) / 2; w = (p.xMax - p.xMin) * SX
    pen = TTGlyphPen(gs)
    gs["minute"].draw(TransformPen(pen, (SX, 0, 0, SY, PAD + w / 2 - cx * SX, p.yMax * (1 - SY))))
    lo = p.yMax - (p.yMax - p.yMin) * SY; mid = round((lo + p.yMax) / 2)
    for poly in [[(PAD - 40, mid - HALF), (PAD - 40, mid + HALF), (PAD + w + 40, mid + HALF), (PAD + w + 40, mid - HALF)]]:
        pen.moveTo(poly[0])
        for q in poly[1:]: pen.lineTo(q)
        pen.closePath()
    G["minute.strk"] = pen.glyph(); G["minute.strk"].recalcBounds(G)
    f["hmtx"]["minute.strk"] = (round(w + 2 * PAD), G["minute.strk"].xMin)
    if "minute.strk" not in f.getGlyphOrder(): f.getGlyphOrder().append("minute.strk")
    if mono:   # squeeze each glyph into a 0.6 em cell and center it, like the Baekil subsets
        gs = f.getGlyphSet(); G = f["glyf"]
        for name in f.getGlyphOrder():
            adv = f["hmtx"][name][0]
            if name == ".notdef" or not adv: continue
            k = min(1, CELL / adv)
            pen = TTGlyphPen(gs)
            gs[name].draw(TransformPen(pen, (k, 0, 0, 1, CELL / 2 - adv / 2 * k, 0)))
            G[name] = pen.glyph(); G[name].recalcBounds(G)
            f["hmtx"][name] = (CELL, G[name].xMin if G[name].numberOfContours else 0)
        f["hhea"].advanceWidthMax = CELL
    # ↂ̵ (myriad): browsers draw a letter and its combining mark from one font, so
    # the short stroke overlay U+0335 must be here too, or ↂ̵ falls back to a
    # proportional system font. Only ↂ̵ uses U+0335, so center it on ↂ.
    cmap = f.getBestCmap(); G = f["glyf"]; gs = f.getGlyphSet()
    m, b = cmap[0x335], G[cmap[0x2182]]
    adv = f["hmtx"][cmap[0x2182]][0]
    dx = -adv / 2 - (G[m].xMin + G[m].xMax) / 2
    dy = (b.yMin + b.yMax) / 2 - (G[m].yMin + G[m].yMax) / 2
    pen = TTGlyphPen(gs); gs[m].draw(TransformPen(pen, (1, 0, 0, 1, dx, dy)))
    G[m] = pen.glyph(); G[m].recalcBounds(G); f["hmtx"][m] = (0, G[m].xMin)
    addOpenTypeFeaturesFromString(f, "feature ccmp { sub minute uni0335 by minute.strk; } ccmp;")
    fam = "DecTurnMono" if mono else "DecTurn"   # renamed: the Vera license forbids the original name on modified fonts
    for rec in f["name"].names:
        if rec.nameID in (1, 4): rec.string = fam
        if rec.nameID == 6: rec.string = fam + "-Regular"
        if rec.nameID == 3: rec.string = fam
    f.flavor = "woff2"; f.save(out)
    print(out, len(f.getGlyphOrder()), "glyphs")

build(PROP, False, OUT + "/DejaVuSans-turn.woff2")
build(MONO, True, OUT + "/DejaVuSansMono-turn.woff2")
