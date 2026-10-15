"""Build a self-contained cover.html (1920x1080) for the Figma file's Cover page.

Usage: python3 -I build_cover.py <hifi_dir>
Reuses the fonts and traced logo prepared for the hi-fi page.
"""
import base64
import sys
from pathlib import Path

D = Path(sys.argv[1])


def b64(p):
    return base64.b64encode((D / p).read_bytes()).decode()


# reuse the logo helpers without running build_hifi's file writing
src = Path(__file__).with_name("build_hifi.py").read_text()
helpers = src.split("# ---- journey line + steps ----")[0]
ns = {"__name__": "helpers", "sys": sys}
sys.argv = [sys.argv[0], str(D)]
exec(compile(helpers, "build_hifi_helpers", "exec"), ns)
logo = ns["logo"](150, 77, "logo")
arc_mark = ns["arc_mark"]("#F49830")

pages = [
    ("01", "Current IA", "What the home page says today, and what isn’t working"),
    ("02", "New IA", "The same content, reorganised around a buyer’s questions"),
    ("03", "Benchmark &amp; synthesis", "60 references from Mobbin, one winning pattern per section"),
    ("04", "Lo-fi wireframe", "The winning sections combined into one page"),
    ("05", "Hi-fi design", "The finished page and its design system"),
]
rows = "".join(
    f'<li><span class="n">{n}</span><div><b>{t}</b><span>{d}</span></div></li>' for n, t, d in pages
)

html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=1920">
<title>Masryef.com redesign — cover</title><style>
@font-face{{font-family:"Rethink Sans";src:url(data:font/woff2;base64,{b64('fonts/rethink-latin.woff2')}) format("woff2");font-weight:400 800;}}
*{{box-sizing:border-box}} html,body{{margin:0;width:1920px;min-width:1920px}}
body{{font-family:"Rethink Sans",sans-serif;-webkit-font-smoothing:antialiased}}
.cover{{position:relative;width:1920px;height:1080px;overflow:hidden;color:#F7F4EE;background:linear-gradient(180deg,#050A20 0%,#0A1230 55%,#17205A 100%)}}
.sky{{position:absolute;left:0;top:0}}
.halo{{position:absolute;left:520px;top:600px;width:1800px;height:560px;border-radius:50%;background:radial-gradient(closest-side,rgba(244,152,48,.34),rgba(244,152,48,0));filter:blur(32px)}}
.halo2{{position:absolute;left:980px;top:770px;width:840px;height:220px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,196,107,.5),rgba(255,196,107,0));filter:blur(20px)}}
.top{{position:absolute;left:120px;right:120px;top:72px;display:flex;justify-content:space-between;align-items:center}}
.meta{{font-size:18px;font-weight:500;color:#C3CAE4}}
.copy{{position:absolute;left:120px;top:250px;width:880px}}
.label{{display:flex;align-items:center;gap:14px;font-size:20px;font-weight:500;color:#C3CAE4}}
h1{{margin:30px 0 34px;font-size:148px;line-height:.92;font-weight:600;letter-spacing:-.05em;color:#FBF8F2}}
.sub{{font-size:24px;line-height:1.5;color:#C3CAE4;margin:0;width:760px}}
ul{{position:absolute;right:120px;top:250px;width:620px;margin:0;padding:0;list-style:none;border-top:1px solid rgba(195,202,228,.18)}}
li{{display:flex;gap:28px;padding:22px 0;border-bottom:1px solid rgba(195,202,228,.18)}}
li .n{{font-size:20px;font-weight:600;color:#F49830;width:32px;padding-top:3px}}
li b{{display:block;font-size:26px;line-height:1.2;font-weight:600;letter-spacing:-.02em;margin-bottom:6px}}
li span{{font-size:17px;line-height:1.45;color:#8E97C1}}
.foot{{position:absolute;left:120px;bottom:64px;font-size:17px;color:#8E97C1}}
</style></head><body>
<div class="cover">
<svg class="sky" width="1920" height="1080" viewBox="0 0 1920 1080" aria-hidden="true"><defs>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F49830" stop-opacity="0"/><stop offset=".2" stop-color="#F49830" stop-opacity="0"/><stop offset=".3" stop-color="#F49830" stop-opacity=".8"/><stop offset=".45" stop-color="#FFC46B"/><stop offset=".5" stop-color="#FFF1D6"/><stop offset=".55" stop-color="#FFC46B"/><stop offset=".7" stop-color="#F49830" stop-opacity=".8"/><stop offset=".8" stop-color="#F49830" stop-opacity="0"/><stop offset="1" stop-color="#F49830" stop-opacity="0"/></linearGradient>
<linearGradient id="planet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A2A5C"/><stop offset=".02" stop-color="#151E4E"/><stop offset=".08" stop-color="#0E1738"/><stop offset="1" stop-color="#0E1738"/></linearGradient></defs>
<circle cx="1400" cy="2400" r="1560" fill="url(#rim)"/><circle cx="1400" cy="2414" r="1560" fill="url(#planet)"/></svg>
<div class="halo"></div><div class="halo2"></div>
<div class="top">{logo}<span class="meta">Website redesign proposal, October 2026</span></div>
<div class="copy"><p class="label">{arc_mark}Masryef.com</p><h1>Home page redesign</h1>
<p class="sub">From today’s page to a new one, step by step. The concept, “Horizon”, lets the arc in Masryef’s logo rise as a sunrise.</p></div>
<ul>{rows}</ul>
<p class="foot">Prepared for Masryef Advisory Sdn Bhd</p>
</div></body></html>"""
(D / "cover.html").write_text(html)
print("wrote", D / "cover.html", len(html))
