"""Build the section benchmark boards (Figma pages 08.00 to 08.10) as self-contained HTML.

Usage:
  python3 -I tools/build_section_boards.py <refs_dir> <before_dir> <hero_png> <out_dir>

<refs_dir>   Mobbin reference images, sNN/<site>-<id>.jpg (third-party, not committed)
<before_dir> crops of the hi-fi v2 page per section, sNN.jpg (not committed)
<hero_png>   a 1440x860 still of the locked hero, used at the top of the stacked page
<out_dir>    receives sNN.html (benchmark sheet + proposal), page.html (all proposals stacked)
             and kit.html (the cohesion board)

Content lives in design/section-boards: boards.json (references and synthesis), kit.css,
board.css and sections/sNN.html (the proposed sections, with {{...}} slots filled here).
"""
import io
import json
import math
import random
import re
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sectionart as A  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SB = ROOT / "design/section-boards"
REFS, BEFORE, HERO, OUT = (Path(p) for p in sys.argv[1:5])
OUT.mkdir(parents=True, exist_ok=True)
DATA = json.loads((SB / "boards.json").read_text())


def jpeg_uri(im, q=84):
    buf = io.BytesIO()
    im.convert("RGB").save(buf, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + __import__("base64").b64encode(buf.getvalue()).decode()


def png_uri(im):
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + __import__("base64").b64encode(buf.getvalue()).decode()


def fit_cover_top(path, w, h, scale=2):
    """Crop to w x h (top-aligned), pre-sized at 2x so Figma needs no object-fit."""
    im = Image.open(path).convert("RGB")
    W, H = w * scale, h * scale
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0 = (im.width - W) // 2
    return jpeg_uri(im.crop((x0, 0, x0 + W, H)))


# ---------------------------------------------------------------- images used inside sections
REG = {"sc": "reg-sc-white.png", "labuan": "reg-labuan-white.png", "skm": "reg-skm-white.png"}


def img_token(key, h):
    h = int(h)
    if key in REG:
        im = Image.open(ROOT / "design/hifi/assets" / REG[key]).convert("RGBA")
        bbox = im.getbbox()
        im = im.crop(bbox)
        w = round(im.width * h / im.height)
        im = im.resize((w * 2, h * 2), Image.LANCZOS)
        return f'<img src="{png_uri(im)}" width="{w}" height="{h}" alt="{key}">'
    if key.startswith("a"):
        im = Image.open(ROOT / f"design/hifi-v2/assets/award-{key}.jpg")
        im = im.resize((h * 2, h * 2), Image.LANCZOS)
        return f'<img src="{jpeg_uri(im, 88)}" width="{h}" height="{h}" alt="Award">'
    raise KeyError(key)


# ---------------------------------------------------------------- section art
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


def art_s04_sky():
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
    body = [f'<ellipse cx="1280" cy="300" rx="330" ry="330" fill="url(#sun4)"/>']
    # the earth: a dome at the foot of the band, midday haze along its edge
    R, ecx, ecy = 1800, 720, 1000 + 1800
    g = A.Globe(ecx, ecy, R, -68, 104)
    near, far = g.dots(0.24, (0, 0, W, H), 1.25, bins=2, key=lambda x, y, z: 0 if y < 1030 else 0.99, min_z=0.22)
    body.append(f'<ellipse cx="720" cy="1000" rx="980" ry="120" fill="url(#haze4)"/>')
    body.append(f'<circle cx="{ecx}" cy="{ecy - 2}" r="{R + 2}" fill="#FFFFFF" fill-opacity=".85"/>')
    body.append(f'<circle cx="{ecx}" cy="{ecy}" r="{R}" fill="url(#pl4)"/>')
    body.append(f'<path d="{near}" fill="#7FA6E6" fill-opacity=".75"/><path d="{far}" fill="#5D85CC" fill-opacity=".6"/>')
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
_cache = {}


def fill(html):
    def rep(m):
        kind, args = m.group(1), m.group(2).split(":") if m.group(2) else []
        if kind == "SUN":
            return A.sun(float(args[0]), args[1])
        if kind == "I":
            name = args[0]
            color = args[1] or A.NAVY
            size = int(args[2]) if len(args) > 2 and args[2] else 24
            return A.icon(name, color, size)
        if kind == "LOGO":
            return A.logo(int(args[0]))
        if kind == "ARC":
            return A.arc_mark(int(args[0]), args[1] if len(args) > 1 else A.ORANGE)
        if kind == "IMG":
            return img_token(args[0], args[1])
        if kind == "ART":
            if args[0] not in _cache:
                _cache[args[0]] = ART[args[0]]()
            return _cache[args[0]]
        raise KeyError(kind)

    # icon colours may contain "rgba(...)" with colons? no: they use commas; split on ":" is safe
    out = re.sub(r"\{\{(SUN|IMG|ART|LOGO|ARC|I):([^}]*)\}\}", rep, html)
    left = re.findall(r"\{\{[^}]+\}\}", out)
    if left:
        raise SystemExit(f"unfilled: {sorted(set(left))}")
    return out


# ---------------------------------------------------------------- fonts + page shell
def font_face():
    b = A.b64
    return (
        f'@font-face{{font-family:"Mona Sans";src:url(data:font/woff2;base64,{b(ROOT / "design/hifi-v2/fonts/mona-latin.woff2")}) format("woff2");font-weight:300 700;'
        'unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;}'
        f'@font-face{{font-family:"Mona Sans";src:url(data:font/woff2;base64,{b(ROOT / "design/hifi-v2/fonts/mona-latinext.woff2")}) format("woff2");font-weight:300 700;'
        'unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF;}'
        f'@font-face{{font-family:"Funnel Sans";src:url(data:font/woff2;base64,{b(ROOT / "public/fonts/funnel-sans-latin.woff2")}) format("woff2");font-weight:300 800;}}'
        f'@font-face{{font-family:"Noto Sans Arabic";src:url(data:font/woff2;base64,{b(ROOT / "design/hifi-v2/fonts/arabic.woff2")}) format("woff2");font-weight:400 600;unicode-range:U+0600-06FF;}}'
        f'@font-face{{font-family:"Inter";src:url(data:font/woff2;base64,{b(ROOT / "design/hifi-v2/fonts/inter-cyr.woff2")}) format("woff2");font-weight:400 600;unicode-range:U+0400-04FF;}}'
    )


CSS = font_face() + (SB / "kit.css").read_text() + (SB / "board.css").read_text() + (
    'body{margin:0;background:#E9EDF3;font-family:"Funnel Sans",sans-serif}'
    '.frames{display:flex;flex-direction:column;align-items:flex-start;gap:80px;padding:80px}'
    '.sx [lang=ar],.sx .ar{font-family:"Noto Sans Arabic"}')


def page(title, body):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=1440">'
            f'<title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def board(sec, idx):
    refs = []
    for i, r in enumerate(sec["refs"], 1):
        url = f"https://mobbin.com/sites/sections/{r['id']}"
        refs.append(
            f'<figure class="ref"><div class="ref__img"><img src="{fit_cover_top(REFS / r["file"], 384, 264)}" width="384" height="264" alt="{esc(r["site"])}">'
            f'<span class="ref__n">{i}</span></div>'
            f'<div class="ref__site"><b>{esc(r["site"])}</b><a href="{url}" style="text-decoration:none"><span>Open on Mobbin</span></a></div>'
            f'<p class="ref__pattern">{esc(r["pattern"])}</p>'
            f'<p class="ref__take"><i>We take</i>{esc(r["take"])}</p>'
            f'<a class="ref__url" href="{url}" style="text-decoration:none">{url}</a></figure>')
    good = "".join(f'<div class="good"><span class="good__n">{i}</span><div><b>{esc(a)}</b><p>{esc(b)}</p></div></div>'
                   for i, (a, b) in enumerate(sec["good"], 1))
    recipe = "".join(f"<li><b style=\"font-weight:500\">{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in sec["recipe"])
    copy = "".join(f"<p>{esc(c)}</p>" for c in sec["copy"])
    bim = Image.open(BEFORE / f"{sec['id']}.jpg")
    bw = 588
    bh = round(bim.height * bw / bim.width)
    bh_show = min(bh, 360)
    before = bim.resize((bw * 2, bh * 2), Image.LANCZOS).crop((0, 0, bw * 2, bh_show * 2))
    nxt = DATA["sections"][idx + 1]["name"] if idx + 1 < len(DATA["sections"]) else None
    return f'''<div class="board" data-frame="{sec["id"]}-benchmark">
  <div class="b-top">
    <div>
      <p class="b-crumb"><b>08.{idx + 1:02d}</b>Section benchmark · Masryef home after the hero</p>
      <h1 class="b-title">{esc(sec["name"])}</h1>
      <p class="b-job">{esc(sec["job"])}</p>
      <div class="b-device"><span>Proposed section</span><b>{esc(sec["device"])}</b><p>{esc(sec["summary"])}</p></div>
    </div>
    <div class="b-today">
      <div class="b-today__img"><img src="{jpeg_uri(before, 86)}" width="{bw}" height="{bh_show}" alt="Today"></div>
      <div class="b-today__cap"><span>Today, hi-fi v2</span><p>{esc(sec["today"])}</p></div>
    </div>
  </div>
  <div class="b-h"><h2>Six references from Mobbin</h2><p>Picked for layout ideas that fit Masryef, Stripe first where it had one.</p></div>
  <div class="b-refs">{"".join(refs)}</div>
  <div class="b-h"><h2>What makes them good</h2><p>Patterns the strongest references share.</p></div>
  <div class="b-good">{good}</div>
  <div class="b-h"><h2>The synthesis</h2><p>Which part of the proposal comes from which reference.</p></div>
  <div class="b-recipe">
    <ul class="recipe">{recipe}</ul>
    <div class="notes">
      <div class="note note--hero"><span>Tie to the hero</span><p>{esc(sec["hero"])}</p></div>
      <div class="note"><span>Copy to confirm</span>{copy}</div>
    </div>
  </div>
  <p class="b-next"><b>Proposed section →</b> the hi-fi frame to the right, at 1440px.{f" Next page: {esc(nxt)}." if nxt else ""}</p>
</div>'''


DAY = [
    ("Hero", "Hero, locked", "Live sky, any hour", "linear-gradient(180deg,#07153A,#1A62D1)", "Live day cycle", "The globe you can drag."),
    ("01", "Credentials", "Sunrise", "linear-gradient(180deg,#07112A,#0A1636)", "Horizon rail", "The hero's globe carries on under the logos."),
    ("02", "Services", "Morning, white", "linear-gradient(180deg,#E3EDFB,#FFFFFF)", "Deliverables bento", "Each service shows the thing you receive."),
    ("03", "Who we work with", "Dawn to night", "linear-gradient(90deg,#0C1C4A,#1A55B8,#1A62D1,#F4B566,#B4768F,#060E26)", "Six skies", "Every client type is a different hour of the day."),
    ("04", "How we work", "Midday blue", "linear-gradient(180deg,#1557C6,#8DBDF3)", "The sun's path", "The endorsement is the sun at its highest."),
    ("05", "Why Masryef", "Afternoon, white", "linear-gradient(135deg,#FFFFFF 50%,#0B1838 50%)", "Two ways to launch", "The usual way, then the same rows with Masryef."),
    ("06", "Impact and reach", "Golden hour", "linear-gradient(180deg,#FFFFFF,#FFE7C2)", "Numbers in dots", "A sunrise of dots behind RM 15bn+."),
    ("07", "Awards", "Dusk", "linear-gradient(180deg,#0A1744,#564C89)", "Hall of fame", "The repeat win reads back to back."),
    ("08", "FAQ", "Evening, white", "linear-gradient(180deg,#FFFFFF,#F1F5FB)", "Ask an advisor", "Questions answered as a conversation."),
    ("09", "Contact", "Sunset", "linear-gradient(180deg,#0A1744,#3A3170 60%,#FCA479)", "Sunset desk", "Office clocks read 5:45 pm in Kuala Lumpur."),
    ("10", "Footer", "Night", "linear-gradient(180deg,#04091C,#16255C)", "Night side", "City lights, and a button back to sunrise."),
]
RULES = [
    ("The v2 tokens stay.", "Mona Sans for headings, Funnel Sans for body, navy and white, orange only for actions and the sun. New: two number sizes (96 and 64) and a 40px statement size."),
    ("One sky palette.", "Every dark band and every panel colour is sampled from the hero's eight moments of the day."),
    ("The arc returns.", "The logo's arc comes back as the sun in each section label, the sun's path, the endorsement seal, the advisor avatar and the Earth's edge."),
    ("The dots return.", "The hero globe's dots come back under the credentials, on the map, in every number picture and on the night side of the footer."),
    ("One grid.", "1200px content, 128px section padding, 8, 12 and 16px corners, the same buttons and chips as v2."),
]


def kit_board(after_png):
    rows = "".join(
        f'<li><span class="day__n">{n}</span><div class="day__name"><b>{esc(name)}</b><span>{esc(dev)}</span></div>'
        f'<div class="day__sky"><i style="background:{bg}"></i>{esc(sky)}</div><p class="day__new"><b>New to find</b>{esc(new)}</p></li>'
        for n, name, sky, bg, dev, new in DAY)
    rules = "".join(f'<div class="rule-card"><b>{esc(a)}</b><p>{esc(b)}</p></div>' for a, b in RULES)
    bim = Image.open(BEFORE / "full.png").convert("RGB")
    bw = 282
    bh = round(bim.height * bw / bim.width)
    thumbs = f'<div class="thumb"><span>Before: hi-fi v2</span><img src="{jpeg_uri(bim.resize((bw * 2, bh * 2), Image.LANCZOS), 80)}" width="{bw}" height="{bh}"></div>'
    if after_png and Path(after_png).exists():
        aim = Image.open(after_png).convert("RGB")
        ah = round(aim.height * bw / aim.width)
        thumbs += f'<div class="thumb"><span>After: this round</span><img src="{jpeg_uri(aim.resize((bw * 2, ah * 2), Image.LANCZOS), 80)}" width="{bw}" height="{ah}"></div>'
    return f'''<div class="board" data-frame="kit">
  <p class="b-crumb"><b>08.00</b>Section benchmark · Masryef home after the hero</p>
  <h1 class="kit-title">One page, one day.</h1>
  <p class="kit-lede">The hero plays a whole day in a minute. The rest of the page follows that day as you scroll: each section takes the light of a later hour, and the small sun in every section label climbs from sunrise to night. Each section also gets a layout of its own, so no two sections repeat.</p>
  <div class="kit-grid">
    <ul class="day">{rows}</ul>
    <div class="rules">{rules}</div>
  </div>
  <div class="thumbs">{thumbs}<div class="rules"><div class="rule-card"><b>How to read pages 08.01 to 08.10</b><p>Left: today's section, six Mobbin references, what makes them good and which part of the proposal comes from which reference. Right: the proposed section at 1440px.</p></div><div class="rule-card"><b>Mobbin references</b><p>60 in total, six per section. Each card links to its page on Mobbin.</p></div></div></div>
</div>'''



def write_doc(path):
    """docs/07-section-benchmark.md, generated from boards.json so the two never drift."""
    L = ["# 07 · Section benchmark: every section after the hero", "",
         "The hero is locked (Figma page 07, **Hero v3.1 · B2 · Globe · iteration 2**). The brief for this round: the sections below it felt bland and repetitive. "
         "Benchmark each one on Mobbin, Stripe first, and redesign each with a layout of its own, so every section has something new to find while the page still reads as one brand from the hero to the footer.",
         "", "**In Figma:** page **08.00 Page rhythm (all sections)** shows the whole page, hero to footer, next to the rules that hold it together. "
         "Pages **08.01** to **08.10** hold one section each: on the left today's section, six Mobbin references, what makes them good and which part of the proposal comes from which reference; on the right the proposed section at 1440px.",
         "", "## One page, one day", "",
         "The hero plays a whole day in a minute. The rest of the page follows that day as you scroll: each section takes the light of a later hour, sampled from the hero's eight moments, and the small sun in every section label climbs from sunrise to night.",
         "", "| # | Section | Hour | Layout | New to find |", "|---|---|---|---|---|"]
    for n, name, sky, _bg, dev, new in DAY:
        L.append(f"| {n} | {name} | {sky} | {dev} | {new} |")
    L += ["", "### What keeps it one brand", ""]
    for a, b in RULES:
        L.append(f"- **{a}** {b}")
    L += ["", "Colour sequence down the page: navy band, white, white with six sky panels, midday blue, white, white with a navy map tile, dusk, white, sunset, night. "
          "Dark and light alternate, and no two dark bands share a colour.", ""]
    for i, sec in enumerate(DATA["sections"], 1):
        L += [f"## 08.{i:02d} · {sec['name']}", "", f"**Job of this section:** {sec['job']}", "",
              f"**Today (hi-fi v2):** {sec['today']}", "", "| # | Site | Pattern | We take | Link |", "|---|---|---|---|---|"]
        for j, r in enumerate(sec["refs"], 1):
            L.append(f"| {j} | {r['site']} | {r['pattern']} | {r['take']} | [Open on Mobbin](https://mobbin.com/sites/sections/{r['id']}) |")
        L += ["", "**What makes them good**", ""]
        L += [f"- **{a}** {b}" for a, b in sec["good"]]
        L += ["", f"**Proposed section: {sec['device']}.** {sec['summary']}", "", "| Part of the proposal | From |", "|---|---|"]
        L += [f"| {a} | {b} |" for a, b in sec["recipe"]]
        L += ["", f"**Tie to the hero:** {sec['hero']}", "", "**Copy to confirm:**", ""]
        L += [f"- {c}" for c in sec["copy"]]
        L.append("")
    L += ["## Notes for the Figma import", "",
          "The boards were written as HTML (`design/section-boards`) and imported with Figma's `html_to_figma` tool, so every section is editable layers. "
          "The importer kept CSS gradients, shadows and the rotated labels in 08.03. Two things needed a hand fix after import: the small laurel in 08.07 sat over the first letter of its title, and the \"↗\" glyph is missing from Funnel Sans, so the Mobbin links show plain text (each one is a real hyperlink).",
          "", "The text and colours are plain layers, not yet linked to the **Masryef v2** variables and **v2/** and **v2.1/** text styles. That is the next step if a direction is chosen.", "",
          "## Rebuilding", "", "```bash",
          "# reference images are third-party and not committed: download each Mobbin image (see boards.json) into <refs>/sNN/<site>-<id>.jpg",
          "python3 -I tools/build_section_boards.py <refs> <before> <hero.png> out/sections",
          "node tools/render_sections.cjs out/sections/page.html out/sections/png   # one PNG per section",
          "```", "",
          "`<before>` holds crops of the hi-fi v2 page per section (`sNN.jpg`) and the full page (`full.png`); `<hero.png>` is a still of the locked hero. The script also rewrites this document from `design/section-boards/boards.json`.", ""]
    Path(path).write_text("\n".join(L))


def section_html(sid):
    return fill((SB / "sections" / f"{sid}.html").read_text())


def main():
    secs = DATA["sections"]
    for i, sec in enumerate(secs):
        body = f'<div class="frames">{board(sec, i)}{section_html(sec["id"])}</div>'
        (OUT / f"{sec['id']}.html").write_text(page(f"Masryef · {sec['name']}", body))
    hero = Image.open(HERO).convert("RGB").resize((2880, 1720), Image.LANCZOS)
    sections = "".join(section_html(s["id"]) for s in secs)
    # page.html goes to Figma (the real hero frame is cloned above it there); preview.html adds a still of the hero
    (OUT / "page.html").write_text(page("Masryef · home, all sections", f'<div class="stacked" style="width:1440px">{sections}</div>'))
    (OUT / "preview.html").write_text(page("Masryef · home preview", (
        f'<div class="stacked" style="width:1440px"><div class="sx" data-section="hero" style="height:860px">'
        f'<img src="{jpeg_uri(hero, 86)}" width="1440" height="860" alt="Hero (locked)" style="display:block"></div>{sections}</div>')))
    after = OUT / "page-full.png"
    (OUT / "kit.html").write_text(page("Masryef · page rhythm", f'<div class="frames">{kit_board(after)}</div>'))
    write_doc(ROOT / "docs/07-section-benchmark.md")
    print("built", len(secs), "boards ->", OUT)


if __name__ == "__main__":
    main()
