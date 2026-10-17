/* Skin B motion: the page-wide grammar every section shares.

   - [data-motion] marks a scene (usually a section). When it starts below the fold it is armed
     (.is-pending) and plays once (.is-in) as it comes into view: its ornaments pop in with a
     spring, its arcs draw themselves and its [data-rise] headings rise from behind a horizon
     (home.css). A scene that is already on screen, every scene without JavaScript and every scene
     with reduced motion simply shows its final state.
   - [data-depth] layers drift with the scroll, a little slower or faster than the page.

   Section-specific moments live in src/scripts/home.js. */

const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function scenes() {
  const all = [...document.querySelectorAll('[data-motion]')];
  if (reduce || !('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver(
    (es) =>
      es.forEach((e) => {
        if (!e.isIntersecting) return;
        io.unobserve(e.target);
        e.target.classList.add('is-in');
        e.target.classList.remove('is-pending');
      }),
    { rootMargin: '0px 0px -18% 0px' },
  );
  all.forEach((el) => {
    if (el.getBoundingClientRect().top < window.innerHeight * 0.82) return;
    el.classList.add('is-pending');
    io.observe(el);
  });
}

function parallax() {
  if (reduce) return;
  const layers = [...document.querySelectorAll('[data-depth]')].map((el) => ({
    el,
    depth: parseFloat(el.dataset.depth) || 0,
    // measured on the layer's scene, never on the layer itself, so its own drift is not fed back
    host: el.closest('[data-motion], section, footer') || el.parentElement,
  }));
  if (!layers.length) return;
  let queued = 0;
  const update = () => {
    queued = 0;
    const vh = window.innerHeight;
    for (const l of layers) {
      const r = l.host.getBoundingClientRect();
      if (r.bottom < -vh * 0.5 || r.top > vh * 1.5) continue;
      const offset = r.top + r.height / 2 - vh / 2;
      l.el.style.setProperty('--py', `${(-offset * l.depth).toFixed(1)}px`);
    }
  };
  const queue = () => {
    if (!queued) queued = requestAnimationFrame(update);
  };
  window.addEventListener('scroll', queue, { passive: true });
  window.addEventListener('resize', queue);
  update();
}

scenes();
parallax();
