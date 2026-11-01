import './arcs.js';
import { presence } from './presence.js';

/* About page (src/pages/about.astro): the hero's opening and the global presence globe. Arc groups
   draw themselves through arcs.js. Everything shows without this script; ?still and reduced motion
   show the final state. */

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

hero();
presence(still);
