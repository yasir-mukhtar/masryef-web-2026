"""Build the sunrise hero prototypes: four self-contained HTML files that share one canvas engine.

Usage: python3 -I build_hero_sunrise.py <repo_root>
Reads  design/hero-sunrise/src/sunrise.js, data/land-mask.png, fonts/, and the v2 logo/tokens.
Writes design/hero-sunrise/alt-a-horizon.html, alt-b-globe.html, alt-c-window.html,
       alt-d-live.html and index.html (an overview that links them).
"""
import base64
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
V2 = ROOT / "design/hifi-v2"
OUT = ROOT / "design/hero-sunrise"

# reuse the v2 token loading and the traced logo without running the v2 page build
src = (ROOT / "tools/build_hifi_v2.py").read_text()
helpers = src.split("# ---- hero art")[0]
ns = {"__name__": "helpers", "sys": sys}
_argv = sys.argv
sys.argv = [sys.argv[0], str(V2)]
exec(compile(helpers, "build_hifi_v2_helpers", "exec"), ns)
sys.argv = _argv
C = ns["C"]
logo = ns["logo"]


def b64(p):
    return base64.b64encode(Path(p).read_bytes()).decode()


FONTS = f"""
@font-face{{font-family:"Mona Sans";src:url(data:font/woff2;base64,{b64(V2 / 'fonts/mona-latin.woff2')}) format("woff2");font-weight:300 700;font-style:normal;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;}}
@font-face{{font-family:"Funnel Sans";src:url(data:font/woff2;base64,{b64(OUT / 'fonts/funnel-latin.woff2')}) format("woff2");font-weight:300 800;font-style:normal;}}
"""

BASE_CSS = """
:root{
  --white:#FFFFFF; --navy-900:#0B1838; --navy-950:#07112A; --navy-800:#142450; --navy-line:#283450;
  --ink:#0B1838; --ink-700:#3F4B66; --ink-500:#5F6B85; --line-200:#E4E8F0; --line-300:#CBD3E1;
  --orange:#F49830; --amber:#FFC46B;
  /* text over the moving sky: chosen so every phase keeps AA contrast (see docs/06) */
  --on-sky-1:#E6ECF7; --on-sky-2:#D3DCEC;
  --font-head:"Mona Sans",system-ui,sans-serif; --font-body:"Funnel Sans",system-ui,sans-serif;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;width:1440px;min-width:1440px;background:var(--white)}
body{font-family:var(--font-body);color:var(--ink);-webkit-font-smoothing:antialiased}
h1,p{margin:0;padding:0}
a{color:inherit;text-decoration:none}
button{font:inherit}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.hero{position:relative;width:1440px;height:860px;overflow:hidden;color:var(--white);background:var(--navy-950)}
.sky{position:absolute;left:0;top:0;width:1440px;height:860px;display:block;touch-action:pan-y;user-select:none;-webkit-user-select:none}

.nav{position:relative;z-index:2;height:88px;padding:0 120px;display:flex;align-items:center}
.nav__logo{display:block;width:104px;height:54px}
.nav__links{display:flex;gap:32px;margin-left:64px;font-size:16px;line-height:26px;color:var(--white)}
.nav__actions{display:flex;align-items:center;gap:24px;margin-left:auto}
.nav__lang{display:flex;align-items:center;gap:8px;font-size:14px;line-height:20px;font-weight:500;color:var(--white)}

.copy{position:absolute;z-index:2;left:120px;top:200px;width:792px}
.label{display:flex;align-items:center;gap:12px;font-size:14px;line-height:20px;font-weight:500;color:var(--on-sky-2)}
.label i{display:block;width:20px;height:2px;border-radius:1px;background:var(--orange)}
.display{margin:16px 0 24px;font-family:var(--font-head);font-size:72px;line-height:76px;font-weight:400;letter-spacing:-.02em}
.lede{width:588px;font-size:20px;line-height:30px;color:var(--on-sky-1)}
.ctas{display:flex;gap:12px;margin-top:48px}
.btn{display:inline-flex;align-items:center;justify-content:center;height:48px;padding:0 24px;border-radius:8px;font-size:16px;line-height:16px;font-weight:500;white-space:nowrap}
.btn--m{height:40px;padding:0 16px;font-size:14px;line-height:14px}
.btn--primary{background:var(--orange);color:var(--ink)}
.btn--ghost{color:var(--white);border:1px solid rgba(255,255,255,.5)}
.btn--secondary{background:var(--white);color:var(--ink);border:1px solid var(--line-300)}
.proof{margin-top:32px;font-size:16px;line-height:26px;color:var(--on-sky-1)}
.proof b{font-weight:500;color:var(--white)}

/* time chip + pause (WCAG 2.2.2: anything that moves for more than 5 s can be paused) */
.time{position:absolute;z-index:3;right:120px;bottom:40px;display:flex;align-items:center;gap:16px}
.hint{display:flex;align-items:center;gap:8px;font-size:14px;line-height:20px;color:var(--on-sky-2);transition:opacity .6s ease}
.hint svg{display:block}
.chip{display:flex;align-items:center;padding:3px 4px 3px 14px;gap:10px;border-radius:999px;background:rgba(4,10,28,.45);border:1px solid rgba(255,255,255,.16);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);font-size:14px;line-height:20px;font-weight:500;color:var(--white)}
.chip__icon{display:block;width:16px;height:16px}
.chip__icon svg{display:block}
.chip__name{min-width:86px}
.chip__btn{display:flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:999px;border:0;background:rgba(255,255,255,.12);color:var(--white);cursor:pointer;padding:0}
.chip__btn:hover{background:rgba(255,255,255,.2)}
.chip__btn:focus-visible,.btn:focus-visible,.nav a:focus-visible{outline:2px solid var(--amber);outline-offset:2px}
"""

# ---------- icons (16px, white line) ----------
def svg16(body, color="#FFFFFF"):
    return (f'<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="{color}" '
            f'stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')


PHASE_ICONS = {
    "sun": svg16('<circle cx="8" cy="8" r="3"/><path d="M8 1.5v1.6M8 12.9v1.6M1.5 8h1.6M12.9 8h1.6M3.4 3.4l1.1 1.1M11.5 11.5l1.1 1.1M3.4 12.6l1.1-1.1M11.5 4.5l1.1-1.1"/>'),
    "rise": svg16('<path d="M1.5 12.5h13"/><path d="M4.6 12.5a3.4 3.4 0 0 1 6.8 0"/><path d="M8 2.5v4"/><path d="M6.3 4.2 8 2.5l1.7 1.7"/>'),
    "set": svg16('<path d="M1.5 12.5h13"/><path d="M4.6 12.5a3.4 3.4 0 0 1 6.8 0"/><path d="M8 2.5v4"/><path d="M6.3 4.8 8 6.5l1.7-1.7"/>'),
    "moon": svg16('<path d="M13 9.6A5.4 5.4 0 0 1 6.4 3a5.4 5.4 0 1 0 6.6 6.6z"/>'),
}
ICON_PAUSE = '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true" fill="#FFFFFF"><rect x="2.5" y="2" width="2.4" height="8" rx=".6"/><rect x="7.1" y="2" width="2.4" height="8" rx=".6"/></svg>'
ICON_PLAY = '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true" fill="#FFFFFF"><path d="M3.5 2.2v7.6a.5.5 0 0 0 .76.43l6.1-3.8a.5.5 0 0 0 0-.86l-6.1-3.8a.5.5 0 0 0-.76.43z"/></svg>'
ICON_DRAG = svg16('<path d="M2 8h12"/><path d="M4.5 5.5 2 8l2.5 2.5"/><path d="M11.5 5.5 14 8l-2.5 2.5"/>', "#D3DCEC")
MIST = "#FFFFFF"
icon_globe = (f'<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="{MIST}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">'
              '<circle cx="8" cy="8" r="6"/><path d="M2 8h12"/><path d="M8 2c1.7 1.7 2.5 3.7 2.5 6S9.7 12.3 8 14C6.3 12.3 5.5 10.3 5.5 8S6.3 3.7 8 2z"/></svg>')
icon_chevron = (f'<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true" fill="none" stroke="{MIST}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">'
                '<path d="M3 4.5l3 3 3-3"/></svg>')


def nav(light=False):
    g = icon_globe.replace(MIST, "#3F4B66") if light else icon_globe
    ch = icon_chevron.replace(MIST, "#3F4B66") if light else icon_chevron
    return f'''<nav class="nav{' nav--light' if light else ''}" aria-label="Main">
    <a href="/" aria-label="Masryef home">{logo(104, "nav__logo")}</a>
    <div class="nav__links"><a href="/about-us/">About</a><a href="/our-services/">Services</a><a href="/insights/">Insights</a><a href="/contact-us/">Contact</a></div>
    <div class="nav__actions">
      <span class="nav__lang">{g}EN{ch}</span>
      <a class="btn btn--m btn--primary" href="#contact">Let’s talk</a>
    </div>
  </nav>'''


LABEL = '<p class="label"><i></i>Your trusted partner in Shariah solutions</p>'
H1 = '<h1 class="display">Your journey in Islamic finance begins here.</h1>'
LEDE = '<p class="lede">Tailored Shariah solutions for fintechs, banks and businesses, backed by a proven track record and industry recognition.</p>'
CTAS = '<div class="ctas"><a class="btn btn--primary" href="#contact">Let’s talk</a><a class="btn btn--ghost" href="#services">Explore services</a></div>'
PROOF = '<p class="proof">Trusted by <b>100+ clients</b> across <b>10+ countries</b></p>'


def time_chip(hint="Drag the Earth to turn it"):
    h = f'<p class="hint">{ICON_DRAG}{hint}</p>' if hint else ""
    return f'''<div class="time">
    {h}
    <div class="chip" role="group" aria-label="Sky animation">
      <span class="chip__icon">{PHASE_ICONS["rise"]}</span>
      <span class="chip__name">Sunrise</span>
      <button class="chip__btn" type="button" aria-label="Pause the sky animation">{ICON_PAUSE}</button>
    </div>
  </div>'''


# Shared page script: wires the chip, the pause button and the URL parameters used for snapshots.
#   ?h=6.1      render a fixed hour, no animation        ?lon=112   longitude facing the viewer
CHIP_JS = """
const ICONS = __ICONS__, PAUSE = __PAUSE__, PLAY = __PLAY__;
function iconFor(name){ return name === 'Night' ? 'moon' : (name === 'Predawn' || name === 'Sunrise') ? 'rise' : (name === 'Sunset' || name === 'Dusk') ? 'set' : 'sun'; }
function wireChip(hero, root){
  const name = root.querySelector('.chip__name'), icon = root.querySelector('.chip__icon'), btn = root.querySelector('.chip__btn'), hint = root.querySelector('.hint');
  const setPhase = p => { if (name.textContent !== p) { name.textContent = p; icon.innerHTML = ICONS[iconFor(p)]; } };
  const setPlay = on => { if (!btn) return; btn.innerHTML = on ? PAUSE : PLAY; btn.setAttribute('aria-label', on ? 'Pause the sky animation' : 'Play the sky animation'); };
  hero.on('phase', p => setPhase(p.name));
  hero.on('play', setPlay);
  if (hint) hero.on('interact', () => { hint.style.opacity = 0; });
  if (btn) btn.addEventListener('click', () => hero.toggle());
  setPhase(hero.phaseOf(hero.state.hour));
  setPlay(hero.state.playing);
}
const params = new URLSearchParams(location.search);
function applyParams(scene){
  if (params.has('h')) { scene.startHour = +params.get('h'); scene.autoplay = false; }
  if (params.has('lon')) scene.earth.lon0 = +params.get('lon');
  if (params.has('scale')) scene.scale = +params.get('scale');
  if (params.has('land')) scene.earth.landBoost = +params.get('land');
  return scene;
}
"""


def page(title, css, body, script, scene):
    js = (CHIP_JS.replace("__ICONS__", json.dumps(PHASE_ICONS)).replace("__PAUSE__", json.dumps(ICON_PAUSE))
          .replace("__PLAY__", json.dumps(ICON_PLAY)))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1440">
<title>{title}</title>
<style>{FONTS}{BASE_CSS}{css}</style>
</head>
<body>
<main>
{body}
</main>
<script>{ENGINE}</script>
<script>
{js}
const scene = applyParams({json.dumps(scene)});
scene.mask = MASK;
{script}
</script>
</body>
</html>
"""


ENGINE = (OUT / "src/sunrise.js").read_text()
MASK = "data:image/png;base64," + b64(OUT / "data/land-mask.png")
ENGINE += f"\nconst MASK = {json.dumps(MASK)};\n"

# ======================================================================================
# A · Horizon — the v2 composition brought to life: a wide limb, the sun climbing at centre-right
# ======================================================================================
scene_a = {
    "width": 1440, "height": 860, "palette": "deep", "startHour": 5.4, "stars": 170, "scrim": {"x1": 1000, "a": 0.68},
    "earth": {"cx": 900, "cy": 2000, "r": 1400, "tilt": -68, "lon0": 112, "spin": 0.35,
              "spacing": 0.45, "dot": 1.3, "latBand": [-30, 26], "shade": 300, "dragScale": 0.9},
    "sun": {"x0": 1000, "y0": 650, "y1": 176, "x2": 1300, "y2": 705, "r": 12, "below": 300},
}
body_a = f'''<header class="hero hero--a" aria-label="Header">
  <canvas class="sky" aria-hidden="true"></canvas>
  {nav()}
  <div class="copy">
    {LABEL}
    {H1}
    {LEDE}
    {CTAS}
    {PROOF}
  </div>
  {time_chip()}
</header>'''
js_a = """
const hero = Sunrise.create(document.querySelector('.sky'), scene);
window.__hero = hero;
wireChip(hero, document.querySelector('.hero'));
"""

# ======================================================================================
# B · Globe — the whole planet rises from the bottom right; drag it in any direction
# ======================================================================================
scene_b = {
    "width": 1440, "height": 860, "palette": "deep", "startHour": 5.4, "stars": 230, "midStop": 0.6,
    "skyMode": "radial", "skyReach": 980, "scrim": {"x1": 900, "a": 0.5},
    "bandScale": 0.72,
    "earth": {"cx": 1110, "cy": 834, "r": 404, "tilt": -34, "lon0": 100, "spin": 1.2,
              "spacing": 1.05, "dot": 1.4, "latBand": [-60, 80], "shade": 800, "tiltRange": 24, "grabPad": 8,
              "landBoost": 2.2},
    "sun": {"x0": 1090, "y0": 482, "y1": 184, "x2": 1400, "y2": 600, "r": 12, "below": 260},
}
css_b = """
.hero--b .copy{width:640px}
.hero--b .time{left:120px;right:auto;flex-direction:row-reverse}
.pins{position:absolute;left:0;top:0;width:1440px;height:860px;z-index:1;pointer-events:none}
.pin{position:absolute;left:0;top:0;display:flex;align-items:center;gap:10px;transition:opacity .3s}
.pin b{display:block;width:8px;height:8px;margin:-4px 0 0 -4px;border-radius:50%;background:var(--orange);box-shadow:0 0 0 3px rgba(244,152,48,.22)}
.pin--hq b{width:10px;height:10px;margin:-5px 0 0 -5px;box-shadow:0 0 0 4px rgba(244,152,48,.25),0 0 0 9px rgba(244,152,48,.10)}
.pin em{font-style:normal;font-size:14px;line-height:20px;font-weight:500;color:var(--white);margin-top:-4px;text-shadow:0 1px 8px rgba(4,10,28,.8)}
.pin em i{font-style:normal;font-size:12px;line-height:16px;color:var(--ink);background:var(--amber);border-radius:999px;padding:1px 6px;margin-left:6px}
"""
body_b = f'''<header class="hero hero--b" aria-label="Header">
  <canvas class="sky" aria-hidden="true"></canvas>
  <div class="pins" aria-hidden="true">
    <span class="pin pin--hq" data-lat="3.14" data-lon="101.69"><b></b><em>Kuala Lumpur<i>HQ</i></em></span>
    <span class="pin" data-lat="25.2" data-lon="55.27"><b></b><em>Dubai</em></span>
    <span class="pin" data-lat="-31.95" data-lon="115.86"><b></b><em>Perth</em></span>
  </div>
  {nav()}
  <div class="copy">
    {LABEL}
    {H1}
    {LEDE}
    {CTAS}
    {PROOF}
  </div>
  {time_chip("Drag the globe")}
</header>'''
js_b = """
const hero = Sunrise.create(document.querySelector('.sky'), scene);
window.__hero = hero;
wireChip(hero, document.querySelector('.hero'));
const pins = [...document.querySelectorAll('.pin')].map(el => ({ el, lat: +el.dataset.lat, lon: +el.dataset.lon }));
hero.on('frame', () => {
  for (const p of pins) {
    const q = hero.project(p.lat, p.lon);
    p.el.style.transform = `translate(${q.x.toFixed(1)}px, ${q.y.toFixed(1)}px)`;
    p.el.style.opacity = q.z > 0.12 && q.y < 846 ? Math.min(1, (q.z - 0.12) * 6) : 0;
  }
});
hero.ready.then(() => hero.renderAt(hero.state.hour));
"""

# ======================================================================================
# C · Window — white page, the sky lives in a framed panel (text never sits on the sky)
# ======================================================================================
scene_c = {
    "width": 1200, "height": 480, "palette": "light", "startHour": 5.4, "stars": 110, "midStop": 0.6,
    "earth": {"cx": 600, "cy": 1530, "r": 1200, "tilt": -66, "lon0": 110, "spin": 0.4,
              "spacing": 0.5, "dot": 1.2, "latBand": [-34, 28], "shade": 170, "dragScale": 0.9, "landBoost": 1.3},
    "sun": {"x0": 660, "y0": 372, "y1": 104, "x2": 900, "y2": 410, "r": 11, "below": 220},
}
css_c = """
.hero--c{height:940px;background:var(--white);color:var(--ink)}
.nav--light .nav__links{color:var(--ink-700)}
.nav--light .nav__lang{color:var(--ink-700)}
.c-head{position:absolute;left:120px;top:168px;width:1200px;display:grid;grid-template-columns:744px 408px;column-gap:48px;align-items:end}
.hero--c .label{color:var(--ink-500)}
.hero--c .display{margin-bottom:0}
.hero--c .lede{width:auto;color:var(--ink-700)}
.hero--c .ctas{margin-top:32px}
.hero--c .btn--ghost{color:var(--ink);border-color:var(--line-300)}
.window{position:absolute;left:120px;top:420px;width:1200px;height:480px;border-radius:16px;overflow:hidden;background:var(--navy-950)}
.window .sky{width:1200px;height:480px}
.window .time{left:50%;right:auto;bottom:20px;transform:translateX(-50%)}
.window__proof{position:absolute;left:28px;bottom:28px;z-index:2;font-size:14px;line-height:20px;font-weight:500;color:var(--on-sky-1)}
.window__proof b{color:var(--white)}
"""
body_c = f'''<header class="hero hero--c" aria-label="Header">
  {nav(light=True)}
  <div class="c-head">
    <div>{LABEL}{H1}</div>
    <div>{LEDE}{CTAS.replace("btn--ghost", "btn--secondary")}</div>
  </div>
  <div class="window">
    <canvas class="sky" aria-hidden="true"></canvas>
    {time_chip("")}
  </div>
</header>'''
js_c = """
const hero = Sunrise.create(document.querySelector('.sky'), scene);
window.__hero = hero;
wireChip(hero, document.querySelector('.window'));
"""

# ======================================================================================
# D · Live sky — the sky over Kuala Lumpur right now; drag the day dial to move the sun
# ======================================================================================
scene_d = {
    "width": 1440, "height": 860, "palette": "deep", "autoplay": False, "clock": True, "drag": False,
    "stars": 160, "midStop": 0.5,
    "earth": {"cx": 720, "cy": 4400, "r": 4000, "tilt": -78, "lon0": 104, "spin": 0,
              "spacing": 0.2, "dot": 1.15, "latBand": [-24, 14], "shade": 320, "fadeX": [760, 1080]},
    "sun": {"x0": 800, "y0": 450, "y1": 150, "x2": 1300, "y2": 462, "r": 12, "below": 220},
}
css_d = """
.hero--d .copy{display:none}
.d-copy{position:absolute;z-index:2;left:120px;top:520px;width:1200px;display:grid;grid-template-columns:744px 408px;column-gap:48px;align-items:end}
.hero--d .display{margin-bottom:0}
.hero--d .lede{width:auto}
.hero--d .ctas{margin-top:32px}
.sunlabel{position:absolute;left:0;top:0;z-index:2;font-size:14px;line-height:20px;font-weight:500;color:var(--white);white-space:nowrap;text-shadow:0 1px 8px rgba(4,10,28,.6);pointer-events:none}
.dial{position:absolute;z-index:3;left:120px;right:120px;bottom:40px;display:grid;grid-template-columns:320px 1fr;column-gap:32px;align-items:center}
.live{display:flex;align-items:center;gap:10px;font-size:14px;line-height:20px;font-weight:500;color:var(--on-sky-2);white-space:nowrap}
.live__dot{display:block;width:8px;height:8px;border-radius:50%;background:#5FD08A;box-shadow:0 0 0 3px rgba(95,208,138,.2)}
.live b{font-weight:500;color:var(--white)}
.live__back{display:none;margin-left:4px;height:28px;padding:0 10px;border-radius:999px;border:1px solid rgba(255,255,255,.3);background:transparent;color:var(--white);font-size:13px;cursor:pointer}
.live.is-scrubbed .live__dot{background:var(--amber);box-shadow:0 0 0 3px rgba(255,196,107,.2)}
.live.is-scrubbed .live__back{display:inline-flex;align-items:center}
.track{position:relative;height:40px}
.track__bar{position:absolute;left:0;right:0;top:12px;height:4px;border-radius:2px}
.track__ticks{position:absolute;left:0;right:0;top:24px;display:flex;justify-content:space-between;font-size:12px;line-height:16px;color:var(--on-sky-2)}
.track input{position:absolute;left:-8px;right:-8px;top:2px;width:calc(100% + 16px);height:24px;margin:0;background:transparent;-webkit-appearance:none;appearance:none;cursor:pointer}
.track input::-webkit-slider-runnable-track{height:24px;background:transparent}
.track input::-webkit-slider-thumb{-webkit-appearance:none;width:16px;height:16px;margin-top:4px;border-radius:50%;background:var(--white);border:3px solid var(--navy-950);box-shadow:0 0 0 1px rgba(255,255,255,.6)}
.track input::-moz-range-thumb{width:16px;height:16px;border-radius:50%;background:var(--white);border:3px solid var(--navy-950)}
.track input:focus-visible{outline:2px solid var(--amber);outline-offset:4px;border-radius:4px}
"""
body_d = f'''<header class="hero hero--d" aria-label="Header">
  <canvas class="sky" aria-hidden="true"></canvas>
  {nav()}
  <div class="d-copy">
    <div>{LABEL}{H1}</div>
    <div>{LEDE}{CTAS}</div>
  </div>
  <div class="dial">
    <p class="live" aria-live="polite"><span class="live__dot"></span><span>Kuala Lumpur</span><b class="live__time">7:42 am</b><button class="live__back" type="button">Back to live</button></p>
    <div class="track">
      <div class="track__bar"></div>
      <label class="sr-only" for="dial">Time of day in Kuala Lumpur</label>
      <input id="dial" type="range" min="0" max="1439" step="5" value="462">
      <div class="track__ticks" aria-hidden="true"><span>12 am</span><span>6 am</span><span>12 pm</span><span>6 pm</span><span>12 am</span></div>
    </div>
  </div>
</header>'''
js_d = """
const hero = Sunrise.create(document.querySelector('.sky'), scene);
window.__hero = hero;
const live = document.querySelector('.live'), liveTime = document.querySelector('.live__time'), back = document.querySelector('.live__back');
const dial = document.getElementById('dial'), bar = document.querySelector('.track__bar');
const fmt = h => { const m = Math.round(h * 60) % 1440, hh = Math.floor(m / 60), mm = m % 60; return ((hh + 11) % 12 + 1) + ':' + String(mm).padStart(2, '0') + (hh < 12 ? ' am' : ' pm'); };
const klNow = () => { const d = new Date(); return ((d.getUTCHours() + 8) % 24) + d.getUTCMinutes() / 60 + d.getUTCSeconds() / 3600; };
// the dial's bar shows the colour of the horizon through the day
const stops = [];
for (let i = 0; i <= 48; i++) { const p = Sunrise.samplePalette('deep', i / 2); stops.push(Sunrise.css(p.band[0], 1) + ' ' + (i / 48 * 100).toFixed(2) + '%'); }
bar.style.background = 'linear-gradient(90deg,' + stops.join(',') + ')';
let scrubbed = false;
function show(h) {
  hero.renderAt(h, 104 - 4 * (h - 12));
  dial.value = Math.round(h * 60 / 5) * 5 % 1440;
  dial.setAttribute('aria-valuetext', fmt(h) + ', ' + hero.phaseOf(h).toLowerCase());
  liveTime.textContent = fmt(h);
}
function goLive() { scrubbed = false; live.classList.remove('is-scrubbed'); show(params.has('h') ? +params.get('h') : klNow()); }
window.__showLive = h => { scrubbed = false; live.classList.remove('is-scrubbed'); show(h); };
dial.addEventListener('input', () => { scrubbed = true; live.classList.add('is-scrubbed'); show(dial.value / 60); });
back.addEventListener('click', goLive);
setInterval(() => { if (!scrubbed && !params.has('h')) show(klNow()); }, 30000);
// a short sweep up to the current time on load (skipped for reduced motion and snapshots)
const target = params.has('h') ? +params.get('h') : klNow();
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
hero.ready.then(() => {
  if (reduce || params.has('h')) { goLive(); return; }
  const from = target > 5.2 ? 5.2 : target - 2, t0 = performance.now(), dur = 2600;
  const step = now => {
    if (scrubbed) return;
    const k = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - k, 3);
    show(from + (target - from) * e);
    if (k < 1) requestAnimationFrame(step); else goLive();
  };
  requestAnimationFrame(step);
});
"""

# ======================================================================================
# B2 · Globe, iteration 2 — no sun disc: the light stays behind the globe and only the sky's
# colours tell the time; a brighter blue at noon, so the copy's side of the sky stays deeper
# ======================================================================================
scene_b2 = json.loads(json.dumps(scene_b))
scene_b2.update({
    "sunDisc": False,
    "light": {"angle": 34, "depth": 70},
    # the glow is rings around the globe (round, following the planet) rather than a radial sky cut
    # back by straight-edged shading, which made the haze look boxy
    "skyMode": "halo", "haloReach": 600, "haloMid": 0.3, "haloLight": 1.9,
    "scrim": None,
    "tweak": {
        "morning": {"zen": "#123F96", "mid": "#2A6CCB", "hor": "#7FB4EE"},
        "midday": {"zen": "#1A63D6", "mid": "#3B86E8", "hor": "#8CC4F6", "glow": "#FFFFFF", "glowA": 0.36, "glowR": 640,
                   "band": ["#F2F8FF", "#FFFFFF", "#D4E9FF", "#9CCBF5"], "bandH": 230, "bandA": 0.9, "spread": 1300,
                   "wing": ["#D4E9FF", "#B5DAFF", "#6FB0F0"], "wingA": 0.7,
                   "earthTop": "#173C7E", "earthBot": "#0D2656", "land": "#DCE7F7", "landA": 0.22},
        "golden": {"zen": "#133C8C", "mid": "#2C62B8", "hor": "#86AEDF"},
    },
})
css_b2 = css_b + """
.hero--b2{--on-sky-1:#FFFFFF;--on-sky-2:#FFFFFF}
.hero--b2 .pin em{padding:2px 8px;border-radius:999px;background:rgba(7,17,42,.62);text-shadow:none;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
"""
body_b2 = body_b.replace('class="hero hero--b"', 'class="hero hero--b hero--b2"')
# the brand-blue wordmark disappears into a bright noon sky: use the reversed (white) wordmark; the arc stays orange
assert body_b2.count(f'fill="{ns["BLUE"]}"') == 1
body_b2 = body_b2.replace(f'fill="{ns["BLUE"]}"', 'fill="#FFFFFF"')

ALTS = [
    ("alt-a-horizon.html", "Masryef — Sunrise hero A · Horizon", "", body_a, js_a, scene_a),
    ("alt-b-globe.html", "Masryef — Sunrise hero B · Globe", css_b, body_b, js_b, scene_b),
    ("alt-b2-globe.html", "Masryef — Sunrise hero B2 · Globe, iteration 2", css_b2, body_b2, js_b, scene_b2),
    ("alt-c-window.html", "Masryef — Sunrise hero C · Window", css_c, body_c, js_c, scene_c),
    ("alt-d-live.html", "Masryef — Sunrise hero D · Live sky", css_d, body_d, js_d, scene_d),
]
for name, title, css, body, js, scene in ALTS:
    html = page(title, css, body, js, scene)
    (OUT / name).write_text(html)
    print("wrote", OUT / name, f"{len(html) / 1024:.0f} KB")

# ---------- overview page ----------
CARDS = [
    ("A", "Horizon", "alt-a-horizon.html", "hero-a-horizon", "The v2 layout brought to life: a wide curve of Earth, the sun rising behind it at centre right. A 60-second day loop. Drag the Earth to spin it.", "Recommended"),
    ("B", "Globe", "alt-b-globe.html", "hero-b-globe", "The whole planet rises from the bottom right, lit from behind, with pins for Kuala Lumpur, Dubai and Perth. Drag the globe in any direction.", ""),
    ("B2", "Globe, iteration 2", "alt-b2-globe.html", "hero-b2-globe", "B without a sun disc: the light stays behind the globe and only the sky’s colours change through the day, with a brighter blue at noon.", "Latest"),
    ("C", "Window", "alt-c-window.html", "hero-c-window", "A calm white page; the day plays inside a framed window under the headline, like Stripe’s panel.", ""),
    ("D", "Live sky", "alt-d-live.html", "hero-d-live", "The sky over Kuala Lumpur right now. Drag the day dial to move the sun through 24 hours.", "Bold option"),
]
cards = "".join(f'''<a class="card" href="{f}">
  <img src="../previews/{img}-key.jpg" width="560" height="{334 if k != "C" else 366}" alt="Alternative {k}, {n}, at sunrise">
  <div class="card__body"><p class="card__tag"><b>{k}</b>{n}{f"<i>{badge}</i>" if badge else ""}</p><p>{d}</p><span>Open the prototype →</span></div>
</a>''' for k, n, f, img, d, badge in CARDS)
overview = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Masryef — Sunrise hero alternatives</title>
<style>{FONTS}
*{{box-sizing:border-box}} body{{margin:0;background:#FFFFFF;color:#0B1838;font-family:"Funnel Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
main{{max-width:1200px;margin:0 auto;padding:96px 24px 128px}}
.label{{display:flex;align-items:center;gap:12px;font-size:14px;line-height:20px;font-weight:500;color:#5F6B85;margin:0}}
.label i{{display:block;width:20px;height:2px;border-radius:1px;background:#F49830}}
h1{{font-family:"Mona Sans",system-ui,sans-serif;font-weight:400;font-size:56px;line-height:62px;letter-spacing:-.02em;margin:16px 0 24px}}
.lede{{max-width:760px;font-size:20px;line-height:30px;color:#3F4B66;margin:0 0 64px}}
.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:32px}}
@media (max-width:720px){{.grid{{grid-template-columns:1fr}} h1{{font-size:40px;line-height:46px}}}}
code{{font-family:inherit;background:#F1F4F9;border-radius:4px;padding:1px 6px}}
.card{{display:block;border:1px solid #E4E8F0;border-radius:12px;overflow:hidden;color:inherit;text-decoration:none}}
.card:hover{{border-color:#CBD3E1}} .card:focus-visible{{outline:2px solid #F49830;outline-offset:2px}}
.card img{{display:block;width:100%;height:auto;border-bottom:1px solid #E4E8F0}}
.card__body{{padding:24px 24px 28px}}
.card__tag{{display:flex;align-items:center;gap:12px;margin:0 0 12px;font-family:"Mona Sans",system-ui,sans-serif;font-size:28px;line-height:34px}}
.card__tag b{{display:flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:8px;background:#0B1838;color:#fff;font-size:18px;font-weight:500}}
.card__tag i{{font-style:normal;font-family:"Funnel Sans",system-ui,sans-serif;font-size:13px;line-height:18px;font-weight:500;background:#FFC46B;border-radius:999px;padding:4px 10px}}
.card p{{font-size:16px;line-height:26px;color:#3F4B66}}
.card span{{display:inline-block;margin-top:8px;font-size:16px;line-height:26px;font-weight:500;border-bottom:1px solid #0B1838}}
.notes{{margin-top:64px;font-size:16px;line-height:26px;color:#3F4B66;max-width:760px}}
</style></head><body><main>
<p class="label"><i></i>Masryef.com · hero alternatives</p>
<h1>Sunrise hero</h1>
<p class="lede">The sky moves through a whole day: predawn, sunrise, morning, midday, golden hour, sunset, dusk and night. The Earth turns slowly, and you can drag it. Headings in Mona Sans, body text in Funnel Sans. Each prototype is a single file; they work offline.</p>
<div class="grid">{cards}</div>
<p class="notes">Add <code>?h=6.2</code> to a prototype’s address to hold one moment of the day (hours, 0–24). Notes: docs/06-hero-sunrise.md.</p>
</main></body></html>
"""
(OUT / "index.html").write_text(overview)
print("wrote", OUT / "index.html")
