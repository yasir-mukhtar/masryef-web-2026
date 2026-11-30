import { createGlobe } from './globe.js';

/* Hero, skin B "Orbit": a light globe rising from the bottom right, lit from behind its upper
   right edge by a sun that rises once the page loads. Numbers are in the 1440 x 860 design frame. */
const SCENE = {
  width: 1440,
  height: 860,
  light: 34,
  earth: {
    cx: 1110, cy: 834, r: 404, tilt: -30, lon0: 96, spin: 2.4,
    spacing: 1.1, dot: 1.7, seaSpacing: 2.6, seaDot: 1.05, latBand: [-60, 80], tiltRange: 24, grabPad: 8,
  },
  palette: {
    haze: 'rgba(246, 132, 44, 0.42)',
    body: [[0, '#FFFFFF'], [0.45, '#FFF8F1'], [0.8, '#FFEBDA'], [1, '#FFDDC2']],
    sea: '#EFA770', seaA: 0.36,
    land: '#EE6A1A', landA: 0.92,
    lit: '#FFB24A', litR: 240,
    rim: 'rgba(232, 80, 28, 0.22)', rimLit: 'rgba(255, 178, 74, 0.95)',
    flight: '#E8501C',
  },
  // two orbits: an ink one tipped across the face, a dotted orange one looping over the top
  orbits: [
    { r: 1.16, inc: 76, roll: -9, color: 'rgba(11, 24, 56, 0.22)', colorBack: 'rgba(11, 24, 56, 0.08)', width: 1.1,
      speed: 0.32, phase: 0.6, sat: 4.5, satColor: '#0B1838' },
    { r: 1.26, inc: 24, roll: 24, color: 'rgba(244, 123, 32, 0.75)', colorBack: 'rgba(244, 123, 32, 0.32)', width: 1.6,
      dash: [1, 7], speed: -0.2, phase: 1.9, sat: 6, satColor: '#F47B20' },
  ],
  // Kuala Lumpur to each of the other five places, the planes staggered round one 10-second cycle
  flights: [
    { from: [3.14, 101.69], to: [25.2, 55.27], lift: 0.16, every: 10, offset: 0 },
    { from: [3.14, 101.69], to: [-31.95, 115.86], lift: 0.13, every: 10, offset: 2 },
    { from: [3.14, 101.69], to: [41.3, 69.24], lift: 0.15, every: 10, offset: 4 },
    { from: [3.14, 101.69], to: [-6.2, 106.85], lift: 0.06, every: 10, offset: 6 },
    { from: [3.14, 101.69], to: [1.35, 103.82], lift: 0.04, every: 10, offset: 8 },
  ],
};

const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function init(root) {
  const canvas = root.querySelector('[data-sky]');
  const inner = root.querySelector('[data-inner]'),
    copy = root.querySelector('[data-copy]');

  // Where the globe sits. Wide screens: its centre 210px in from the content's right edge and just
  // above the bottom, at full size from 1440px. Narrower screens stack the copy above the globe,
  // which rises from the bottom of the hero (HeroGlobe.astro's stage keeps room for it).
  const layout = (w, h) => {
    const host = canvas.parentElement.getBoundingClientRect();
    if (w >= 1024) {
      const s = Math.min(1, Math.max(0.7, w / 1440));
      const right = inner.getBoundingClientRect().right - host.left - parseFloat(getComputedStyle(inner).paddingRight);
      return { cx: right - 210 * s, cy: h - 26 * s, r: 404 * s };
    }
    const r = Math.min(w * 0.78, 380),
      s = r / 404;
    return { cx: w * (w < 600 ? 0.56 : 0.6), cy: h - 26 * s, r };
  };

  // ?still holds the scene (for reviews and screenshots)
  const params = new URLSearchParams(location.search);
  const scene = { ...SCENE, layout, mask: root.dataset.mask };
  if (params.has('still')) scene.autoplay = false;

  const globe = createGlobe(canvas, scene);

  /* the sun: placed where the light meets the globe's edge, a little outside it, and sized with the
     globe. It rises from behind the globe once; "Back to sunrise" in the footer plays it again. */
  const sun = root.querySelector('[data-sun]');
  const placeSun = () => {
    const g = globe.geometry();
    const dx = Math.sin(g.light),
      dy = -Math.cos(g.light);
    const size = g.r * 0.74,
      out = g.r + size * 0.08;
    sun.style.transform = `translate(${(g.cx + dx * out).toFixed(1)}px, ${(g.cy + dy * out).toFixed(1)}px)`;
    sun.style.setProperty('--sun', `${size.toFixed(1)}px`);
    // where the rise starts: back along the light, hidden behind the globe
    sun.style.setProperty('--from-x', `${(-dx * size * 0.95).toFixed(1)}px`);
    sun.style.setProperty('--from-y', `${(-dy * size * 0.95).toFixed(1)}px`);
    sun.classList.add('is-placed');
  };
  const rise = () => {
    sun.classList.remove('is-rising');
    if (reduce) return;
    void sun.offsetWidth;
    sun.classList.add('is-rising');
  };

  /* city pins follow the globe as it turns. Hidden on the far side and below the hero's edge;
     the label moves to the dot's left when it would run off the screen, or always for a pin whose
     side is "left"; a pin whose side is "below" centres its label under the dot. */
  const pins = [...root.querySelectorAll('[data-pin]')].map((el) => ({ el, lat: +el.dataset.lat, lon: +el.dataset.lon, side: el.dataset.side, w: 0 }));
  let measured = false;
  globe.on('frame', () => {
    const { width, height } = globe.size();
    if (!measured) {
      for (const p of pins) p.w = p.el.offsetWidth;
      measured = true;
      placeSun();
    }
    for (const p of pins) {
      const q = globe.project(p.lat, p.lon);
      const below = p.side === 'below';
      const flip = !below && (p.side === 'left' || q.x + p.w > width - 8);
      const x = below ? q.x - p.w / 2 : flip ? q.x - p.w : q.x;
      p.el.classList.toggle('is-flipped', flip);
      p.el.style.transform = `translate(${x.toFixed(1)}px, ${q.y.toFixed(1)}px)`;
      p.el.style.opacity = q.z > 0.12 && q.y < height - 14 ? Math.min(1, (q.z - 0.12) * 6) : 0;
    }
  });
  new ResizeObserver(() => {
    measured = false;
    globe.redraw();
  }).observe(root);
  document.fonts && document.fonts.ready.then(() => (measured = false));

  /* the ornaments lean towards the pointer, each by its own depth */
  const orns = [...root.querySelectorAll('[data-orns] .orn')];
  if (!reduce && window.matchMedia('(pointer: fine)').matches) {
    const depth = [18, 10, 26, 14];
    let target = { x: 0, y: 0 },
      now = { x: 0, y: 0 },
      raf = 0;
    const step = () => {
      now.x += (target.x - now.x) * 0.08;
      now.y += (target.y - now.y) * 0.08;
      orns.forEach((o, i) => {
        o.style.setProperty('--px', `${(now.x * depth[i % depth.length]).toFixed(2)}px`);
        o.style.setProperty('--py', `${(now.y * depth[i % depth.length]).toFixed(2)}px`);
      });
      sun.style.setProperty('translate', `${(now.x * -6).toFixed(2)}px ${(now.y * -6).toFixed(2)}px`);
      raf = Math.abs(target.x - now.x) + Math.abs(target.y - now.y) > 0.002 ? requestAnimationFrame(step) : 0;
    };
    root.addEventListener('pointermove', (e) => {
      const r = root.getBoundingClientRect();
      target = { x: (e.clientX - r.left) / r.width - 0.5, y: (e.clientY - r.top) / r.height - 0.5 };
      if (!raf) raf = requestAnimationFrame(step);
    });
    root.addEventListener('pointerleave', () => {
      target = { x: 0, y: 0 };
      if (!raf) raf = requestAnimationFrame(step);
    });
  }

  globe.ready.then(() => {
    placeSun();
    rise();
  });
  globe.rise = rise;

  // "Back to sunrise" in the footer replays the sunrise (src/scripts/home.js)
  window.masryefHero = globe;
}

const root = document.querySelector('[data-hero-globe]');
if (root) init(root);
