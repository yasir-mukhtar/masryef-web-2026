/* Insights (src/pages/insights/index.astro, docs/15). Everything shows without this script;
   ?still and reduced motion keep every section in its final state. */

const still = /[?&]still/.test(location.search) || matchMedia('(prefers-reduced-motion: reduce)').matches;

/* a moment that waits for a scroll plays only for a reader who scrolls to it: not when the section
   starts in the first screen, and not when the address takes the reader to it or past it (#keep-up),
   since the browser jumps there after this script has measured */
const arrivesLater = (root) => {
  if (still || root.getBoundingClientRect().top < innerHeight) return false;
  const target = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
  if (target && (root.contains(target) || root.compareDocumentPosition(target) & Node.DOCUMENT_POSITION_FOLLOWING)) return false;
  return true;
};

/* the hero: the lead story's three circles start apart and meet around the year, once, as the page
   opens. The hero is the first screen, so the moment plays on load; the labels stay readable all
   the way. */
function hero() {
  const venn = document.querySelector('[data-venn]');
  if (!venn || still) return;
  venn.classList.add('is-apart');
  // two frames, so the apart positions are painted before the meeting starts
  requestAnimationFrame(() =>
    requestAnimationFrame(() => {
      setTimeout(() => venn.classList.remove('is-apart'), 250);
    }),
  );
}

/* the library: the filter itself is CSS on the radio group (src/components/insights/Library.astro),
   so it works without this script. Here: a ?for= in the address chooses the tab on arrival (sector
   pages can link to their pieces), a new choice is kept in the address and its line is read out, and
   the moment plays: the reader's own shelf rises in, each rule drawing from the left. */
function library() {
  const root = document.querySelector('[data-lib]');
  if (!root) return;
  const inputs = [...root.querySelectorAll('.tab__input')];
  const live = root.querySelector('[data-live]');
  const wanted = new URLSearchParams(location.search).get('for');
  const start = inputs.find((i) => i.value === wanted);
  if (start) {
    start.checked = true;
    // on a narrow screen the tabs scroll sideways: bring the chosen one into view, without moving the page
    const row = root.querySelector('.tabs__row');
    const tab = start.closest('.tab');
    if (row.scrollWidth > row.clientWidth) row.scrollLeft = Math.max(0, tab.offsetLeft - row.offsetLeft - 16);
  }

  root.addEventListener('change', (e) => {
    const input = e.target.closest('.tab__input');
    if (!input) return;
    const v = input.value;
    const q = new URLSearchParams(location.search);
    v === 'all' ? q.delete('for') : q.set('for', v);
    const qs = q.toString();
    history.replaceState(null, '', `${location.pathname}${qs ? `?${qs}` : ''}${location.hash}`);

    const line = root.querySelector(`.line[data-line="${v}"]`);
    if (line && live) live.textContent = line.textContent.replace(/\s+/g, ' ').trim();

    if (still) return;
    const mine = [...root.querySelectorAll('.shelf__item')].filter((li) => li.dataset.own.split(' ').includes(v));
    mine.forEach((li, i) => {
      li.classList.remove('is-rising');
      void li.offsetWidth; // restart the animation on a second choice of the same kind
      li.style.setProperty('--n', Math.min(i, 5));
      li.classList.add('is-rising');
    });
  });
}

/* hear it in person: as the calendar pages arrive, their bands fill in one after another, left to
   right. Armed only for a reader who scrolls to them; the words are never hidden. */
function meet() {
  const root = document.querySelector('[data-meet]');
  if (!root || !arrivesLater(root)) return;
  root.classList.add('is-armed');
  const io = new IntersectionObserver(
    (entries) => {
      if (!entries.some((e) => e.isIntersecting)) return;
      io.disconnect();
      requestAnimationFrame(() => requestAnimationFrame(() => root.classList.remove('is-armed')));
    },
    { threshold: 0.3 },
  );
  io.observe(root.querySelector('.meet__grid'));
}

/* the close: the reader's choice lives in the sample email's header ("Insights for [fintechs]"); the
   sample shows that kind's newest articles, its own first, and says so when it has none of its own.
   It follows the library's choice until the reader picks one here. Until a mailing service is
   connected, a valid sign-up opens the visitor's email app addressed to info@masryef.com, as the
   contact form does, and the line under the field says what happened. As the field arrives, the
   letter rises into place; only for a reader who scrolls to it. */
const ICON = {
  no: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5v.01"/></svg>',
  ok: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12.3l2.7 2.7L16 9.6"/></svg>',
};
function keep() {
  const root = document.querySelector('[data-keep]');
  if (!root) return;
  const feed = JSON.parse(root.dataset.feed || '{}');
  const notes = JSON.parse(root.dataset.notes || '{}');
  const form = root.querySelector('[data-sign]');
  const select = root.querySelector('[data-sign-for]');
  const list = root.querySelector('[data-letter-list]');
  const note = root.querySelector('[data-letter-note]');
  const email = form.querySelector('input[type="email"]');
  const status = root.querySelector('[data-sign-status]');
  const scope = [...list.attributes].find((a) => a.name.startsWith('data-astro-cid'));
  let touched = false;

  const draw = (k) => {
    const items = feed[k] || feed.all;
    list.replaceChildren(
      ...items.map((p) => {
        const li = document.createElement('li');
        li.className = 'letter__item';
        [['letter__line', p.line], ['letter__title', p.title], ['letter__meta', p.meta]].forEach(([c, t]) => {
          const span = document.createElement('span');
          span.className = c;
          span.textContent = t;
          li.append(span);
        });
        return li;
      }),
    );
    // the scoped styles apply to elements made here too: copy the scope marker
    if (scope) list.querySelectorAll('*').forEach((el) => el.setAttribute(scope.name, ''));
    note.textContent = notes[k] || '';
    note.hidden = !notes[k];
  };
  const follow = (k) => {
    if (touched || !feed[k]) return;
    select.value = k;
    draw(k);
  };

  const chosen = document.querySelector('[data-lib] .tab__input:checked');
  if (chosen) follow(chosen.value);
  document.querySelector('[data-lib]')?.addEventListener('change', (e) => {
    if (e.target.matches('.tab__input')) follow(e.target.value);
  });
  select.addEventListener('change', () => {
    touched = true;
    draw(select.value);
  });

  const say = (kind, text) => {
    status.innerHTML = `${ICON[kind]}<span></span>`;
    status.querySelector('span').textContent = text;
  };
  email.addEventListener('input', () => {
    email.removeAttribute('aria-invalid');
    status.replaceChildren();
  });
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const value = email.value.trim();
    if (!value || !email.validity.valid) {
      email.setAttribute('aria-invalid', 'true');
      say('no', value ? 'That address looks incomplete; check it and try again.' : 'Please add your work email.');
      email.focus();
      return;
    }
    const what = select.options[select.selectedIndex].text;
    const subject = `Masryef Insights for ${what}`;
    const body = `Please send me new Insights for ${what}, at ${value}.`;
    window.location.href = `mailto:info@masryef.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    say('ok', 'Thanks. Your email app should open with your request to info@masryef.com; send it from there.');
  });

  if (!arrivesLater(root)) return;
  root.classList.add('is-armed');
  const io = new IntersectionObserver(
    (entries) => {
      if (!entries.some((en) => en.isIntersecting)) return;
      io.disconnect();
      requestAnimationFrame(() => requestAnimationFrame(() => root.classList.remove('is-armed')));
    },
    { threshold: 0.2 },
  );
  io.observe(root.querySelector('.keep__field'));
}

hero();
library();
meet();
keep();
