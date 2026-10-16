"""Section artwork for the Masryef home page (pages 08.01 to 08.10 and the website).

Shared by tools/build_section_boards.py (Figma boards) and tools/build_site_art.py (public/art).
Every SVG is drawn at its final size (width == viewBox) because Figma's HTML importer ignores
viewBox scaling; the site exporter adds xmlns and lets CSS scale the files.
"""
import math
import random
import re

import sectionart as A

def svg(w, h, body, defs="", extra=""):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true"{extra}>'
            + (f"<defs>{defs}</defs>" if defs else "") + body + "</svg>")


def stops(*s):
    return "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in s)


def art_s01_globe():
    """The hero's globe continues below the fold: same centre, radius and tilt as the B2 hero
    (cx 1110, cy 834, r 404, facing 34 S, 100 E), so its lower half sits under the credentials."""
    W, H = 1440, 248
    g = A.Globe(1110, 834 - 860, 404, -34, 100)
    near, far = g.dots(1.05, (0, 0, W, H), 1.25, bins=2, key=lambda x, y, z: 0 if z > 0.55 else 0.99)
    defs = (f'<radialGradient id="s01g" cx=".5" cy=".5" r=".5">{stops((0, "#12234F", 1), (0.86, "#0A1636", 1), (1, "#0A1636", 1))}</radialGradient>'
            f'<linearGradient id="s01f" x1="0" y1="0" x2="0" y2="1">{stops((0, "#07112A", 0), (0.55, "#07112A", 0.35), (1, "#07112A", 0.85))}</linearGradient>')
    body = (f'<circle cx="1110" cy="-26" r="404" fill="url(#s01g)"/>'
            f'<circle cx="1110" cy="-26" r="404" fill="none" stroke="#2C4A8A" stroke-opacity=".55" stroke-width="1"/>'
            f'<path d="{far}" fill="#4F6FB0" fill-opacity=".5"/><path d="{near}" fill="#6F8FD0" fill-opacity=".62"/>'
            f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#s01f)"/>')
    return svg(W, H, body, defs)


def art_stage(w, h):
    """Pale morning horizon at the foot of every service stage."""
    y0 = h - 34
    peak = h - 96
    body = (f'<path d="M0 {h}L0 {y0}Q{w / 2:.0f} {peak} {w} {y0}L{w} {h}Z" fill="#E8EFFA"/>'
            f'<path d="M0 {y0}Q{w / 2:.0f} {peak} {w} {y0}" fill="none" stroke="#C9D5EA" stroke-width="1.2"/>'
            f'<circle cx="{w * .78:.0f}" cy="{peak + 22}" r="38" fill="url(#sg{w}{h})"/>')
    defs = f'<radialGradient id="sg{w}{h}" cx=".5" cy=".5" r=".5">{stops((0, "#F49830", .22), (1, "#F49830", 0))}</radialGradient>'
    return f'<span class="stage__arc">{svg(w, h, body, defs)}</span>'


def art_seal():
    s = 76
    c = s / 2
    ticks = "".join(
        f'<circle cx="{c + 31 * math.cos(a):.1f}" cy="{c + 31 * math.sin(a):.1f}" r="1.1" fill="#FFFFFF" fill-opacity=".7"/>'
        for a in [i * 2 * math.pi / 36 for i in range(36)])
    arc = A.scale_path(A.ARC_D, 40 / 873, 0, 0)
    # place the arc mark centred (arc box ~ 40 x 8.7 after scaling)
    arc_tx = re.sub(r"(-?\d+\.\d+) (-?\d+\.\d+)", lambda m: f"{float(m.group(1)) + c - 20:.2f} {float(m.group(2)) + c - 12:.2f}", arc)
    body = (f'<circle cx="{c}" cy="{c}" r="{c}" fill="#F49830"/>'
            f'<circle cx="{c}" cy="{c}" r="{c - 3}" fill="none" stroke="#FFFFFF" stroke-opacity=".55" stroke-width="1"/>'
            f'{ticks}<path d="{arc_tx}" fill="#FFFFFF"/>'
            f'<path d="M{c - 8} {c + 7}l5 5 11-11" fill="none" stroke="#0B1838" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(s, s, body)


def art_sig(i):
    d = ["M4 20C10 6 14 4 16 12S20 26 26 14 34 4 38 14 44 22 50 12 60 8 64 16 72 18 78 10 86 12 96 16",
         "M4 18C8 10 14 8 18 16S26 22 30 10 40 6 42 18 50 24 58 12 66 6 70 14 80 20 88 14 96 10"][i]
    return svg(104, 28, f'<path d="{d}" fill="none" stroke="#0B1838" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>')


def art_org():
    """Shariah governance chart, centred in a 358 x 300 stage."""
    oy = 34
    n = []

    def node(x, y, w, label, cls=""):
        n.append(f'<span class="node {cls}" style="left:{x}px;top:{y + oy}px;width:{w}px;justify-content:center">{label}</span>')

    node(114, 22, 130, "Board of directors", "node--dark")
    node(28, 94, 148, "Shariah Committee", "node--key")
    node(196, 94, 134, "Management")
    xs = [16, 100, 184, 268]
    for x, lab in zip(xs, ["Review", "Compliance", "Risk", "Audit"]):
        node(x, 166, 76, lab)
    L = "#9AA8C2"
    lines = (f'<path d="M179 {52 + oy}V{73 + oy}M102 {73 + oy}H263M102 {73 + oy}V{94 + oy}M263 {73 + oy}V{94 + oy}'
             f'M102 {124 + oy}V{145 + oy}M54 {145 + oy}H138M54 {145 + oy}V{166 + oy}M138 {145 + oy}V{166 + oy}'
             f'M263 {124 + oy}V{145 + oy}M222 {145 + oy}H306M222 {145 + oy}V{166 + oy}M306 {145 + oy}V{166 + oy}" '
             f'fill="none" stroke="{L}" stroke-width="1.2"/>')
    cap = f'<span class="t-micro" style="position:absolute;left:16px;top:16px;color:#5F6B85">Shariah governance framework</span>'
    return f'<span class="org">{svg(358, 300, lines)}</span>{cap}' + "".join(n)


def art_flow():
    parts = (
        f'<span class="t-micro" style="position:absolute;left:16px;top:16px;color:#5F6B85">Contract structure</span>'
        f'<span class="party" style="left:18px;top:44px">{A.icon("user", "#0B1838", 22)}Customer</span>'
        f'<span class="party" style="left:260px;top:44px">{A.icon("bank", "#0B1838", 22)}Financier</span>'
        f'<span class="contract" style="left:126px;top:68px;width:106px">Murabahah</span>'
        f'<span class="rule" style="left:18px;top:150px">{A.icon("check", "#2F5E9E", 14)}<b>Profit</b> fixed at signing</span>'
        f'<span class="rule" style="left:18px;top:184px">{A.icon("check", "#2F5E9E", 14)}<b>Late charges</b> go to charity</span>'
        f'<span class="rule" style="left:196px;top:150px;background:#0B1838;border-color:#0B1838;color:#B6C1D9">{A.icon("check", "#FFC46B", 14)}<b style="color:#FFFFFF">Rules</b> in your system</span>'
    )
    L = "#9AA8C2"
    arrows = (f'<path d="M98 90H124M232 90H258" stroke="{L}" stroke-width="1.2" fill="none"/>'
              f'<path d="M119 86l5 4-5 4M253 86l5 4-5 4" stroke="{L}" stroke-width="1.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return f'<span class="org">{svg(358, 236, arrows)}</span>' + parts


def art_cta_sun():
    w, h = 200, 128
    defs = (f'<radialGradient id="cg" cx=".5" cy=".5" r=".5">{stops((0, "#FFC46B", .9), (.3, "#F49830", .45), (1, "#F49830", 0))}</radialGradient>'
            f'<linearGradient id="cr" x1="0" y1="0" x2="1" y2="0">{stops((0, "#F49830", 0), (.35, "#F49830", .9), (.5, "#FFC46B", 1), (.65, "#F49830", .9), (1, "#F49830", 0))}</linearGradient>')
    body = (f'<ellipse cx="104" cy="96" rx="110" ry="64" fill="url(#cg)"/>'
            f'<circle cx="104" cy="420" r="322" fill="url(#cr)"/>'
            f'<circle cx="104" cy="422" r="322" fill="#0E1D45"/>')
    return svg(w, h, body, defs)


def art_stars(seed, w=112, h=560, n=26, top=0.0, bottom=0.6):
    rnd = random.Random(seed)
    ds = "".join(A.dot(rnd.uniform(6, w - 6), rnd.uniform(h * top + 6, h * bottom), rnd.choice([0.6, 0.8, 1.0, 1.2])) for _ in range(n))
    return f'<span style="position:absolute;left:0;top:0">{svg(w, h, f"<path d=\"{ds}\" fill=\"#FFFFFF\" fill-opacity=\".55\"/>")}</span>'


def art_sky_sun():
    defs = f'<radialGradient id="ss" cx=".5" cy=".5" r=".5">{stops((0, "#FFF3DE", .95), (.12, "#FFC46B", .85), (.3, "#F49830", .35), (1, "#F49830", 0))}</radialGradient>'
    return svg(300, 260, '<circle cx="230" cy="70" r="200" fill="url(#ss)"/><circle cx="230" cy="70" r="16" fill="#FFF6E8"/>', defs)


# ---- 04: the sun's path
S04 = dict(W=1440, H=1080, cx=1280, cy=900, rx=1120, ry=600)
S04_X = [190, 410, 630, 850, 1070, 1280]
S04_STEPS = [
    ("01", "Idea validation &amp; strategy", "Test the idea and shape the strategy.", "Feasibility view"),
    ("02", "Shariah structuring", "Design the Shariah contract structure.", "Contract structure"),
    ("03", "Operational model design", "Map how the product will run, day to day.", "Operating model"),
    ("04", "Documentation", "Prepare the documents that make it real.", "Product documents"),
    ("05", "System integration", "Build the Shariah rules into your systems.", "Rules in your system"),
    ("06", "Final Shariah endorsement", "Sign-off, ready for launch.", "Endorsement"),
]


def s04_points():
    pts = []
    for x in S04_X:
        c = (x - S04["cx"]) / S04["rx"]
        th = math.acos(max(-1, min(1, c)))
        pts.append((x, S04["cy"] - S04["ry"] * math.sin(th), th))
    return pts


def art_s04_sky(earth=True, path_on=True):
    """The midday band: earth dome with haze (earth) and the sun's path with its six nodes (path_on)."""
    W, H = S04["W"], S04["H"]
    cx, cy, rx, ry = S04["cx"], S04["cy"], S04["rx"], S04["ry"]
    pts = s04_points()
    th0 = pts[0][2]
    # path: from the horizon (left) along the ellipse to the apex
    seg = []
    N = 80
    th_start = th0
    for i in range(N + 1):
        th = th_start + (math.pi / 2 - th_start) * i / N
        seg.append((cx + rx * math.cos(th), cy - ry * math.sin(th)))
    path = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in seg)
    # after launch: a dotted loop from the sun, round to the right and down to the pill
    loop = "M1312 306C1420 340 1440 760 1330 952"
    defs = (f'<linearGradient id="p4" x1="0" y1="0" x2="1" y2="0">{stops((0, "#FFFFFF", .25), (.55, "#FFFFFF", .7), (.85, "#FFC46B", 1), (1, "#F49830", 1))}</linearGradient>'
            f'<radialGradient id="sun4" cx=".5" cy=".5" r=".5">{stops((0, "#FFF6E3", 1), (.08, "#FFE2AE", .95), (.22, "#FFC46B", .55), (.5, "#F49830", .16), (1, "#F49830", 0))}</radialGradient>'
            f'<radialGradient id="haze4" cx=".5" cy=".5" r=".5">{stops((0, "#FFFFFF", .85), (.35, "#E7F1FD", .45), (1, "#E7F1FD", 0))}</radialGradient>'
            f'<linearGradient id="pl4" x1="0" y1="0" x2="0" y2="1">{stops((0, "#2B5BAA", 1), (.012, "#173E86", 1), (.06, "#102E64", 1), (1, "#0B1E48", 1))}</linearGradient>')
    body = [f'<ellipse cx="1280" cy="300" rx="330" ry="330" fill="url(#sun4)"/>'] if path_on else []
    # the earth: a dome at the foot of the band, midday haze along its edge
    R, ecx, ecy = 1800, 720, 1000 + 1800
    g = A.Globe(ecx, ecy, R, -68, 104)
    near, far = g.dots(0.24, (0, 0, W, H), 1.25, bins=2, key=lambda x, y, z: 0 if y < 1030 else 0.99, min_z=0.22)
    if earth:
        body.append(f'<ellipse cx="720" cy="1000" rx="980" ry="120" fill="url(#haze4)"/>')
        body.append(f'<circle cx="{ecx}" cy="{ecy - 2}" r="{R + 2}" fill="#FFFFFF" fill-opacity=".85"/>')
        body.append(f'<circle cx="{ecx}" cy="{ecy}" r="{R}" fill="url(#pl4)"/>')
        body.append(f'<path d="{near}" fill="#7FA6E6" fill-opacity=".75"/><path d="{far}" fill="#5D85CC" fill-opacity=".6"/>')
    if not path_on:
        return svg(W, H, "".join(body), defs)
    # dotted guide beyond the apex, the path itself, the nodes
    body.append(f'<path d="{loop}" fill="none" stroke="#FFFFFF" stroke-opacity=".7" stroke-width="1.5" stroke-dasharray="2 6" stroke-linecap="round"/>')
    body.append(f'<path d="{path}" fill="none" stroke="url(#p4)" stroke-width="2.5" stroke-linecap="round"/>')
    for i, (x, y, _) in enumerate(pts[:-1]):
        body.append(f'<circle cx="{x}" cy="{y:.1f}" r="11" fill="#1A62D1" stroke="#FFFFFF" stroke-opacity=".9" stroke-width="2"/>'
                    f'<circle cx="{x}" cy="{y:.1f}" r="4" fill="#FFFFFF"/>')
    x, y, _ = pts[-1]
    body.append(f'<circle cx="{x}" cy="{y:.1f}" r="30" fill="#FFF6E8"/><circle cx="{x}" cy="{y:.1f}" r="30" fill="none" stroke="#FFC46B" stroke-width="2"/>')
    body.append(f'<path d="M{x - 10} {y + 1:.1f}l7 7 14-15" fill="none" stroke="#F49830" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(W, H, "".join(body), defs)


def art_s04_steps():
    out = []
    for i, ((x, y, _), (n, t, d, g)) in enumerate(zip(s04_points(), S04_STEPS)):
        if i < 4:
            left, top, cls = x - 14, y + 26, "step"
        elif i == 4:
            left, top, cls = x - 14, y - 196, "step"
        else:
            left, top, cls = x - 212 + 26, y + 46, "step step--sun"
        out.append(f'<div class="{cls}" style="left:{left:.0f}px;top:{top:.0f}px">'
                   f'<p class="step__n">{n}</p><h3 class="h-title-s">{t}</h3><p>{d}</p>'
                   f'<span class="get"><i>You get</i>{g}</span></div>')
    return "".join(out)


def art_s05_glow():
    W, H = 588, 560
    defs = (f'<radialGradient id="g5" cx=".5" cy=".5" r=".5">{stops((0, "#FFC46B", .55), (.25, "#F49830", .32), (.6, "#F49830", .08), (1, "#F49830", 0))}</radialGradient>'
            f'<linearGradient id="r5" x1="0" y1="0" x2="1" y2="0">{stops((0, "#F49830", 0), (.38, "#F49830", .9), (.5, "#FFE3B8", 1), (.62, "#F49830", .9), (1, "#F49830", 0))}</linearGradient>')
    body = (f'<ellipse cx="400" cy="560" rx="420" ry="240" fill="url(#g5)"/>'
            f'<circle cx="400" cy="1440" r="928" fill="url(#r5)"/>'
            f'<circle cx="400" cy="1443" r="928" fill="#0A1430"/>')
    return svg(W, H, body, defs)


# ---- 06: numbers in dots
def art_s06_map():
    W, H = 588, 330
    fl = A.Flat(30, 150, 44, -42, W, H)
    dots = fl.dots(8, 1.9)
    kl, du, pe = fl.project(*A.KL), fl.project(*A.DUBAI), fl.project(*A.PERTH)

    def arc(p, q, lift):
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - lift
        return f'<path d="M{p[0]:.1f} {p[1]:.1f}Q{mx:.1f} {my:.1f} {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="#F49830" stroke-width="1.6" stroke-linecap="round"/>'

    # thin dotted rays to client regions (no labels: the countries are not named on the site)
    rnd = random.Random(7)
    targets = [(24.7, 46.7), (29.4, 47.9), (25.3, 51.5), (23.6, 58.4), (-6.2, 106.8), (1.35, 103.8), (14.6, 121.0), (23.8, 90.4), (33.7, 73.0), (41.0, 29.0)]
    rays = "".join(
        f'<path d="M{kl[0]:.1f} {kl[1]:.1f}Q{(kl[0] + q[0]) / 2:.1f} {(kl[1] + q[1]) / 2 - 40:.1f} {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="#709CD0" stroke-opacity=".55" stroke-width="1" stroke-dasharray="1.5 4" stroke-linecap="round"/>'
        f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="2.6" fill="#709CD0"/>'
        for q in (fl.project(*t) for t in targets))

    def pin(p, big=False):
        return (f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{18 if big else 13}" fill="#F49830" fill-opacity=".18"/>'
                f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{7 if big else 5.5}" fill="#F49830"/>'
                f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{3 if big else 2.4}" fill="#FFFFFF"/>')

    body = (f'<path d="{dots}" fill="#3B5288"/>{arc(kl, du, 90)}{arc(kl, pe, 40)}{pin(du)}{pin(pe)}{pin(kl, True)}')
    art_s06_map.pins = {"kl": kl, "du": du, "pe": pe, "top": 520 - H}
    return svg(W, H, body)


def art_s06_labels():
    p = art_s06_map.pins
    top = p["top"]

    def lab(pt, html, dx, dy):
        return f'<span class="maplabel" style="left:{pt[0] + dx:.0f}px;top:{top + pt[1] + dy:.0f}px">{html}</span>'

    return lab(p["kl"], "Kuala Lumpur <i>HQ</i>", 22, -15) + lab(p["du"], "Dubai", 18, -15) + lab(p["pe"], "Perth", 18, -15)


def art_dots100():
    W, H = 156, 128
    ds = "".join(A.dot(20 + i * 10.4, 16 + j * 10.4, 3) for j in range(10) for i in range(10))
    body = f'<path d="{ds}" fill="#2F5E9E"/>' + f'<path d="M127 106h10M132 101v10" stroke="#F49830" stroke-width="2.6" stroke-linecap="round"/>'
    return svg(W, H, body)


def art_dots200():
    W, H = 168, 128
    heights = [8, 10, 13, 15, 17, 19, 22, 24, 26, 46]
    tot = sum(heights)
    heights[-1] += 200 - tot
    paths = []
    cols = ["#C9D5EA", "#B7C8E6", "#A2B9E0", "#8DA9D9", "#709CD0", "#5C8BC6", "#4B79B6", "#3B69A8", "#2F5E9E", "#F49830"]
    for i, hgt in enumerate(heights):
        x = 22 + i * 13
        d = "".join(A.dot(x + (k % 2) * 5.2 - 2.6, 116 - (k // 2) * 4.4, 1.8) for k in range(hgt))
        paths.append(f'<path d="{d}" fill="{cols[i]}"/>')
    return svg(W, H, "".join(paths))


def art_ring90():
    W, H = 140, 132
    cx, cy, r = 76, 66, 42
    out = []
    for i in range(10):
        a = -math.pi / 2 + i * 2 * math.pi / 10
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        if i < 9:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#F49830"/>')
        else:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8.2" fill="none" stroke="#CBD3E1" stroke-width="1.6" stroke-dasharray="2 2.6"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="20" fill="none" stroke="#E4E8F0" stroke-width="1.2"/>')
    return svg(W, H, "".join(out))


def art_cluster40():
    W, H = 140, 132
    cx, cy = 76, 66
    rings = [(0, 1), (14, 6), (28, 13), (42, 20)]
    ds_core, ds = [], []
    for r, n in rings:
        for i in range(n):
            a = i * 2 * math.pi / n + (0.3 if r == 28 else 0)
            (ds_core if r == 0 else ds).append(A.dot(cx + r * math.cos(a), cy + r * math.sin(a), 3.4 if r else 5))
    return svg(W, H, f'<path d="{"".join(ds)}" fill="#0B1838"/><path d="{"".join(ds_core)}" fill="#F49830"/>')


def art_sunburst():
    """A sunrise drawn in dots: rays from a point under the tile's bottom edge."""
    W, H = 700, 240
    ox, oy = 430, 268
    bins = {}
    pal = [("#F49830", 1), ("#F7A84A", .95), ("#FFC46B", .9), ("#E9BD84", .8), ("#B9C5DC", .75), ("#8EA8D2", .7), ("#709CD0", .6), ("#5E86C2", .5)]
    nr = 41
    for k in range(nr):
        a = math.radians(12 + k * (156 / (nr - 1)))
        d = 34
        j = 0
        while d < 520:
            x, y = ox + d * math.cos(a), oy - d * math.sin(a)
            if -4 <= x <= W + 4 and -4 <= y <= H + 4:
                b = min(len(pal) - 1, int(d / 64))
                r = max(1.1, 3.0 - d / 230)
                bins.setdefault(b, []).append(A.dot(x, y, r))
            j += 1
            d += 9 + j * 0.9
    defs = f'<radialGradient id="sb" cx=".5" cy=".5" r=".5">{stops((0, "#FFC46B", .55), (.35, "#F49830", .18), (1, "#F49830", 0))}</radialGradient>'
    body = f'<ellipse cx="{ox}" cy="{oy}" rx="330" ry="230" fill="url(#sb)"/>' + "".join(
        f'<path d="{"".join(v)}" fill="{pal[b][0]}" fill-opacity="{pal[b][1]}"/>' for b, v in sorted(bins.items()))
    return svg(W, H, body, defs)


# ---- 07
def art_s07_glow():
    W, H = 1440, 1000
    defs = (f'<radialGradient id="v7" cx=".5" cy=".5" r=".5">{stops((0, "#564C89", .55), (.45, "#46427C", .22), (1, "#46427C", 0))}</radialGradient>'
            f'<radialGradient id="a7" cx=".5" cy=".5" r=".5">{stops((0, "#F49830", .16), (1, "#F49830", 0))}</radialGradient>')
    rnd = random.Random(3)
    stars = "".join(A.dot(rnd.uniform(0, W), rnd.uniform(0, 420), rnd.choice([.6, .8, 1])) for _ in range(70))
    return svg(W, H, f'<ellipse cx="1180" cy="40" rx="760" ry="420" fill="url(#v7)"/><ellipse cx="160" cy="1000" rx="620" ry="300" fill="url(#a7)"/>'
                     f'<path d="{stars}" fill="#FFFFFF" fill-opacity=".35"/>', defs)


def laurel_svg(W, H, cx, cy, r, n=7, leaf=7.5, a0=250, a1=128, color="#FFC46B"):
    """A wreath: two mirrored branches climbing a circle (centre cx, cy, radius r) from a0 to a1 degrees,
    each with paired almond leaves and a thin stem."""
    paths, stem = [], []
    for side in (-1, 1):
        pts = []
        for i in range(n):
            a = math.radians(a0 + (a1 - a0) * i / (n - 1))
            px, py = cx + r * math.cos(a), cy - r * math.sin(a)
            tx, ty = math.sin(a), math.cos(a)  # up the branch (screen coords, left side)
            ox, oy = math.cos(a), -math.sin(a)  # away from the centre
            L = leaf * (1.0 - 0.35 * i / (n - 1))
            for k, tilt in ((1, 0.62), (-1, -0.5)):
                dx, dy = tx * math.cos(tilt) + ox * math.sin(tilt), ty * math.cos(tilt) + oy * math.sin(tilt)
                ex, ey = px + dx * L, py + dy * L
                nx, ny = -dy * L * 0.36, dx * L * 0.36
                mx, my = (px + ex) / 2, (py + ey) / 2
                q = [(px, py), (mx + nx, my + ny), (ex, ey), (mx - nx, my - ny)]
                if side > 0:
                    q = [(2 * cx - x, y) for x, y in q]
                (p0, c1, p1, c2) = q
                paths.append(f"M{p0[0]:.1f} {p0[1]:.1f}Q{c1[0]:.1f} {c1[1]:.1f} {p1[0]:.1f} {p1[1]:.1f}Q{c2[0]:.1f} {c2[1]:.1f} {p0[0]:.1f} {p0[1]:.1f}Z")
            pts.append((px if side < 0 else 2 * cx - px, py))
        stem.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts))
    return svg(W, H, f'<path d="{"".join(stem)}" fill="none" stroke="{color}" stroke-width="1.2" stroke-linecap="round"/>'
                     f'<path d="{"".join(paths)}" fill="{color}"/>')


def art_laurel():
    return '<span class="laurel">' + laurel_svg(32, 30, 16, 15, 11, n=4, leaf=7) + "</span>"


def art_laurel_big():
    return laurel_svg(150, 140, 75, 70, 54, n=7, leaf=16)


# ---- 09 + 10: one globe under the contact sky and the footer
S9H, S10H = 1040, 660
EARTH = A.Globe(720, 840 + 1500, 1500, -48, 92)


def art_s09_sky():
    W, H = 1440, S9H
    g = EARTH
    rnd = random.Random(9)
    stars = "".join(A.dot(rnd.uniform(0, W), rnd.uniform(0, 560), rnd.choice([.6, .8, 1.0, 1.2])) for _ in range(110))
    lim, mid, deep = g.dots(0.3, (0, 0, W, H), 1.25, bins=3, key=lambda x, y, z: 0 if z < .4 else (.5 if z < .48 else .99), min_z=0.3)
    dx, dy, dz = g.project(*A.DUBAI)
    defs = (f'<radialGradient id="g9" cx=".5" cy=".5" r=".5">{stops((0, "#FCA479", .62), (.22, "#F89695", .4), (.5, "#B47FFF", .2), (1, "#8E7BFA", 0))}</radialGradient>'
            f'<linearGradient id="r9" x1="0" y1="0" x2="1" y2="0">{stops((0, "#8E7BFA", 0), (.18, "#B47FFF", .55), (.34, "#F89695", .9), (.46, "#FCA479", 1), (.5, "#FFE1BE", 1), (.54, "#FCA479", 1), (.66, "#F89695", .9), (.82, "#B47FFF", .55), (1, "#8E7BFA", 0))}</linearGradient>'
            f'<linearGradient id="p9" x1="0" y1="0" x2="0" y2="1">{stops((0, "#3B2E5E", 1), (.01, "#1B1C47", 1), (.05, "#0B1336", 1), (.12, "#08112E", 1), (1, "#08112E", 1))}</linearGradient>'
            f'<radialGradient id="c9" cx=".5" cy=".5" r=".5">{stops((0, "#FFC46B", .9), (.3, "#F49830", .35), (1, "#F49830", 0))}</radialGradient>')
    body = (f'<path d="{stars}" fill="#FFFFFF" fill-opacity=".42"/>'
            f'<ellipse cx="720" cy="860" rx="1020" ry="330" fill="url(#g9)"/>'
            f'<circle cx="{g.cx}" cy="{g.cy - 3}" r="{g.R + 1}" fill="url(#r9)"/>'
            f'<circle cx="{g.cx}" cy="{g.cy}" r="{g.R}" fill="url(#p9)"/>'
            f'<path d="{lim}" fill="#C78FA6" fill-opacity=".5"/><path d="{mid}" fill="#7E78A6" fill-opacity=".6"/><path d="{deep}" fill="#3A4E85" fill-opacity=".9"/>')
    if dz > 0 and 0 < dy < H:
        body += f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="26" fill="url(#c9)"/><circle cx="{dx:.1f}" cy="{dy:.1f}" r="2.6" fill="#FFE1BE"/>'
    return svg(W, H, body, defs)


def art_s10_earth():
    W, H = 1440, S10H
    g = EARTH
    y0 = S9H
    a, b = g.dots(0.3, (0, y0, W, H), 1.3, bins=2, key=lambda x, y, z: 0 if y < y0 + 300 else .99)
    defs = (f'<radialGradient id="c10" cx=".5" cy=".5" r=".5">{stops((0, "#FFC46B", .95), (.25, "#F49830", .4), (1, "#F49830", 0))}</radialGradient>'
            f'<linearGradient id="v10" x1="0" y1="0" x2="0" y2="1">{stops((0, "#08112E", 0), (.32, "#08112E", .08), (.55, "#08112E", .72), (1, "#08112E", .92))}</linearGradient>')
    body = f'<path d="{a}" fill="#3A4E85" fill-opacity=".9"/><path d="{b}" fill="#33467A" fill-opacity=".8"/>'
    lights = []
    for lat, lon, s in [(A.KL[0], A.KL[1], 1.25), (1.35, 103.8, .6), (13.75, 100.5, .6), (14.6, 121.0, .55), (10.8, 106.7, .5), (13.08, 80.27, .5), (22.3, 114.2, .5)]:
        x, y, z = g.project(lat, lon)
        y -= y0
        if z > 0 and 20 < y < 270 and -40 < x < W + 40:
            lights.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{34 * s:.0f}" fill="url(#c10)"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{2.8 * s + .6:.1f}" fill="#FFE9C7"/>')
    body += "".join(lights) + f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#v10)"/>'
    return svg(W, H, body, defs)


ART = {
    "s01_globe": art_s01_globe,
    "stage_420x536": lambda: art_stage(420, 536),
    "stage_358x300": lambda: art_stage(358, 300),
    "stage_358x236": lambda: art_stage(358, 236),
    "seal": art_seal, "sig1": lambda: art_sig(0), "sig2": lambda: art_sig(1),
    "org": art_org, "flow": art_flow, "cta_sun": art_cta_sun,
    "stars_a": lambda: art_stars(1, top=0, bottom=.55), "stars_b": lambda: art_stars(2, n=40, top=0, bottom=.85),
    "sky_sun": art_sky_sun,
    "s04_sky": art_s04_sky, "s04_steps": art_s04_steps,
    "s05_glow": art_s05_glow,
    "s06_map": art_s06_map, "s06_labels": art_s06_labels,
    "dots100": art_dots100, "dots200": art_dots200, "ring90": art_ring90, "cluster40": art_cluster40, "sunburst": art_sunburst,
    "s07_glow": art_s07_glow, "laurel": art_laurel, "laurel_big": art_laurel_big,
    "s09_sky": art_s09_sky, "s10_earth": art_s10_earth,
}
