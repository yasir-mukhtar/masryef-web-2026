"""Build the visual-style benchmark board (Figma page 06) as one self-contained HTML file.

Usage: python3 -I build_style_board.py <board_dir> <fonts_dir>
<board_dir> holds style-benchmark.json, board.css and img/ with the
reference screenshots (made with tools/measure_refs.js; not committed, as they are
third-party pages). <fonts_dir> holds Mona_Sans.woff2 and Mona_Sans_ext.woff2.
"""
import base64
import json
import sys
from pathlib import Path

from PIL import Image

D = Path(sys.argv[1])
F = Path(sys.argv[2])
data = json.loads((D / "style-benchmark.json").read_text())
tok = json.loads((Path(__file__).resolve().parent.parent / "design/hifi-v2/tokens.json").read_text())


def b64(p):
    return base64.b64encode(Path(p).read_bytes()).decode()


def fitted(name, w, h, mode="cover"):
    """Return a JPEG data URI pre-sized to w x h at 2x (no object-fit needed in Figma)."""
    im = Image.open(D / "img" / f"{name}.jpg").convert("RGB")
    W, H = w * 2, h * 2
    if mode == "cover":
        s = max(W / im.width, H / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        x0 = (im.width - W) // 2 if name.startswith("payoneer") else 0
        im = im.crop((x0, 0, x0 + W, H))
    else:
        s = min(W / im.width, H / im.height)
        im2 = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        im = Image.new("RGB", (W, H), (255, 255, 255))
        im.paste(im2, ((W - im2.width) // 2, (H - im2.height) // 2))
    out = D / "img" / f"_{name}_{w}x{h}.jpg"
    im.save(out, quality=84)
    return f"data:image/jpeg;base64,{b64(out)}"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def label(text):
    return f'<p class="label"><i></i>{esc(text)}</p>'


# ---------- reference cards ----------
cards = []
for r in data["references"]:
    sw = "".join(
        f'<span class="sw"><b style="background:{c}"></b>{esc(c)} <em>{esc(n)}</em></span>' for c, n in r["colors"]
    )
    good = "".join(f"<li>{esc(g)}</li>" for g in r["good"])
    note = f'<p class="note">{esc(r["note"])}</p>' if r.get("note") else ""
    cards.append(
        f'''<article class="ref">
  <img class="ref__img" src="{fitted(r["key"], 528, 330)}" width="528" height="330" alt="{esc(r["name"])} home page">
  <div class="ref__body">
    <div class="ref__top"><h3>{esc(r["name"])}</h3><span class="tag">{esc(r["tag"])}</span></div>
    <p class="url">{esc(r["url"].replace("https://", ""))}</p>
    <ul class="good">{good}</ul>
    <dl class="spec">
      <dt>Type</dt><dd>{esc(r["type"])}</dd>
      <dt>Colour</dt><dd class="sws">{sw}</dd>
      <dt>Shape</dt><dd>{esc(r["shape"])}</dd>
      <dt>Space</dt><dd>{esc(r["space"])}</dd>
      <dt>Accent</dt><dd>{esc(r["accent"])} of the page</dd>
    </dl>{note}
  </div>
</article>'''
    )

# ---------- numbers table ----------
def bar(v, cls):
    w = max(2, round(v / 100 * 180)) if v > 0 else 0
    return f'<span class="bar"><span class="bar__fill {cls}" style="width:{w}px"></span></span><span class="pct">{v:g}%</span>'


rows = []
for name, white, acc, dark, sizes, weight, corners in data["numbers"]["rows"]:
    cls = "v1" if name == "Masryef v1" else ("v2" if name.startswith("Masryef v2") else "")
    rows.append(
        f'<tr class="{cls}"><th>{esc(name)}</th><td>{bar(white, "f-white")}</td><td>{bar(acc, "f-acc")}</td>'
        f'<td>{bar(dark, "f-dark")}</td><td class="n">{sizes}</td><td class="n">{esc(weight)}</td><td class="n">{esc(corners)}</td></tr>'
    )
heads = "".join(f"<th>{esc(c)}</th>" for c in data["numbers"]["columns"])

# ---------- principles ----------
princ = "".join(
    f'<div class="pr"><h3>{esc(t)}</h3><p>{esc(x)}</p><p class="ev">{esc(e)}</p></div>' for t, x, e in data["principles"]
)

# ---------- detail studies + Mobbin ----------
details = "".join(
    f'<figure class="det"><img src="{fitted(k, 816, 330, "contain" if k == "brex-stats" else "cover")}" width="816" height="330" alt="{esc(t)}"><figcaption><b>{esc(t)}</b>{esc(c)}</figcaption></figure>'
    for k, t, c in data["details"]
)
mobbin = "".join(
    f'<figure class="mb"><img src="{fitted("mb-" + k, 528, 330, "contain")}" width="528" height="330" alt="{esc(t)}">'
    f'<figcaption><b>{esc(t)}</b><span>{esc(c)}</span><a href="{u}">{esc(u.replace("https://", ""))}</a></figcaption></figure>'
    for k, t, u, c in data["mobbin"]
)

# ---------- v2 spec ----------
swatches = "".join(
    f'<div class="pal"><span class="pal__chip{" pal__chip--line" if c["hex"] in ("#FFFFFF",) else ""}" style="background:{c["hex"]}"></span>'
    f'<b>{esc(c["name"])}</b><span class="hex">{c["hex"]}</span><span>{esc(c["use"])}</span>'
    + (f'<span class="share">{esc(c["share"])}</span>' if c["share"] else "")
    + "</div>"
    for c in tok["color"]
)
specimen = "".join(
    f'<div class="ts"><div class="ts__meta"><b>{t["name"]}</b><span>{t["size"]}/{t["lh"]} · {"Regular" if t["weight"] == 400 else "Medium"} · {t["ls"]:g}%</span><span>{esc(t["use"])}</span></div>'
    f'<p style="font-size:{t["size"]}px;line-height:{t["lh"]}px;font-weight:{t["weight"]};letter-spacing:{t["ls"] / 100:.3f}em">{esc(t["sample"])}</p></div>'
    for t in tok["type"]
)
spaces = "".join(
    f'<div class="sp"><span class="sp__box" style="width:{s}px;height:{s}px"></span><span>{s}</span></div>' for s in tok["space"]
)
radii = "".join(
    f'<div class="rd"><span class="rd__box" style="border-radius:{r}px"></span><b>{"Pill" if r == 999 else str(r) + "px"}</b><span>{esc(n)}</span></div>'
    for n, r in tok["radius"]
)
L = tok["layout"]

css = (D / "board.css").read_text()
html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=1920">
<title>Masryef · Visual style benchmark</title>
<style>
@font-face{{font-family:"Mona Sans";src:url(data:font/woff2;base64,{b64(F / "Mona_Sans.woff2")}) format("woff2");font-weight:300 700;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;}}
@font-face{{font-family:"Mona Sans";src:url(data:font/woff2;base64,{b64(F / "Mona_Sans_ext.woff2")}) format("woff2");font-weight:300 700;unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF;}}
{css}
</style></head>
<body><main class="board">

<header class="intro" aria-label="Header">
  {label("06 · Visual style benchmark")}
  <h1>What makes polished finance sites look good, measured.</h1>
  <p class="lede">The direction of the first hi-fi was right; the execution was not. So we measured nine sites with the vibe we want (the client’s three references, five finance brands and one Islamic finance brand), plus six Mobbin references, and turned what they share into one visual style for v2.</p>
  <p class="meta">{esc(data["measured"])} · Masryef v1 measured the same way</p>
</header>

<section class="block" aria-label="References">
  <div class="head">{label("The references")}<h2>Nine sites, and why each is here.</h2></div>
  <div class="refs">{"".join(cards)}</div>
</section>

<section class="block" aria-label="Numbers">
  <div class="head">{label("By the numbers")}<h2>Where v1 drifted from every reference.</h2>
  <p class="lede">The same measurements on each full page. v1 had almost no white, four to seven times the usual amount of accent colour and nearly twice as many text sizes.</p></div>
  <table class="nums"><thead><tr><th>Site</th>{heads}</tr></thead><tbody>{"".join(rows)}</tbody></table>
  <p class="note">{esc(data["numbers"]["note"])}</p>
</section>

<section class="block" aria-label="Principles">
  <div class="head">{label("What makes them good")}<h2>Eight things they all do.</h2></div>
  <div class="prs">{princ}</div>
  <div class="dets">{details}</div>
</section>

<section class="block" aria-label="Mobbin references">
  <div class="head">{label("Mobbin references")}<h2>Section-level models for v2.</h2></div>
  <div class="mbs">{mobbin}</div>
</section>

<section class="block block--spec" aria-label="Masryef v2 visual style">
  <div class="head">{label("Masryef v2 · visual style")}<h2>The rules v2 is built on.</h2>
  <p class="lede">Pure white and Masryef navy carry the page. Orange is saved for the next step: the main button, small markers, the hero sunrise and the map pins. One typeface, Mona Sans, in two weights.</p></div>

  <h3 class="sub">Colour</h3>
  <div class="pals">{swatches}</div>

  <h3 class="sub">Type · Mona Sans, Regular and Medium</h3>
  <div class="tss">{specimen}</div>

  <div class="two">
    <div>
      <h3 class="sub">Space · 8-point scale</h3>
      <div class="sps">{spaces}</div>
      <p class="body">Frame {L["frame"]}px · content {L["container"]}px · {L["columns"]} columns · {L["gutter"]}px gutter · {L["section"]}px above and below every section · {L["head_to_content"]}px between a section heading and its content.</p>
    </div>
    <div>
      <h3 class="sub">Corners and lines</h3>
      <div class="rds">{radii}</div>
      <p class="body">1px lines in line/200 separate content on white. No shadows on cards; one soft shadow is kept for floating elements.</p>
    </div>
  </div>

  <h3 class="sub">Buttons and fields</h3>
  <div class="comps">
    <div class="comp"><a class="btn btn--primary">Let’s talk</a><a class="btn btn--secondary">Explore services</a><span class="chip">P2P financing</span></div>
    <div class="comp comp--dark"><a class="btn btn--primary">Let’s talk</a><a class="btn btn--ghost">Explore services</a><span class="chip chip--dark">Digital banks</span></div>
    <div class="comp"><div class="field"><span>Email *</span><div class="input">you@company.com</div></div></div>
  </div>

  <div class="two dodont">
    <div><h3 class="sub">Do</h3><ul>
      <li>Pure white #FFFFFF for every light surface.</li>
      <li>Navy for headings, slate for body text.</li>
      <li>Regular weight for big type, Medium for small titles.</li>
      <li>The same heading size and section spacing everywhere.</li>
      <li>One card style: white, 1px line, 12px corners.</li>
      <li>One expressive moment: the hero sunrise.</li>
    </ul></div>
    <div><h3 class="sub">Avoid</h3><ul>
      <li>Cream, ivory or any other broken white.</li>
      <li>Orange or blue as full-width section colours.</li>
      <li>Glow blobs, blurred lights and arcs inside cards.</li>
      <li>Gradient cards next to white, navy and beige cards.</li>
      <li>Corners above 16px, except pill-shaped chips.</li>
      <li>More than seven text sizes.</li>
    </ul></div>
  </div>
</section>

</main></body></html>'''
(D / "board.html").write_text(html)
print("wrote", D / "board.html", len(html), "bytes")
