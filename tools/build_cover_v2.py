"""Build a self-contained cover.html (1920x1080) in the v2 visual style for the Figma Cover page.

Usage: python3 -I build_cover_v2.py <hifi_v2_dir>
Reuses the fonts, tokens and traced logo of the v2 page.
"""
import base64
import sys
from pathlib import Path

D = Path(sys.argv[1])


def b64(p):
    return base64.b64encode((D / p).read_bytes()).decode()


# reuse the token loading and logo helpers without running the page build
src = Path(__file__).with_name("build_hifi_v2.py").read_text()
helpers = src.split("# ---- hero art")[0]
ns = {"__name__": "helpers", "sys": sys}
sys.argv = [sys.argv[0], str(D)]
exec(compile(helpers, "build_hifi_v2_helpers", "exec"), ns)
C, NAVY, ORANGE, AMBER = ns["C"], ns["NAVY"], ns["ORANGE"], ns["AMBER"]
logo = ns["logo"](132, "logo")

# Horizon for a 1920x1080 frame: centre (1300, 3840), r 3000 -> top of the arc at y 840.
# The circle's box spans x -1700..4300, so the visible frame is 0.28-0.60 of the gradient.
CX, CY, R = 1300, 3840, 3000
rim_stops = [(0, 0), (0.29, 0), (0.36, 0.55), (0.44, 0.95), (0.48, "amber"), (0.5, "pale"), (0.53, "amber"), (0.57, 0.95), (0.62, 0.5), (0.7, 0), (1, 0)]


def stop(o, a):
    if a == "amber":
        return f'<stop offset="{o}" stop-color="{AMBER}"/>'
    if a == "pale":
        return f'<stop offset="{o}" stop-color="#FFE9C7"/>'
    return f'<stop offset="{o}" stop-color="{ORANGE}" stop-opacity="{a}"/>'


art = f'''<svg class="art" width="1920" height="1080" viewBox="0 0 1920 1080" aria-hidden="true"><defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070F26"/><stop offset=".6" stop-color="{NAVY}"/><stop offset="1" stop-color="#0F2150"/></linearGradient>
<radialGradient id="dawn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{ORANGE}" stop-opacity=".34"/><stop offset=".45" stop-color="{ORANGE}" stop-opacity=".12"/><stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/></radialGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="0">{"".join(stop(o, a) for o, a in rim_stops)}</linearGradient>
<linearGradient id="planet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B2E66"/><stop offset=".006" stop-color="#0E1C45"/><stop offset=".03" stop-color="#08132F"/><stop offset="1" stop-color="#08132F"/></linearGradient>
</defs>
<rect width="1920" height="1080" fill="url(#sky)"/>
<ellipse cx="{CX}" cy="860" rx="900" ry="300" fill="url(#dawn)"/>
<circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#rim)"/>
<circle cx="{CX}" cy="{CY + 3}" r="{R}" fill="url(#planet)"/>
</svg>'''

pages = [
    ("01", "Current IA", "What the home page says today, and what isn’t working", False),
    ("02", "New IA", "The same content, reorganised around a buyer’s questions", False),
    ("03", "Benchmark &amp; synthesis", "60 references from Mobbin, one winning pattern per section", False),
    ("04", "Lo-fi wireframe", "The winning sections combined into one page", False),
    ("05", "Hi-fi design · v1", "The first visual direction: night and sunrise", False),
    ("06", "Visual style benchmark", "Nine finance sites measured, and the rules behind v2", True),
    ("07", "Hi-fi design · v2", "The refined page, its design system and four sunrise hero alternatives", True),
]
rows = "".join(
    f'<li><span class="n">{n}</span><div class="t"><b>{t}</b><span>{d}</span></div>{"<i>New</i>" if new else ""}</li>'
    for n, t, d, new in pages
)

html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=1920">
<title>Masryef.com redesign — cover (v2)</title><style>
@font-face{{font-family:"Mona Sans";src:url(data:font/woff2;base64,{b64('fonts/mona-latin.woff2')}) format("woff2");font-weight:300 700;}}
*{{box-sizing:border-box}} html,body{{margin:0;width:1920px;min-width:1920px}}
body{{font-family:"Mona Sans",sans-serif;-webkit-font-smoothing:antialiased}}
h1,p,ul{{margin:0;padding:0}} ul{{list-style:none}}
.cover{{position:relative;width:1920px;height:1080px;overflow:hidden;color:#FFFFFF;background:{NAVY}}}
.art{{position:absolute;left:0;top:0}}
.logo{{position:absolute;left:120px;top:96px;display:block}}
.meta{{position:absolute;right:120px;top:112px;font-size:14px;line-height:20px;font-weight:500;color:{C['mist/300']}}}
.copy{{position:absolute;left:120px;top:312px;width:720px}}
.label{{display:flex;align-items:center;gap:12px;font-size:14px;line-height:20px;font-weight:500;color:{C['mist/500']}}}
.label i{{display:block;width:20px;height:2px;border-radius:1px;background:{ORANGE}}}
h1{{margin:16px 0 24px;font-size:72px;line-height:76px;font-weight:400;letter-spacing:-.02em}}
.lede{{width:600px;font-size:20px;line-height:30px;color:{C['mist/300']}}}
.toc{{position:absolute;left:1080px;top:192px;width:720px;border-top:1px solid {C['navy/line']}}}
.toc li{{display:flex;align-items:center;gap:32px;padding:16px 0;border-bottom:1px solid {C['navy/line']}}}
.toc .n{{width:24px;font-size:14px;line-height:20px;font-weight:500;color:{C['mist/500']}}}
.toc .t{{display:flex;flex-direction:column;gap:4px;flex:1}}
.toc b{{font-size:18px;line-height:26px;font-weight:500}}
.toc .t span{{font-size:14px;line-height:20px;color:{C['mist/500']}}}
.toc i{{font-style:normal;font-size:14px;line-height:20px;font-weight:500;color:#FFFFFF;background:{C['navy/800']};border:1px solid {C['navy/line']};border-radius:999px;padding:5px 11px}}
.foot{{position:absolute;left:120px;bottom:128px;font-size:14px;line-height:20px;color:{C['mist/500']}}}
</style></head><body>
<main class="cover" aria-label="Cover">
{art}
{logo}
<p class="meta">Website redesign proposal · October 2026</p>
<div class="copy">
  <p class="label"><i></i>Masryef.com</p>
  <h1>Home page<br>redesign</h1>
  <p class="lede">From today’s page to a new one, step by step. Version 2 refines the visual style: pure white, Masryef navy and one orange accent, with the logo’s arc rising as a sunrise.</p>
</div>
<ul class="toc">{rows}</ul>
<p class="foot">Prepared for Masryef Advisory Sdn Bhd</p>
</main></body></html>"""
(D / "cover.html").write_text(html)
print("wrote", D / "cover.html", len(html), "bytes")
