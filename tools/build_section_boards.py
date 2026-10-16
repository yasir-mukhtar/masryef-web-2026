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


from sectionscenes import ART, S04, S9H, S10H, EARTH, svg, stops  # noqa: E402,F401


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
