/* The Expertise page (src/pages/expertise/index.astro, docs/13): one moment per section.
   Everything here only adds motion or convenience; without it every section shows its final state. */

const still = /[?&]still/.test(location.search) || matchMedia('(prefers-reduced-motion: reduce)').matches;

/* 1 · Hero. The arc spans the headline the way the logo's arc spans the name. When the headline
   wraps, the lockup is as wide as the column, so the arc is narrowed to the lines of type
   themselves; on one line, or without the script, it spans the lockup (the CSS default). Then the
   arc draws from its left foot to its right and the light blue point lands (the CSS in Hero.astro). */
const hero = document.querySelector('[data-xhero]');
if (hero) {
  const arc = hero.querySelector('.xhero__arc');
  const lockup = hero.querySelector('.xhero__lockup');
  const title = hero.querySelector('.xhero__title');
  const fit = () => {
    const range = document.createRange();
    range.selectNodeContents(title);
    const lines = [...range.getClientRects()].filter((r) => r.width > 1);
    const tops = new Set(lines.map((r) => Math.round(r.top)));
    if (tops.size < 2) {
      arc.removeAttribute('style');
      return;
    }
    const box = lockup.getBoundingClientRect();
    const left = Math.min(...lines.map((r) => r.left));
    const right = Math.max(...lines.map((r) => r.right));
    arc.style.setProperty('--from', `${Math.max(0, left - box.left)}px`);
    arc.style.setProperty('--to', `${Math.max(0, box.right - right)}px`);
  };
  const ready = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
  ready.then(() => {
    fit();
    new ResizeObserver(fit).observe(lockup);
    if (!still) requestAnimationFrame(() => requestAnimationFrame(() => hero.classList.add('is-open')));
  });
}

/* 2 · Our firsts. The filter works on its own (radio buttons and :has() in Firsts.astro); this
   only keeps the count line true and says it to screen readers. */
const firsts = document.querySelector('[data-firsts]');
if (firsts) {
  const form = firsts.querySelector('[data-firsts-filter]');
  const count = firsts.querySelector('[data-firsts-count]');
  const rows = [...firsts.querySelectorAll('.first')];
  form.addEventListener('submit', (e) => e.preventDefault());
  form.addEventListener('change', () => {
    const input = form.querySelector('input:checked');
    const field = input.value;
    if (field === 'all') {
      count.textContent = `Showing all ${rows.length}`;
      return;
    }
    const n = rows.filter((r) => r.dataset.field === field).length;
    const name = input.nextElementSibling.firstChild.textContent.trim();
    count.textContent = `${n} of ${rows.length} in ${name.toLowerCase()}, in dark type`;
  });
}
