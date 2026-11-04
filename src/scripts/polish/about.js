import './arcs.js';

/* About page (src/pages/about.astro): the hero's opening and the global presence local times. Arc
   groups draw themselves through arcs.js. Everything shows without this script; ?still and reduced
   motion show the final state. */

const still = /[?&]still/.test(location.search) || matchMedia('(prefers-reduced-motion: reduce)').matches;

/* the hero: wait for the fonts (at most 700ms) so the lines rise as they will be read, then open */
function hero() {
  const root = document.querySelector('[data-about-hero]');
  if (!root) return;
  if (still || !document.documentElement.classList.contains('js-motion')) {
    root.classList.add('is-open');
    return;
  }
  const fonts = document.fonts ? document.fonts.ready : Promise.resolve();
  Promise.race([fonts, new Promise((r) => setTimeout(r, 700))]).then(() =>
    requestAnimationFrame(() => root.classList.add('is-open')),
  );
}

/* global presence: fill in each place's local time (without the script each row shows its GMT
   offset); on phones start with every place closed, so all six fit on one screen; and keep one
   place open where the browser does not support <details name> on its own */
function places() {
  const root = document.querySelector('[data-places]');
  if (!root) return;
  const stamps = [...root.querySelectorAll('time[data-tz]')];
  const tick = () => {
    const now = new Date();
    stamps.forEach((t) => {
      try {
        t.textContent = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: t.dataset.tz }).format(now);
        t.dateTime = now.toISOString();
      } catch {
        /* an unknown time zone keeps the GMT offset alone */
      }
    });
  };
  tick();
  setInterval(tick, 30000);
  const all = [...root.querySelectorAll('details')];
  if (matchMedia('(max-width: 599px)').matches) all.forEach((d) => (d.open = false));
  all.forEach((d) =>
    d.addEventListener('toggle', () => {
      if (d.open) all.forEach((o) => o !== d && (o.open = false));
    }),
  );
}

/* Shariah governance: the chain's line draws down to its foundation once half the chain is in view,
   so the draw is seen arriving; a chain already on screen, reduced motion and ?still show it drawn */
function chain() {
  const el = document.querySelector('[data-chain]');
  if (!el || still || !('IntersectionObserver' in window)) return;
  if (el.getBoundingClientRect().top < innerHeight * 0.82) return;
  el.classList.add('is-pending');
  const io = new IntersectionObserver(
    (es) => {
      if (!es.some((e) => e.isIntersecting)) return;
      io.disconnect();
      el.classList.add('is-in');
      el.classList.remove('is-pending');
    },
    { threshold: 0.5 },
  );
  io.observe(el);
}

hero();
places();
chain();
