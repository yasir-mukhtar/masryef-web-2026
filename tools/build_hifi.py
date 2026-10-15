"""Fill hifi/page.src.html placeholders and write a self-contained hifi/index.html.

Usage: python3 -I build_hifi.py <hifi_dir>
"""
import base64
import json
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
src = (D / "page.src.html").read_text()


def b64(p):
    return base64.b64encode((D / p).read_bytes()).decode()


INK = "#0A1230"
ORANGE = "#F49830"
MIST = "#C3CAE4"
LIGHT = "#F7F4EE"

# ---- logo (traced vector) ----
logo_svg = (D / "assets/masryef-logo.svg").read_text()
arc_d = re.search(r'id="arc" d="([^"]+)"', logo_svg).group(1)
word_d = re.search(r'id="wordmark" d="([^"]+)"', logo_svg).group(1)


def scale_path(d, s, tx=0.0, ty=0.0):
    """Pre-scale an absolute M/L/C/Z path so the SVG needs no viewBox scaling
    (the Figma HTML importer ignores viewBox scaling on vectors)."""
    res, pair = [], []
    for tok in re.findall(r"[MLCZ]|-?\d+(?:\.\d+)?", d):
        if tok in "MLCZ":
            res.append(tok)
            continue
        pair.append(float(tok))
        if len(pair) == 2:
            x, y = pair
            res.append(f"{(x + tx) * s:.2f} {(y + ty) * s:.2f}")
            pair = []
    return " ".join(res).replace(" M", "M").replace(" L", "L").replace(" C", "C").replace(" Z", "Z")


def logo(w, h, cls, word="#709CD0"):
    s = w / 873
    return (
        f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Masryef">'
        f'<path d="{scale_path(arc_d, s)}" fill="{ORANGE}" fill-rule="evenodd"/>'
        f'<path d="{scale_path(word_d, s)}" fill="{word}" fill-rule="evenodd"/></svg>'
    )


def arc_deco(cls, color, w):
    # crop to the logo arc (bbox 17,5 .. 855,180), then scale to width w
    s = w / 838
    h = round(175 * s)
    return (
        f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">'
        f'<path d="{scale_path(arc_d, s, -17, -5)}" fill="{color}" fill-rule="evenodd"/></svg>'
    )


def arc_mark(color):
    return (
        f'<svg width="24" height="10" viewBox="0 0 24 10" aria-hidden="true">'
        f'<path d="M1.5 8.5C5.5 3.6 9.2 1.6 12 1.6s6.5 2 10.5 6.9" stroke="{color}" stroke-width="2.4" fill="none" stroke-linecap="round"/></svg>'
    )


def icon_plus(color, size=28):
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 28 28" aria-hidden="true">'
        f'<path d="M14 6v16M6 14h16" stroke="{color}" stroke-width="2" stroke-linecap="round"/></svg>'
    )


def icon_minus(color, size=28):
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 28 28" aria-hidden="true">'
        f'<path d="M6 14h16" stroke="{color}" stroke-width="2" stroke-linecap="round"/></svg>'
    )


icon_globe = (
    f'<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true" fill="none" stroke="{MIST}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">'
    '<circle cx="9" cy="9" r="6.75"/><path d="M2.25 9h13.5"/><path d="M9 2.25c1.9 1.95 2.85 4.2 2.85 6.75S10.9 13.8 9 15.75C7.1 13.8 6.15 11.55 6.15 9S7.1 4.2 9 2.25z"/></svg>'
)
icon_chevron = (
    f'<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true" fill="none" stroke="{MIST}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M3.5 5.25l3.5 3.5 3.5-3.5"/></svg>'
)

# ---- journey line + steps ----
STOPS = [(0.0, (0x5C, 0x82, 0xC8)), (0.35, (0x8F, 0xB2, 0xE3)), (0.70, (0xF6, 0xB9, 0x7A)), (1.0, (0xF4, 0x98, 0x30))]


def color_at(t):
    for (t0, c0), (t1, c1) in zip(STOPS, STOPS[1:]):
        if t0 <= t <= t1:
            k = (t - t0) / (t1 - t0)
            return "#%02X%02X%02X" % tuple(round(a + (b - a) * k) for a, b in zip(c0, c1))
    return "#%02X%02X%02X" % STOPS[-1][1]


xs = [7 + i * 204 for i in range(6)]
grad = "".join(f'<stop offset="{t}" stop-color="#%02X%02X%02X"/>' % c for t, c in STOPS)
dots = "".join(
    f'<circle cx="{x}" cy="12" r="11" fill="{color_at(x / 1200)}" fill-opacity=".18"/>'
    f'<circle cx="{x}" cy="12" r="6" fill="{color_at(x / 1200)}"/>'
    for x in xs
)
journey = (
    f'<svg width="1200" height="24" viewBox="0 0 1200 24" aria-hidden="true"><defs>'
    f'<linearGradient id="jl" x1="0" y1="0" x2="1" y2="0">{grad}</linearGradient></defs>'
    f'<rect x="0" y="10.5" width="1200" height="3" rx="1.5" fill="url(#jl)"/>{dots}</svg>'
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
    f'<div class="step"><p class="step__n" style="color:{color_at(xs[i] / 1200)}">0{i + 1}</p><h3>{t}</h3><p>{d}</p></div>'
    for i, (t, d) in enumerate(steps_data)
)

# ---- map ----
m = json.load(open(D / "data/dotmap800.json"))
W, H = m["w"], m["h"]
kl, du, pe = m["pins"]["kl"], m["pins"]["dubai"], m["pins"]["perth"]


def pin(p, big=False):
    x, y = p
    r = 8 if big else 6
    return (
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{30 if big else 22}" fill="{ORANGE}" fill-opacity=".08"/>'
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{17 if big else 13}" fill="none" stroke="{ORANGE}" stroke-opacity=".45" stroke-width="1.2"/>'
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{ORANGE}"/>'
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 3}" fill="#FFE2B0"/>'
    )


c1 = ((kl[0] + du[0]) / 2, (kl[1] + du[1]) / 2 - 150)
c2 = ((kl[0] + pe[0]) / 2 + 110, (kl[1] + pe[1]) / 2 - 30)
map_svg = (
    f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-label="Offices in Kuala Lumpur, Dubai and Perth">'
    '<defs><linearGradient id="arcg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFC46B"/><stop offset="1" stop-color="#F49830"/></linearGradient></defs>'
    f'<path d="{m["path"]}" fill="#2A3772"/>'
    f'<path d="M{kl[0]:.1f} {kl[1]:.1f}Q{c1[0]:.1f} {c1[1]:.1f} {du[0]:.1f} {du[1]:.1f}" fill="none" stroke="url(#arcg)" stroke-width="2.2" stroke-linecap="round"/>'
    f'<path d="M{kl[0]:.1f} {kl[1]:.1f}Q{c2[0]:.1f} {c2[1]:.1f} {pe[0]:.1f} {pe[1]:.1f}" fill="none" stroke="url(#arcg)" stroke-width="2.2" stroke-linecap="round"/>'
    f"{pin(du)}{pin(pe)}{pin(kl, True)}</svg>"
)
MAP_LEFT, MAP_TOP = 690, 170


def label(p, text, dx=26, dy=-17):
    return f'<span class="pin-label" style="left:{MAP_LEFT + p[0] + dx:.0f}px;top:{MAP_TOP + p[1] + dy:.0f}px">{text}</span>'


pin_labels = label(kl, "Kuala Lumpur <i>HQ</i>", 34, -17) + label(du, "Dubai") + label(pe, "Perth")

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
    f'<figure class="award"><img src="data:image/jpeg;base64,{b64(f"assets/award-{k}.jpg")}" alt="{t}">'
    f'<p class="yr">{y}</p><h3>{t}</h3><p>{body}</p></figure>'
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
    f'<div class="qa"><div class="qa__q"><h3>{q}</h3>{icon_minus(INK) if a else icon_plus(INK)}</div>'
    + (f'<p class="qa__a">{a}</p>' if a else "")
    + "</div>"
    for q, a in qa
)

repl = {
    "FONT_RETHINK_LATIN": b64("fonts/rethink-latin.woff2"),
    "FONT_RETHINK_EXT": b64("fonts/rethink-latinext.woff2"),
    "FONT_ARABIC": b64("fonts/arabic.woff2"),
    "FONT_INTER_CYR": b64("fonts/inter-cyr.woff2"),
    "LOGO_SVG_NAV": logo(124, 64, "nav__logo"),
    "LOGO_SVG_FOOTER": logo(1200, 618, "footer__mark"),
    "ARC_MARK": arc_mark(ORANGE),
    "ARC_MARK_INK": arc_mark(INK),
    "ARC_SVG_CARD": arc_deco("arc", "#FFFFFF", 1000),
    "ARC_SVG_CONTACT": arc_deco("sunrise__arc", "#FFFFFF", 1240),
    "ICON_GLOBE": icon_globe,
    "ICON_CHEVRON": icon_chevron,
    "ICON_PLUS_INK": icon_plus(INK),
    "ICON_MINUS_LIGHT": icon_minus(LIGHT),
    "JOURNEY_SVG": journey,
    "STEPS": steps,
    "MAP_SVG": map_svg,
    "PIN_LABELS": pin_labels,
    "AWARDS": awards,
    "QAS": qas,
    "IMG_SC": b64("assets/reg-sc-white.png"),
    "IMG_LABUAN": b64("assets/reg-labuan-white.png"),
    "IMG_SKM": b64("assets/reg-skm-white.png"),
}
out = src
for k, v in repl.items():
    out = out.replace("{{" + k + "}}", v)
left = re.findall(r"\{\{[A-Z_]+\}\}", out)
if left:
    raise SystemExit(f"unfilled placeholders: {sorted(set(left))}")
(D / "index.html").write_text(out)
print("wrote", D / "index.html", len(out), "bytes")
