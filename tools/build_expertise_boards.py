"""Build the Expertise page revamp boards (Figma pages 10.00 to 10.06) and docs/13 from one data file.

Usage:
  python3 -I tools/build_expertise_boards.py <work_dir> <out_dir>

<work_dir> holds files that are not committed:
  refs/sNN/<rank>-<site>.jpg    Mobbin reference images (third-party)
  today/sNN.jpg                 the section before this round (the wireframe), 1440px wide
  proposals/sNN-desktop.png     the new section from the code, 1440px wide (2x pixels)
  proposals/sNN-phone.png       the new section on a 390px phone (3x pixels)
  proposals/page-desktop.jpg    the whole new page, for the brief board (optional)
<out_dir> receives brief.html and sNN.html (self-contained, ready for Figma's html_to_figma).

Content lives in design/expertise-boards/expertise.json; this script also rewrites docs/13-expertise-revamp.md
from it, so the boards and the document never drift.
"""
import base64
import io
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "design/expertise-boards/expertise.json").read_text())
WORDS = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten"]
N_SEC = len(DATA["sections"])
N_MSG = len(DATA["page"]["messages"])
WORK, OUT = (Path(p) for p in sys.argv[1:3])
OUT.mkdir(parents=True, exist_ok=True)
Image.MAX_IMAGE_PIXELS = None


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def uri(im, fmt="JPEG", q=84):
    buf = io.BytesIO()
    if fmt == "JPEG":
        im.convert("RGB").save(buf, "JPEG", quality=q, optimize=True)
    else:
        im.save(buf, "PNG", optimize=True)
    return f"data:image/{fmt.lower()};base64," + base64.b64encode(buf.getvalue()).decode()


def cover_top(path, w, h, scale=2):
    """Crop to w x h from the top, pre-sized at 2x, so Figma needs no object-fit."""
    im = Image.open(path).convert("RGB")
    W, H = w * scale, h * scale
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0 = (im.width - W) // 2
    return uri(im.crop((x0, 0, x0 + W, H)))


def fit_width(path, w, scale=2, max_h=None):
    im = Image.open(path).convert("RGB")
    s = (w * scale) / im.width
    im = im.resize((w * scale, round(im.height * s)), Image.LANCZOS)
    if max_h and im.height > max_h * scale:
        im = im.crop((0, 0, im.width, max_h * scale))
    return uri(im, q=86), im.height // scale


def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()


FONTS = (
    f'@font-face{{font-family:"Inter Tight";src:url(data:font/woff2;base64,{b64(ROOT / "public/fonts/inter-tight-latin.woff2")}) format("woff2");font-weight:100 900;}}'
    f'@font-face{{font-family:"Inter Tight";src:url(data:font/woff2;base64,{b64(ROOT / "public/fonts/inter-tight-latin-ext.woff2")}) format("woff2");font-weight:100 900;'
    'unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113;}'
    f'@font-face{{font-family:"Readex Pro";src:url(data:font/woff2;base64,{b64(ROOT / "public/fonts/readex-pro-arabic.woff2")}) format("woff2");font-weight:160 700;unicode-range:U+0600-06FF;}}'
)

CSS = FONTS + """
body{margin:0;background:#F2EEEA;font-family:"Inter Tight","Readex Pro",system-ui,sans-serif;color:#0B1838;-webkit-font-smoothing:antialiased}
*{box-sizing:border-box}
h1,h2,h3,p,ul,ol,figure{margin:0;padding:0}
ul,ol{list-style:none}
a{color:inherit;text-decoration:none}
.wall{display:flex;align-items:flex-start;gap:80px;padding:80px;width:max-content}
.board{width:1440px;background:#FFFFFF;padding:96px 120px 120px}
.crumb{display:flex;align-items:center;gap:10px;font-size:14px;line-height:20px;font-weight:500;color:#5F6880}
.crumb b{display:inline-flex;align-items:center;height:24px;padding:0 10px;border-radius:999px;background:#0B1838;color:#FFFFFF;font-size:12px;font-weight:500}
.top{display:grid;grid-template-columns:588px 588px;column-gap:24px;align-items:start;padding-bottom:64px;border-bottom:1px solid #0B1838}
.title{margin-top:24px;font-size:76px;line-height:76px;font-weight:500;letter-spacing:-.02em}
.q{margin-top:24px;font-size:24px;line-height:30px;font-weight:500;letter-spacing:-.01em;color:#B3410E}
.job{margin-top:12px;font-size:20px;line-height:30px;color:#3C4560}
.focal{margin-top:40px;padding:24px;border-radius:24px;background:#0B1838;color:#FFFFFF}
.focal span,.lab{display:block;font-size:12px;line-height:16px;font-weight:500;letter-spacing:.06em;text-transform:uppercase;color:#F49830}
.focal b{display:block;margin-top:8px;font-size:24px;line-height:32px;font-weight:500;letter-spacing:-.01em}
.today{border:1px solid #ECE5DE;border-radius:24px;overflow:hidden}
.today img{display:block}
.today .cap{padding:16px 20px 20px;border-top:1px solid #ECE5DE}
.today .cap span{display:block;font-size:12px;line-height:16px;font-weight:500;letter-spacing:.06em;text-transform:uppercase;color:#5F6880}
.today .cap p{margin-top:6px;font-size:15px;line-height:23px;color:#3C4560}
.h{display:flex;align-items:baseline;justify-content:space-between;gap:48px;margin:72px 0 32px}
.h h2{flex:1 1 auto;font-size:48px;line-height:52px;font-weight:500;letter-spacing:-.015em}
.h p{flex:0 0 340px;font-size:14px;line-height:20px;color:#5F6880;text-align:right}
.must{display:grid;grid-template-columns:588px 588px;column-gap:24px}
.must h3{padding-bottom:12px;border-bottom:1px solid #0B1838;font-size:20px;line-height:28px;font-weight:500}
.must li{display:flex;gap:12px;padding:12px 0;border-bottom:1px solid #ECE5DE;font-size:15px;line-height:23px;color:#3C4560}
.must li i{flex:none;width:8px;height:8px;margin-top:8px;border-radius:999px;background:#F47B20}
.must .del li i{background:#709CD0}
.refs{display:grid;grid-template-columns:repeat(3,384px);gap:48px 24px}
.ref .img{position:relative;width:384px;height:264px;border-radius:12px;overflow:hidden;border:1px solid #ECE5DE;background:#FFF6EE}
.ref .img img{display:block}
.ref .n{position:absolute;left:12px;top:12px;display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;border-radius:999px;background:#0B1838;color:#FFFFFF;font-size:13px;font-weight:500}
.ref .site{display:flex;align-items:baseline;justify-content:space-between;margin-top:16px}
.ref .site b{font-size:20px;line-height:28px;font-weight:500}
.ref .site a{font-size:12px;line-height:16px;font-weight:500;color:#3D6AA3}
.ref .shows{margin-top:6px;font-size:14px;line-height:21px;color:#3C4560}
.ref .good{margin-top:10px;font-size:14px;line-height:21px;color:#0B1838}
.ref .take{display:flex;gap:10px;margin-top:12px;padding-top:12px;border-top:1px solid #ECE5DE;font-size:14px;line-height:21px}
.ref .take i{flex:none;font-style:normal;font-size:11px;line-height:21px;font-weight:500;letter-spacing:.06em;text-transform:uppercase;color:#B3410E}
.goods{display:grid;grid-template-columns:repeat(2,588px);gap:0 24px;border-top:1px solid #ECE5DE}
.gd{display:flex;gap:16px;padding:24px 0;border-bottom:1px solid #ECE5DE}
.gd .num{flex:none;width:32px;font-size:28px;line-height:32px;font-weight:500;color:#F47B20}
.gd b{display:block;font-size:18px;line-height:26px;font-weight:500}
.gd p{margin-top:4px;font-size:15px;line-height:23px;color:#3C4560}
.design{display:grid;grid-template-columns:690px 486px;column-gap:24px}
.design .name{font-size:32px;line-height:38px;font-weight:500;letter-spacing:-.01em}
.design .sum{margin-top:12px;font-size:17px;line-height:27px;color:#3C4560}
.recipe{margin-top:32px;border-top:1px solid #0B1838}
.recipe li{display:grid;grid-template-columns:1fr 200px;column-gap:24px;padding:12px 0;border-bottom:1px solid #ECE5DE;font-size:15px;line-height:23px}
.recipe li span{color:#5F6880}
.notes{display:flex;flex-direction:column;gap:16px}
.note{padding:20px;border-radius:24px;border:1px solid #ECE5DE}
.note .lab{color:#5F6880}
.note p{margin-top:8px;font-size:15px;line-height:23px;color:#3C4560}
.note li{margin-top:8px;font-size:15px;line-height:23px;color:#3C4560}
.note--dark{background:#0B1838;border-color:#0B1838}
.note--dark .lab{color:#F49830}
.note--dark p,.note--dark li{color:#E6EAF2}
.crit{display:grid;grid-template-columns:588px 588px;column-gap:24px}
.crit h3{padding-bottom:12px;border-bottom:1px solid #0B1838;font-size:20px;line-height:28px;font-weight:500}
.crit li{padding:12px 0;border-bottom:1px solid #ECE5DE;font-size:15px;line-height:23px;color:#3C4560}
.crit li b{color:#0B1838;font-weight:500}
.frame{background:#FFFFFF}
.frame .fcap{display:flex;align-items:center;justify-content:space-between;height:72px;padding:0 32px;border-bottom:1px solid #ECE5DE}
.frame .fcap b{font-size:22px;line-height:30px;font-weight:500}
.frame .fcap span{font-size:14px;line-height:20px;color:#5F6880}
.frame img{display:block}
.phone{width:390px}
.phone .fcap{padding:0 20px}
/* brief board */
.lede{margin-top:24px;width:792px;font-size:24px;line-height:34px;color:#3C4560}
.big{margin-top:24px;font-size:96px;line-height:96px;font-weight:500;letter-spacing:-.025em}
.grid2{display:grid;grid-template-columns:588px 588px;column-gap:24px;margin-top:48px}
.aud li{padding:14px 0;border-bottom:1px solid #ECE5DE;font-size:16px;line-height:25px;color:#3C4560}
.remember{padding:32px;border-radius:24px;background:linear-gradient(100deg,#FFC46B 0%,#F49830 50%,#F47B20 100%)}
.remember .lab{color:#0B1838;opacity:.7}
.remember p{margin-top:12px;font-size:28px;line-height:36px;font-weight:500;letter-spacing:-.01em}
.msgs{display:grid;grid-template-columns:repeat(4,282px);gap:24px}
.msg{padding:24px;border-radius:24px;border:1px solid #ECE5DE;min-height:212px}
.msg b{display:block;font-size:13px;line-height:16px;font-weight:500;letter-spacing:.06em;text-transform:uppercase;color:#B3410E}
.msg p{margin-top:12px;font-size:16px;line-height:24px}
.table{border-top:1px solid #0B1838}
.table li{display:grid;grid-template-columns:48px 220px 300px 1fr;column-gap:24px;padding:16px 0;border-bottom:1px solid #ECE5DE;font-size:15px;line-height:23px;align-items:baseline}
.table li .n{font-size:20px;font-weight:500;color:#F47B20}
.table li b{font-size:18px;line-height:26px;font-weight:500}
.table li span{color:#3C4560}
.table li em{font-style:normal;color:#0B1838}
.note-y{margin-top:48px;padding:24px;border-radius:24px;background:#FFF6EE;font-size:16px;line-height:25px;color:#3C4560}
.note-y b{color:#0B1838;font-weight:500}
"""


def page(title, body):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=1440">'
            f'<title>{esc(title)}</title><style>{CSS}</style></head><body>{body}</body></html>')


def lis(items, cls=""):
    return "".join(f'<li><i></i><span>{esc(x)}</span></li>' for x in items)


def brief_board():
    p = DATA["page"]
    secs = DATA["sections"]
    msgs = "".join(f'<div class="msg"><b>{i}. {esc(a)}</b><p>{esc(b)}</p></div>' for i, (a, b) in enumerate(p["messages"], 1))
    rows = "".join(
        f'<li><span class="n">{i:02d}</span><b>{esc(s["name"])}</b><span>{esc(s["question"])}</span><em>{esc(s["focal"])}</em></li>'
        for i, s in enumerate(secs, 1))
    full = ""
    fp = WORK / "proposals/page-desktop.jpg"
    if fp.exists():
        src, h = fit_width(fp, 1200, scale=1)
        full = (f'<div class="h"><h2>The whole page</h2><p>Rendered from the code at 1440px, scaled to fit.</p></div>'
                f'<img src="{src}" width="1200" height="{h}" style="display:block;border:1px solid #ECE5DE;border-radius:12px">')
    rv = p.get("review")
    review = ""
    if rv:
        review = (f'<div class="h"><h2>The whole page, reviewed</h2><p>{esc(rv.get("by", "An independent reviewer"))}</p></div>'
                  f'<div class="crit"><div><h3>What the review found</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in rv.get("found", []))}</ul></div>'
                  f'<div><h3>What changed</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in rv.get("changed", []))}</ul></div></div>')
    rounds = ""
    for rd in p.get("rounds", []):
        rv2 = rd.get("review", {})
        rounds += (f'<div class="h"><h2>{esc(rd["title"])}</h2><p>{esc(rd.get("ask", ""))}</p></div>'
                   f'<div class="crit"><div><h3>What changed</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in rd.get("changed", []))}</ul></div>'
                   f'<div><h3>{esc(rv2.get("label", "Reviewed"))}</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in rv2.get("found", []) + rv2.get("changed", []))}</ul></div></div>')
    return f'''<div class="board" data-frame="brief">
  <p class="crumb"><b>10.00</b>Expertise page revamp · the brief</p>
  <h1 class="big">What the Expertise page<br>has to do.</h1>
  <p class="lede">{esc(p["role"])}</p>
  <div class="grid2">
    <div><h3 class="lab" style="color:#5F6880">Who reads it</h3><ul class="aud">{"".join(f"<li>{esc(a)}</li>" for a in p["audience"])}</ul></div>
    <div class="remember"><span class="lab">What they should remember</span><p>{esc(p["remember"])}</p></div>
  </div>
  <div class="h"><h2>{WORDS[N_MSG]} messages, in the order a buyer asks</h2><p>Each section carries one of them.</p></div>
  <div class="msgs">{msgs}</div>
  <div class="h"><h2>What must be true for the whole page</h2><p>Information: what the page says. Delivery: how it comes across.</p></div>
  <div class="must"><div><h3>Information</h3><ul>{lis(p["must_info"])}</ul></div><div class="del"><h3>Delivery</h3><ul>{lis(p["must_delivery"])}</ul></div></div>
  <div class="h"><h2>{WORDS[N_SEC]} sections, {WORDS[N_SEC].lower()} focal points</h2><p>The question each section answers, and the one thing you see first.</p></div>
  <ul class="table">{rows}</ul>
  <p class="note-y"><b>Before this round.</b> {esc(p["yesterday"])}</p>
  {review}
  {rounds}
  {full}
</div>'''


def section_board(i, s):
    sid = s["id"]
    today = WORK / f"today/{sid}.jpg"
    tsrc, th = fit_width(today, 586, max_h=420) if today.exists() else ("", 0)
    refs = []
    for j, r in enumerate(s.get("refs", []), 1):
        refs.append(
            f'<figure class="ref"><div class="img"><img src="{cover_top(WORK / r["file"], 384, 264)}" width="384" height="264" alt="{esc(r["site"])}">'
            f'<span class="n">{j}</span></div>'
            f'<div class="site"><b>{esc(r["site"])}</b><a href="{esc(r["mobbin_url"])}">Open on Mobbin</a></div>'
            f'<p class="shows">{esc(r["shows"])}</p><p class="good">{esc(r["good"])}</p>'
            f'<p class="take"><i>We take</i><span>{esc(r["take"])}</span></p></figure>')
    goods = "".join(f'<div class="gd"><span class="num">{k}</span><div><b>{esc(a)}</b><p>{esc(b)}</p></div></div>'
                    for k, (a, b) in enumerate(s.get("good", []), 1))
    d = s.get("design", {})
    recipe = "".join(f'<li>{esc(a)}<span>{esc(b)}</span></li>' for a, b in d.get("recipe", []))
    notes = ""
    if d.get("page_tie"):
        notes += f'<div class="note note--dark"><span class="lab">How it fits the page</span><p>{esc(d["page_tie"])}</p></div>'
    if d.get("confirm"):
        notes += '<div class="note"><span class="lab">To confirm with Masryef</span><ul>' + "".join(f"<li>{esc(c)}</li>" for c in d["confirm"]) + "</ul></div>"
    c = s.get("critique", {})
    crit = ""
    if c:
        crit = (f'<div class="h"><h2>Design critique</h2><p>{esc(c.get("by", "An independent reviewer"))}</p></div>'
                f'<div class="crit"><div><h3>What the review found</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in c.get("found", []))}</ul></div>'
                f'<div><h3>What changed</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in c.get("changed", []))}</ul></div></div>')
    board = f'''<div class="board" data-frame="{sid}">
  <div class="top">
    <div>
      <p class="crumb"><b>10.{i:02d}</b>Expertise page revamp · section {i} of {N_SEC}</p>
      <h1 class="title">{esc(s["name"])}</h1>
      <p class="q">“{esc(s["question"])}”</p>
      <p class="job">{esc(s["job"])}</p>
      <div class="focal"><span>Focal point</span><b>{esc(s["focal"])}</b></div>
    </div>
    <div class="today">{f'<img src="{tsrc}" width="586" height="{th}" alt="Before">' if tsrc else ""}<div class="cap"><span>{esc(s.get("today_label", "Before: the wireframe"))}</span><p>{esc(s["today"])}</p></div></div>
  </div>
  <div class="h"><h2>What must be true</h2><p>Information: what the section says. Delivery: how it comes across.</p></div>
  <div class="must"><div><h3>Information</h3><ul>{lis(s["must_info"])}</ul></div><div class="del"><h3>Delivery</h3><ul>{lis(s["must_delivery"])}</ul></div></div>
  {f'<div class="h"><h2>{len(refs)} references from Mobbin</h2><p>{esc(s.get("refs_note", "Picked for the information they carry or the way they show it."))}</p></div><div class="refs">{"".join(refs)}</div>' if refs else ""}
  {f'<div class="h"><h2>What makes them good</h2><p>What the strongest references share.</p></div><div class="goods">{goods}</div>' if goods else ""}
  {f'<div class="h"><h2>The design</h2><p>Which part comes from which reference.</p></div><div class="design"><div><p class="name">{esc(d.get("name", ""))}</p><p class="sum">{esc(d.get("summary", ""))}</p><ul class="recipe">{recipe}</ul></div><div class="notes">{notes}</div></div>' if d else ""}
  {crit}
</div>'''
    frames = ""
    dp, pp = WORK / f"proposals/{sid}-desktop.png", WORK / f"proposals/{sid}-phone.png"
    if dp.exists():
        src, h = fit_width(dp, 1440)
        frames += (f'<div class="frame"><div class="fcap"><b>10.{i:02d} {esc(s["name"])} · desktop</b><span>From the code, 1440px</span></div>'
                   f'<img src="{src}" width="1440" height="{h}" alt="Proposed section, desktop"></div>')
    if pp.exists():
        src, h = fit_width(pp, 390, scale=2)
        frames += (f'<div class="frame phone"><div class="fcap"><b>Phone</b><span>390px</span></div>'
                   f'<img src="{src}" width="390" height="{h}" alt="Proposed section, phone"></div>')
    return f'<div class="wall">{board}{frames}</div>'


def write_doc(path):
    p = DATA["page"]
    L = ["# 13 · Expertise page revamp: the brief, 5 to 6 references per section, and a new design", "",
         "The Expertise page at [b-masryef.luncur.in/expertise/](https://b-masryef.luncur.in/expertise/) is the hub of the advisory services, the firsts and Fast-Track (site plan, [10](10-site-ia-v2.md), section 6.3). "
         + p["yesterday"], "",
         f"**In Figma** (the Masryef file): page **10.00** holds this brief; pages **10.01** to **10.{N_SEC:02d}** hold one section each: the brief, the references, "
         "what makes them good, the design and its critique on the left, and the new section from the code (desktop and phone) on the right.", "",
         "The Mobbin images are third-party, so they are not committed; every reference keeps its Mobbin link.", "",
         "## The page", "", f"**Its job.** {p['role']}", "", "**Who reads it.**", ""]
    L += [f"- {a}" for a in p["audience"]]
    L += ["", f"**What they should remember.** {p['remember']}", "", f"**{WORDS[N_MSG]} messages, in the order a buyer asks.**", ""]
    L += [f"{i}. **{a}.** {b}" for i, (a, b) in enumerate(p["messages"], 1)]
    L += ["", "**What must be true for the whole page: information.**", ""] + [f"- {x}" for x in p["must_info"]]
    L += ["", "**What must be true for the whole page: delivery.**", ""] + [f"- {x}" for x in p["must_delivery"]]
    L += ["", "| # | Section | The visitor asks | Focal point |", "|---|---|---|---|"]
    L += [f"| {i} | {s['name']} | {s['question']} | {s['focal']} |" for i, s in enumerate(DATA["sections"], 1)]
    for i, s in enumerate(DATA["sections"], 1):
        L += ["", "---", "", f"## {i} · {s['name']}", "", f"**The visitor asks:** {s['question']}", "", f"**Job:** {s['job']}", "",
              f"**Focal point:** {s['focal']}", "", f"**Before this round:** {s['today']}", ""]
        if s.get("history"):
            L += [f"**Earlier round:** {s['history']}", ""]
        L += ["**What must be true: information**", ""]
        L += [f"- {x}" for x in s["must_info"]]
        L += ["", "**What must be true: delivery**", ""] + [f"- {x}" for x in s["must_delivery"]]
        if s.get("refs"):
            L += ["", "| # | Site | What it shows | What makes it good | We take | Link |", "|---|---|---|---|---|---|"]
            L += [f"| {j} | {r['site']} | {r['shows']} | {r['good']} | {r['take']} | [Open on Mobbin]({r['mobbin_url']}) |"
                  for j, r in enumerate(s["refs"], 1)]
        if s.get("good"):
            L += ["", "**What makes them good**", ""] + [f"- **{a}** {b}" for a, b in s["good"]]
        d = s.get("design")
        if d:
            L += ["", f"**The design: {d.get('name', '')}.** {d.get('summary', '')}", ""]
            if d.get("recipe"):
                L += ["| Part of the design | From |", "|---|---|"] + [f"| {a} | {b} |" for a, b in d["recipe"]]
            if d.get("page_tie"):
                L += ["", f"**How it fits the page:** {d['page_tie']}"]
            if d.get("confirm"):
                L += ["", "**To confirm with Masryef:**", ""] + [f"- {x}" for x in d["confirm"]]
        c = s.get("critique")
        if c:
            L += ["", f"**Design critique** ({c.get('by', 'independent reviewer')})", ""] + [f"- {x}" for x in c.get("found", [])]
            L += ["", "**What changed after it**", ""] + [f"- {x}" for x in c.get("changed", [])]
    rv = p.get("review")
    if rv:
        L += ["", "---", "", "## The whole page, reviewed", "", f"*{rv.get('by', 'An independent reviewer')}*", "", "**What the review found**", ""]
        L += [f"- {x}" for x in rv.get("found", [])]
        L += ["", "**What changed after it**", ""] + [f"- {x}" for x in rv.get("changed", [])]
    for rd in p.get("rounds", []):
        L += ["", "---", "", f"## Later round: {rd['title']}", "", rd.get("ask", ""), "", "**What changed**", ""]
        L += [f"- {x}" for x in rd.get("changed", [])]
        rv2 = rd.get("review")
        if rv2:
            L += ["", f"**Reviewed** ({rv2.get('by', 'independent reviewer')})", ""] + [f"- {x}" for x in rv2.get("found", [])]
            if rv2.get("changed"):
                L += ["", "**What changed after it**", ""] + [f"- {x}" for x in rv2["changed"]]
    L += ["", "---", "", "## Rebuilding the boards", "", "```bash",
          "python3 -I tools/build_expertise_boards.py <work_dir> out/expertise-boards   # boards for Figma, and this document",
          "```", "", "`<work_dir>` holds the reference images, the before crops and the screenshots of the new sections (see the script's header).", ""]
    Path(path).write_text("\n".join(L))


def main():
    (OUT / "brief.html").write_text(page("Masryef Expertise · brief", f'<div class="wall">{brief_board()}</div>'))
    n = 0
    for i, s in enumerate(DATA["sections"], 1):
        if s.get("refs") or "--all" in sys.argv:
            (OUT / f"{s['id']}.html").write_text(page(f"Masryef Expertise · {s['name']}", section_board(i, s)))
            n += 1
    write_doc(ROOT / "docs/13-expertise-revamp.md")
    print("built brief +", n, "section boards ->", OUT)


if __name__ == "__main__":
    main()
