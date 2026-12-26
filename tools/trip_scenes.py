"""Line drawings for the sample itinerary pages, in the home page's style:
ink lines, one orange accent, indigo water. All 540x330, drawn here."""

INK, ORANGE, INDIGO, PURPLE = "#0a0908", "#f0501e", "#5046e5", "#6b46c1"
LAV, LILAC, PEACH, CREAM, WHITE = "#e6dcf7", "#cdbcec", "#fbe3d8", "#f5f1ea", "#ffffff"
LINE = f'stroke="{INK}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'


def _arch(x: float, base: float, w: float, h: float, fill: str = INK) -> str:
    r = w / 2
    return f'<path d="M{x} {base}V{base - h + r}a{r} {r} 0 0 1 {w} 0V{base}z" fill="{fill}"/>'


def _ripples(points: list[tuple[int, int]]) -> str:
    d = "".join(f"M{x} {y}c12-6 22 6 34 0s22 6 34 0" for x, y in points)
    return f'<path d="{d}" fill="none" stroke="{WHITE}" stroke-width="2.4" stroke-linecap="round" opacity=".75"/>'


def italy() -> str:
    out = [f'<rect width="540" height="330" fill="{PEACH}"/><circle cx="238" cy="70" r="30" fill="{ORANGE}"/>']
    # The Colosseum, with its broken outer wall.
    out.append(f'<path d="M26 226V116c40-14 96-14 128-6v30h18v24h20v62z" fill="{WHITE}" {LINE}/>')
    out.append(f'<path d="M26 152h146M26 190h166" fill="none" {LINE}/>')
    for i in range(5):
        out.append(_arch(36 + i * 24, 146, 13, 24))
    for i in range(6):
        out.append(_arch(36 + i * 24, 184, 13, 24))
    for i in range(6):
        out.append(_arch(36 + i * 25, 224, 14, 26))
    # Florence: the dome and the bell tower.
    out.append(f'<path d="M318 226V116h28v110z" fill="{CREAM}" {LINE}/><path d="M318 140h28M318 166h28M318 194h28" fill="none" {LINE}/>')
    out.append(_arch(327, 137, 10, 15) + _arch(327, 163, 10, 15) + _arch(327, 190, 10, 15))
    out.append(f'<path d="M210 226v-54h96v54z" fill="{CREAM}" {LINE}/>')
    out.append(f'<path d="M218 172c0-38 18-58 40-62 22 4 40 24 40 62z" fill="{ORANGE}" {LINE}/>')
    out.append(f'<path d="M258 110c-10 16-14 38-14 62M258 110c10 16 14 38 14 62M258 110V94M252 94h12" fill="none" {LINE}/>')
    out.append(f'<circle cx="232" cy="198" r="7" fill="{INK}"/><circle cx="258" cy="198" r="7" fill="{INK}"/><circle cx="284" cy="198" r="7" fill="{INK}"/>')
    # Venice: a tall bell tower and houses on the canal.
    out.append(f'<path d="M388 226V102h30v124z" fill="{ORANGE}" {LINE}/><path d="M384 102h38l-19-46z" fill="{WHITE}" {LINE}/>')
    out.append(_arch(394, 122, 7, 13, WHITE) + _arch(405, 122, 7, 13, WHITE))
    out.append(f'<path d="M424 226v-76h50v76z" fill="{LILAC}" {LINE}/><path d="M474 226v-98h54v98z" fill="{WHITE}" {LINE}/>')
    for x, y in ((433, 178), (453, 178), (433, 210), (453, 210)):
        out.append(_arch(x, y, 11, 20))
    for x, y in ((484, 158), (506, 158), (484, 188), (506, 188), (484, 218), (506, 218)):
        out.append(_arch(x, y, 11, 20))
    out.append(f'<path d="M0 226h540v104H0z" fill="{INDIGO}"/><path d="M0 226h540" fill="none" {LINE}/>')
    # A gondola.
    out.append(f'<path d="M150 262c20 24 60 30 116 30s104-8 122-38c-4 0-8 2-10 6-14 14-54 18-112 18-50 0-88-4-104-18-2-4-8-4-12 2z" fill="#1a1714" {LINE}/>')
    out.append(f'<path d="M222 278v-14h52v14z" fill="{ORANGE}" {LINE}/>')
    out.append(f'<path d="M334 270v-32M334 246l-14 10M334 246l12 10M300 306l52-72" fill="none" {LINE}/><circle cx="334" cy="230" r="7" fill="{WHITE}" {LINE}/>')
    out.append(_ripples([(36, 258), (430, 268), (70, 308), (410, 312)]))
    return "".join(out)


def _palm(x: int, base: int, h: int, lean: int) -> str:
    tx, ty = x + lean, base - h
    trunk = f'<path d="M{x - 7} {base}C{x - 4} {base - h * .5} {tx - 8} {ty + 40} {tx - 3} {ty}h6C{tx + 2} {ty + 40} {x + 8} {base - h * .5} {x + 9} {base}z" fill="{CREAM}" {LINE}/>'
    leaves = ""
    for dx, dy, cx, cy in ((-62, 26, -34, -30), (-46, 56, -40, 4), (60, 22, 32, -32), (48, 54, 40, 2), (-14, -40, -24, -22), (34, -30, 10, -32)):
        leaves += (f'<path d="M{tx} {ty}Q{tx + cx} {ty + cy} {tx + dx} {ty + dy}Q{tx + cx * .55} {ty + cy * .3 + 12} {tx} {ty}z" fill="{PURPLE}" {LINE}/>')
    return trunk + leaves + f'<circle cx="{tx - 5}" cy="{ty + 7}" r="6" fill="{ORANGE}" {LINE}/><circle cx="{tx + 7}" cy="{ty + 8}" r="6" fill="{ORANGE}" {LINE}/>'


def hawaii() -> str:
    out = [f'<rect width="540" height="330" fill="{LAV}"/><circle cx="318" cy="96" r="36" fill="{ORANGE}"/>']
    # Diamond Head.
    out.append(f'<path d="M0 206v-46c24-8 40-34 62-52 14-10 24-6 34 2 14-10 26-14 38-6 12 10 22 12 36 20 30 16 52 52 98 66 26 8 50 12 74 16z" fill="{LILAC}" {LINE}/>')
    out.append(f'<path d="M64 110c0 22-10 40-16 66M98 112c4 24-4 44-4 72M134 106c4 28 6 48 14 76M172 126c6 20 16 38 30 58" fill="none" {LINE}/>')
    out.append(f'<path d="M0 206h540v124H0z" fill="{INDIGO}"/><path d="M0 206h540" fill="none" {LINE}/>')
    # A breaking wave with a surfer on it.
    out.append(f'<path d="M-6 296c56 0 94-26 130-50 26-20 66-18 80 6-20-8-36-2-38 12-2 18 22 26 60 28 40 2 70 0 104 4 34 6 60 20 76 42H-6z" fill="{WHITE}" {LINE}/>')
    out.append(f'<path d="M84 292c26-6 44-18 58-32M112 300c18-4 30-10 40-18M196 306c30 4 70 0 100 2" fill="none" {LINE}/>')
    out.append(f'<path d="M206 262c34-18 70-24 104-20-24 18-62 32-96 30-8 0-12-6-8-10z" fill="{ORANGE}" {LINE}/>')
    out.append(f'<path d="M244 254l12-22 20 16M256 232l10-22M266 210l-24 8M266 210l22 12" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="271" cy="198" r="8" fill="{INK}"/>')
    # The beach and two palms.
    out.append(f'<path d="M540 246c-60 0-110 14-140 44-12 12-18 26-20 40h160z" fill="{PEACH}" {LINE}/>')
    out.append(_palm(500, 280, 176, -36) + _palm(440, 304, 120, 14))
    out.append(_ripples([(340, 224), (20, 232), (300, 262)]))
    return "".join(out)


def iceland() -> str:
    out = [f'<rect width="540" height="330" fill="{LAV}"/><circle cx="452" cy="70" r="30" fill="{ORANGE}"/>']
    # Snowy peaks and a glacier running down between them.
    out.append(f'<path d="M120 226L214 74l40 52 34-44 92 144z" fill="{LILAC}" {LINE}/>')
    out.append(f'<path d="M214 74l40 52 34-44 24 38-14 10-10-10-14 18-16-6-14 14-12-10-16 14-10-14-18 12-6-12z" fill="{WHITE}" {LINE}/>')
    out.append(f'<path d="M246 142c-2 26-22 46-34 84h84c-8-36-26-54-24-84z" fill="{WHITE}" {LINE}/>')
    out.append(f'<path d="M244 176c12 6 22 6 34 0M234 200c18 8 36 8 52 0" fill="none" {LINE}/>')
    # A cliff with a waterfall.
    out.append(f'<path d="M0 226V104h54l12 10h52l14 14v98z" fill="#1a1714" {LINE}/>')
    out.append(f'<path d="M66 114h34v112H66z" fill="{WHITE}" {LINE}/><path d="M76 122v84M84 130v84M92 122v78" fill="none" stroke="{LILAC}" stroke-width="3" stroke-linecap="round"/>')
    out.append(f'<path d="M0 104c18-8 40-8 54 0l12 10H0z" fill="{PURPLE}" {LINE}/><path d="M100 114h18l14 14h-32z" fill="{PURPLE}" {LINE}/>')
    # The church on the hill at Vik.
    out.append(f'<path d="M318 226c24-34 66-40 100-28 24 8 40 18 54 28z" fill="{PURPLE}" {LINE}/>')
    out.append(f'<path d="M368 194v-30h44v30z" fill="{WHITE}" {LINE}/><path d="M362 166l28-20 28 20z" fill="{ORANGE}" {LINE}/>')
    out.append(f'<path d="M350 194v-44h20v44z" fill="{WHITE}" {LINE}/><path d="M346 150l14-34 14 34z" fill="{ORANGE}" {LINE}/>')
    out.append(_arch(356, 178, 8, 13) + _arch(380, 184, 8, 13) + _arch(396, 184, 8, 13))
    # The sea, the black beach and the sea stacks.
    out.append(f'<path d="M0 226h540v104H0z" fill="{INDIGO}"/><path d="M0 226h540" fill="none" {LINE}/>')
    out.append(f'<path d="M448 258l12-62 12 24 8-46 14 40 10-22 16 66z" fill="#1a1714" {LINE}/><path d="M400 262l8-34 10 12 6 22z" fill="#1a1714" {LINE}/>')
    out.append(f'<path d="M0 330v-52c60-12 120 4 180 14s120 14 180 38z" fill="#1a1714" {LINE}/><path d="M0 268c62-12 124 4 184 14 66 12 128 16 190 44" fill="none" stroke="{WHITE}" stroke-width="4" stroke-linecap="round"/>')
    out.append(_ripples([(190, 250), (290, 258), (440, 290), (350, 292)]))
    return "".join(out)
