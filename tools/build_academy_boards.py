"""Build the Academy revamp boards (Figma pages 12.00 to 12.07) from docs/15.

Usage:
  python3 -I tools/build_academy_boards.py <work_dir> <out_dir>

The content comes from docs/15-academy-revamp.md, so the boards and the document never drift:
the page brief, and for each section its brief, references, what makes them good, the design, what
it was before its review, the critique and what changed after it (and a re-check where there was
one). The layout is the Who we serve boards' (tools/build_serve_boards.py).

<work_dir> holds files that are not committed:
  refs/sNN/<rank>-<site>.jpg    Mobbin reference images (third-party)
  before/sNN.jpg                the section on the wireframe page, 1440px wide (if it had one)
    proposals/sNN-desktop.png     the section now, from the code, 1440px wide (2x pixels)
  proposals/sNN-phone.png       the section now on a 390px phone (2x pixels)
  proposals/page-desktop.jpg    the whole page now, for the brief board
<out_dir> receives brief.html and sNN.html (self-contained, ready for Figma's html_to_figma).
"""
import base64
import io
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DOC = (ROOT / "docs/15-academy-revamp.md").read_text()
WORK, OUT = (Path(p) for p in sys.argv[1:3])
OUT.mkdir(parents=True, exist_ok=True)
Image.MAX_IMAGE_PIXELS = None
PAGE_NO = "12"


# ---------- reading docs/15 ----------

def md(s):
    """Markdown bold, code and links inside one line, as plain text."""
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("**", "").replace("`", "")
    return s.strip()


def blocks(text):
    """Split on '## ' headings: {heading: body}."""
    out = {}
    for part in re.split(r"\n## ", "\n" + text)[1:]:
        head, _, body = part.partition("\n")
        out[head.strip()] = body
    return out


def line_after(body, label):
    m = re.search(r"^\*\*" + re.escape(label) + r"\*\*\s*(.*)$", body, re.M)
    return md(m.group(1)) if m else ""


def bullets_after(body, label):
    """The '- ' list that follows a line starting with **label**."""
    m = re.search(r"^\*\*" + re.escape(label) + r"\*\*.*$", body, re.M)
    if not m:
        return []
    items, started = [], False
    for ln in body[m.end():].split("\n"):
        if ln.startswith("- "):
            items.append(md(ln[2:]))
            started = True
        elif ln.strip() == "" and not started:
            continue
        elif ln.strip() == "":
            break
        elif started and ln.startswith("  "):
            items[-1] += " " + md(ln)
        else:
            break
    return items


def label_note(body, label):
    """The text in brackets after **label** on its line."""
    m = re.search(r"^\*\*" + re.escape(label) + r"\*\*\s*\((.*)\)\s*$", body, re.M)
    return md(m.group(1)) if m else ""


def table_after(body, first_header):
    m = re.search(r"^\|\s*" + re.escape(first_header) + r".*$", body, re.M)
    if not m:
        return []
    rows = []
    for ln in body[m.end():].split("\n")[2:]:
        if not ln.startswith("|"):
            break
        rows.append([c.strip() for c in ln.strip().strip("|").split("|")])
    return rows


def page_data():
    b = blocks(DOC)["The page"]
    msgs = [(md(a), md(c)) for a, c in re.findall(r"^\d+\.\s+\*\*(.+?)\*\*\s*(.*)$", b, re.M)]
    secs = [{"n": r[0], "name": md(r[1]), "question": md(r[2]), "focal": md(r[3])} for r in table_after(b, "# | Section")]
    return {
        "role": line_after(b, "Its job."),
        "audience": bullets_after(b, "Who reads it."),
        "remember": line_after(b, "What they should remember."),
        "messages": msgs,
        "must_info": bullets_after(b, "What must be true for the whole page: information."),
        "must_delivery": bullets_after(b, "What must be true for the whole page: delivery."),
        "sections": secs,
    }


def section_data(head, b):
    i, _, name = head.partition(" · ")
    refs = []
    for r in table_after(b, "# | Site"):
        url = re.search(r"\((https?://[^)]+)\)", r[5])
        refs.append({"site": md(r[1]), "shows": md(r[2]), "good": md(r[3]), "take": md(r[4]), "url": url.group(1) if url else ""})
    goods = [(md(a), md(c)) for a, c in re.findall(r"^- \*\*(.+?)\*\*\s*(.*)$", b.split("**What makes them good**")[1].split("**The design")[0], re.M)] if "**What makes them good**" in b else []
    dm = re.search(r"^\*\*The design: (.+?)\.\*\*\s*(.*)$", b, re.M)
    return {
        "i": int(i),
        "id": f"s{int(i):02d}",
        "name": name.strip(),
        "question": line_after(b, "The visitor asks:"),
        "job": line_after(b, "Job:"),
        "focal": line_after(b, "Focal point:"),
        "before": line_after(b, "Before this round:"),
        "must_info": bullets_after(b, "What must be true: information"),
        "must_delivery": bullets_after(b, "What must be true: delivery"),
        "refs": refs,
        "good": goods,
        "design": {
            "name": md(dm.group(1)) if dm else "",
            "summary": md(dm.group(2)) if dm else "",
            "recipe": [(md(a), md(c)) for a, c in table_after(b, "Part of the design")],
            "tie": line_after(b, "How it fits the page:"),
            "confirm": bullets_after(b, "To confirm with Masryef:"),
        },
        "round2": {
            "asked": bullets_after(b, "Round 2: what the client asked"),
            "changed": bullets_after(b, "What changed in round 2"),
            "was": "",
        },
        "critique": {
            "by": label_note(b, "Design critique"),
            "found": bullets_after(b, "Design critique"),
            "changed": bullets_after(b, "What changed after it"),
            "was": line_after(b, "Round 1 was:") or line_after(b, "Before the review:"),
            "was_label": "Round 1 was" if line_after(b, "Round 1 was:") else "Before the review",
            "recheck_by": label_note(b, "Re-check"),
            "recheck": bullets_after(b, "Re-check"),
            "recheck_changed": bullets_after(b, "What changed after the re-check"),
        },
    }


def review_data():
    b = blocks(DOC).get("The whole page, reviewed", "")
    by = re.search(r"^\*(.+)\*\s*$", b, re.M)
    out = {"by": md(by.group(1)) if by else "", "found": bullets_after(b, "What the review found"),
           "changed": bullets_after(b, "What changed after it")}
    r2 = blocks(DOC).get("Round 2: the client's review", "")
    out["r2_asked"] = bullets_after(r2, "What the client asked")
    out["r2_changed"] = bullets_after(r2, "What changed")
    out["r2_review"] = bullets_after(r2, "What the round 2 review found")
    out["r2_review_changed"] = bullets_after(r2, "What changed after the round 2 review")
    return out


PAGE = page_data()
SECTIONS = [section_data(h, b) for h, b in blocks(DOC).items() if re.match(r"^\d+ · ", h)]
REVIEW = review_data()


# ---------- images ----------

def uri(im, fmt="JPEG", q=84):
    buf = io.BytesIO()
    if fmt == "JPEG":
        im.convert("RGB").save(buf, "JPEG", quality=q, optimize=True)
    else:
        im.save(buf, "PNG", optimize=True)
    return f"data:image/{fmt.lower()};base64," + base64.b64encode(buf.getvalue()).decode()


def cover_top(path, w, h, scale=2):
    """Crop to w x h from the top, pre-sized at 2x, so Figma needs no object-fit. Mobbin's footer bar
    (the last 7% of its images) is cut off first."""
    im = Image.open(path).convert("RGB")
    im = im.crop((0, 0, im.width, round(im.height * 0.93)))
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


# ---------- the boards ----------

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


FONTS = (
    f'@font-face{{font-family:"Inter Tight";src:url(data:font/woff2;base64,{b64(ROOT / "public/fonts/inter-tight-latin.woff2")}) format("woff2");font-weight:100 900;}}'
    f'@font-face{{font-family:"Inter Tight";src:url(data:font/woff2;base64,{b64(ROOT / "public/fonts/inter-tight-latin-ext.woff2")}) format("woff2");font-weight:100 900;'
    'unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+1EF2-1EFF,U+2011,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113;}'
)

CSS = FONTS + """
body{margin:0;background:#F2EEEA;font-family:"Inter Tight",system-ui,sans-serif;color:#0B1838;-webkit-font-smoothing:antialiased}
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
.today--none .cap{border-top:0}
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
.was{margin-bottom:24px;padding:20px 24px;border-radius:12px;background:#FFF6EE;font-size:16px;line-height:25px;color:#3C4560}
.was b{color:#0B1838;font-weight:500}
.crit{display:grid;grid-template-columns:588px 588px;column-gap:24px}
.crit h3{padding-bottom:12px;border-bottom:1px solid #0B1838;font-size:20px;line-height:28px;font-weight:500}
.crit li{padding:12px 0;border-bottom:1px solid #ECE5DE;font-size:15px;line-height:23px;color:#3C4560}
.r2{padding:40px;border-radius:24px;background:linear-gradient(160deg,#FFC46B 0%,#F49830 52%,#F47B20 100%)}
.r2 .was{margin-bottom:24px;font-size:17px;line-height:27px}
.r2 .crit h3{border-bottom-color:rgba(11,24,56,.4)}
.r2 .crit li{border-bottom-color:rgba(11,24,56,.18);color:#0B1838}
.frame{background:#FFFFFF}
.frame .fcap{display:flex;align-items:center;justify-content:space-between;height:72px;padding:0 32px;border-bottom:1px solid #ECE5DE}
.frame .fcap b{font-size:22px;line-height:30px;font-weight:500}
.frame .fcap span{font-size:14px;line-height:20px;color:#5F6880}
.frame img{display:block}
.phone{width:390px}
.phone .fcap{padding:0 20px}
.stack{display:flex;flex-direction:column;gap:80px}
.lede{margin-top:24px;width:792px;font-size:24px;line-height:34px;color:#3C4560}
.big{margin-top:24px;font-size:96px;line-height:96px;font-weight:500;letter-spacing:-.025em}
.grid2{display:grid;grid-template-columns:588px 588px;column-gap:24px;margin-top:48px}
.aud li{padding:14px 0;border-bottom:1px solid #ECE5DE;font-size:16px;line-height:25px;color:#3C4560}
.remember{padding:32px;border-radius:24px;background:linear-gradient(100deg,#FFC46B 0%,#F49830 50%,#F47B20 100%)}
.remember .lab{color:#0B1838;opacity:.7}
.remember p{margin-top:12px;font-size:28px;line-height:36px;font-weight:500;letter-spacing:-.01em}
.msgs{display:grid;grid-template-columns:repeat(3,384px);gap:24px}
.msg{padding:24px;border-radius:24px;border:1px solid #ECE5DE;min-height:180px}
.msg b{display:block;font-size:13px;line-height:16px;font-weight:500;letter-spacing:.06em;text-transform:uppercase;color:#B3410E}
.msg p{margin-top:12px;font-size:16px;line-height:24px}
.table{border-top:1px solid #0B1838}
.table li{display:grid;grid-template-columns:48px 220px 300px 1fr;column-gap:24px;padding:16px 0;border-bottom:1px solid #ECE5DE;font-size:15px;line-height:23px;align-items:baseline}
.table li .n{font-size:20px;font-weight:500;color:#F47B20}
.table li b{font-size:18px;line-height:26px;font-weight:500}
.table li span{color:#3C4560}
.table li em{font-style:normal;color:#0B1838}
"""


def page(title, body):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=1440">'
            f'<title>{esc(title)}</title><style>{CSS}</style></head><body>{body}</body></html>')


def lis(items):
    return "".join(f'<li><i></i><span>{esc(x)}</span></li>' for x in items)


def plain(items):
    return "".join(f"<li>{esc(x)}</li>" for x in items)


def brief_board():
    p = PAGE
    msgs = "".join(f'<div class="msg"><b>{i}. {esc(a.rstrip("."))}</b><p>{esc(b)}</p></div>' for i, (a, b) in enumerate(p["messages"], 1))
    rows = "".join(
        f'<li><span class="n">{int(s["n"]):02d}</span><b>{esc(s["name"])}</b><span>{esc(s["question"])}</span><em>{esc(s["focal"])}</em></li>'
        for s in p["sections"])
    full = ""
    fp = WORK / "proposals/page-desktop.jpg"
    if fp.exists():
        src, h = fit_width(fp, 1200, scale=1)
        full = (f'<div class="h"><h2>The whole page</h2><p>Rendered from the code at 1440px, scaled to fit.</p></div>'
                f'<img src="{src}" width="1200" height="{h}" style="display:block;border:1px solid #ECE5DE;border-radius:12px">')
    rv = REVIEW
    review = ""
    if rv["r2_asked"]:
        review += (f'<div class="h"><h2>Round 2: the client\'s review</h2><p>What the client asked after the first preview, and what changed.</p></div>'
                   f'<div class="r2"><div class="crit"><div><h3>What the client asked</h3><ul>{plain(rv["r2_asked"])}</ul></div>'
                   f'<div><h3>What changed</h3><ul>{plain(rv["r2_changed"])}</ul></div></div></div>')
    if rv["r2_review"]:
        review += (f'<div class="h"><h2>Round 2, reviewed</h2><p>An independent reviewer (Opus, high effort) on the whole page after round 2.</p></div>'
                   f'<div class="crit"><div><h3>What the review found</h3><ul>{plain(rv["r2_review"])}</ul></div>'
                   f'<div><h3>What changed</h3><ul>{plain(rv["r2_review_changed"])}</ul></div></div>')
    if rv["found"]:
        review += (f'<div class="h"><h2>The whole page, reviewed</h2><p>{esc(rv["by"])}</p></div>'
                   f'<div class="crit"><div><h3>What the review found</h3><ul>{plain(rv["found"])}</ul></div>'
                   f'<div><h3>What changed</h3><ul>{plain(rv["changed"])}</ul></div></div>')
    return f'''<div class="board" data-frame="brief">
  <p class="crumb"><b>{PAGE_NO}.00</b>Academy page revamp · the brief</p>
  <h1 class="big">What the Academy<br>page has to do.</h1>
  <p class="lede">{esc(p["role"])}</p>
  <div class="grid2">
    <div><h3 class="lab" style="color:#5F6880">Who reads it</h3><ul class="aud">{plain(p["audience"])}</ul></div>
    <div class="remember"><span class="lab">What they should remember</span><p>{esc(p["remember"])}</p></div>
  </div>
  <div class="h"><h2>{len(p["messages"])} messages, in the order a buyer asks</h2><p>Each section carries one of them.</p></div>
  <div class="msgs">{msgs}</div>
  <div class="h"><h2>What must be true for the whole page</h2><p>Information: what the page says. Delivery: how it comes across.</p></div>
  <div class="must"><div><h3>Information</h3><ul>{lis(p["must_info"])}</ul></div><div class="del"><h3>Delivery</h3><ul>{lis(p["must_delivery"])}</ul></div></div>
  <div class="h"><h2>{len(p["sections"])} sections, {len(p["sections"])} focal points</h2><p>The question each section answers, and the one thing you see first.</p></div>
  <ul class="table">{rows}</ul>
  {review}
  {full}
</div>'''


def section_board(s):
    sid, i, n = s["id"], s["i"], len(SECTIONS)
    before = WORK / f"before/{sid}.jpg"
    if before.exists():
        tsrc, th = fit_width(before, 586, max_h=420)
        today = (f'<div class="today"><img src="{tsrc}" width="586" height="{th}" alt="Before">'
                 f'<div class="cap"><span>Before: the wireframe</span><p>{esc(s["before"])}</p></div></div>')
    else:
        today = f'<div class="today today--none"><div class="cap"><span>Before: the wireframe</span><p>{esc(s["before"])}</p></div></div>'
    refs = []
    for j, r in enumerate(s["refs"], 1):
        img = next((WORK / f"refs/{sid}").glob(f"{j}-*.jpg"))
        refs.append(
            f'<figure class="ref"><div class="img"><img src="{cover_top(img, 384, 264)}" width="384" height="264" alt="{esc(r["site"])}">'
            f'<span class="n">{j}</span></div>'
            f'<div class="site"><b>{esc(r["site"])}</b><a href="{esc(r["url"])}">Open on Mobbin</a></div>'
            f'<p class="shows">{esc(r["shows"])}</p><p class="good">{esc(r["good"])}</p>'
            f'<p class="take"><i>We take</i><span>{esc(r["take"])}</span></p></figure>')
    goods = "".join(f'<div class="gd"><span class="num">{k}</span><div><b>{esc(a)}</b><p>{esc(b)}</p></div></div>'
                    for k, (a, b) in enumerate(s["good"], 1))
    d = s["design"]
    recipe = "".join(f'<li>{esc(a)}<span>{esc(b)}</span></li>' for a, b in d["recipe"])
    notes = ""
    if d["tie"]:
        notes += f'<div class="note note--dark"><span class="lab">How it fits the page</span><p>{esc(d["tie"])}</p></div>'
    if d["confirm"]:
        notes += f'<div class="note"><span class="lab">To confirm with Masryef</span><ul>{plain(d["confirm"])}</ul></div>'
    r2 = s["round2"]
    round2 = ""
    if r2["asked"] or r2["changed"]:
        was = f'<p class="was"><b>Round 1 was:</b> {esc(r2["was"])}</p>' if r2["was"] else ""
        round2 = (f'<div class="h"><h2>Round 2: the client\'s review</h2><p>What the client asked after the first preview, and what changed.</p></div>'
                  f'<div class="r2">{was}<div class="crit"><div><h3>What the client asked</h3><ul>{plain(r2["asked"])}</ul></div>'
                  f'<div><h3>What changed</h3><ul>{plain(r2["changed"])}</ul></div></div></div>')
    c = s["critique"]
    crit = ""
    if c["found"]:
        was = f'<p class="was"><b>{esc(c["was_label"])}:</b> {esc(c["was"])}</p>' if c["was"] else ""
        crit = (f'<div class="h"><h2>{"Round 1 critique" if round2 else "Design critique"}</h2><p>{esc(c["by"])}</p></div>'
                f'{was}<div class="crit"><div><h3>What the review found</h3><ul>{plain(c["found"])}</ul></div>'
                f'<div><h3>What changed</h3><ul>{plain(c["changed"])}</ul></div></div>')
    if c["recheck"]:
        crit += (f'<div class="h"><h2>Re-check</h2><p>{esc(c["recheck_by"])}</p></div>'
                 f'<div class="crit"><div><h3>What the re-check found</h3><ul>{plain(c["recheck"])}</ul></div>'
                 f'<div><h3>What changed</h3><ul>{plain(c["recheck_changed"])}</ul></div></div>')
    board = f'''<div class="board" data-frame="{sid}">
  <div class="top">
    <div>
      <p class="crumb"><b>{PAGE_NO}.{i:02d}</b>Academy page revamp · section {i} of {n}</p>
      <h1 class="title">{esc(s["name"])}</h1>
      <p class="q">“{esc(s["question"])}”</p>
      <p class="job">{esc(s["job"])}</p>
      <div class="focal"><span>Focal point</span><b>{esc(s["focal"])}</b></div>
    </div>
    {today}
  </div>
  <div class="h"><h2>What must be true</h2><p>Information: what the section says. Delivery: how it comes across.</p></div>
  <div class="must"><div><h3>Information</h3><ul>{lis(s["must_info"])}</ul></div><div class="del"><h3>Delivery</h3><ul>{lis(s["must_delivery"])}</ul></div></div>
  <div class="h"><h2>{len(refs)} references from Mobbin</h2><p>Picked for the information they carry or the way they show it.</p></div><div class="refs">{"".join(refs)}</div>
  <div class="h"><h2>What makes them good</h2><p>What the strongest references share.</p></div><div class="goods">{goods}</div>
  <div class="h"><h2>The design</h2><p>Which part comes from which reference.</p></div><div class="design"><div><p class="name">{esc(d["name"])}</p><p class="sum">{esc(d["summary"])}</p><ul class="recipe">{recipe}</ul></div><div class="notes">{notes}</div></div>
  {round2}
  {crit}
</div>'''
    frames = ""
    dp, pp, r1 = WORK / f"proposals/{sid}-desktop.png", WORK / f"proposals/{sid}-phone.png", WORK / f"round1/{sid}.png"
    if dp.exists():
        src, h = fit_width(dp, 1440)
        frames += (f'<div class="frame"><div class="fcap"><b>{PAGE_NO}.{i:02d} {esc(s["name"])} · desktop</b><span>From the code, 1440px</span></div>'
                   f'<img src="{src}" width="1440" height="{h}" alt="The section, desktop"></div>')
    if r1.exists() and (r2["asked"] or r2["changed"]):
        src, h = fit_width(r1, 1440, scale=1)
        frames += (f'<div class="frame"><div class="fcap"><b>Round 1, before the client\'s review</b><span>From the code, 1440px</span></div>'
                   f'<img src="{src}" width="1440" height="{h}" alt="The section in round 1"></div>')
    left = f'<div class="stack">{frames}</div>' if frames else ""
    phone = ""
    if pp.exists():
        src, h = fit_width(pp, 390, scale=2)
        phone = (f'<div class="frame phone"><div class="fcap"><b>Phone</b><span>390px</span></div>'
                 f'<img src="{src}" width="390" height="{h}" alt="The section, phone"></div>')
    return f'<div class="wall">{board}{left}{phone}</div>'


def main():
    (OUT / "brief.html").write_text(page("Masryef Academy · brief", f'<div class="wall">{brief_board()}</div>'))
    for s in SECTIONS:
        (OUT / f"{s['id']}.html").write_text(page(f"Masryef Academy · {s['name']}", section_board(s)))
    print("built brief +", len(SECTIONS), "section boards ->", OUT)
    for s in SECTIONS:
        print(f"  {s['id']} {s['name']}: {len(s['refs'])} refs, {len(s['good'])} good, recipe {len(s['design']['recipe'])},"
              f" critique {len(s['critique']['found'])}/{len(s['critique']['changed'])}, re-check {len(s['critique']['recheck'])}, was {bool(s['critique']['was'])}")


if __name__ == "__main__":
    main()
