import { arcGroup } from './lens.js';

/* Arc groups that draw themselves (src/components/polish/Arcs.astro with draw). The group is drawn
   in its final state at build time; when it starts below the fold and motion is allowed, it is
   emptied and then drawn once as it comes into view: each arc grows from its middle on the draw
   curve, 1200ms, the next one 160ms later. Reduced motion, ?still, and groups already on screen
   keep their final state. */

const DRAW = 1200,
  STAGGER = 160;
const still = /[?&]still/.test(location.search) || matchMedia('(prefers-reduced-motion: reduce)').matches;

function setup(svg) {
  const spec = JSON.parse(svg.dataset.arcs);
  const paths = spec.arcs.map((_, i) => svg.querySelector(`[data-arc="${i}"]`));
  const paint = (progress) =>
    arcGroup(spec.circle, spec.arcs, spec.light, progress).forEach((p, i) => paths[i]?.setAttribute('d', p.d));

  if (still || !('IntersectionObserver' in window)) return;
  if (svg.getBoundingClientRect().top < innerHeight * 0.9) return;
  paint(spec.arcs.map(() => 0));

  const io = new IntersectionObserver(
    (es) => {
      if (!es.some((e) => e.isIntersecting)) return;
      io.disconnect();
      const t0 = performance.now();
      const step = (now) => {
        const progress = spec.arcs.map((_, i) => Math.min(1, Math.max(0, (now - t0 - i * STAGGER) / DRAW)));
        paint(progress);
        if (progress.some((p) => p < 1)) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    },
    { rootMargin: '0px 0px -15% 0px' },
  );
  io.observe(svg);
}

document.querySelectorAll('svg[data-arcs]').forEach(setup);
