import { createSunrise } from './sunrise.js';

/* Hero B2 · Globe, iteration 2: the whole planet rises from the bottom right, lit from behind its
   upper right edge, with no sun disc. Numbers are in the 1440 x 860 design frame (Figma 78:1170). */
const SCENE = {
  width: 1440, height: 860, startHour: 5.4, stars: 230, bandScale: 0.72,
  earth: { cx: 1110, cy: 834, r: 404, tilt: -34, lon0: 100, spin: 1.2,
    spacing: 1.05, dot: 1.4, latBand: [-60, 80], shade: 800, tiltRange: 24, grabPad: 8, landBoost: 2.2 },
  sun: { x0: 1090, y0: 482, y1: 184, x2: 1400, y2: 600, below: 260 },
  // the light stays still behind the globe, 34 degrees round from the top
  light: { angle: 34, depth: 70 },
  // the glow is rings around the globe, so the haze keeps the planet's round shape
  haloReach: 600, haloMid: 0.3, haloLight: 1.9,
  // a brighter blue at noon; morning and golden hour lifted to sit between night and noon
  tweak: {
    morning: { zen: '#123F96', mid: '#2A6CCB', hor: '#7FB4EE' },
    midday: { zen: '#1A63D6', mid: '#3B86E8', hor: '#8CC4F6', glow: '#FFFFFF', glowA: 0.36, glowR: 640,
      band: ['#F2F8FF', '#FFFFFF', '#D4E9FF', '#9CCBF5'], bandH: 230, bandA: 0.9, spread: 1300,
      wing: ['#D4E9FF', '#B5DAFF', '#6FB0F0'], wingA: 0.7,
      earthTop: '#173C7E', earthBot: '#0D2656', land: '#DCE7F7', landA: 0.22 },
    golden: { zen: '#133C8C', mid: '#2C62B8', hor: '#86AEDF' },
  },
};

function init(root) {
  const canvas = root.querySelector('[data-sky]');
  const inner = root.querySelector('[data-inner]'), copy = root.querySelector('[data-copy]');

  // Where the globe sits. Wide screens follow the Figma frame: the globe's centre 210px in from
  // the content's right edge and just above the bottom, at full size from 1440px. Narrower screens
  // stack the copy above the globe, which rises from the bottom of the hero (the stage in
  // HeroGlobe.astro keeps room for it), and the sky behind the copy stays deep so the white text
  // reads at every hour, even when the bright noon glow sits just below it.
  const layout = (w, h) => {
    const host = canvas.parentElement.getBoundingClientRect();
    if (w >= 1024) {
      const s = Math.min(1, Math.max(0.7, w / 1440));
      const right = inner.getBoundingClientRect().right - host.left - parseFloat(getComputedStyle(inner).paddingRight);
      return { cx: right - 210 * s, cy: h - 26 * s, r: 404 * s };
    }
    const r = Math.min(w * 0.78, 380), s = r / 404, cy = h - 26 * s;
    const copyBottom = copy.getBoundingClientRect().bottom - host.top;
    return { cx: w * (w < 600 ? 0.6 : 0.64), cy, r, scrim: { y0: copyBottom + 4, y1: cy - r + 28 } };
  };

  // ?h=12 holds a moment of the day (for reviews and screenshots), ?lon=100 turns the globe
  const params = new URLSearchParams(location.search);
  const scene = { ...SCENE, layout, mask: root.dataset.mask };
  const num = key => (params.has(key) && Number.isFinite(+params.get(key)) ? +params.get(key) : null);
  if (num('h') !== null) { scene.startHour = num('h'); scene.autoplay = false; }
  if (num('lon') !== null) scene.earth = { ...scene.earth, lon0: num('lon') };

  const hero = createSunrise(canvas, scene);

  /* city pins follow the globe as it turns. Hidden on the far side and below the hero's edge;
     the label moves to the dot's left when it would run off the screen. */
  const pins = [...root.querySelectorAll('[data-pin]')].map(el => ({ el, lat: +el.dataset.lat, lon: +el.dataset.lon, w: 0 }));
  let measured = false;
  hero.on('frame', () => {
    const { width, height } = hero.size();
    if (!measured) { for (const p of pins) p.w = p.el.offsetWidth; measured = true; }
    for (const p of pins) {
      const q = hero.project(p.lat, p.lon);
      const flip = q.x + p.w > width - 8;
      const x = flip ? q.x - p.w : q.x;
      p.el.classList.toggle('is-flipped', flip);
      p.el.style.transform = `translate(${x.toFixed(1)}px, ${q.y.toFixed(1)}px)`;
      p.el.style.opacity = q.z > 0.12 && q.y < height - 14 ? Math.min(1, (q.z - 0.12) * 6) : 0;
    }
  });
  new ResizeObserver(() => { measured = false; }).observe(root);
  document.fonts && document.fonts.ready.then(() => { measured = false; });
  hero.ready.then(() => hero.renderAt(hero.state.hour));

  // the home page sections below continue the globe and can restart the day (src/scripts/home.js)
  window.masryefHero = hero;
  document.dispatchEvent(new CustomEvent('masryef:hero', { detail: hero }));
}

const root = document.querySelector('[data-hero-globe]');
if (root) init(root);
