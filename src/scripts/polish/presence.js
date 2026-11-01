import { createGlobe } from '../globe.js';

/* Global presence on the About page (src/components/about/Presence.astro).

   Six countries as tabs. Choosing one turns the dotted globe so the country faces the visitor,
   shows its pin's label and draws the route from Kuala Lumpur; choosing Malaysia shows all five
   routes and the whole team. The globe stays still between choices (it can be dragged) and every
   panel's local time ticks. Without JavaScript the six countries read as a list; with ?still or
   reduced motion the globe turns at once instead of easing. */

const D = Math.PI / 180;
const easeArrive = (x) => 1 - Math.pow(1 - x, 4);
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));

/* where the globe looks for each choice: the country itself, held within a band of latitudes so
   the southern and northern countries stay above the section's bottom line; the headquarters view
   takes in all six */
const VIEW = { my: { lat: -2, lon: 90 } };
const view = (p) => VIEW[p.id] || { lat: clamp(p.lat, -14, 30), lon: p.lon };

const SCENE = {
  width: 1440,
  height: 880,
  light: -24,
  earth: {
    cx: 720, cy: 700, r: 400, tilt: -2, lon0: 90, spin: 0,
    spacing: 1.1, dot: 1.7, seaSpacing: 2.6, seaDot: 1.0, latBand: [-60, 80], tiltRange: 24, grabPad: 8,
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
  flights: [],
  autoplay: false,
};

export function presence(still) {
  const root = document.querySelector('[data-presence]');
  if (!root) return;
  const canvas = root.querySelector('[data-globe]');
  const tabs = [...root.querySelectorAll('[data-tab]')];
  const panels = [...root.querySelectorAll('[data-panel]')];
  const pins = [...root.querySelectorAll('[data-pin]')].map((el) => ({
    el,
    id: el.dataset.pin,
    lat: +el.dataset.lat,
    lon: +el.dataset.lon,
    w: 0,
    h: 0,
  }));
  const byId = Object.fromEntries(pins.map((p) => [p.id, p]));
  const hq = pins[0];

  /* the globe: wide screens put it at the right, cut by the section's bottom line, clear of the
     copy; narrow screens give it its own stage under the copy */
  const layout = (w, h) => {
    if (w >= 560) {
      const r = Math.min(w * 0.5, h * 0.5, 460);
      return { cx: w * 0.52, cy: h - r * 0.66, r };
    }
    const r = Math.min(w * 0.62, h * 0.62);
    return { cx: w * 0.5, cy: h - r * 0.62, r };
  };
  const globe = createGlobe(canvas, { ...SCENE, earth: { ...SCENE.earth }, layout, mask: root.dataset.mask });
  const E = globe.scene.earth;

  /* the tabs: one country at a time; arrow keys, Home and End move between them */
  let current = hq;
  const choose = (id, { focus = false, instant = false } = {}) => {
    current = byId[id] || hq;
    tabs.forEach((t) => {
      const on = t.dataset.tab === current.id;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
      // in the row of chips, keep the chosen one in view (sideways only: the page itself never moves)
      const row = t.parentElement;
      if (on && row.scrollWidth > row.clientWidth) {
        const r = row.getBoundingClientRect(),
          c = t.getBoundingClientRect();
        if (c.left < r.left) row.scrollLeft += c.left - r.left - 16;
        else if (c.right > r.right) row.scrollLeft += c.right - r.right + 16;
      }
    });
    panels.forEach((p) => (p.hidden = p.dataset.panel !== current.id));
    pins.forEach((p) => p.el.classList.toggle('is-current', p === current));
    globe.setFlights(
      (current === hq ? pins.slice(1) : [current]).map((p) => ({ from: [hq.lat, hq.lon], to: [p.lat, p.lon], lift: 0.12 })),
    );
    turnTo(view(current), instant || still);
  };
  if (tabs.length) {
    const tablist = root.querySelector('[data-tabs]');
    tablist.hidden = false;
    // a vertical list beside the globe on wide screens, a row of chips under it on narrow ones
    const wide = matchMedia('(min-width: 1024px)');
    const orient = () => tablist.setAttribute('aria-orientation', wide.matches ? 'vertical' : 'horizontal');
    wide.addEventListener('change', orient);
    orient();
    panels.forEach((p) => {
      p.setAttribute('role', 'tabpanel');
      p.setAttribute('aria-labelledby', `tab-${p.dataset.panel}`);
      p.tabIndex = 0;
    });
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => choose(t.dataset.tab));
      t.addEventListener('keydown', (e) => {
        const n = tabs.length;
        const to = { ArrowDown: i + 1, ArrowRight: i + 1, ArrowUp: i - 1, ArrowLeft: i - 1, Home: 0, End: n - 1 }[e.key];
        if (to === undefined) return;
        e.preventDefault();
        choose(tabs[(to + n) % n].dataset.tab, { focus: true });
      });
    });
  }

  /* turning the globe: ease the longitude the shortest way round and the latitude, 900ms */
  let raf = 0;
  function turnTo({ lat, lon }, instant) {
    const s = globe.state;
    const from = { lon: s.lon0, tilt: s.tilt };
    const d = ((((lon * D - from.lon + Math.PI) % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI)) - Math.PI;
    const tilt = lat * D;
    E.tilt = lat;
    cancelAnimationFrame(raf);
    if (instant) {
      s.lon0 = from.lon + d;
      s.tilt = tilt;
      globe.redraw();
      return;
    }
    const t0 = performance.now();
    const step = (now) => {
      const k = easeArrive(Math.min(1, (now - t0) / 900));
      s.lon0 = from.lon + d * k;
      s.tilt = from.tilt + (tilt - from.tilt) * k;
      globe.redraw();
      if (k < 1) raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
  }

  /* pins follow the globe; only the chosen country carries its label, on the dot's right unless
     that runs off the stage. Hidden on the far side and below the section's line. */
  let measured = false;
  globe.on('frame', () => {
    const { width, height } = globe.size();
    if (!measured) {
      pins.forEach((p) => {
        p.el.classList.add('is-current');
        p.w = p.el.offsetWidth;
        p.h = p.el.offsetHeight;
        p.el.classList.toggle('is-current', p === current);
      });
      measured = true;
    }
    for (const p of pins) {
      const q = globe.project(p.lat, p.lon);
      const seen = q.z > 0.1 && q.y < height - 16 && q.x > 8 && q.x < width - 8 ? Math.min(1, (q.z - 0.1) * 6) : 0;
      const flip = p === current && q.x + p.w > width - 12;
      p.el.classList.toggle('is-flipped', flip);
      p.el.style.transform = `translate(${(flip ? q.x - p.w : q.x).toFixed(1)}px, ${q.y.toFixed(1)}px)`;
      p.el.style.opacity = seen.toFixed(3);
    }
  });
  new ResizeObserver(() => {
    measured = false;
    globe.redraw();
  }).observe(root);

  /* local time in each country, every 30 seconds */
  const clocks = [...root.querySelectorAll('[data-clock]')].map((el) => ({
    el,
    fmt: new Intl.DateTimeFormat('en-GB', { timeZone: el.dataset.clock, hour: 'numeric', minute: '2-digit', weekday: 'short' }),
  }));
  const tick = () => clocks.forEach((c) => (c.el.textContent = c.fmt.format(new Date())));
  tick();
  setInterval(tick, 30000);

  // the tabs and panels settle at once; the globe draws its land when the map has loaded
  choose(hq.id, { instant: true });
}
