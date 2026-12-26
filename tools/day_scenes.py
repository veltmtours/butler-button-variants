"""One drawing for each day of the sample itineraries, on the pages and in the PDFs. A trip
with an odd number of days has one more, beside the "Good to know" list in its PDF.
Same hand as trip_scenes.py: ink lines, flat brand colors. All 340x440.

They show places, never a client, a hotel we booked or a named ship."""
from trip_scenes import CREAM, INDIGO, INK, LAV, LILAC, LINE, ORANGE, PEACH, PURPLE, WHITE, _arch, _palm

COAL, DEEP, GOLD, ICE = "#1a1714", "#2b2190", "#ffc25c", "#c3d2ff"


def p(d: str, fill: str = "none", extra: str = "") -> str:
    return f'<path d="{d}" fill="{fill}" {LINE} {extra}/>'


def flat(d: str, fill: str, extra: str = "") -> str:
    return f'<path d="{d}" fill="{fill}" {extra}/>'


def rect(x, y, w, h, fill, line=True, r=0) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {LINE if line else ""}/>'


def dot(x, y, r, fill, line=False) -> str:
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {LINE if line else ""}/>'


def stroke(d: str, color: str = INK, w: float = 2.6, op: float = 1) -> str:
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'


def sky(c: str) -> str:
    return f'<rect width="340" height="440" fill="{c}"/>'


def rays(x, y, r1, r2, color=ORANGE, n=16, half=False) -> str:
    from math import cos, pi, sin
    d = ""
    for i in range(n):
        a = pi + i * pi / (n - 1) if half else i * 2 * pi / n
        d += f"M{x + r1 * cos(a):.1f} {y + r1 * sin(a):.1f}L{x + r2 * cos(a):.1f} {y + r2 * sin(a):.1f}"
    return stroke(d, color, 4)


def cloud(x, y, s=1.0, fill=WHITE) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">' + p("M0 30c-14 0-14-20 2-20 2-16 26-18 32-4 12-10 30 0 26 12 14 0 14 12 2 12z", fill) + "</g>"


def waves(points, color=WHITE, op=.75) -> str:
    return stroke("".join(f"M{x} {y}c10-6 18 6 28 0s18 6 28 0" for x, y in points), color, 2.4, op)


def stars(points) -> str:
    return "".join(f'<path d="M{x} {y - 5}l1.6 3.4 3.4 1.6-3.4 1.6L{x} {y + 5}l-1.6-3.4L{x - 5} {y}l3.4-1.6z" fill="{CREAM}"/>' for x, y in points)


def plane(x, y, s=1.0, rot=-14) -> str:
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            + p("M58-6L34-58h16l40 52z", LILAC) + p("M-84-6l-22-34h16l28 30z", ORANGE)
            + p("M-96 4c0-10 20-12 40-12H70c26 0 44 8 50 16-6 8-24 12-50 12H-52C-82 20-96 14-96 4z", WHITE)
            + p("M34 8L-6 62h18L74 10z", ORANGE) + p("M92-5c8 1 14 4 19 8H94z", INDIGO)
            + "".join(dot(i, 2, 3.2, INK) for i in range(-46, 80, 15)) + "</g>")


def karst(x, base, w, h, fill=LILAC, marks=True) -> str:
    out = p(f"M{x} {base}c{w * .02} {-h * .5} {w * .1} {-h * .74} {w * .24} {-h * .8} {w * .1}-{h * .04} {w * .12}-{h * .2} {w * .28}-{h * .2} {w * .16} 0 {w * .18} {h * .24} {w * .26} {h * .34} {w * .14} {h * .12} {w * .2} {h * .34} {w * .22} {h * .66}z", fill)
    if marks:
        out += stroke(f"M{x + w * .36} {base - h * .78}c4 {h * .08} 4 {h * .16} 0 {h * .26}M{x + w * .62} {base - h * .7}c6 {h * .1} 6 {h * .2} 2 {h * .28}M{x + w * .22} {base - h * .5}c4 {h * .08} 2 {h * .14} 0 {h * .2}")
    return out


def person(x, y, s=1.0, shirt=ORANGE, hat="") -> str:
    out = f'<g transform="translate({x} {y}) scale({s})">' + stroke("M-5 0l3-18M6 0L3-18", INK, 5) + p("M-9-16c0-16 2-24 10-24s10 8 10 24z", shirt) + dot(1, -48, 7.5, WHITE, True)
    if hat == "cone":
        out += p("M-14-49L1-63l15 14z", GOLD)
    if hat == "pack":
        out += p("M-16-36h8v18h-8z", PURPLE)
    return out + "</g>"


def lantern(x, y, s=1.0, fill=ORANGE) -> str:
    return (f'<g transform="translate({x} {y}) scale({s})">' + stroke("M0-60V0") + p("M-10 0h20v6h-20z", COAL)
            + p("M-10 6c-30 8-30 46 0 54h20c30-8 30-46 0-54z", fill) + stroke("M-6 6c-14 16-14 38 0 54M6 6c14 16 14 38 0 54") + p("M-10 60h20v6h-20z", COAL)
            + stroke("M-5 66v18M0 66v24M5 66v18", GOLD, 3) + "</g>")


# ---------- Vietnam ----------

def vietnam_1() -> str:
    """Khue Van Cac, the pavilion at the Temple of Literature."""
    o = sky(PEACH) + rays(170, 150, 128, 156, "#f7bfa8", 28) + dot(170, 150, 112, ORANGE)
    o += p("M-10 330c30-60 70-70 96-34 10 12 16 22 18 34zM350 330c-20-66-70-74-100-30-8 10-12 20-14 30z", PURPLE)
    o += rect(-10, 328, 360, 130, INDIGO)
    for x in (92, 222):
        o += rect(x, 236, 26, 96, WHITE)
        o += stroke(f"M{x} 252h26M{x} 318h26")
    o += rect(84, 222, 172, 16, CREAM)
    o += rect(106, 150, 128, 72, ORANGE) + dot(170, 186, 26, GOLD, True)
    o += stroke("M170 160v52M144 186h52M152 168l36 36M188 168l-36 36") + stroke("M118 150v72M222 150v72")
    o += p("M66 152c20-4 34-14 42-28h124c8 14 22 24 42 28-6 6-14 8-22 8H88c-8 0-16-2-22-8z", COAL)
    o += rect(124, 100, 92, 24, WHITE) + p("M88 104c18-4 34-18 44-36h76c10 18 26 32 44 36-6 6-12 7-20 7H108c-8 0-14-1-20-7z", COAL) + p("M132 68c12-6 20-12 38-12s26 6 38 12z", ORANGE)
    o += p("M60 332h220v14H60z", CREAM)
    o += flat("M92 352h26v52H92zM222 352h26v52h-26zM106 388h128v22H106z", DEEP, 'opacity=".55"')
    o += waves([(20, 372), (264, 378), (140, 424), (30, 420), (250, 416)])
    for x, y in ((46, 398), (296, 402)):
        o += p(f"M{x - 22} {y}c8-8 36-8 44 0-8 8-36 8-44 0z", PURPLE) + p(f"M{x} {y - 2}c-12-4-12-14-8-18 4 2 6 4 8 8 2-4 4-6 8-8 4 4 4 14-8 18z", PEACH)
    return o


def vietnam_2() -> str:
    """Turtle Tower on Hoan Kiem Lake, under Old Quarter lanterns."""
    o = sky(LAV) + dot(250, 196, 40, ORANGE)
    o += flat("M-5 292c40-40 80-50 120-20 30-36 70-40 100-6 40-30 90-20 130 16v30H-5z", LILAC)
    o += rect(-10, 300, 360, 150, INDIGO)
    o += p("M86 318c20-22 148-24 172 0-20 14-150 16-172 0z", PURPLE)
    o += rect(116, 246, 112, 62, CREAM) + rect(130, 204, 84, 42, CREAM) + rect(148, 172, 48, 32, CREAM)
    o += "".join(_arch(x, 306, 22, 44) for x in (124, 161, 198)) + "".join(_arch(x, 244, 16, 30) for x in (139, 164, 189)) + _arch(163, 203, 18, 22)
    o += p("M108 248c8 0 10-4 14-8h100c4 4 6 8 14 8zM122 206c8 0 10-4 14-8h72c4 4 6 8 14 8zM140 174c12-2 24-14 32-30 8 16 20 28 32 30z", COAL)
    o += flat("M116 330h112v40H116zM130 370h84v24h-84z", DEEP, 'opacity=".5"')
    o += waves([(20, 336), (258, 344), (60, 400), (220, 408), (140, 424)])
    o += stroke("M-5 28C80 60 240 60 345 22") + lantern(50, 62, .92) + lantern(128, 74, .72, GOLD) + lantern(208, 72, .8, PURPLE) + lantern(292, 58, 1)
    return o


def vietnam_3() -> str:
    """Night on Ha Long Bay."""
    o = sky(DEEP) + stars([(40, 50), (96, 96), (150, 40), (300, 40), (316, 130), (30, 150), (200, 90), (120, 160)])
    o += dot(236, 92, 40, GOLD) + dot(222, 82, 34, DEEP)
    o += karst(-60, 270, 190, 170, PURPLE) + karst(232, 270, 170, 140, PURPLE) + karst(110, 270, 110, 80, "#4a35a8", False)
    o += rect(-10, 268, 360, 190, INDIGO)
    o += stroke("M256 284h64M268 296h40M262 308h52", GOLD, 5, .8)
    o += p("M172 326V168c50 18 74 80 70 144zM160 316V196c-38 16-58 62-54 110z", ORANGE)
    o += stroke("M172 214c22 2 38 10 52 24M172 258c30 0 48 6 66 14M160 234c-16 4-28 10-38 20M160 276c-20 2-36 6-50 14") + stroke("M166 340V152")
    o += rect(96, 318, 150, 24, WHITE) + "".join(rect(x, 324, 12, 11, GOLD, True, 2) for x in range(106, 236, 21))
    o += p("M70 342h204c-10 34-40 48-102 48S80 376 70 342z", COAL)
    o += lantern(82, 320, .3, GOLD) + lantern(262, 320, .3, GOLD)
    o += waves([(12, 300), (276, 306), (10, 380), (280, 392), (40, 420), (200, 416)])
    return o


def vietnam_4() -> str:
    """A beach on Cat Ba, with the bay's islands behind."""
    o = sky("#fbd3c1") + dot(94, 104, 42, ORANGE) + rays(94, 104, 54, 70, ORANGE, 18) + cloud(216, 50, 1.1)
    o += karst(150, 236, 150, 130) + karst(262, 236, 130, 90, PURPLE) + karst(-40, 236, 110, 70, PURPLE)
    o += rect(-10, 234, 360, 130, INDIGO)
    o += p("M118 268h84c-6 16-18 20-42 20s-36-4-42-20z", ORANGE) + rect(136, 252, 46, 16, WHITE) + "".join(dot(x, 260, 3, INK) for x in (146, 159, 172)) + stroke("M160 252v-22l22 14-22 6")
    o += waves([(20, 262), (236, 282), (60, 306), (260, 314)])
    o += p("M-10 336c60-24 120 4 180-6s120-26 190-8v130H-10z", GOLD) + stroke("M-10 326c60-24 120 4 180-6s120-26 190-8", WHITE, 5)
    o += stroke("M112 424l28-128", INK, 6) + p("M48 312c20-58 120-84 172 8-20-8-34-4-42 4-14-14-34-16-46-8-14-14-34-14-44-4-12-8-26-8-40 0z", WHITE)
    o += p("M88 312c4-26 20-46 52-54 2 20 0 40-8 58-14-14-34-14-44-4zM178 324c8-8 22-12 42-4-16-34-46-58-80-62 18 14 34 38 38 66z", ORANGE)
    o += p("M170 398l84-12 40-44 12 8-38 52-92 12z", PURPLE) + stroke("M186 410l-6 20M256 402l8 22") + p("M24 402c10-14 26-14 34 0z", CREAM) + stroke("M34 401l4-8M48 401l-4-8")
    return o


def vietnam_5() -> str:
    """Back in Hanoi, with an evening free for pho."""
    o = sky(PURPLE) + rays(170, 210, 150, 210, "#7d5bd0", 20) + dot(170, 210, 138, ORANGE)
    o += lantern(44, 40, .8, GOLD) + lantern(296, 40, .8, GOLD)
    o += rect(-10, 348, 360, 100, GOLD)
    for x in (108, 164, 220):
        o += stroke(f"M{x} 176c-16-18 14-28 0-48s14-28 2-46", CREAM, 5, .9)
    o += p("M46 220h248c0 74-46 122-86 134h-76c-40-12-86-60-86-134z", WHITE)
    o += p("M62 262c36 12 180 12 216 0-2 10-5 18-8 26-44 10-156 10-200 0-3-8-6-16-8-26z", INDIGO) + stroke("M88 277l10 10 10-10 10 10 10-10 10 10 10-10 10 10 10-10 10 10 10-10 10 10 10-10 10 10 10-10 10 10", WHITE, 2.4)
    o += rect(124, 352, 92, 14, WHITE)
    o += f'<ellipse cx="170" cy="220" rx="124" ry="30" fill="{GOLD}" {LINE}/>'
    o += stroke("M84 222c18-12 30 10 48 0s30 10 46 0 28 10 44 0M96 234c18-10 30 8 48 0s30 8 46 0", WHITE, 5)
    o += p("M196 212c10-14 40-14 48 0-10 10-38 10-48 0z", "#e98a6d") + p("M118 208c-2-12 10-16 16-8 8-6 18 2 12 10-8 6-20 6-28-2z", PURPLE)
    o += dot(156, 236, 5, ORANGE) + dot(214, 232, 5, ORANGE)
    o += stroke("M150 214L286 98M166 220L304 116", INK, 7) + stroke("M150 214L286 98M166 220L304 116", COAL, 4)
    o += p("M34 400c0-10 48-10 48 0-4 14-44 14-48 0z", WHITE) + p("M44 398c6-10 24-10 28 0z", ORANGE)
    return o


def vietnam_6() -> str:
    """The Mua Caves steps and a rowboat below, in Ninh Binh."""
    o = sky(LAV) + dot(74, 86, 36, ORANGE) + cloud(226, 40, 1)
    o += karst(-50, 310, 160, 130, PURPLE) + karst(230, 310, 170, 150, PURPLE)
    o += p("M70 312c4-90 30-140 58-150 18-6 20-48 48-50 32 0 34 54 50 72 26 20 48 70 52 128z", LILAC)
    o += stroke("M160 312c40-14 50-28 22-40s-56-22-26-40 40-24 20-40-14-34 0-44", INK, 15) + stroke("M160 312c40-14 50-28 22-40s-56-22-26-40 40-24 20-40-14-34 0-44", WHITE, 10)
    o += stroke("M160 312c40-14 50-28 22-40s-56-22-26-40 40-24 20-40-14-34 0-44", INK, 10, .55).replace('stroke-linecap="round"', 'stroke-dasharray="1.6 6"')
    o += rect(162, 94, 30, 20, ORANGE) + p("M150 96c10-2 18-10 26-22 8 12 16 20 26 22z", COAL)
    o += rect(-10, 310, 360, 140, INDIGO)
    o += p("M-10 310h360v10c-40 8-70-4-120 2s-110 8-150 0-60 4-90 0z", GOLD)
    for x in range(4, 340, 24):
        o += stroke(f"M{x} 318c0-10-4-14-8-18M{x} 318c0-12 4-16 8-20", PURPLE, 3)
    o += person(196, 386, .95, WHITE, "cone") + person(142, 386, .95, ORANGE, "cone")
    o += p("M72 372c40 14 150 14 196 0-10 24-34 32-98 32s-88-8-98-32z", COAL) + stroke("M206 352l46 60M130 352l-46 60", INK, 4)
    for x, y in ((40, 420), (296, 404), (300, 356)):
        o += p(f"M{x - 20} {y}c8-7 32-7 40 0-8 7-32 7-40 0z", PURPLE)
    o += waves([(20, 350), (110, 426), (200, 424)])
    return o


def vietnam_7() -> str:
    o = sky(ORANGE) + dot(170, 276, 96, GOLD) + rays(170, 276, 112, 150, "#ff7a4d", 26)
    o += cloud(28, 70, 1.3, PEACH) + cloud(238, 196, 1.1, PEACH) + plane(170, 160, 1.12)
    o += karst(-50, 380, 200, 130, PURPLE) + karst(210, 380, 190, 150, PURPLE) + karst(110, 380, 140, 80)
    o += rect(-10, 378, 360, 80, INDIGO) + waves([(30, 402), (150, 416), (252, 398)])
    return o


def vietnam_8() -> str:
    """Packed: a bag, a hat and shoes to climb in."""
    o = sky(GOLD) + rays(170, 220, 150, 230, "#ffd48a", 22) + dot(170, 220, 132, ORANGE)
    o += rect(-10, 356, 360, 100, PURPLE)
    o += p("M108 196c0-60 124-60 124 0v140c0 22-10 30-30 30h-64c-20 0-30-8-30-30z", INDIGO) + p("M126 272h88v60c0 14-6 20-18 20h-52c-12 0-18-6-18-20z", LILAC) + stroke("M126 292h88M170 292v14")
    o += p("M140 156c0-34 60-34 60 0") + rect(130, 214, 80, 22, WHITE, True, 6) + stroke("M108 210c-20 4-26 30-24 70s8 50 24 54M232 210c20 4 26 30 24 70s-8 50-24 54", INK, 6)
    o += p("M96 158C130 146 156 116 170 92c14 24 40 54 74 66-40 14-108 14-148 0z", CREAM) + stroke("M118 158c30-10 44-30 52-56M222 158c-30-10-44-30-52-56M144 164c16-16 24-36 26-62M196 164c-16-16-24-36-26-62", INK, 1.8)
    for x in (34, 222):
        o += f'<g transform="translate({x} 372)">' + p("M4 0h34c2 18 20 24 40 28 8 2 10 8 10 16H0C0 28 2 14 4 0z", WHITE if x < 100 else CREAM) + p("M-4 44h96v12H-4z", ORANGE) + stroke("M34 12l12-4M42 20l12-6M52 26l10-6", INK, 3) + "</g>"
    return o


# ---------- Italy ----------

def italy_1() -> str:
    """The Pantheon at dusk."""
    o = sky("#fbd3c1") + dot(276, 82, 34, ORANGE) + cloud(24, 58, 1.1)
    o += p("M50 210c4-62 58-98 120-98s116 36 120 98z", LILAC) + stroke("M62 180h216M82 152h176M112 130h116") + rect(40, 208, 260, 130, CREAM)
    o += p("M30 214L170 146l140 68z", WHITE) + p("M66 206l104-48 104 48z", PEACH) + rect(28, 214, 284, 20, WHITE)
    for x in range(38, 300, 36):
        o += rect(x, 234, 16, 96, WHITE) + rect(x - 4, 234, 24, 8, WHITE)
    o += _arch(151, 330, 20, 74) + rect(18, 330, 304, 12, CREAM) + rect(6, 342, 328, 12, CREAM)
    o += rect(-10, 354, 360, 100, PURPLE) + stroke("M0 380h340M0 408h340M60 354l-30 90M130 354l-14 90M210 354l14 90M280 354l30 90", LILAC, 2, .7)
    o += person(66, 408, 1.1, ORANGE) + person(92, 410, 1.05, INDIGO)
    o += p("M210 398h92l-10 26h-72z", WHITE) + p("M222 398c0-20 12-30 34-30s34 10 34 30z", ICE) + stroke("M256 368v-26M256 350c-14-10-22 0-24 10M256 350c14-10 22 0 24 10", INDIGO, 4)
    return o


def italy_2() -> str:
    """The Colosseum."""
    o = sky(LAV) + rays(214, 128, 88, 118, "#f7a98c", 26) + dot(214, 128, 74, ORANGE)
    o += p("M20 340V166c30-22 84-32 136-32v36c40 2 62 8 84 18v30c34 4 60 14 82 26v96z", WHITE)
    o += p("M156 134v36c40 2 62 8 84 18v30c34 4 60 14 82 26", "none")
    o += stroke("M20 206c60-14 150-16 220-6M20 252c80-14 220-14 302 0M20 298c80-10 220-10 302 0")
    o += "".join(_arch(x, 200 - (i % 3), 15, 28) for i, x in enumerate((32, 60, 88, 116, 138)))
    o += "".join(_arch(30 + i * 27, 246 - (2 if 1 < i < 7 else 0), 16, 32) for i in range(8))
    o += "".join(_arch(30 + i * 27, 293 - (2 if 1 < i < 9 else 0), 17, 33) for i in range(11))
    o += "".join(_arch(30 + i * 27, 340, 18, 34) for i in range(11))
    o += rect(-10, 338, 360, 110, GOLD) + stroke("M0 372h60M100 384h70M220 368h90M30 418h80M190 424h100", "#e0a03c", 4)
    for x, h in ((302, 150), (330, 180)):
        o += stroke(f"M{x} 342v-{h - 40}", INK, 7) + p(f"M{x - 34} {342 - h + 44}c0-30 14-40 34-40s34 10 34 40c-14 10-54 10-68 0z", PURPLE)
    o += person(90, 406, 1.1, INDIGO) + person(118, 408, 1.1, ORANGE) + person(168, 398, .95, PURPLE) + person(50, 402, 1.05, WHITE)
    o += stroke("M54 360V326") + p("M54 326l22 8-22 8z", ORANGE)
    return o


def italy_3() -> str:
    """St. Peter's Basilica."""
    o = sky(INDIGO) + cloud(20, 60, 1.2, LAV) + cloud(246, 104, 1.1, LAV)
    o += dot(170, 156, 120, "#6359ee")
    o += rect(110, 176, 120, 46, WHITE) + "".join(_arch(x, 216, 11, 28) for x in range(119, 222, 18))
    o += p("M104 178c0-60 32-96 66-102 34 6 66 42 66 102z", ORANGE) + stroke("M170 76c-22 24-32 60-32 102M170 76c22 24 32 60 32 102M170 76v102")
    o += rect(158, 50, 24, 28, WHITE) + p("M156 50c4-10 8-16 14-18 6 2 10 8 14 18z", ORANGE) + stroke("M170 32V12M162 20h16", GOLD, 4)
    o += rect(40, 230, 260, 104, CREAM) + rect(34, 218, 272, 14, WHITE) + p("M116 232l54-28 54 28z", WHITE)
    for x in range(48, 292, 30):
        o += rect(x, 236, 9, 96, WHITE)
    o += "".join(_arch(x, 332, 14, 46) for x in (64, 94, 154 + 9, 230, 260)) + "".join(rect(x, 248, 12, 18, COAL, False, 2) for x in (65, 95, 125, 200, 231, 261))
    o += "".join(dot(x, 212, 4.5, WHITE, True) for x in range(48, 104, 18)) + "".join(dot(x, 212, 4.5, WHITE, True) for x in range(240, 300, 18))
    o += rect(-10, 332, 360, 120, PEACH) + stroke("M170 440L90 334M170 440l80-106M170 440L10 350M170 440l160-90", WHITE, 4)
    o += p("M-10 300h44v62h-44zM306 300h44v62h-44z", WHITE) + stroke("M4 300v62M18 300v62M320 300v62M334 300v62")
    o += p("M160 398l6-104h8l6 104z", COAL) + rect(150, 396, 40, 14, WHITE)
    o += person(86, 416, 1, PURPLE) + person(252, 412, 1, ORANGE) + person(276, 414, .95, WHITE)
    return o


def italy_4() -> str:
    """Florence at sunset, from Piazzale Michelangelo."""
    o = sky(ORANGE) + dot(70, 126, 52, GOLD) + rays(70, 126, 64, 86, GOLD, 20) + cloud(222, 38, 1.1, PEACH)
    o += p("M-10 250c60-50 110-46 160-20s120-40 200-10v60H-10z", PURPLE)
    o += rect(112, 128, 30, 146, WHITE) + stroke("M112 160h30M112 194h30M112 228h30") + "".join(_arch(121, y, 12, 20) for y in (156, 190, 224))
    o += rect(160, 208, 128, 66, WHITE) + p("M166 210c0-54 28-82 58-90 30 8 58 36 58 90z", "#d8431a") + stroke("M224 120c-18 24-26 54-26 90M224 120c18 24 26 54 26 90M224 120v90") + rect(214, 100, 20, 22, WHITE) + p("M212 100l12-18 12 18z", GOLD) + "".join(dot(x, 238, 8, COAL) for x in (184, 224, 264))
    for x, w, h, c in ((-10, 44, 46, CREAM), (34, 38, 62, PEACH), (72, 42, 44, WHITE), (288, 34, 60, PEACH), (320, 40, 44, CREAM), (140, 24, 40, PEACH)):
        o += rect(x, 288 - h, w, h, c) + p(f"M{x - 4} {290 - h}l{w / 2 + 4}-14 {w / 2 + 4} 14z", "#d8431a") + _arch(x + 7, 288 - h + 28, 9, 16) + _arch(x + w - 16, 288 - h + 28, 9, 16)
    o += rect(-10, 286, 360, 170, INDIGO)
    o += p("M-10 346v-34h360v34c-20 0-24 0-28 0-4-26-72-26-78 0h-28c-4-28-84-28-90 0H98c-4-26-74-26-80 0z", CREAM)
    for x, c in zip(range(30, 310, 40), (GOLD, WHITE, PEACH, GOLD, WHITE, PEACH, GOLD)):
        o += rect(x, 288, 40, 26, c) + p(f"M{x - 3} 290l23-13 23 13z", "#d8431a") + rect(x + 8, 296, 9, 11, COAL, False) + rect(x + 24, 296, 9, 11, COAL, False)
    o += waves([(20, 372), (130, 366), (250, 380), (70, 400), (200, 404)])
    o += p("M-10 440c40-34 90-30 130-14 60 20 140 0 240-10v40H-10z", PURPLE) + stroke("M306 424V330", INK, 6) + p("M306 340c-22 20-22 60 0 84 22-24 22-64 0-84z", COAL) + p("M276 360c-16 16-16 50 0 68 16-18 16-52 0-68z", COAL)
    return o


def italy_5() -> str:
    """A room at the Uffizi: Botticelli's shell on the wall."""
    o = sky(PURPLE) + stroke("M0 30h340M0 38h340", LILAC, 2, .5)
    o += rect(62, 60, 216, 196, GOLD, True, 3) + rect(78, 76, 184, 164, WHITE)
    o += rect(80, 78, 180, 100, ICE, False) + rect(80, 170, 180, 68, INDIGO, False) + waves([(92, 188), (190, 186), (100, 226), (196, 222)])
    from math import cos, pi, sin
    ribs = [(170 + 70 * cos(a), 214 - 82 * sin(a)) for a in (pi * (.08 + .105 * i) for i in range(9))]
    fan = "M170 220L%.0f %.0f" % ribs[0] + "".join("A13 13 0 0 0 %.0f %.0f" % r for r in ribs[1:]) + "z"
    o += p(fan, PEACH) + stroke("".join("M170 216L%.0f %.0f" % (170 + (x - 170) * .93, 216 + (y - 216) * .93) for x, y in ribs[1:-1])) + p("M146 212c-2 14 50 14 48 0l-24 8z", PEACH)
    for x, y in ((94, 100), (238, 98), (240, 142), (92, 146)):
        o += p(f"M{x} {y}c-8-2-8-10 0-10 0-8 10-8 10 0 8 0 8 8 0 10 0 8-10 8-10 0z", "#f58f73")
    o += rect(-10, 316, 360, 140, CREAM) + stroke("M-10 316h360M40 316L-10 372M120 316l-40 130M220 316l40 130M300 316l50 56", LILAC, 3)
    o += rect(-10, 304, 360, 12, WHITE)
    o += stroke("M60 384v-58M280 384v-58M60 340c50 30 170 30 220 0", INK, 5) + stroke("M62 340c50 28 166 28 216 0", ORANGE, 5) + dot(60, 324, 6, GOLD, True) + dot(280, 324, 6, GOLD, True)
    o += person(150, 422, 1.5, ORANGE) + person(192, 424, 1.5, INDIGO)
    return o


def italy_6() -> str:
    """A side canal in Venice."""
    o = sky(LAV) + dot(170, 96, 40, ORANGE)
    o += rect(142, 120, 26, 132, ORANGE) + p("M138 122h34l-17-46z", WHITE) + rect(168, 176, 40, 80, WHITE)
    o += p("M-10 440V30l116 50v306z", PEACH) + p("M350 440V20L234 76v310z", GOLD)
    for x, y, h in ((10, 150, 48), (46, 154, 44), (78, 158, 40), (10, 240, 50), (46, 238, 46), (78, 236, 42)):
        o += _arch(x, y, 20, h) + stroke(f"M{x - 3} {y + 3}h26", WHITE, 4)
    for x, y, h in ((310, 144, 50), (276, 150, 46), (246, 156, 40), (310, 236, 50), (276, 236, 46), (246, 236, 42)):
        o += _arch(x, y, 20, h, PURPLE) + stroke(f"M{x - 3} {y + 3}h26", WHITE, 4)
    o += p("M106 280c30-44 98-44 128 0v26c-30-40-98-40-128 0z", WHITE) + stroke("M118 270v20M144 256v20M170 250v22M196 256v20M222 270v20")
    o += flat("M106 306c30-40 98-40 128 0l116 90v60H-10v-60z", INDIGO) + stroke("M106 306c30-40 98-40 128 0M106 306L-10 392M234 306l116 86")
    o += p("M60 382c26 26 66 34 116 34s92-6 122-52c-6-2-10 2-14 8-20 22-60 26-108 26-46 0-80-4-100-20-6-4-12-4-16 4z", COAL)
    o += p("M126 400v-18c14-10 46-10 60 0v18z", ORANGE) + stroke("M298 364l12-16", GOLD, 5)
    o += person(238, 398, 1.35, WHITE) + stroke("M226 372h24M226 380h24", INDIGO, 4) + p("M224 332h30v-6h-7v-6h-16v6h-7z", GOLD) + stroke("M252 362l-44 70", INK, 5)
    o += waves([(130, 336), (176, 354), (10, 420), (260, 428)]) + stroke("M28 440V330", ORANGE, 9) + stroke("M28 420v-10M28 396v-10M28 372v-10M28 348v-10", WHITE, 9).replace('stroke-linecap="round"', "")
    return o


def italy_7() -> str:
    """The painted houses of Burano."""
    o = sky(ICE) + dot(270, 74, 34, ORANGE) + cloud(24, 46, 1.2)
    for x, w, h, c in ((-10, 74, 176, ORANGE), (64, 66, 146, GOLD), (130, 74, 190, INDIGO), (204, 62, 150, "#f58f73"), (266, 84, 180, PURPLE)):
        y = 300 - h
        o += rect(x, y, w, h, c) + p(f"M{x - 5} {y}h{w + 10}v-10h-{w + 10}z", "#d8431a")
        for wx in (x + 11, x + w - 27):
            for wy in (y + 22, y + 74):
                o += rect(wx, wy, 16, 26, WHITE) + rect(wx - 7, wy, 7, 26, "#3c7a5c") + rect(wx + 16, wy, 7, 26, "#3c7a5c")
        o += rect(x + w / 2 - 9, 262, 18, 38, WHITE)
    o += stroke("M64 208c22 14 44 14 66 0", INK, 2) + p("M76 213h12v16H76zM94 217h12v18H94zM111 214h10v14h-10z", WHITE)
    o += rect(-10, 298, 360, 14, CREAM) + rect(-10, 312, 360, 140, "#6fa3f7")
    for x, w, c in ((-10, 74, ORANGE), (64, 66, GOLD), (130, 74, INDIGO), (204, 62, "#f58f73"), (266, 84, PURPLE)):
        o += flat(f"M{x} 312h{w}v60c-10 10-20-8-{w / 2} 4s-{w / 4} 2-{w / 2} 0z", c, 'opacity=".45"')
    o += p("M80 366h176c-8 30-30 40-88 40s-80-12-88-40z", WHITE) + p("M80 366h176l-3 11H83z", ORANGE) + p("M124 366v-20h70l10 20z", INDIGO) + rect(134, 351, 22, 10, WHITE) + rect(164, 351, 22, 10, WHITE)
    o += stroke("M30 400v-84M44 408v-88", INK, 7) + waves([(20, 424), (262, 398), (150, 426), (276, 340)])
    return o


def italy_8() -> str:
    """A last coffee in Venice."""
    o = sky(PEACH) + dot(84, 112, 40, ORANGE) + plane(226, 96, .62, -16) + stroke("M22 158c40-4 80-14 118-34", WHITE, 4).replace("/>", ' stroke-dasharray="2 10"/>')
    o += rect(262, 176, 26, 100, ORANGE) + p("M258 178h34l-17-44z", WHITE) + rect(-10, 238, 60, 40, WHITE) + rect(50, 222, 50, 56, LILAC) + rect(288, 234, 62, 44, WHITE)
    o += "".join(_arch(x, 262, 9, 17) for x in (2, 22, 62, 80, 300, 322)) + rect(-10, 274, 360, 40, INDIGO) + waves([(16, 294), (240, 296)])
    o += rect(-10, 312, 360, 140, PURPLE) + stroke("M-10 312h360")
    o += f'<ellipse cx="164" cy="384" rx="126" ry="28" fill="{WHITE}" {LINE}/><ellipse cx="164" cy="378" rx="80" ry="15" fill="{LAV}" {LINE}/>'
    o += p("M236 270c50-10 56 62-14 66l2-16c36-4 34-42 10-34z", WHITE)
    o += p("M82 246h160c4 70-20 118-50 128h-58c-32-12-56-58-52-128z", WHITE) + p("M83 276h159c-1 10-3 20-5 28H87c-2-8-4-18-4-28z", ORANGE)
    o += f'<ellipse cx="162" cy="246" rx="80" ry="18" fill="{WHITE}" {LINE}/><ellipse cx="162" cy="248" rx="68" ry="12" fill="#6b3a22" {LINE}/>'
    o += stroke("M134 248c14-8 22 8 34 0s18 6 28 0", PEACH, 4)
    for x in (134, 164, 194):
        o += stroke(f"M{x} 214c-10-12 10-20 0-34s8-18 2-28", WHITE, 5)
    o += p("M232 376c18-20 52-14 56 6-16 14-44 12-56-6z", GOLD) + stroke("M248 368l4 20M264 367l2 20M42 400l40-10", INK, 3)
    return o


# ---------- Hawaii ----------

def hawaii_1() -> str:
    """First sunset at Waikiki."""
    o = sky(ORANGE) + rays(150, 262, 116, 330, "#ff7446", 18, True) + dot(150, 262, 96, GOLD)
    o += p("M210 262c10-30 30-34 44-50 8-10 18-6 24 2 10-6 18-4 26 4 14 10 26 30 50 34v10z", PURPLE)
    o += rect(-10, 260, 360, 110, INDIGO)
    o += stroke("M70 278h160M96 294h112M118 310h66M134 326h34", GOLD, 7)
    o += p("M-10 372c60-26 110-4 170-14s120-20 190-2v96H-10z", PEACH) + stroke("M-10 362c60-26 110-4 170-14s120-20 190-2", WHITE, 6)
    o += _palm(286, 420, 262, -20) + _palm(330, 430, 170, 6)
    for x, y in ((60, 420), (84, 408), (104, 418), (128, 404), (150, 412)):
        o += f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4" fill="#e7a98f"/>'
    o += stroke("M36 316v-26M36 290l20 22H36", INK, 3) + p("M20 318h36c-4 8-8 9-18 9s-14-1-18-9z", WHITE)
    return o


def hawaii_2() -> str:
    """The Diamond Head trail."""
    o = sky(LAV) + dot(82, 92, 42, ORANGE) + rays(82, 92, 54, 72, ORANGE, 18) + cloud(214, 44, 1.1)
    o += rect(-10, 214, 360, 60, INDIGO) + waves([(10, 234), (60, 252)])
    o += p("M60 300c10-50 40-70 66-104 12-14 20-8 30-20 14-16 26-6 38-12 16-10 28 2 40 4 20 6 26 20 44 30 40 24 60 60 80 102z", LILAC)
    o += stroke("M136 192c-4 30-14 50-30 80M176 172c0 34-4 60-14 90M214 170c6 34 8 60 6 90M252 190c8 26 18 46 24 70M290 220c8 16 16 30 24 40")
    o += p("M-10 300c80-22 260-24 360-6v160H-10z", PURPLE)
    o += p("M96 450C96 390 220 392 214 344c-4-24-40-20-30-44h24c-4 20 38 20 40 50 2 50-70 50-66 100z", GOLD)
    o += stroke("M100 434h84M106 418h84M120 402h88M150 388h78M184 372h60M208 356h40M204 340h34M188 326h34M184 312h24")
    o += person(146, 422, 1.5, ORANGE, "pack") + person(224, 366, 1, WHITE, "pack")
    for x, y in ((40, 392), (292, 408), (314, 346), (22, 340)):
        o += p(f"M{x} {y}c-20-6-22-22-20-30 10 4 16 10 20 20 0-14 2-24 8-34 8 10 8 24 4 34 8-8 16-10 24-10-2 12-12 20-26 22z", "#3c9a6c")
    return o


def hawaii_3() -> str:
    """The USS Arizona Memorial."""
    o = sky(ICE) + dot(250, 110, 38, ORANGE) + cloud(26, 60, 1.2) + cloud(110, 132, .8)
    o += p("M-10 252c50-40 90-34 130-14s110-30 240 0v20H-10z", LILAC) + rect(-10, 256, 360, 200, INDIGO)
    o += stroke("M170 206V84", INK, 4) + p("M170 86c22-10 34 10 60 0v36c-26 10-38-10-60 0z", WHITE) + stroke("M170 96c22-10 34 10 60 0M170 106c22-10 34 10 60 0M170 116c22-10 34 10 60 0", ORANGE, 4) + p("M170 86c10-4 18-3 26 0v18c-8-3-16-4-26 0z", INDIGO)
    o += p("M22 200c50 2 90 24 148 24s98-22 148-24v66c-50-2-90 4-148 4s-98-6-148-4z", WHITE)
    for i, x in enumerate((112, 134, 156, 178, 200, 222)):
        o += p(f"M{x - 5} 258v-{20 if i in (0, 5) else 16}h12v{20 if i in (0, 5) else 16}z", COAL)
    o += rect(44, 222, 30, 30, LILAC) + rect(266, 222, 30, 30, LILAC) + stroke("M54 222v30M64 222v30M276 222v30M286 222v30")
    for x in (50, 96, 142, 188, 234, 280):
        o += rect(x, 268, 12, 22, CREAM)
    o += flat("M22 296h296l-16 34H38z", DEEP, 'opacity=".5"')
    o += p("M94 368h150c-6 24-24 32-76 32s-68-8-74-32z", WHITE) + p("M120 368v-24h92l8 24z", ORANGE) + "".join(rect(x, 350, 14, 12, WHITE) for x in (130, 152, 174, 194))
    for x, y in ((40, 352), (292, 350), (60, 412), (278, 416)):
        o += "".join(f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="6" ry="4" fill="{c}"/>' for dx, dy, c in ((-6, 0, "#f58f73"), (6, 0, "#f58f73"), (0, -4, PEACH), (0, 4, PEACH)))
    return o + waves([(12, 320), (262, 326), (130, 424), (10, 384), (270, 384)])


def hawaii_4() -> str:
    """Makapuu lighthouse and the two islands off it."""
    o = sky("#fbd3c1") + dot(96, 84, 36, ORANGE) + cloud(20, 140, .9)
    o += rect(-10, 216, 360, 240, INDIGO) + p("M20 218c10-34 30-44 46-30 14 6 22 18 26 30z", PURPLE) + p("M92 218c8-14 22-18 32-10 8 2 12 6 14 10z", PURPLE)
    o += p("M350 100c-40 0-60 14-84 20-26 6-40 24-60 34-22 12-22 50-38 78-12 24-20 60-14 106h196z", LILAC)
    o += stroke("M218 168c-6 40-22 60-26 110M256 180c0 40-20 60-22 120M296 170c6 40-10 70-8 120M326 190c4 30-2 60 2 90")
    o += rect(222, 96, 38, 44, WHITE) + rect(216, 90, 50, 9, COAL) + rect(226, 68, 30, 22, GOLD) + p("M222 68c2-16 10-22 19-24 9 2 17 8 19 24z", ORANGE) + _arch(234, 140, 14, 26)
    o += flat("M226 76L60 40v56z", GOLD, 'opacity=".35"')
    o += waves([(14, 246), (80, 268), (20, 306), (96, 318)])
    o += p("M-10 450v-66c70-30 130-46 200-46s110 0 160-10v122z", "#3c9a6c") + p("M-10 420c80-34 140-44 210-46 60-2 100-6 150-16v34c-60 10-100 10-150 12-70 4-130 16-210 50z", COAL) + stroke("M10 424c60-24 120-34 180-36s110-6 150-14", GOLD, 4).replace("/>", ' stroke-dasharray="16 14"/>')
    o += '<g transform="translate(150 372) rotate(-6)">' + p("M-54 4c0-16 8-20 22-22l16-20h42l22 20c14 2 20 6 20 22z", ORANGE) + p("M-26-18l12-16h16v16zM8-34h16l18 16H8z", ICE) + dot(-28, 6, 10, WHITE, True) + dot(42, 6, 10, WHITE, True) + p("M-20-40h56v-6h-56z", PURPLE) + "</g>"
    return o


def hawaii_5() -> str:
    """Waimea Valley at dusk: the waterfall and luau torches."""
    o = sky(DEEP) + stars([(36, 46), (92, 84), (280, 100), (310, 40), (240, 36)]) + dot(72, 116, 30, GOLD)
    o += p("M-10 300V170c30-10 60 0 80 24 20-60 60-90 104-90s80 30 100 84c20-26 50-30 76-20v132z", "#2c6b52")
    o += p("M136 300V128c10-8 60-8 70 0v172z", WHITE) + stroke("M150 140v144M166 134v150M182 140v130M195 148v138", ICE, 4)
    o += p("M90 300c10-22 30-26 46-10v14zM252 304c-8-26-28-32-46-14v14z", COAL)
    o += f'<ellipse cx="170" cy="318" rx="140" ry="28" fill="{INDIGO}" {LINE}/>' + waves([(90, 316), (190, 326)])
    o += p("M-10 350c100-20 260-20 360 0v100H-10z", PURPLE)
    for x in (36, 304):
        o += stroke(f"M{x} 440V262", INK, 8) + stroke(f"M{x} 440V262", GOLD, 4) + p(f"M{x - 13} 238h26l-6 28h-14z", COAL) + dot(x, 214, 34, ORANGE).replace("/>", ' opacity=".25"/>') + p(f"M{x} 172c22 24 24 50 10 66h-20c-14-14-12-26-2-38 2 6 4 8 6 8 6-12 4-22 6-36z", ORANGE) + p(f"M{x} 206c10 12 10 24 4 32h-9c-7-8-3-16 1-20 1 3 2 4 2 4 3-5 2-10 2-16z", GOLD)
    for x, y, s, c in ((112, 398, 1.25, ORANGE), (236, 404, 1.05, "#f58f73")):
        o += f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<g transform="rotate({a})">' + p("M0-4c-18-10-16-36 0-38 16 2 18 28 0 38z", c) + "</g>" for a in range(0, 360, 72)) + stroke("M0 0L18-26", GOLD, 5) + dot(19, -28, 5, GOLD, True) + dot(0, 0, 6, DEEP) + "</g>"
    o += p("M160 440c-10-30 0-50 14-62 14 12 22 36 10 62zM60 444c-20-10-26-26-24-40 16 4 26 18 28 38z", "#3c9a6c")
    return o


def hawaii_6() -> str:
    """A free day, maybe under the water."""
    o = sky(LAV) + dot(262, 62, 30, ORANGE) + p("M76 104h74c-6 14-16 18-38 18s-30-4-36-18z", WHITE) + p("M114 100V34l44 60zM106 100V46L78 94z", ORANGE)
    o += p("M-10 122c28-14 56 14 84 0s56 14 84 0 56 14 84 0 56 14 108 0v330H-10z", INDIGO)
    o += flat("M60 130l-50 310h70l20-310zM200 130l30 310h70l-50-310z", WHITE, 'opacity=".1"')
    o += '<g transform="translate(172 246) rotate(-16)">' + p("M-28-44c-24-34-60-38-76-26 14 26 36 44 62 50zM34-46c20-20 40-22 50-14-6 16-20 26-38 30zM-36 40c-16 24-34 30-44 24 0-18 14-30 32-36zM40 40c10 18 24 22 32 16 0-14-10-24-22-28z", "#3c9a6c") + p("M-78 0c0-14 20-18 30-10v20c-10 8-30 4-30-10z", "#3c9a6c").replace("M-78", "M-88") + f'<ellipse cx="6" cy="0" rx="66" ry="48" fill="{GOLD}" {LINE}/>' + stroke("M-14-24h38l16 24-16 24h-38l-16-24zM-14-24l-14-14M24-24l12-14M40 0h32M24 24l12 14M-14 24l-14 14M-30 0h-30") + dot(-78, -4, 3, INK) + "</g>"
    for x, y, s, c in ((66, 336, 1, ORANGE), (276, 176, .8, ORANGE), (270, 342, 1.1, "#f58f73"), (54, 182, .7, GOLD)):
        o += f'<g transform="translate({x} {y}) scale({s})">' + p("M20 0l20-14v28z", c) + p("M-30 0c10-20 40-20 54 0-14 20-44 20-54 0z", c) + stroke("M-4-14v28M8-13v26", WHITE, 4) + dot(-18, -3, 3, INK) + "</g>"
    o += p("M-10 412c60-16 110 6 170-2s110-14 190 0v40H-10z", PEACH)
    o += stroke("M40 414v-34M40 396l-16-20M40 392l18-22M296 412v-44M296 392l-18-18M296 384l16-20M296 374l-8-22", "#f58f73", 9)
    o += p("M150 412c-4-12 8-14 10-4 4-12 16-6 10 4 10 4 2 14-6 8-6 8-16 2-14-8z", ORANGE)
    return o + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{WHITE}" stroke-width="2.4" opacity=".8"/>' for x, y, r in ((92, 218, 6), (100, 198, 4), (238, 300, 5), (246, 284, 3), (110, 320, 5)))


def hawaii_7() -> str:
    o = sky(ICE)
    for r, c in ((210, ORANGE), (192, GOLD), (174, "#6dc39a"), (156, INDIGO), (138, PURPLE)):
        o += dot(170, 330, r, c)
    o += dot(170, 330, 120, ICE) + cloud(10, 60, 1.1) + cloud(262, 96, .9) + plane(174, 120, 1.05)
    o += p("M-10 348c30-10 50-50 80-80 14-14 26-6 36 4 14-12 28-14 40-4 14 10 24 14 38 24 34 22 60 48 100 54 30 4 50 4 70 4z", "#3c9a6c") + stroke("M72 272c0 24-10 44-18 64M110 274c4 24 0 44-2 66M148 270c6 28 10 44 16 66M190 296c6 16 14 28 24 40")
    o += rect(-10, 346, 360, 110, INDIGO) + waves([(24, 368), (150, 376), (250, 366), (80, 404), (212, 412)])
    return o


def hawaii_8() -> str:
    """Beach things: a board, a hat and slippers in the sand."""
    o = sky(GOLD) + "".join(waves([(20 + (i % 3) * 110, 40 + i * 34)], "#e9a53f", .8) for i in range(12))
    o += p("M-10-10h360v60c-40 26-80-6-130 10s-90 6-130-8-60 14-100 4z", INDIGO) + stroke("M-10 66c40 10 60-18 100-4s80 24 130 8 90 16 130-10", WHITE, 7)
    o += '<g transform="translate(112 262) rotate(-14)">' + p("M0-172c44 40 58 100 52 180-4 60-20 110-52 134-32-24-48-74-52-134-6-80 8-140 52-180z", WHITE) + p("M-51 20c30 16 72 16 102 0-2 30-6 50-12 70-26 10-52 10-78 0-6-20-10-40-12-70z", ORANGE) + stroke("M0-172v314", INK, 3) + "</g>"
    o += '<g transform="translate(250 190)">' + f'<ellipse cx="0" cy="0" rx="68" ry="60" fill="{CREAM}" {LINE}/><ellipse cx="0" cy="0" rx="36" ry="32" fill="{WHITE}" {LINE}/><ellipse cx="0" cy="0" rx="36" ry="32" fill="none" stroke="{PURPLE}" stroke-width="9"/>' + stroke("M-56 0a56 49 0 0 0 112 0", "#cbbf9f", 2) + "</g>"
    for x, r in ((232, -10), (284, 12)):
        o += f'<g transform="translate({x} 356) rotate({r})">' + p("M0-46c22 0 24 26 20 44-4 20 0 48-18 50-22 0-18-28-22-50-4-20-2-44 20-44z", PURPLE) + stroke("M0-22c-10 4-16 12-18 24M0-22c10 4 16 12 18 24", GOLD, 6) + dot(0, -24, 4, GOLD) + "</g>"
    o += p("M34 88c14-14 34-4 30 14 16 6 10 28-8 24-6 16-28 10-26-6-18 0-20-22-4-26-2-4 2-8 8-6z", "#f58f73")
    return o


# ---------- Iceland ----------

def _peak(x, base, w, h, fill=LILAC) -> str:
    t = x + w * .5
    y = base - h
    return p(f"M{x} {base}L{t} {y}l{w * .5} {h}z", fill) + p(f"M{t} {y}l{w * .16} {h * .32}-{w * .07} {h * .04}-{w * .06}-{h * .06}-{w * .06} {h * .1}-{w * .06}-{h * .08}-{w * .07} {h * .02}z", WHITE)


def iceland_1() -> str:
    """The Blue Lagoon."""
    o = sky(LAV) + dot(250, 90, 36, ORANGE) + _peak(-30, 210, 170, 90) + _peak(90, 210, 150, 70, PURPLE)
    o += p("M-10 226c20-30 50-32 70-14 16-20 44-16 58 2 20-22 50-20 66 0 20-20 50-16 66 2 20-22 60-22 110 6v20H-10z", COAL)
    o += rect(-10, 226, 360, 230, "#8fb4ff") + stroke("M-10 226h360")
    for x in (58, 128, 204, 280):
        o += stroke(f"M{x} 226c-22-24 20-36 0-62s18-34 4-56", WHITE, 9, .85)
    for x, y, s, c in ((118, 330, 1.55, ORANGE), (226, 300, 1.15, PURPLE)):
        o += f'<g transform="translate({x} {y}) scale({s})">' + dot(0, -24, 13, WHITE, True) + p("M-14-28c0-22 28-22 28 0z", c) + dot(0, -46, 5, WHITE, True) + stroke("M-5-23c2 2 3 2 4 0M3-23c2 2 3 2 4 0M-4-17c3 3 6 3 8 0", INK, 1.8) + p("M-26 2c4-14 14-14 26-14s22 0 26 14z", PEACH) + stroke("M-40 3c12-6 18 5 28 0s18 5 28 0 16 4 24 0", WHITE, 3.4) + "</g>"
    o += waves([(20, 264), (250, 256), (20, 380), (180, 372), (264, 350)])
    o += p("M-10 450v-36c20-30 54-34 74-14 20-18 48-12 60 10 24-14 46-6 56 14 30-22 60-16 74 0 26-24 60-20 96-6v32z", COAL)
    return o


def iceland_2() -> str:
    """Strokkur erupting, at Geysir."""
    o = sky(LAV) + dot(74, 100, 38, ORANGE) + _peak(196, 306, 190, 120) + _peak(-60, 306, 180, 90, PURPLE)
    o += p("M150 318c4-80 0-140-10-190-30 6-44-24-24-38-14-26 18-44 32-28 8-26 48-24 50 4 24-10 42 16 26 34 16 16-2 42-26 32-8 50-8 110-4 186z", WHITE)
    o += stroke("M166 306c2-70 0-120-8-166M180 306c-2-70 2-120 8-170M150 84c8-10 18-6 22 2M190 92c8-8 18-2 18 6", ICE, 5)
    for x, y in ((112, 150), (100, 182), (232, 156), (244, 190), (118, 214), (226, 222)):
        o += p(f"M{x} {y}c-6 8-6 14 0 14s6-6 0-14z", "#8fb4ff")
    o += rect(-10, 304, 360, 150, GOLD) + p("M-10 304h360v14c-60 10-80-6-140 0s-140 10-220-2z", "#3c9a6c")
    o += f'<ellipse cx="172" cy="338" rx="104" ry="26" fill="{WHITE}" {LINE}/><ellipse cx="172" cy="334" rx="74" ry="16" fill="#8fb4ff" {LINE}/>'+ flat("M151 318h42c0 12 6 16 12 20-20 6-46 6-66 0 6-4 12-8 12-20z", WHITE)
    o += stroke("M-10 392h360", INK, 3) + stroke("M20 392v18M100 392v18M180 392v18M260 392v18M330 392v18", INK, 4)
    return o + person(66, 426, 1.35, ORANGE, "pack") + person(98, 428, 1.3, INDIGO) + person(270, 426, 1.35, PURPLE, "pack") + stroke("M278 372l14-26", INK, 5)


def iceland_3() -> str:
    """Hallgrimskirkja, over the painted roofs of Reykjavik."""
    o = sky(INDIGO) + dot(272, 88, 36, ORANGE) + cloud(20, 70, 1.1, LAV) + cloud(236, 150, .9, LAV)
    o += p("M148 330V96l22-58 22 58v234z", WHITE) + stroke("M170 38V16M163 23h14", GOLD, 4)
    left = right = ""
    for i in range(7):
        x, y = 148 - (i + 1) * 14, 128 + i * 26
        left += p(f"M{x} 330V{y}l14-10V330z", CREAM if i % 2 else WHITE)
        right += p(f"M{340 - x} 330V{y}l-14-10V330z", CREAM if i % 2 else WHITE)
    o += left + right + stroke("M160 96v230M180 96v230M170 60v40")
    o += dot(170, 122, 13, GOLD, True) + stroke("M170 122v-8M170 122l6 3") + _arch(159, 176, 22, 36) + _arch(156, 330, 28, 62)
    for x, w, h, c, r in ((-16, 74, 70, ORANGE, COAL), (58, 66, 54, WHITE, PURPLE), (124, 74, 66, GOLD, "#d8431a"), (198, 66, 56, "#f58f73", COAL), (264, 86, 74, WHITE, "#d8431a")):
        y = 404 - h
        o += rect(x, y, w, h + 60, c) + p(f"M{x - 6} {y + 2}L{x + w / 2} {y - 34}l{w / 2 + 6} 36z", r)
        o += "".join(rect(wx, y + 16, 15, 18, ICE) + stroke(f"M{wx + 7.5} {y + 16}v18M{wx} {y + 25}h15", INK, 2) for wx in (x + 12, x + w - 27))
    return o + rect(-10, 418, 360, 30, PURPLE) + person(80, 436, 1, INDIGO) + person(250, 436, 1, ORANGE)


def iceland_4() -> str:
    """Skogafoss, with its rainbow."""
    o = sky("#fbd3c1") + dot(58, 66, 30, ORANGE) + cloud(236, 26, 1)
    o += p("M-10 354V120c30-14 60-10 90-4l30 12v226zM350 354V104c-30-10-60-4-90 6l-30 16v228z", COAL)
    o += p("M-10 122c30-14 60-10 90-4l30 12-14 14c-30-8-60-8-106 0zM350 106c-30-10-60-4-90 6l-30 16 12 14c30-10 70-14 108-8z", "#3c9a6c")
    o += stroke("M20 160v90M52 156v60M78 170v120M270 160v80M300 150v130M324 160v60", LILAC, 3, .6)
    o += p("M108 354V132c20-10 104-12 124-4v226z", WHITE) + stroke("M124 144v180M142 138v170M160 142v190M178 136v176M196 140v188M214 138v170", "#a9c0ff", 5)
    for r, c in ((128, ORANGE), (120, GOLD), (112, "#6dc39a"), (104, INDIGO), (96, PURPLE)):
        o += f'<path d="M{216 - r} 356a{r} {r} 0 0 1 {2 * r} 0" fill="none" stroke="{c}" stroke-width="8.5" opacity=".92"/>'
    o += rect(-10, 352, 360, 100, "#8fb4ff")
    o += p("M70 356c8-20 26-20 34-8 8-18 32-18 40-2 10-16 34-14 40 2 12-14 32-10 38 4 14-10 30-4 34 8-40 12-150 12-186-4z", WHITE)
    o += p("M-10 450v-60c40-14 70-2 110 14s60 30 80 46zM350 450v-70c-30-6-60 4-84 24-20 16-30 30-36 46z", "#3c9a6c") + waves([(130, 392), (190, 408), (150, 428)])
    return o + person(58, 420, 1.35, ORANGE, "pack") + stroke("M66 382l16-18M50 382l-14-18", INK, 5)


def iceland_5() -> str:
    """Out on Solheimajokull, roped and helmeted."""
    o = sky(INDIGO) + dot(80, 82, 34, ORANGE) + _peak(150, 230, 230, 170) + _peak(-40, 230, 190, 120, PURPLE)
    o += p("M-10 240l40-24 30 14 40-26 34 20 40-18 36 22 44-20 34 16 62-20v250H-10z", WHITE)
    o += p("M-10 290c30-14 60-10 96-22-24 22-56 30-96 34zM110 286c40-4 70-20 104-22-20 20-60 32-104 22zM236 270c40-2 70-16 114-18v14c-40 14-74 18-114 4z", ICE)
    o += p("M-10 380c50-26 90-6 140-22s90-6 130-20 60-10 90-14v130H-10z", LAV) + p("M20 440c20-30 60-34 110-42-30 20-60 30-84 56H12zM176 432c40-24 90-22 150-46-36 34-90 40-128 68h-30z", INDIGO)
    o += stroke("M76 344C110 366 130 352 164 336s60 0 92-14", ORANGE, 4)
    for x, y, c in ((72, 370, ORANGE), (164, 356, GOLD), (256, 342, PURPLE)):
        o += person(x, y, 1.25, c, "pack") + p(f"M{x - 10} {y - 60}c0-16 23-16 23 0z", ORANGE if c != ORANGE else INDIGO) + stroke(f"M{x + 14} {y - 34}l14 34M{x + 8} {y - 36}h16", INK, 4) + stroke(f"M{x - 10} {y}h8M{x + 4} {y}h9", INK, 5)
    return o


def iceland_6() -> str:
    """The road back to the airport, by 4x4."""
    o = sky(LAV) + rays(170, 214, 92, 128, "#f7a98c", 17, True) + dot(170, 214, 80, ORANGE) + plane(224, 78, .6, -14) + cloud(20, 76, 1)
    o += _peak(-50, 246, 200, 150) + _peak(200, 246, 210, 170) + p("M-10 246h360v210H-10z", "#3c9a6c")
    o += p("M150 246h40l130 204H20z", COAL) + stroke("M170 256v14M170 284v18M170 416v24", GOLD, 7)
    for x, y, s in ((38, 306, 1), (300, 300, .9), (22, 380, 1.3)):
        o += f'<g transform="translate({x} {y}) scale({s})">' + stroke("M-10 14v-10M10 14v-10", INK, 4) + p("M-20 0c-6-16 8-20 14-14 6-8 20-4 20 4 10 2 8 14-2 14h-26z", WHITE) + dot(-20, -6, 6, COAL) + "</g>"
    o += '<g transform="translate(170 366)">' + rect(-52, 26, 22, 24, INK, True, 4) + rect(30, 26, 22, 24, INK, True, 4) + p("M-46-20l12-38h68l12 38z", ORANGE) + p("M-36-22l8-28h56l8 28z", ICE) + rect(-60, -22, 120, 52, ORANGE, True, 8) + rect(-36, -64, 72, 8, PURPLE) + rect(-30, -78, 26, 14, GOLD) + rect(0, -76, 28, 12, INDIGO) + rect(-54, -8, 16, 14, GOLD) + rect(38, -8, 16, 14, GOLD) + rect(-24, 6, 48, 14, WHITE) + stroke("M-60 30h120", INK, 5) + "</g>"
    return o


# What each day's drawing shows, for people who can't see it.
ALT = {
    "vietnam": ["Temple of Literature pavilion", "Turtle Tower and lanterns", "Sailboat on Ha Long Bay at night",
                "Beach on Cat Ba Island", "Bowl of pho in Hanoi", "Mua Caves steps above a rowboat", "Plane over limestone hills"],
    "italy": ["The Pantheon", "The Colosseum", "St. Peter’s Basilica", "Florence at sunset", "Shell painting at the Uffizi",
              "Gondola on a Venice canal", "Painted houses in Burano", "Coffee cup and a plane over Venice"],
    "hawaii": ["Sunset at Waikiki", "Hikers on the Diamond Head trail", "USS Arizona Memorial", "Makapuu Lighthouse and a car",
               "Waimea waterfall and luau torches", "Sea turtle and fish", "Plane and rainbow over Oahu"],
    "iceland": ["Bathers in the Blue Lagoon", "Geyser erupting", "Hallgrimskirkja church", "Skogafoss waterfall and rainbow",
                "Hikers on a glacier", "Car on the road to the airport"],
}


def scene(slug: str, day: int) -> str:
    return globals()[f"{slug}_{day}"]()
