"""Export the home page section artwork for the website.

Usage: python3 -I tools/build_site_art.py

Writes public/art/*.svg (decorative SVGs, scaled by CSS), public/images/regulators/*.png,
public/images/awards/*.jpg and src/data/art.json (positions the components need: the sun's
path steps and the map pins). The drawings come from tools/sectionscenes.py, the same code
that draws the Figma boards, so the site and Figma stay in step.
"""
import json
import shutil
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sectionscenes as S  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "public/art"
ART.mkdir(parents=True, exist_ok=True)


def save(name, svg_text):
    svg_text = svg_text.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    (ART / f"{name}.svg").write_text(svg_text)
    return len(svg_text)


files = {
    "stage-wide": S.art_stage(420, 536),
    "stage-tall": S.art_stage(358, 300),
    "stage": S.art_stage(358, 236),
    "seal": S.art_seal(),
    "sig-1": S.art_sig(0),
    "sig-2": S.art_sig(1),
    "cta-sun": S.art_cta_sun(),
    "stars-dawn": S.art_stars(1, top=0, bottom=.55),
    "stars-night": S.art_stars(2, n=40, top=0, bottom=.85),
    "sky-sun": S.art_sky_sun(),
    "path-earth": S.art_s04_sky(earth=True, path_on=False),
    "path-sun": S.art_s04_sky(earth=False, path_on=True),
    "why-glow": S.art_s05_glow(),
    "impact-map": S.art_s06_map(),
    "dots-100": S.art_dots100(),
    "dots-200": S.art_dots200(),
    "ring-90": S.art_ring90(),
    "cluster-40": S.art_cluster40(),
    "sunburst": S.art_sunburst(),
    "awards-glow": S.art_s07_glow(),
    "laurel": S.laurel_svg(32, 30, 16, 15, 11, n=4, leaf=7),
    "laurel-big": S.art_laurel_big(),
    "contact-sky": S.art_s09_sky(),
    "footer-earth": S.art_s10_earth(),
}
# the stage art is wrapped in a span for the boards; keep only the svg
files = {k: v[v.index("<svg"):v.rindex("</svg>") + 6] for k, v in files.items()}
sizes = {k: save(k, v) for k, v in files.items()}

# positions for the components
pins = S.art_s06_map.pins
mw, mh = 588, 330
steps = []
for i, ((x, y, _), (n, t, d, g)) in enumerate(zip(S.s04_points(), S.S04_STEPS)):
    side = "below" if i < 4 else ("above" if i == 4 else "sun")
    steps.append({"n": n, "title": t.replace("&amp;", "&"), "text": d, "get": g, "x": x, "y": round(y, 1), "side": side})
data = {
    "path": {"width": S.S04["W"], "height": S.S04["H"], "steps": steps},
    "map": {"width": mw, "height": mh, "pins": {k: [round(v[0] / mw * 100, 2), round(v[1] / mh * 100, 2)] for k, v in pins.items() if k in ("kl", "du", "pe")}},
}
(ROOT / "src/data").mkdir(parents=True, exist_ok=True)
(ROOT / "src/data/art.json").write_text(json.dumps(data, indent=2) + "\n")

# regulator logos (white, trimmed) and award photos
REG = ROOT / "public/images/regulators"
REG.mkdir(parents=True, exist_ok=True)
for key, h in (("sc", 46), ("labuan", 30), ("skm", 40)):
    im = Image.open(ROOT / f"design/hifi/assets/reg-{key}-white.png").convert("RGBA")
    im = im.crop(im.getbbox())
    w = round(im.width * h * 2 / im.height)
    im.resize((w, h * 2), Image.LANCZOS).save(REG / f"{key}.png", optimize=True)
AW = ROOT / "public/images/awards"
AW.mkdir(parents=True, exist_ok=True)
for i in range(1, 7):
    shutil.copy(ROOT / f"design/hifi-v2/assets/award-a{i}.jpg", AW / f"award-{i}.jpg")

for k, v in sorted(sizes.items(), key=lambda kv: -kv[1]):
    print(f"{k:14} {v / 1024:7.1f} KB")
