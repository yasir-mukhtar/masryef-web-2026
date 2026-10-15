"""Fill hifi-v2/page.src.html placeholders and write a self-contained hifi-v2/index.html.

Usage: python3 -I build_hifi_v2.py <hifi_v2_dir>
"""
import base64
import json
import re
import sys
from pathlib import Path

from PIL import Image

D = Path(sys.argv[1])
src = (D / "page.src.html").read_text()
tok = json.loads((D / "tokens.json").read_text())
C = {c["name"]: c["hex"] for c in tok["color"]}

NAVY, INK, ORANGE, AMBER, BLUE = C["navy/900"], C["navy/900"], C["brand/orange"], C["brand/amber"], C["brand/blue"]
MIST, DOT = C["mist/300"], C["map/dot"]


def b64(p):
    return base64.b64encode((D / p).read_bytes()).decode()


# ---- logo (traced vector) ----
logo_svg = (D / "assets/masryef-logo.svg").read_text()
arc_d = re.search(r'id="arc" d="([^"]+)"', logo_svg).group(1)
word_d = re.search(r'id="wordmark" d="([^"]+)"', logo_svg).group(1)


def scale_path(d, s, tx=0.0, ty=0.0):
    """Pre-scale an absolute M/L/C/Z path so the SVG needs no viewBox scaling
    (the Figma HTML importer ignores viewBox scaling on vectors)."""
    res, pair = [], []
    for t in re.findall(r"[MLCZ]|-?\d+(?:\.\d+)?", d):
        if t in "MLCZ":
            res.append(t)
            continue
        pair.append(float(t))
        if len(pair) == 2:
            x, y = pair
            res.append(f"{(x + tx) * s:.2f} {(y + ty) * s:.2f}")
            pair = []
    return " ".join(res).replace(" M", "M").replace(" L", "L").replace(" C", "C").replace(" Z", "Z")


def logo(w, cls):
    s = w / 873
    h = round(450 * s)
    return (
        f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Masryef">'
        f'<path d="{scale_path(arc_d, s)}" fill="{ORANGE}" fill-rule="evenodd"/>'
        f'<path d="{scale_path(word_d, s)}" fill="{BLUE}" fill-rule="evenodd"/></svg>'
    )


# ---- hero art: night sky, dawn light, planet horizon with a crisp sunrise rim ----
# Gradients use the default objectBoundingBox units (userSpaceOnUse imports wrongly).
# Planet: centre (980, 3040), r 2400 -> a wide, flat horizon: top of the arc at y 640,
# meeting the left edge near the bottom-left corner and the right edge at y 684.
# The circle's box runs from x -1420 to 3380, so the visible frame is 0.30-0.60 of the gradient.
CX, CY, R = 980, 3040, 2400
rim_stops = [(0, ORANGE, 0), (0.31, ORANGE, 0), (0.37, ORANGE, 0.55), (0.44, ORANGE, 0.95), (0.48, AMBER, 1),
             (0.5, "#FFE9C7", 1), (0.53, AMBER, 1), (0.57, ORANGE, 0.95), (0.62, ORANGE, 0.5), (0.7, ORANGE, 0), (1, ORANGE, 0)]
rim = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in rim_stops)
hero_art = f'''<svg class="hero__art" width="1440" height="860" viewBox="0 0 1440 860" aria-hidden="true">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#070F26"/><stop offset=".6" stop-color="{NAVY}"/><stop offset="1" stop-color="#0F2150"/>
    </linearGradient>
    <radialGradient id="dawn" cx=".5" cy=".5" r=".5">
      <stop offset="0" stop-color="{ORANGE}" stop-opacity=".34"/><stop offset=".45" stop-color="{ORANGE}" stop-opacity=".12"/><stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="rim" x1="0" y1="0" x2="1" y2="0">{rim}</linearGradient>
    <linearGradient id="planet" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#1B2E66"/><stop offset=".008" stop-color="#0E1C45"/><stop offset=".04" stop-color="#08132F"/><stop offset="1" stop-color="#08132F"/>
    </linearGradient>
  </defs>
  <rect width="1440" height="860" fill="url(#sky)"/>
  <ellipse cx="{CX}" cy="660" rx="700" ry="250" fill="url(#dawn)"/>
  <circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#rim)"/>
  <circle cx="{CX}" cy="{CY + 3}" r="{R}" fill="url(#planet)"/>
</svg>'''


# ---- icons (24px line icons, drawn at native size so no viewBox scaling is needed) ----
def icon(body, size=24, color=INK, width=1.5):
    return (
        f'<svg class="card__icon" width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-hidden="true" fill="none" '
        f'stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
    )


icons = {
    "ICON_ENDORSE": icon('<path d="M12 3.2l7 2.8v5.1c0 4.4-2.9 8.2-7 9.7-4.1-1.5-7-5.3-7-9.7V6l7-2.8z"/><path d="M8.8 12.2l2.2 2.2 4.4-4.6"/>'),
    "ICON_STRATEGY": icon('<circle cx="12" cy="12" r="8.5"/><path d="M15.4 8.6l-1.9 4.9-4.9 1.9 1.9-4.9 4.9-1.9z"/>'),
    "ICON_PRODUCT": icon('<path d="M12 3.5l8.5 4.5-8.5 4.5L3.5 8 12 3.5z"/><path d="M3.5 12l8.5 4.5 8.5-4.5"/><path d="M3.5 16l8.5 4.5 8.5-4.5"/>'),
    "ICON_AUDIT": icon('<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.3 15.3l5 5"/><path d="M7.8 10.6l1.9 1.9 3.3-3.4"/>'),
    "ICON_TRAINING": icon('<path d="M3.5 5.5c3-.9 5.8-.5 8.5 1.3v12.7c-2.7-1.8-5.5-2.2-8.5-1.3V5.5z"/><path d="M20.5 5.5c-3-.9-5.8-.5-8.5 1.3v12.7c2.7-1.8 5.5-2.2 8.5-1.3V5.5z"/>'),
}
icon_globe = (
    f'<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="{MIST}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">'
    '<circle cx="8" cy="8" r="6"/><path d="M2 8h12"/><path d="M8 2c1.7 1.7 2.5 3.7 2.5 6S9.7 12.3 8 14C6.3 12.3 5.5 10.3 5.5 8S6.3 3.7 8 2z"/></svg>'
)
icon_chevron = (
    f'<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true" fill="none" stroke="{MIST}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M3 4.5l3 3 3-3"/></svg>'
)


def plus_minus(open_):
    v = "" if open_ else '<path d="M10 4v12"/>'
    return (
        f'<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round">'
        f'<path d="M4 10h12"/>{v}</svg>'
    )


# ---- journey line + steps (Masryef blue to Masryef orange) ----
# blue -> periwinkle -> peach -> orange: a pre-dawn-to-sunrise sky that never passes through grey
STOPS = [(0.0, (0x70, 0x9C, 0xD0)), (0.4, (0xA8, 0xB4, 0xE2)), (0.62, (0xEB, 0xB3, 0xA4)), (1.0, (0xF4, 0x98, 0x30))]


def color_at(t):
    for (t0, c0), (t1, c1) in zip(STOPS, STOPS[1:]):
        if t0 <= t <= t1:
            k = (t - t0) / (t1 - t0)
            return "#%02X%02X%02X" % tuple(round(a + (b - a) * k) for a, b in zip(c0, c1))
    return "#%02X%02X%02X" % STOPS[-1][1]


xs = [6 + i * 204 for i in range(6)]
grad = "".join(f'<stop offset="{t}" stop-color="#%02X%02X%02X"/>' % c for t, c in STOPS)
markers = "".join(
    f'<circle cx="{x}" cy="12" r="10" fill="{NAVY}"/><circle cx="{x}" cy="12" r="5" fill="{color_at(x / 1200)}"/>' for x in xs
)
journey = (
    f'<svg width="1200" height="24" viewBox="0 0 1200 24" aria-hidden="true"><defs>'
    f'<linearGradient id="jl" x1="0" y1="0" x2="1" y2="0">{grad}</linearGradient></defs>'
    f'<rect x="0" y="11" width="1200" height="2" rx="1" fill="url(#jl)"/>{markers}</svg>'
)
steps_data = [
    ("Idea validation &amp; strategy", "Test the idea and shape the strategy."),
    ("Shariah structuring", "Design the Shariah contract structure."),
    ("Operational model design", "Map how the product will run, day to day."),
    ("Documentation", "Prepare the documents that make it real."),
    ("System integration", "Build the Shariah rules into your systems."),
    ("Final Shariah endorsement", "Sign-off, ready for launch."),
]
steps = "".join(
    f'<div class="step"><p class="n" style="color:{color_at(xs[i] / 1200)}">0{i + 1}</p><h3 class="t-title-s">{t}</h3><p>{d}</p></div>'
    for i, (t, d) in enumerate(steps_data)
)

# ---- dotted map (light dots on white, orange pins) ----
m = json.load(open(D / "data/dotmap720.json"))
W, H = m["w"], m["h"]
kl, du, pe = m["pins"]["kl"], m["pins"]["dubai"], m["pins"]["perth"]


def pin(p, big=False):
    x, y = p
    return (
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{16 if big else 12}" fill="{ORANGE}" fill-opacity=".14"/>'
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7 if big else 5.5}" fill="{ORANGE}"/>'
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3 if big else 2.4}" fill="#FFFFFF"/>'
    )


c1 = ((kl[0] + du[0]) / 2, (kl[1] + du[1]) / 2 - 130)
c2 = ((kl[0] + pe[0]) / 2 + 100, (kl[1] + pe[1]) / 2 - 30)
map_svg = (
    f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-label="Offices in Kuala Lumpur, Dubai and Perth">'
    '<defs><linearGradient id="fadeL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>'
    f'<path d="{m["path"]}" fill="{DOT}"/>'
    f'<rect x="0" y="0" width="150" height="{H}" fill="url(#fadeL)"/>'
    f'<path d="M{kl[0]:.1f} {kl[1]:.1f}Q{c1[0]:.1f} {c1[1]:.1f} {du[0]:.1f} {du[1]:.1f}" fill="none" stroke="{ORANGE}" stroke-width="1.5" stroke-linecap="round"/>'
    f'<path d="M{kl[0]:.1f} {kl[1]:.1f}Q{c2[0]:.1f} {c2[1]:.1f} {pe[0]:.1f} {pe[1]:.1f}" fill="none" stroke="{ORANGE}" stroke-width="1.5" stroke-linecap="round"/>'
    f"{pin(du)}{pin(pe)}{pin(kl, True)}</svg>"
)
MAP_LEFT, MAP_TOP = 620, 168


def label(p, html, dx, dy):
    return f'<span class="pin-label" style="left:{MAP_LEFT + p[0] + dx:.0f}px;top:{MAP_TOP + p[1] + dy:.0f}px">{html}</span>'


pin_labels = label(kl, "Kuala Lumpur <i>HQ</i>", 26, -16) + label(du, "Dubai", 22, -16) + label(pe, "Perth", 22, -16)

# ---- awards ----
awards_data = [
    ("a1", "2026", "Best Islamic Boutique Finance Consultancy", "Islamic Finance Consulting Award, Triple A Awards"),
    ("a2", "2025", "Best Islamic Finance Consultancy", "Islamic Finance News Awards (IFN)"),
    ("a3", "2025", "IFN Investor Best Consultancy", "Islamic Funds Industry, IFN Awards"),
    ("a4", "2024", "Best Islamic Finance Consultancy", "Islamic Finance News Awards (IFN)"),
    ("a5", "2024", "Best Musharakah Deal of the Year", "Islamic Finance News Awards (IFN)"),
    ("a6", "2024", "Best Islamic Financial Product Innovation", "Global Islamic Fintech Awards"),
]
awards = "".join(
    f'<figure class="award"><img src="data:image/jpeg;base64,{b64(f"assets/award-{k}.jpg")}" width="180" height="180" alt="{t}">'
    f'<p class="yr">{y}</p><h3 class="t-title-s">{t}</h3><p>{body}</p></figure>'
    for k, y, t, body in awards_data
)

# ---- FAQ ----
qa = [
    ("What is Masryef?", "Masryef Advisory is an Islamic finance advisory firm based in Kuala Lumpur, led by industry practitioners in banking and finance, and recognised as a leader in the Islamic fintech and digital space, specializing in Shariah advisory, product development, and governance for financial institutions and fintech companies."),
    ("Is Masryef registered with any regulators or industry bodies?", None),
    ("How do you ensure regulatory compliance in Malaysia?", None),
    ("Does Masryef only provide advisory, or also implementation?", None),
    ("Can Masryef help fintech startups?", None),
    ("Does Masryef provide Shariah audit services?", None),
    ("Does Masryef work on global Islamic finance projects?", None),
    ("Why is Shariah advisory important for fintech?", None),
]
qas = "".join(
    f'<div class="qa"><div class="qa__q"><h3 class="t-title-s">{q}</h3>{plus_minus(bool(a))}</div>'
    + (f'<p class="qa__a t-body">{a}</p>' if a else "")
    + "</div>"
    for q, a in qa
)


# ---- regulator logos (slate versions for the white band) ----
def logo_w(name, h):
    w, hh = Image.open(D / f"assets/reg-{name}-slate.png").size
    return str(round(w * h / hh))


repl = {
    "FONT_MONA_LATIN": b64("fonts/mona-latin.woff2"),
    "FONT_MONA_EXT": b64("fonts/mona-latinext.woff2"),
    "FONT_ARABIC": b64("fonts/arabic.woff2"),
    "FONT_INTER_CYR": b64("fonts/inter-cyr.woff2"),
    "HERO_ART": hero_art,
    "LOGO_NAV": logo(104, "nav__logo"),
    "LOGO_FOOTER": logo(104, "footer__logo"),
    "ICON_GLOBE": icon_globe,
    "ICON_CHEVRON": icon_chevron,
    "JOURNEY": journey,
    "STEPS": steps,
    "MAP": map_svg,
    "PIN_LABELS": pin_labels,
    "AWARDS": awards,
    "QAS": qas,
    "IMG_SC": b64("assets/reg-sc-slate.png"),
    "IMG_LABUAN": b64("assets/reg-labuan-slate.png"),
    "IMG_SKM": b64("assets/reg-skm-slate.png"),
    "SC_W": logo_w("sc", 60),
    "LABUAN_W": logo_w("labuan", 38),
    "SKM_W": logo_w("skm", 50),
    **icons,
}
out = src
for k, v in repl.items():
    out = out.replace("{{" + k + "}}", v)
left = re.findall(r"\{\{[A-Z_]+\}\}", out)
if left:
    raise SystemExit(f"unfilled placeholders: {sorted(set(left))}")
(D / "index.html").write_text(out)
print("wrote", D / "index.html", len(out), "bytes")
