import { createGlobe } from '../globe.js';

/* Hero on the polish rules (src/components/polish/Hero.astro).

   The scene: a light dotted globe rising from the hero's bottom line, the logo's arc lying on its
   lit edge, and two lighter arcs outside it. The arcs are the logo's own shape: a lens between two
   circles, thick in the middle and pointed at both ends, not a stroke with round caps.

   The opening, once: the headline rises line by line, the rest of the copy follows, the globe
   comes up, the arcs light its edge one after another, then the city pins appear. The globe sways
   slowly so the three offices stay in view, and it can be dragged. ?still and reduced motion show
   the final state with the globe held still. Numbers are in the 1440 x 880 design frame. */
const SCENE = {
  width: 1440,
  height: 880,
  light: -4, // where the arc lies: degrees clockwise from the top of the globe
  earth: {
    cx: 1180, cy: 850, r: 430, tilt: -44, lon0: 80, spin: 0,
    sway: { amp: 12, period: 48 },
    spacing: 1.1, dot: 1.7, seaSpacing: 2.6, seaDot: 1.0, latBand: [-60, 80], tiltRange: 16, grabPad: 8,
  },
  palette: {
    haze: null,
    planeGlow: false,
    body: [[0, '#FFFFFF'], [0.55, '#FFFAF5'], [1, '#FFE6D0']],
    sea: '#E9B285', seaA: 0.34,
    land: '#F49830', landA: 0.95,
    lit: '#F47B20', litR: 230,
    rim: 'rgba(233, 120, 40, 0.2)', rimLit: 'rgba(244, 152, 48, 0.85)',
    flight: '#E8501C',
  },
  orbits: [],
  // Kuala Lumpur to Dubai and to Perth
  flights: [
    { from: [3.14, 101.69], to: [25.2, 55.27], lift: 0.14, every: 7, offset: 0 },
    { from: [3.14, 101.69], to: [-31.95, 115.86], lift: 0.12, every: 7, offset: 3.5 },
  ],
};

/* the arcs, from the globe outwards, in globe radii: gap before the arc, thickness at the middle,
   half its span in degrees, and when it starts to draw (ms after the first) */
const ARCS = [
  { gap: 0.035, t: 0.15, span: 50, at: 0 },
  { gap: 0.05, t: 0.036, span: 40, at: 160 },
  { gap: 0.04, t: 0.02, span: 31, at: 320 },
];

const params = new URLSearchParams(location.search);
const still = params.has('still') || window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const easeDraw = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const easeArrive = (x) => 1 - Math.pow(1 - x, 4);

/* the lens between the circle of radius rho round c and a second circle through its two tips that
   bulges out by t at the middle. phi is the middle's direction (clockwise from the top). */
function lens(cx, cy, rho, t, phi, half) {
  const at = (a) => [cx + rho * Math.sin(a), cy - rho * Math.cos(a)];
  const [ax, ay] = at(phi - half),
    [bx, by] = at(phi + half);
  if (t < 0.01) return { d: '', ax, bx };
  // the outer circle's centre sits on the line from c through the middle, k from c
  const k = (2 * rho * t + t * t) / (2 * (rho * (1 - Math.cos(half)) + t));
  const R = rho + t - k;
  const f = (n) => n.toFixed(2);
  return {
    d: `M${f(ax)} ${f(ay)}A${f(rho)} ${f(rho)} 0 0 1 ${f(bx)} ${f(by)}A${f(R)} ${f(R)} 0 0 0 ${f(ax)} ${f(ay)}Z`,
    ax,
    bx,
  };
}

function init(root) {
  const art = root.querySelector('[data-art]');
  const canvas = root.querySelector('[data-globe]');
  const copy = root.querySelector('.hero__copy');
  const paths = ARCS.map((_, i) => root.querySelector(`[data-arc="${i}"]`));
  const paint = root.querySelector('[data-arc-paint]');

  // Where the globe sits. Wide screens: bottom right, cut by the hero's bottom line, and always at
  // least 64px clear of the copy. Narrow screens: the art has its own stage under the copy and the
  // globe rises from its bottom, leaving room above it for the arcs.
  const layout = (w, h) => {
    if (w >= 1024) {
      const s = Math.min(1.12, Math.max(0.78, w / 1440));
      const r = 450 * s,
        cy = h - 30 * s;
      let cx = w - 260 * s;
      const host = art.getBoundingClientRect(),
        c = copy.getBoundingClientRect();
      const right = c.right - host.left,
        low = c.bottom - host.top;
      const dy = Math.max(0, cy - low);
      if (dy < r) cx = Math.max(cx, right + 64 + Math.sqrt(r * r - dy * dy));
      return { cx, cy, r };
    }
    const r = Math.min(w * 0.6, (h - 16) / 1.36, 360);
    return { cx: w * (w < 600 ? 0.58 : 0.6), cy: h - r * 0.04, r };
  };

  const scene = { ...SCENE, layout, mask: root.dataset.mask };
  if (still) scene.autoplay = false;
  const globe = createGlobe(canvas, scene);

  /* the arcs: progress 0..1 each, drawn from the globe's geometry */
  const progress = ARCS.map(() => (still ? 1 : 0));
  const drawArcs = () => {
    const g = globe.geometry();
    let rho = g.r;
    ARCS.forEach((a, i) => {
      rho += a.gap * g.r;
      const p = progress[i];
      const e = easeDraw(p);
      const { d, ax, bx } = lens(g.cx, g.cy, rho, a.t * g.r * e, g.light, a.span * (Math.PI / 180) * (0.35 + 0.65 * e));
      paths[i].setAttribute('d', d);
      if (i === 0) {
        paint.setAttribute('x1', ax.toFixed(1));
        paint.setAttribute('x2', bx.toFixed(1));
      }
      rho += a.t * g.r;
    });
  };
  const light = () =>
    new Promise((done) => {
      const t0 = performance.now(),
        dur = 1200;
      const step = (now) => {
        let busy = false;
        ARCS.forEach((a, i) => {
          progress[i] = Math.min(1, Math.max(0, (now - t0 - a.at) / dur));
          if (progress[i] < 1) busy = true;
        });
        drawArcs();
        if (busy) requestAnimationFrame(step);
        else done();
      };
      requestAnimationFrame(step);
    });

  /* city pins follow the globe; hidden on the far side and below the hero's line. Each label sits
     on the dot's right unless that runs off the edge or onto a label already placed (Kuala Lumpur
     is placed first), then on its left; if both sides collide it waits. They come up one by one
     after the arcs. */
  const pins = [...root.querySelectorAll('[data-pin]')].map((el, i) => ({ el, i, lat: +el.dataset.lat, lon: +el.dataset.lon, w: 0, h: 0 }));
  let pinsAt = still ? 0 : Infinity,
    measured = false;
  const overlaps = (a, b) => a.x0 < b.x1 + 8 && b.x0 < a.x1 + 8 && a.y0 < b.y1 + 4 && b.y0 < a.y1 + 4;
  globe.on('frame', () => {
    const { width, height } = globe.size();
    if (!measured) {
      for (const p of pins) {
        p.w = p.el.offsetWidth;
        p.h = p.el.offsetHeight;
      }
      measured = true;
      drawArcs();
    }
    const now = performance.now(),
      placed = [];
    for (const p of pins) {
      const q = globe.project(p.lat, p.lon);
      const seen = q.z > 0.12 && q.y < height - 16 && q.x > 12 && q.x < width - 12 ? Math.min(1, (q.z - 0.12) * 6) : 0;
      const box = (flip) => {
        const x0 = flip ? q.x - p.w : q.x - 6;
        return { x0, x1: x0 + p.w, y0: q.y - p.h / 2 - 5, y1: q.y + p.h / 2 - 5 };
      };
      let flip = q.x + p.w > width - 12;
      if (placed.some((b) => overlaps(box(flip), b))) flip = !flip;
      const free = !placed.some((b) => overlaps(box(flip), b)) && box(flip).x0 > 4;
      if (seen > 0 && free) placed.push(box(flip));
      const x = flip ? q.x - p.w : q.x;
      const k = still ? 1 : easeArrive(Math.min(1, Math.max(0, (now - pinsAt - p.i * 120) / 420)));
      p.el.classList.toggle('is-flipped', flip);
      p.el.style.transform = `translate(${x.toFixed(1)}px, ${(q.y + (1 - k) * 8).toFixed(1)}px)`;
      p.el.style.opacity = (free ? seen * k : 0).toFixed(3);
    }
  });
  new ResizeObserver(() => {
    measured = false;
    globe.redraw();
  }).observe(root);

  /* the opening */
  const open = () => {
    // group the headline's words by line, so each line rises behind its own edge
    const words = [...root.querySelectorAll('[data-lines] .w')];
    let line = -1,
      top = null;
    for (const w of words) {
      if (top === null || Math.abs(w.offsetTop - top) > 4) {
        line++;
        top = w.offsetTop;
      }
      w.style.setProperty('--line', line);
    }
    requestAnimationFrame(() => {
      root.classList.add('is-open');
      globe.ready.then(() => {
        drawArcs();
        setTimeout(() => {
          light().then(() => {
            pinsAt = performance.now();
            // while the globe is held still, play the pins in by redrawing
            if (!globe.state.playing) {
              const tick = () => {
                globe.redraw();
                if (performance.now() - pinsAt < 900) requestAnimationFrame(tick);
              };
              requestAnimationFrame(tick);
            }
          });
        }, 520);
      });
    });
  };

  if (still || !document.documentElement.classList.contains('js-motion')) {
    root.classList.add('is-open');
    globe.ready.then(drawArcs);
    return;
  }
  const fonts = document.fonts ? document.fonts.ready : Promise.resolve();
  Promise.race([fonts, new Promise((r) => setTimeout(r, 700))]).then(open);
}

const root = document.querySelector('[data-polish-hero]');
if (root) init(root);
