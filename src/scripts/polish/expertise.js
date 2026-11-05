/* The Expertise page (src/pages/expertise/index.astro, docs/13): one moment per section.
   Everything here only adds motion or convenience; without it every section shows its final state. */

const still = /[?&]still/.test(location.search) || matchMedia('(prefers-reduced-motion: reduce)').matches;

/* 1 · Hero. The engraved arc spans the headline the way the logo's arc spans the name, sized by the
   layout alone (two set lines below 1200px, Hero.astro). Once the fonts are in, every route is drawn
   at once from the concept to the certificate and the light blue point lands; then the drawing's
   dashes are dropped (is-drawn), so the final state never depends on them (the CSS in Hero.astro). */
const hero = document.querySelector('[data-xhero]');
if (hero && !still) {
  const ready = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
  ready.then(() =>
    requestAnimationFrame(() =>
      requestAnimationFrame(() => {
        hero.classList.add('is-open');
        setTimeout(() => hero.classList.add('is-drawn'), 1700);
      }),
    ),
  );
}

/* 2 · Our firsts. The filter and its count line work without the script (radio buttons and :has()
   in Firsts.astro); this only announces the count to screen readers. */
const firsts = document.querySelector('[data-firsts]');
if (firsts) {
  const form = firsts.querySelector('[data-firsts-filter]');
  const live = firsts.querySelector('[data-firsts-live]');
  form.addEventListener('submit', (e) => e.preventDefault());
  form.addEventListener('change', () => {
    const value = form.querySelector('input:checked').value;
    const line = firsts.querySelector(`[data-count="${value}"]`);
    if (line) live.textContent = line.textContent;
  });
}

/* Arm a section's one moment only when it starts below the fold and motion is allowed, then play
   it once as it comes into view; a section already on screen simply shows its final state. */
function onArrive(section, play, margin = '0px 0px -20% 0px') {
  if (!section || still || !('IntersectionObserver' in window)) return;
  if (section.getBoundingClientRect().top < innerHeight * 0.9) return;
  section.classList.add('is-armed');
  const io = new IntersectionObserver(
    (es) => {
      if (!es.some((e) => e.isIntersecting)) return;
      io.disconnect();
      play(section);
    },
    { rootMargin: margin },
  );
  io.observe(section.querySelector('[data-arrive]') || section);
}

/* 3 · Services: each half's rule, under "Business savvy" and "Shariah ready", draws from left to
   right as that rule comes into view (the CSS in Services.astro). */
document
  .querySelectorAll('[data-services-half]')
  .forEach((half) => onArrive(half, (h) => requestAnimationFrame(() => h.classList.add('is-in')), '0px 0px -12% 0px'));

/* 4 · How we work: as the path comes into view, the three pins' stems draw down onto their
   stations, then those stations take a ring (the CSS in HowWeWork.astro). */
onArrive(document.querySelector('[data-how]'), (s) => requestAnimationFrame(() => s.classList.add('is-in')), '0px 0px -25% 0px');

/* 5 · Fast-Track: the three hops draw one after another, day by day, as the days come into view,
   then the certificate's light blue point lands (the CSS in FastTrack.astro). */
onArrive(document.querySelector('[data-fasttrack] .days'), (d) => requestAnimationFrame(() => d.classList.add('is-in')), '0px 0px -15% 0px');

/* 6 · Close: picking what you are building rewrites the sentence's last words, and the sunrise
   underline draws itself again under them. The choice travels with Let's talk as ?product= (a
   real form), so this only changes the words and says them to screen readers. */
const close = document.querySelector('[data-close-form]');
if (close) {
  const blank = close.querySelector('[data-close-blank]');
  const words = close.querySelector('[data-close-words]');
  const live = close.querySelector('[data-close-live]');
  close.addEventListener('change', (e) => {
    const input = e.target.closest('input[name="product"]');
    if (!input) return;
    const phrase = input.dataset.phrase;
    words.textContent = phrase ? `your ${phrase}` : 'what you’re building';
    live.textContent = `Let’s talk about ${words.textContent}.`;
    if (!still) {
      blank.classList.remove('is-redrawn');
      void blank.offsetWidth; // restart the drawing
      blank.classList.add('is-redrawn');
    }
  });
}
