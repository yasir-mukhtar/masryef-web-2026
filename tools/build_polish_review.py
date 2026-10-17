"""Build the polish review page (references, notes, rules and the finished section) and the
benchmark notes in docs/08-polish-benchmark.md, from design/polish/benchmark.json.

Usage: python3 -I tools/build_polish_review.py <work> <out>

<work> holds the captures, which are not committed (the Mobbin images are third-party):
  refs/<section>/<file>        the Mobbin references named in benchmark.json (1000px wide)
  live/stripe/sd-vNN.jpg       stripe.com, one 1440 x 900 screen per step down the page
  live/jeton/jd-vNN.jpg        jeton.com, the same
  cur/d-NN-<section>.jpg       today's sections at 1440 (cur/p-00-hero.jpg: today's hero on a phone)
  new/d1440.png, new/p390.png  the rebuilt section on desktop and phone
  new/frames/f0..f7.jpg        the rebuilt section's opening, frame by frame
  review/hero.html             the rebuilt section as one file (tools/bundle_page.py)
<out> receives review.html and the images it uses, ready to publish together.
"""
import html
import json
import pathlib
import shutil
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
work, out = map(pathlib.Path, sys.argv[1:3])
data = json.loads((ROOT / 'design/polish/benchmark.json').read_text())
sections = data['sections']
ORDER = [s['key'] for s in sections]
e = html.escape


def jpg(src, dst, width, crop=None, quality=78):
    dst = out / dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert('RGB')
    if crop:
        im = im.crop(tuple(crop))
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(dst, quality=quality, optimize=True, progressive=True)
    return dst.relative_to(out).as_posix(), im.width, im.height


def img(path, w, h, alt, cls=''):
    return f'<img class="{cls}" src="{path}" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy" decoding="async" data-zoom>'


def comment_btn(label='Comment'):
    return f'<button class="cbtn" type="button" data-comment hidden><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 3.5h10a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1H7l-3 2.5V11.5H3a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1Z" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>{label}</button>'


# ---------------------------------------------------------------- images
if out.exists():
    shutil.rmtree(out)
out.mkdir(parents=True)
shutil.copy(work / 'review/hero.html', out / 'hero.html')

today = {}
for i, k in enumerate(ORDER):
    src = next(work.glob(f'cur/d-{i:02d}-*.jpg'))
    today[k] = jpg(src, f'img/today/{k}.jpg', 1000)

hero_imgs = {
    'before_d': jpg(work / 'cur/d-00-hero.jpg', 'img/hero/before-desktop.jpg', 1200),
    'after_d': jpg(work / 'new/d1440.png', 'img/hero/after-desktop.jpg', 1200),
    'before_p': jpg(work / 'cur/p-00-hero.jpg', 'img/hero/before-phone.jpg', 600, crop=(0, 0, 390, 844)),
    'after_p': jpg(work / 'new/p390.png', 'img/hero/after-phone.jpg', 600, crop=(0, 0, 780, 1688)),
}
frames = [jpg(work / f'new/frames/f{i}.jpg', f'img/hero/opening-{n}.jpg', 720) for n, i in enumerate([0, 2, 4, 7])]

refs, live = {}, {}
for s in sections:
    k = s['key']
    refs[k] = [jpg(work / 'refs' / k / r['file'], f"img/refs/{k}/{r['file']}", 1000, quality=80) for r in s['refs']]
    for site, d, tag in (('stripe', 'stripe', 'sd'), ('jeton', 'jeton', 'jd')):
        f = s[site].get('frame')
        if f:
            live[(k, site)] = jpg(work / 'live' / d / f'{f}.jpg', f'img/live/{k}-{site}.jpg', 900, crop=s[site].get('crop'))

# ---------------------------------------------------------------- page parts
RULE_TYPE = [
    ('Figure', 96, 56, '1.0', '-0.025em', 'One big number per section at most', 'RM 15bn+'),
    ('Display', 76, 44, '1.0', '-0.02em', 'The hero headline only', 'Your journey'),
    ('Heading', 48, 34, '1.08', '-0.015em', 'One per section', 'Proven across 10+ countries.'),
    ('Title L', 32, 26, '1.15', '-0.01em', 'Panel titles, statements, closing lines', 'With Masryef'),
    ('Title', 24, 20, '1.25', '-0.01em', 'Card titles, step names, award names', 'Shariah Endorsement'),
    ('Lede', 20, 18, '1.5', '-0.005em', 'The line under a heading, in slate', 'Tailored Shariah solutions for fintechs, banks and businesses.'),
    ('Body', 16, 16, '26px', '0', 'All running text, 65 characters a line at most', 'Independent Shariah review and audit to ensure ongoing compliance and risk mitigation.'),
    ('Small', 14, 14, '20px', '0', 'Medium buttons, chips, labels, captions, menu', 'Check the register'),
    ('Micro', 12, 12, '16px', '+0.01em', 'Pin tags and small tags only', 'HQ'),
]
RULE_SPACE = [
    ('Above and below every section', '96px', '64px'),
    ('Heading to lede', '24px', '16px'),
    ('Section head to its content', '64px', '40px'),
    ('Lede to buttons', '40px', '32px'),
    ('Between cards', '24px', '16px'),
    ('Inside a card', '32px', '24px'),
    ('Closest a shape may come to text, a button or a form', '48px', '32px'),
]
RULE_COLOUR = [
    ('White', '#FFFFFF', 'The page, always'),
    ('Ink', '#0B1838', 'Headings, body, the primary button'),
    ('Slate', '#3C4560', 'Ledes and descriptions'),
    ('Mist', '#5F6880', 'Captions only'),
    ('Hairline', '#ECE5DE', 'Card edges and rules'),
    ('Sand', '#FFF6EE', 'The one tint: behind artefacts and the form'),
    ('Peach', '#FFE3C8', 'Soft shapes, the outer arc'),
    ('Gold', '#FFC46B', 'Light end of the sunrise'),
    ('Logo orange', '#F49830', 'The logo’s arc, the main shape'),
    ('Tangerine', '#F47B20', 'Focus rings, pins'),
    ('Rust', '#B3410E', 'The only orange for words'),
]
CHANGES = [
    'One picture instead of eight things: the globe with the logo’s arc lying on its lit edge, held by the bottom right corner. The orange haze, the sun, the two orbits and the four floating shapes are gone.',
    'The arc is now the logo’s real shape, thick in the middle and pointed at both ends, repeated outwards in two lighter steps.',
    'Headline at 76px (was 84px) with the letters a little less tight, in a narrower column so it always breaks into three even lines.',
    'The tagline pill above the headline has moved to the bottom left, where the hero meets the next section, so the headline opens the page.',
    'The globe sways gently instead of turning away, so Kuala Lumpur, Dubai and Perth stay on screen, and their labels never overlap. You can still drag it.',
    'One opening, played once: the headline rises line by line, the globe comes up, the arc lights its edge, then the three offices appear. The words are readable within 0.7 seconds.',
    'The hero ends on a thin line, where the credentials strip will start.',
    'Menu and buttons: the mark under a hovered link is now the logo’s arc; buttons press without a bounce; the medium button is 44px tall, a comfortable tap.',
]
QUESTIONS = [
    'Is the logo’s arc on the globe the right signature? If yes, each section below gets one arc group from the same family, placed by the shape rules.',
    'The tagline now sits at the bottom left instead of in a pill above the headline. Keep it there, or drop it from the hero?',
    'Section headings go from 60px down to 48px across the page. Happy with that scale?',
]


def type_rows():
    rows = []
    for name, d, p, lh, tr, use, sample in RULE_TYPE:
        rows.append(
            f'<div class="type-row"><div class="type-meta"><b>{name}</b><span>{d}px · phone {p}px</span><span>line {lh} · tracking {tr}</span><span class="muted">{e(use)}</span></div>'
            f'<div class="type-sample" style="--d:{d}px;--p:{p}px;--lh:{lh};--tr:{tr.replace("+", "")};--w:{400 if name in ("Lede", "Body") else 500}">{e(sample)}</div></div>'
        )
    return '\n'.join(rows)


def space_rows():
    scale = ''.join(f'<div class="sp"><i style="width:{v}px"></i><span>{v}</span></div>' for v in (4, 8, 12, 16, 24, 32, 48, 64, 96, 128))
    named = ''.join(f'<tr><td>{e(a)}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in RULE_SPACE)
    return scale, named


def colour_rows():
    return ''.join(
        f'<div class="sw"><i style="background:{hx}"></i><b>{e(n)}</b><code>{hx}</code><span>{e(r)}</span></div>' for n, hx, r in RULE_COLOUR
    )


# the logo's arc as a lens between two circles (the same construction as src/scripts/polish/hero.js)
def lens(cx, cy, rho, t, phi_deg, half_deg):
    import math

    phi, half = math.radians(phi_deg), math.radians(half_deg)
    at = lambda a: (cx + rho * math.sin(a), cy - rho * math.cos(a))
    ax, ay = at(phi - half)
    bx, by = at(phi + half)
    k = (2 * rho * t + t * t) / (2 * (rho * (1 - math.cos(half)) + t))
    R = rho + t - k
    return f'M{ax:.1f} {ay:.1f}A{rho:.1f} {rho:.1f} 0 0 1 {bx:.1f} {by:.1f}A{R:.1f} {R:.1f} 0 0 0 {ax:.1f} {ay:.1f}Z'


def arc_group(cx, cy, r, phi=0, scale=1.0):
    out, rho = [], r
    for gap, t, span, fill in ((0.035, 0.15, 50, 'url(#sun)'), (0.05, 0.036, 40, '#FFC999'), (0.04, 0.02, 31, '#FFE3C8')):
        rho += gap * r
        out.append(f'<path d="{lens(cx, cy, rho, t * r, phi, span)}" fill="{fill}"/>')
        rho += t * r
    return ''.join(reversed(out))


SUN = '<defs><linearGradient id="sun" x1="0" x2="1"><stop offset="0" stop-color="#FFC46B"/><stop offset=".5" stop-color="#F49830"/><stop offset="1" stop-color="#F47B20"/></linearGradient></defs>'


def shapes_svgs():
    shape = f'<svg viewBox="0 0 320 120" role="img" aria-label="The logo arc: a lens, thick in the middle, pointed at both ends">{SUN}<path d="{lens(160, 360, 300, 34, 0, 26)}" fill="url(#sun)"/><text x="160" y="112" text-anchor="middle" class="svg-cap">thick in the middle, pointed at both ends</text></svg>'
    good = (
        f'<svg viewBox="0 0 320 200" role="img" aria-label="Allowed: one arc group anchored to the bottom right corner, cut by the edges, clear of the text">{SUN}'
        '<rect x="1" y="1" width="318" height="198" rx="10" class="svg-frame"/>'
        '<clipPath id="c1"><rect x="1" y="1" width="318" height="198" rx="10"/></clipPath>'
        f'<g clip-path="url(#c1)"><circle cx="262" cy="224" r="96" class="svg-globe"/>{arc_group(262, 224, 96)}</g>'
        '<rect x="20" y="30" width="120" height="14" rx="3" class="svg-ink"/><rect x="20" y="50" width="96" height="14" rx="3" class="svg-ink"/>'
        '<rect x="20" y="74" width="132" height="6" rx="3" class="svg-slate"/><rect x="20" y="86" width="110" height="6" rx="3" class="svg-slate"/>'
        '<rect x="20" y="104" width="44" height="16" rx="8" class="svg-ink"/>'
        '<rect x="8" y="18" width="160" height="114" rx="6" class="svg-zone"/>'
        '<text x="88" y="148" text-anchor="middle" class="svg-cap">clear zone round the text</text></svg>'
    )
    bad = (
        '<svg viewBox="0 0 320 200" role="img" aria-label="Not allowed: a ring floating in open space, a shape behind text, a blurred glow">'
        '<defs><radialGradient id="blob"><stop offset="0" stop-color="#F49830" stop-opacity=".7"/><stop offset="1" stop-color="#F49830" stop-opacity="0"/></radialGradient></defs>'
        '<rect x="1" y="1" width="318" height="198" rx="10" class="svg-frame"/>'
        '<circle cx="250" cy="150" r="70" fill="url(#blob)"/>'
        '<circle cx="190" cy="56" r="20" fill="none" stroke="#F49830" stroke-width="5"/>'
        '<circle cx="74" cy="66" r="30" fill="#FFE3C8"/>'
        '<rect x="20" y="30" width="120" height="14" rx="3" class="svg-ink"/><rect x="20" y="50" width="96" height="14" rx="3" class="svg-ink"/>'
        '<rect x="20" y="74" width="132" height="6" rx="3" class="svg-slate"/><rect x="20" y="86" width="110" height="6" rx="3" class="svg-slate"/>'
        '<path d="M290 14l16 16M306 14l-16 16" stroke="#B3410E" stroke-width="3" stroke-linecap="round"/></svg>'
    )
    return shape, good, bad


def ref_card(k, r, im):
    path, w, h = im
    return f'''<article class="ref" data-comment-target>
  <button class="ref__img" type="button" aria-label="Enlarge {e(r['site'])}">{img(path, w, h, r['site'] + ': ' + r['what'])}</button>
  <div class="ref__body">
    <p class="ref__site"><b>{e(r['site'])}</b><a href="{e(r['mobbin_url'])}" target="_blank" rel="noopener">Mobbin ↗</a></p>
    <p class="ref__what">{e(r['what'])}</p>
    <p class="ref__take"><span>We take</span>{e(r['borrow'])}</p>
    <details><summary>Type, spacing, shapes, motion</summary>
      <dl><dt>Type</dt><dd>{e(r['type'])}</dd><dt>Spacing</dt><dd>{e(r['spacing'])}</dd><dt>Shapes and colour</dt><dd>{e(r['decoration'])}</dd><dt>Motion</dt><dd>{e(r['motion'])}</dd></dl>
    </details>
  </div>
</article>'''


def live_card(k, site, label, s):
    im = live.get((k, site))
    pic = (
        f'<button class="ref__img ref__img--live" type="button" aria-label="Enlarge {label}">{img(im[0], im[1], im[2], label + ": " + s[site]["note"])}</button>'
        if im
        else ''
    )
    return f'<article class="live" data-comment-target>{pic}<div class="ref__body"><p class="ref__site"><b>{label}</b><span class="tag">live page</span></p><p class="ref__what">{e(s[site]["note"])}</p></div></article>'


def section_block(i, s):
    k = s['key']
    n = s['note']
    tp, tw, th = today[k]
    cards = '\n'.join(ref_card(k, r, im) for r, im in zip(s['refs'], refs[k]))
    status = '<span class="pill pill--built">Built: see part 1</span>' if k == 'hero' else '<span class="pill">Next, after your go-ahead</span>'
    return f'''<section class="sec" id="s-{k}" data-comment-target>
  <header class="sec__head">
    <p class="sec__n">{i:02d}</p>
    <div><h3>{e(s['name'])}</h3><p class="sec__q">The visitor asks: “{e(s['question'])}”</p></div>
    {status}
  </header>
  <div class="today">
    <button class="ref__img" type="button" aria-label="Enlarge today’s {e(s['name'])}">{img(tp, tw, th, 'Today on b-masryef.luncur.in: ' + s['name'])}</button>
    <p><span class="tag">Today</span>{e(s['today'])}</p>
  </div>
  <h4>Six references from Mobbin</h4>
  <div class="refs">{cards}</div>
  <h4>Stripe and Jeton, live</h4>
  <div class="lives">{live_card(k, 'stripe', 'Stripe', s)}{live_card(k, 'jeton', 'Jeton', s)}</div>
  <div class="note">
    <h4>What the best ones do</h4>
    <dl class="note__dl">
      <dt>Layout</dt><dd>{e(n['layout'])}</dd>
      <dt>Type size</dt><dd>{e(n['type'])}</dd>
      <dt>Spacing</dt><dd>{e(n['spacing'])}</dd>
      <dt>Where decoration sits</dt><dd>{e(n['decoration'])}</dd>
      <dt>Motion</dt><dd>{e(n['motion'])}</dd>
    </dl>
    <h4>What we’ll borrow</h4>
    <ul class="borrow">{''.join(f'<li>{e(b)}</li>' for b in n['borrow'])}</ul>
  </div>
  <div class="sec__foot">{comment_btn('Comment on ' + s['name'])}</div>
</section>'''


scale, named = space_rows()
shape, good, bad = shapes_svgs()
H = hero_imgs
nav = ''.join(f'<a href="#s-{s["key"]}">{e(s["name"])}</a>' for s in sections)
frames_html = ''.join(
    f'<figure>{img(p, w, h, label)}<figcaption>{label}</figcaption></figure>'
    for (p, w, h), label in zip(frames, ['0.15s · the headline rises line by line', '0.75s · the copy and the globe arrive', '1.4s · the arc lights the globe’s edge', '3.2s · the three offices are pinned'])
)

page = f'''<title>Masryef Polish Review</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600&display=swap">
<style>
/* A review sheet in Masryef's own system: white, ink, one orange. One column you scroll on a phone; references in a swipeable row. */
:root {{
  --bg: #ffffff; --fg: #0b1838; --slate: #3c4560; --mist: #5f6880; --line: #ece5de; --line2: #d9cec3;
  --tint: #fff6ee; --accent: #f49830; --rust: #b3410e; --chip: #ffffff; --shadow: 0 12px 32px rgba(120,60,10,.12);
  --frame: #f3efeb;
  --font: 'Inter Tight', ui-sans-serif, system-ui, -apple-system, 'Segoe UI', sans-serif;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #0d1222; --fg: #eef0f6; --slate: #c2c7d6; --mist: #9aa1b7; --line: #252c42; --line2: #343c56;
  --tint: #1a1f30; --accent: #f49830; --rust: #ffb27a; --chip: #151b2d; --shadow: 0 12px 32px rgba(0,0,0,.4); --frame: #181e31; color-scheme: dark; }} }}
:root[data-theme="dark"] {{
  --bg: #0d1222; --fg: #eef0f6; --slate: #c2c7d6; --mist: #9aa1b7; --line: #252c42; --line2: #343c56;
  --tint: #1a1f30; --accent: #f49830; --rust: #ffb27a; --chip: #151b2d; --shadow: 0 12px 32px rgba(0,0,0,.4); --frame: #181e31; color-scheme: dark; }}
* {{ box-sizing: border-box; }}
body {{ background: var(--bg); color: var(--fg); font: 400 16px/26px var(--font); -webkit-font-smoothing: antialiased; }}
::selection {{ background: #ffe3c8; color: #0b1838; }}
a {{ color: inherit; text-decoration-color: var(--accent); text-underline-offset: 3px; }}
a:hover {{ color: var(--rust); }}
:focus-visible {{ outline: 2px solid #f47b20; outline-offset: 3px; border-radius: 6px; }}
h1, h2, h3, h4, p, ul, dl, figure {{ margin: 0; }}
.wrap {{ max-width: 1120px; margin: 0 auto; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }}
.muted {{ color: var(--mist); }}
.tag {{ display: inline-block; margin-right: 8px; padding: 1px 8px; border-radius: 999px; background: var(--tint); color: var(--rust); font-size: 12px; line-height: 18px; font-weight: 500; vertical-align: 1px; }}
.pill {{ align-self: start; white-space: nowrap; padding: 4px 12px; border-radius: 999px; border: 1px solid var(--line2); font-size: 13px; line-height: 18px; font-weight: 500; color: var(--slate); }}
.pill--built {{ border-color: transparent; background: #f49830; color: #0b1838; }}

/* top */
.top {{ padding-block: 40px 32px; border-bottom: 1px solid var(--line); }}
.mark {{ display: block; width: 44px; height: 15px; margin-bottom: 20px; }}
.top h1 {{ font-size: clamp(34px, 6vw, 56px); line-height: 1.04; font-weight: 500; letter-spacing: -0.02em; text-wrap: balance; }}
.top .lede {{ max-width: 40em; margin-top: 16px; color: var(--slate); font-size: clamp(17px, 2.2vw, 20px); line-height: 1.5; }}
.how {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin-top: 28px; padding: 0; list-style: none; counter-reset: how; }}
.how li {{ padding: 16px; border-radius: 16px; background: var(--tint); font-size: 15px; line-height: 22px; }}
.how b {{ display: block; margin-bottom: 4px; font-weight: 600; }}
@media (max-width: 720px) {{ .how {{ grid-template-columns: 1fr; }} }}

/* jump bar */
.jump {{ position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--bg); border-bottom: 1px solid var(--line); }}
body::before {{ content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); z-index: 10; background: var(--bg); }}
.jump .wrap {{ display: flex; gap: 6px; overflow-x: auto; padding-block: 10px; scrollbar-width: none; }}
.jump a {{ flex: none; padding: 6px 12px; border: 1px solid var(--line2); border-radius: 999px; background: var(--chip); font-size: 14px; line-height: 20px; font-weight: 500; text-decoration: none; }}
.jump a.k {{ border-color: transparent; background: var(--fg); color: var(--bg); }}

/* parts */
.part {{ padding-block: 56px 24px; }}
.part > .wrap > h2 {{ font-size: clamp(28px, 4.4vw, 40px); line-height: 1.1; font-weight: 500; letter-spacing: -0.015em; }}
.part > .wrap > .intro {{ max-width: 42em; margin-top: 12px; color: var(--slate); font-size: 17px; line-height: 27px; }}
h3 {{ font-size: 26px; line-height: 1.2; font-weight: 500; letter-spacing: -0.01em; }}
h4 {{ margin: 32px 0 12px; font-size: 13px; line-height: 18px; font-weight: 600; letter-spacing: 0.02em; color: var(--mist); }}
.cbtn {{ display: inline-flex; align-items: center; gap: 8px; min-height: 40px; padding: 0 16px; border: 1px solid var(--line2); border-radius: 999px; background: var(--chip); color: var(--fg); font: 500 14px/1 var(--font); cursor: pointer; transition: border-color .2s, background-color .2s; }}
.cbtn[hidden] {{ display: none; }}
.cbtn:hover {{ border-color: var(--fg); }}
.part, .sec, .rule {{ scroll-margin-top: 64px; }}
.cbtn:active {{ transform: scale(.98); }}

/* the built section */
.demo {{ margin-top: 28px; padding: 16px; border-radius: 24px; background: var(--frame); }}
.demo__bar {{ display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-bottom: 14px; }}
.seg {{ display: inline-flex; padding: 3px; border-radius: 999px; background: var(--bg); border: 1px solid var(--line); }}
.seg button {{ min-height: 34px; padding: 0 14px; border: 0; border-radius: 999px; background: none; color: var(--slate); font: 500 14px/1 var(--font); cursor: pointer; }}
.seg button[aria-pressed="true"] {{ background: var(--fg); color: var(--bg); }}
.demo__bar .sp1 {{ flex: 1; }}
.ghost {{ display: inline-flex; align-items: center; min-height: 36px; padding: 0 14px; border: 1px solid var(--line2); border-radius: 999px; background: var(--bg); color: var(--fg); font: 500 14px/1 var(--font); text-decoration: none; cursor: pointer; }}
.stage {{ position: relative; margin: 0 auto; overflow: hidden; border-radius: 14px; background: #fff; box-shadow: var(--shadow); }}
.stage iframe {{ position: absolute; left: 0; top: 0; border: 0; transform-origin: 0 0; background: #fff; }}
.stage__hint {{ margin-top: 10px; color: var(--mist); font-size: 13px; line-height: 18px; text-align: center; }}
.ba {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 16px; }}
.ba figure {{ min-width: 0; }}
.ba img, .phones img {{ display: block; width: 100%; height: auto; border-radius: 12px; border: 1px solid var(--line); background: #fff; }}
.ba figcaption, .frames figcaption, .phones figcaption {{ margin-top: 8px; font-size: 13px; line-height: 18px; color: var(--mist); }}
.ba figcaption b, .phones figcaption b {{ color: var(--fg); font-weight: 600; }}
.phones {{ display: grid; grid-template-columns: repeat(2, minmax(0, 260px)); gap: 16px; margin-top: 16px; }}
.frames {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }}
.frames img {{ display: block; width: 100%; height: auto; border-radius: 10px; border: 1px solid var(--line); }}
@media (max-width: 720px) {{ .ba {{ grid-template-columns: 1fr; }} .frames {{ grid-template-columns: 1fr 1fr; }} }}
.changes {{ display: grid; gap: 10px; padding: 0; list-style: none; counter-reset: c; }}
.changes li {{ position: relative; padding-left: 30px; color: var(--slate); }}
.changes li::before {{ content: ""; position: absolute; left: 0; top: 9px; width: 18px; height: 7px; background: #f49830; -webkit-mask: var(--arc) center/100% 100% no-repeat; mask: var(--arc) center/100% 100% no-repeat; }}
:root {{ --arc: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 7'%3E%3Cpath d='M0.4 6.6C5.6 0.2 14.4 0.2 19.6 6.6C14.4 3.4 5.6 3.4 0.4 6.6Z'/%3E%3C/svg%3E"); }}
.ask {{ margin-top: 28px; padding: 20px; border-radius: 20px; border: 1px solid var(--line2); }}
.ask ol {{ margin: 8px 0 16px; padding-left: 20px; display: grid; gap: 8px; }}

/* rules */
.rule {{ margin-top: 36px; padding-top: 28px; border-top: 1px solid var(--line); }}
.rule__head {{ display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px; }}
.rule__head p {{ max-width: 40em; margin-top: 6px; color: var(--slate); }}
.type-row {{ display: grid; grid-template-columns: 220px minmax(0, 1fr); gap: 20px; align-items: center; padding-block: 14px; border-bottom: 1px solid var(--line); }}
.type-meta {{ display: grid; font-size: 13px; line-height: 19px; color: var(--slate); }}
.type-meta b {{ color: var(--fg); font-size: 15px; font-weight: 600; }}
.type-sample {{ min-width: 0; overflow-wrap: anywhere; font-size: var(--d); line-height: var(--lh); letter-spacing: var(--tr); font-weight: var(--w); }}
@media (max-width: 720px) {{ .type-row {{ grid-template-columns: 1fr; gap: 6px; }} .type-sample {{ font-size: var(--p); }} }}
.spscale {{ display: grid; gap: 6px; margin-top: 16px; }}
.sp {{ display: flex; align-items: center; gap: 10px; font-size: 13px; color: var(--mist); }}
.sp i {{ display: block; height: 12px; max-width: 70%; border-radius: 3px; background: #f49830; }}
table {{ width: 100%; border-collapse: collapse; font-size: 15px; line-height: 22px; }}
.tbl {{ overflow-x: auto; margin-top: 16px; }}
td, th {{ padding: 10px 12px 10px 0; border-bottom: 1px solid var(--line); text-align: left; vertical-align: top; }}
th {{ font-size: 13px; font-weight: 600; color: var(--mist); }}
td:nth-child(n+2) {{ white-space: nowrap; font-variant-numeric: tabular-nums; }}
.swatches {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 12px; margin-top: 16px; }}
.sw {{ display: grid; gap: 2px; font-size: 13px; line-height: 18px; color: var(--slate); }}
.sw i {{ display: block; height: 56px; margin-bottom: 8px; border-radius: 12px; border: 1px solid var(--line); }}
.sw b {{ color: var(--fg); font-size: 14px; font-weight: 600; }}
.sw code {{ font: 500 12px/16px ui-monospace, SFMono-Regular, Menlo, monospace; color: var(--mist); }}
.corners {{ display: flex; flex-wrap: wrap; gap: 16px; margin-top: 16px; }}
.corners div {{ display: grid; place-items: center; width: 120px; height: 84px; border: 1.5px solid var(--fg); font-size: 13px; font-weight: 500; }}
.shapes {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; margin-top: 16px; }}
.shapes figure {{ min-width: 0; padding: 14px; border-radius: 20px; background: var(--tint); }}
.shapes svg {{ display: block; width: 100%; height: auto; }}
.shapes figcaption {{ margin-top: 10px; font-size: 14px; line-height: 21px; color: var(--slate); }}
.shapes figcaption b {{ color: var(--fg); }}
.svg-frame {{ fill: #fff; stroke: #d9cec3; }} .svg-ink {{ fill: #0b1838; }} .svg-slate {{ fill: #9aa1b7; }}
.svg-zone {{ fill: none; stroke: #f47b20; stroke-width: 1.2; stroke-dasharray: 4 4; }}
.svg-globe {{ fill: #fffaf5; stroke: #f3c7a0; }}
.svg-cap {{ font: 500 11px var(--font); fill: #5f6880; }}
@media (max-width: 860px) {{ .shapes {{ grid-template-columns: 1fr; }} }}
.rlist {{ display: grid; gap: 10px; margin-top: 16px; padding-left: 20px; color: var(--slate); }}
.rlist b {{ color: var(--fg); font-weight: 600; }}
.play {{ margin-top: 16px; display: flex; align-items: center; gap: 16px; flex-wrap: wrap; }}
.play svg {{ width: 220px; height: auto; }}
.play path {{ transform-origin: 160px 330px; }}
.play.is-on .d1 {{ animation: drawarc 1.2s cubic-bezier(.65,0,.35,1) both; }}
.play.is-on .d2 {{ animation: drawarc 1.2s cubic-bezier(.65,0,.35,1) .16s both; }}
.play.is-on .d3 {{ animation: drawarc 1.2s cubic-bezier(.65,0,.35,1) .32s both; }}
@keyframes drawarc {{ from {{ opacity: 0; transform: scale(.94, .82); }} }}
@media (prefers-reduced-motion: reduce) {{ .play.is-on path {{ animation: none; }} }}

/* benchmark */
.sec {{ margin-top: 40px; padding-top: 28px; border-top: 2px solid var(--fg); }}
.sec__head {{ display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: 14px; align-items: start; }}
.sec__n {{ font-size: 13px; line-height: 34px; font-weight: 600; color: var(--mist); font-variant-numeric: tabular-nums; }}
.sec__q {{ margin-top: 4px; color: var(--slate); }}
@media (max-width: 560px) {{ .sec__head {{ grid-template-columns: auto minmax(0, 1fr); }} .sec__head .pill {{ grid-column: 2; justify-self: start; }} }}
.today {{ display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); gap: 16px; align-items: start; margin-top: 20px; }}
.today p {{ color: var(--slate); }}
@media (max-width: 720px) {{ .today {{ grid-template-columns: 1fr; }} }}
.ref__img {{ display: block; width: 100%; padding: 0; border: 1px solid var(--line); border-radius: 12px; overflow: hidden; background: #fff; cursor: zoom-in; }}
.ref__img img {{ display: block; width: 100%; height: auto; }}
.refs {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }}
.lives {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }}
@media (max-width: 900px) {{
  .refs {{ display: flex; overflow-x: auto; scroll-snap-type: x mandatory; gap: 12px; margin-right: calc(-1 * max(16px, env(safe-area-inset-right, 0px))); padding-right: 16px; padding-bottom: 6px; }}
  .refs .ref {{ flex: none; width: min(78vw, 340px); scroll-snap-align: start; }}
  .lives {{ grid-template-columns: 1fr; }}
}}
.ref, .live {{ min-width: 0; display: grid; align-content: start; gap: 10px; }}
.ref__body {{ display: grid; gap: 6px; font-size: 14.5px; line-height: 22px; }}
.ref__site {{ display: flex; justify-content: space-between; gap: 8px; font-size: 15px; }}
.ref__site b {{ font-weight: 600; }}
.ref__site a {{ font-size: 13px; color: var(--rust); text-decoration: none; }}
.ref__what {{ color: var(--slate); }}
.ref__take span {{ display: block; font-size: 12px; line-height: 16px; font-weight: 600; color: var(--rust); }}
details {{ font-size: 13.5px; line-height: 20px; color: var(--slate); }}
summary {{ cursor: pointer; color: var(--mist); font-weight: 500; }}
details dl {{ display: grid; gap: 4px; margin-top: 6px; }}
details dt {{ font-weight: 600; color: var(--fg); }}
details dd {{ margin: 0 0 4px; }}
.note {{ margin-top: 8px; padding: 4px 20px 20px; border-radius: 20px; background: var(--tint); }}
.note__dl {{ display: grid; grid-template-columns: 170px minmax(0, 1fr); gap: 8px 16px; }}
.note__dl dt {{ font-weight: 600; }}
.note__dl dd {{ margin: 0; color: var(--slate); }}
@media (max-width: 640px) {{ .note__dl {{ grid-template-columns: 1fr; gap: 2px; }} .note__dl dd {{ margin-bottom: 8px; }} }}
.borrow {{ display: grid; gap: 8px; padding-left: 20px; }}
.sec__foot {{ margin-top: 16px; }}
.foot {{ padding-block: 40px 64px; color: var(--mist); font-size: 14px; line-height: 22px; }}

/* zoom */
dialog.zoom {{ width: 100vw; max-width: 100vw; height: 100vh; max-height: 100vh; margin: 0; padding: 0; border: 0; background: rgba(8, 12, 26, .92); }}
dialog.zoom::backdrop {{ background: rgba(8, 12, 26, .6); }}
.zoom__in {{ height: 100%; overflow: auto; display: grid; place-items: center; padding: max(16px, env(safe-area-inset-top, 0px)) max(16px, env(safe-area-inset-right, 0px)) 16px max(16px, env(safe-area-inset-left, 0px)); }}
.zoom img {{ max-width: 100%; height: auto; border-radius: 8px; }}
.zoom__x {{ position: fixed; top: calc(12px + env(safe-area-inset-top, 0px)); right: calc(12px + env(safe-area-inset-right, 0px)); min-height: 40px; padding: 0 16px; border: 0; border-radius: 999px; background: #fff; color: #0b1838; font: 500 14px/1 var(--font); cursor: pointer; }}
</style>

<header class="top"><div class="wrap">
  <svg class="mark" viewBox="0 0 20 7" aria-hidden="true"><path d="M0.4 6.6C5.6 0.2 14.4 0.2 19.6 6.6C14.4 3.4 5.6 3.4 0.4 6.6Z" fill="#F49830"/></svg>
  <h1>Polishing b-masryef: the rules and the hero</h1>
  <p class="lede">I benchmarked every section (6 Mobbin references each, plus the live Stripe and Jeton pages), fixed one page of rules, and rebuilt the hero on them. Nothing on b-masryef.luncur.in has changed yet: the new hero lives on its own page until you approve it.</p>
  <ol class="how">
    <li><b>1 · Try the new hero</b>Live below, on a phone or a desktop frame. Drag the globe.</li>
    <li><b>2 · Check the rules</b>Type sizes, spacing, colours and where shapes may go, on one page.</li>
    <li><b>3 · Approve or redirect</b>Tap Comment on anything, or use comment mode to pin a note on any picture. I’ll wait for your call before building the next section.</li>
  </ol>
</div></header>

<nav class="jump" aria-label="Jump to"><div class="wrap"><a class="k" href="#built">New hero</a><a class="k" href="#rules">Rules</a>{nav}</div></nav>

<main>
<section class="part" id="built"><div class="wrap">
  <h2>1 · The finished section: hero</h2>
  <p class="intro">Built on the rules in part 2. It runs here exactly as it will on the site, opening included. Tap Replay to see the opening again.</p>

  <div class="demo" data-comment-target>
    <div class="demo__bar">
      <div class="seg" role="group" aria-label="Screen size"><button type="button" data-size="phone" aria-pressed="true">Phone</button><button type="button" data-size="desktop" aria-pressed="false">Desktop</button></div>
      <span class="sp1"></span>
      <button class="ghost" type="button" data-replay>Replay</button>
      <a class="ghost" href="hero.html" target="_blank" rel="noopener">Full screen ↗</a>
    </div>
    <div class="stage" data-stage><iframe title="The rebuilt hero" src="hero.html" data-frame loading="lazy"></iframe></div>
    <p class="stage__hint" data-hint>Phone, 390 × 844</p>
  </div>

  <h4>Before and after, desktop at 1440</h4>
  <div class="ba" data-comment-target>
    <figure>{img(H['before_d'][0], H['before_d'][1], H['before_d'][2], 'Before: today’s hero on desktop')}<figcaption><b>Before.</b> Today on b-masryef.luncur.in.</figcaption></figure>
    <figure>{img(H['after_d'][0], H['after_d'][1], H['after_d'][2], 'After: the rebuilt hero on desktop')}<figcaption><b>After.</b> One composition, cut by the bottom right corner.</figcaption></figure>
  </div>
  <h4>Before and after, phone</h4>
  <div class="phones" data-comment-target>
    <figure>{img(H['before_p'][0], H['before_p'][1], H['before_p'][2], 'Before: today’s hero on a phone')}<figcaption><b>Before</b></figcaption></figure>
    <figure>{img(H['after_p'][0], H['after_p'][1], H['after_p'][2], 'After: the rebuilt hero on a phone')}<figcaption><b>After</b></figcaption></figure>
  </div>
  <h4>The opening, frame by frame</h4>
  <div class="frames" data-comment-target>{frames_html}</div>

  <h4>What changed</h4>
  <ul class="changes">{''.join(f'<li>{e(c)}</li>' for c in CHANGES)}</ul>

  <div class="ask" data-comment-target>
    <h3>Three calls for you</h3>
    <ol>{''.join(f'<li>{e(q)}</li>' for q in QUESTIONS)}</ol>
    {comment_btn('Comment on the hero')}
  </div>
</div></section>

<section class="part" id="rules"><div class="wrap">
  <h2>2 · The rules, on one page</h2>
  <p class="intro">Fixed before any section is built. Every section from now on uses only these numbers. They come from the references in part 3; where they change today’s page, it says so.</p>

  <div class="rule" data-comment-target>
    <div class="rule__head"><div><h3>Type</h3><p>One family, Inter Tight. Two weights: regular for reading, medium for everything else. Nine sizes and nothing in between; the samples below are shown at the real size for your screen. Headings drop from 60px to 48px, where Stripe and most references sit.</p></div>{comment_btn()}</div>
    {type_rows()}
    <ul class="rlist"><li><b>No small label above a heading.</b> The heading carries the section.</li><li><b>Numbers (01, 02) only where order matters:</b> the six steps of How we work.</li></ul>
  </div>

  <div class="rule" data-comment-target>
    <div class="rule__head"><div><h3>Spacing</h3><p>The 8px scale and no other values. Space above a heading is always at least twice the space below it.</p></div>{comment_btn()}</div>
    <div class="spscale">{scale}</div>
    <div class="tbl"><table><thead><tr><th>Distance</th><th>Desktop</th><th>Phone</th></tr></thead><tbody>{named}</tbody></table></div>
    <p class="muted" style="margin-top:12px">Content column 1200px, with 120px side margins at 1440 and 20px on phones.</p>
  </div>

  <div class="rule" data-comment-target>
    <div class="rule__head"><div><h3>Colour</h3><p>The page is white, always. Orange is for shapes, small markers and focus, never for running text. One gradient, the sunrise, and only inside a crisp shape. No glows, no blurred blobs. At most two full orange fields on the whole page, never next to each other.</p></div>{comment_btn()}</div>
    <div class="swatches">{colour_rows()}</div>
  </div>

  <div class="rule" data-comment-target>
    <div class="rule__head"><div><h3>Corners and depth</h3><p>Three corner sizes. Only things that float cast a shadow, and it is warm. Cards at rest are flat with a hairline.</p></div>{comment_btn()}</div>
    <div class="corners"><div style="border-radius:12px">12px · inputs</div><div style="border-radius:24px">24px · cards</div><div style="border-radius:999px">pill · buttons</div></div>
  </div>

  <div class="rule" data-comment-target>
    <div class="rule__head"><div><h3>Shapes: where they may go</h3><p>The one shape is the logo’s own arc. Its family: the arc repeated outwards in lighter steps, the circle it comes from (the globe), and the globe’s dots. Retired: loose rings, arcs with round ends, quarter discs, pills and striped discs as ornaments, and loose dot clusters.</p></div>{comment_btn()}</div>
    <div class="shapes">
      <figure>{shape}<figcaption><b>The shape.</b> A lens between two circles, like the logo: thick in the middle, pointed at both ends.</figcaption></figure>
      <figure>{good}<figcaption><b>Yes.</b> One arc group per section, anchored to an edge and cut by it, at least 48px clear of text, buttons and forms.</figcaption></figure>
      <figure>{bad}<figcaption><b>No.</b> Shapes floating in open space, shapes behind text, glows and blurred blobs.</figcaption></figure>
    </div>
    <ol class="rlist"><li><b>Anchored.</b> Every shape touches an edge and is cut by it, or lies on the picture it belongs to.</li><li><b>Clear.</b> 48px from text, buttons and forms (32px on phones). Never behind text.</li><li><b>One group per section,</b> plus small markers of 16px or less.</li><li><b>Big or small.</b> Large (40% of the section’s height or more) or a marker. Nothing in between.</li><li><b>Flat.</b> One colour or the sunrise, crisp edges.</li></ol>
  </div>

  <div class="rule" data-comment-target>
    <div class="rule__head"><div><h3>Motion</h3><p>One moment per section, written for that section. Text is never hidden waiting for a scroll. Nothing overshoots or bounces.</p></div>{comment_btn()}</div>
    <div class="play" data-play><svg viewBox="40 150 240 110" aria-hidden="true">{SUN}<path class="d3" d="{lens(160, 330, 168, 4, 0, 31)}" fill="#FFE3C8"/><path class="d2" d="{lens(160, 330, 152, 6, 0, 40)}" fill="#FFC999"/><path class="d1" d="{lens(160, 330, 120, 26, 0, 50)}" fill="url(#sun)"/></svg><button class="ghost" type="button">Play: an arc draws in 1.2s</button></div>
    <ul class="rlist">
      <li><b>Two curves.</b> Arrive: fast, then settles (<code>cubic-bezier(0.16, 1, 0.3, 1)</code>). Draw: even, for arcs (<code>cubic-bezier(0.65, 0, 0.35, 1)</code>).</li>
      <li><b>Durations.</b> Press 120ms, hover 200ms, open and close 300ms, entrances 700ms, an arc drawing 1200ms. Slow loops 20s or more, stopped off screen.</li>
      <li><b>Stagger</b> 60 to 120ms per item, six items at most.</li>
      <li><b>Headings do not animate,</b> except the hero headline, line by line.</li>
      <li><b>Scroll.</b> Shapes may drift up to 24px. Text never moves with the scroll.</li>
      <li><b>Hover.</b> Links: the logo’s arc rises under them. Primary button: the sunrise rises inside. Cards: the edge darkens, no lift.</li>
      <li><b>Reduced motion:</b> everything in its final state, nothing loops.</li>
    </ul>
  </div>
</div></section>

<section class="part" id="bench"><div class="wrap">
  <h2>3 · References, section by section</h2>
  <p class="intro">For each of the eleven sections: today’s version, six references from Mobbin, the matching part of the live Stripe and Jeton pages, what the best ones do, and what we’ll borrow. Swipe the references sideways on a phone; tap any picture to enlarge it. Sizes are measured as they would be on a 1440px-wide page.</p>
  {''.join(section_block(i, s) for i, s in enumerate(sections))}
</div></section>
</main>

<footer class="foot"><div class="wrap">Mobbin references link to their pages on Mobbin. Stripe and Jeton were captured live on 17 October 2026 at 1440 × 900. The rules are also in the repository as docs/09-polish-rules.md, and the notes as docs/08-polish-benchmark.md.</div></footer>

<dialog class="zoom" data-zoombox><div class="zoom__in"><img alt="" data-zoomimg></div><button class="zoom__x" type="button" data-zoomclose>Close</button></dialog>

<script>
(() => {{
  // the live hero: a 390 x 844 phone or a 1440 x 880 desktop, scaled to the width available
  const stage = document.querySelector('[data-stage]'), frame = document.querySelector('[data-frame]'), hint = document.querySelector('[data-hint]');
  const sizes = {{ phone: [390, 844, 'Phone, 390 × 844'], desktop: [1440, 880, 'Desktop, 1440 × 880'] }};
  let size = 'phone';
  const fit = () => {{
    const [w, h, label] = sizes[size];
    const room = stage.parentElement.clientWidth - 32;
    const max = size === 'phone' ? Math.min(room, 390) : room;
    const k = Math.min(1, max / w);
    frame.style.width = w + 'px'; frame.style.height = h + 'px'; frame.style.transform = 'scale(' + k + ')';
    stage.style.width = Math.round(w * k) + 'px'; stage.style.height = Math.round(h * k) + 'px';
    hint.textContent = label + (k < 1 ? ', shown at ' + Math.round(k * 100) + '%' : '');
  }};
  document.querySelectorAll('[data-size]').forEach((b) => b.addEventListener('click', () => {{
    size = b.dataset.size;
    document.querySelectorAll('[data-size]').forEach((o) => o.setAttribute('aria-pressed', String(o === b)));
    fit();
  }}));
  document.querySelector('[data-replay]').addEventListener('click', () => {{ frame.src = 'hero.html?t=' + Date.now(); }});
  new ResizeObserver(fit).observe(stage.parentElement);
  fit();

  // tap any picture to see it full size
  const box = document.querySelector('[data-zoombox]'), big = document.querySelector('[data-zoomimg]');
  document.addEventListener('click', (ev) => {{
    const t = ev.target.closest('.ref__img, .ba img, .phones img, .frames img');
    if (!t) return;
    const im = t.tagName === 'IMG' ? t : t.querySelector('img');
    big.src = im.src; big.alt = im.alt;
    if (box.showModal) box.showModal();
  }});
  document.querySelector('[data-zoomclose]').addEventListener('click', () => box.close());
  box.addEventListener('click', (ev) => {{ if (ev.target === box || ev.target.classList.contains('zoom__in')) box.close(); }});

  // the motion sample
  const play = document.querySelector('[data-play]');
  play.querySelector('button').addEventListener('click', () => {{ play.classList.remove('is-on'); void play.offsetWidth; play.classList.add('is-on'); }});

  // Comment buttons open the comment box on their block, where this view allows comments
  if (window.claude && window.claude.use) {{
    window.claude.use('comments').then((c) => {{
      if (!c) return;
      document.querySelectorAll('[data-comment]').forEach((b) => {{
        b.hidden = false;
        b.addEventListener('click', () => {{
          const el = b.closest('[data-comment-target]') || b.parentElement;
          c.openComposer({{ element: el }}).catch((err) => {{
            if (err && (err.code === 'unavailable' || err.code === 'not_granted')) document.querySelectorAll('[data-comment]').forEach((x) => (x.hidden = true));
          }});
        }});
      }});
    }});
  }}
}})();
</script>
'''
(out / 'review.html').write_text(page)

# ---------------------------------------------------------------- docs/08
md = [
    '# 08 · Polish benchmark: every section, 6 Mobbin references plus Stripe and Jeton',
    '',
    'Skin B has good structure and content, but its looks, motion and interaction were half finished. Before rebuilding anything, each section was benchmarked again: six references from Mobbin per section (66 in all), and the matching part of the live stripe.com and jeton.com pages (captured on 17 October 2026 at 1440 x 900). For each section the notes say what the best examples do (layout, type size, spacing, where decoration sits, motion) and what Masryef borrows. The rules that came out of it are in [09](09-polish-rules.md).',
    '',
    'The Mobbin images are third-party, so they are not committed; every reference keeps its Mobbin link. The data is in [`design/polish/benchmark.json`](../design/polish/benchmark.json); `tools/build_polish_review.py` builds the review page from it.',
    '',
]
for i, s in enumerate(sections):
    n = s['note']
    md += [f"## {i:02d} · {s['name']}", '', f"**The visitor asks:** {s['question']}", '', f"**Today:** {s['today']}", '', '| # | Site | What it shows | We take | Link |', '|---|---|---|---|---|']
    md += [f"| {r['n']} | {r['site']} | {r['what']} | {r['borrow']} | [Open on Mobbin]({r['mobbin_url']}) |" for r in s['refs']]
    md += ['', f"**Stripe (live):** {s['stripe']['note']}", '', f"**Jeton (live):** {s['jeton']['note']}", '', '**What the best ones do**', '']
    md += [f'- **Layout.** {n["layout"]}', f'- **Type size.** {n["type"]}', f'- **Spacing.** {n["spacing"]}', f'- **Where decoration sits.** {n["decoration"]}', f'- **Motion.** {n["motion"]}', '', '**What we’ll borrow**', '']
    md += [f'- {b}' for b in n['borrow']] + ['']
(ROOT / 'docs/08-polish-benchmark.md').write_text('\n'.join(md))

files = sorted(p.relative_to(out).as_posix() for p in out.rglob('*') if p.is_file())
print(len(files), 'files,', sum((out / f).stat().st_size for f in files) // 1024, 'KB')
