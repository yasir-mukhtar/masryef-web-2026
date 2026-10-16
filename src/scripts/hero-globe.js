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

// Phase chip icons (Figma: Hero / Phase chip): sunrise arrow for predawn and sunrise, sun for
// morning to golden hour, sunset arrow for sunset and dusk, moon for night.
const iconFor = name => name === 'Night' ? 'moon'
  : (name === 'Predawn' || name === 'Sunrise') ? 'rise'
  : (name === 'Sunset' || name === 'Dusk') ? 'set' : 'sun';

function init(root) {
  const canvas = root.querySelector('[data-sky]');
  const inner = root.querySelector('[data-inner]'), copy = root.querySelector('[data-copy]');
  const controls = root.querySelector('[data-controls]');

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
  root.classList.add('is-live');

  /* the time chip: phase name and icon, and the pause control (WCAG 2.2.2) */
  const chip = root.querySelector('[data-chip]');
  const name = chip.querySelector('[data-chip-name]'), icon = chip.querySelector('[data-chip-icon]');
  const btn = chip.querySelector('[data-chip-toggle]'), btnIcon = btn.querySelector('img');
  const hint = root.querySelector('[data-hint]');
  const iconUrl = n => `${root.dataset.icons}${n}.svg`;
  const setPhase = p => {
    if (name.textContent === p) return;
    name.textContent = p;
    icon.src = iconUrl(iconFor(p));
  };
  const setPlay = on => {
    btnIcon.src = iconUrl(on ? 'pause' : 'play');
    btn.setAttribute('aria-label', on ? 'Pause the sky animation' : 'Play the sky animation');
  };
  hero.on('phase', p => setPhase(p.name));
  hero.on('play', setPlay);
  hero.on('interact', () => hint && hint.classList.add('is-done'));
  btn.addEventListener('click', () => hero.toggle());
  setPhase(hero.phaseOf(hero.state.hour));
  setPlay(hero.state.playing);

  /* city pins follow the globe as it turns. Hidden on the far side, below the hero's edge and
     behind the time chip; the label moves to the dot's left when it would run off the screen. */
  const pins = [...root.querySelectorAll('[data-pin]')].map(el => ({ el, lat: +el.dataset.lat, lon: +el.dataset.lon, w: 0 }));
  let bar = null;
  const measurePins = () => {
    for (const p of pins) p.w = p.el.offsetWidth;
    const h = root.getBoundingClientRect(), c = controls.getBoundingClientRect();
    bar = { x0: c.left - h.left - 12, x1: c.right - h.left + 12, y0: c.top - h.top - 16 };
  };
  hero.on('frame', () => {
    const { width, height } = hero.size();
    if (!bar) measurePins();
    for (const p of pins) {
      const q = hero.project(p.lat, p.lon);
      const flip = q.x + p.w > width - 8;
      const x = flip ? q.x - p.w : q.x;
      const underBar = q.y > bar.y0 && x + p.w > bar.x0 && x < bar.x1;
      p.el.classList.toggle('is-flipped', flip);
      p.el.style.transform = `translate(${x.toFixed(1)}px, ${q.y.toFixed(1)}px)`;
      p.el.style.opacity = q.z > 0.12 && q.y < height - 14 && !underBar ? Math.min(1, (q.z - 0.12) * 6) : 0;
    }
  });
  new ResizeObserver(() => { bar = null; }).observe(root);
  document.fonts && document.fonts.ready.then(() => { bar = null; });
  hero.ready.then(() => hero.renderAt(hero.state.hour));

  // the home page sections below continue the globe and can restart the day (src/scripts/home.js)
  window.masryefHero = hero;
  document.dispatchEvent(new CustomEvent('masryef:hero', { detail: hero }));
}

const root = document.querySelector('[data-hero-globe]');
if (root) init(root);
