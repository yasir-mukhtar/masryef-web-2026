/* Who we serve (src/pages/who-we-serve/index.astro, docs/14). Everything shows without this script;
   ?still and reduced motion keep every section in its final state. */

const still = /[?&]still/.test(location.search) || matchMedia('(prefers-reduced-motion: reduce)').matches;

/* the hero: one kind of client is lit at a time (its name in the sentence and its group of words
   in the panel), every 3.2s, for one full round, then the first rests lit (content never changes on
   its own for long: WCAG 2.2.2). Pointing at a name or a group lights it once the pointer has rested
   for 180ms, so crossing the panel doesn't flicker; tabbing to a name lights it at once. The round
   pauses while the visitor is on the sentence or the panel, stops when the hero is off screen, and
   never runs with reduced motion or ?still (pointing still works). */
function hero() {
  const root = document.querySelector('[data-who]');
  if (!root) return;
  const names = [...root.querySelectorAll('.who__name')];
  const groups = [...root.querySelectorAll('.finder__group')];
  const slugs = names.map((n) => n.dataset.slug);
  let lit = 0;
  let timer = 0;
  let steps = 0;
  let paused = false;
  let visible = true;
  let intent = 0;

  const light = (i) => {
    if (i === lit) return;
    names[lit].classList.remove('is-lit');
    names[i].classList.add('is-lit');
    groups.forEach((g) => g.classList.toggle('is-lit', g.dataset.slug === slugs[i]));
    lit = i;
  };

  const stop = () => clearInterval(timer);
  const run = () => {
    stop();
    if (still || paused || !visible || steps >= names.length) return;
    timer = setInterval(() => {
      steps += 1;
      light(steps % names.length);
      if (steps >= names.length) stop();
    }, 3200);
  };

  /* a name the visitor chose (not the round) lights; one they rested the pointer on is also passed
     on, so "Sound familiar?" opens on it. Tabbing through the sentence only lights, so a keyboard
     user passing through does not choose the last name for them. */
  const choose = (i, pass) => {
    steps = names.length; // the visitor has taken over: the round does not start again
    light(i);
    if (pass) document.dispatchEvent(new CustomEvent('serve:sector', { detail: slugs[i] }));
  };
  /* clicking a name (or its group) takes the visitor down to "Sound familiar?" with that sector
     chosen, without reloading the page; without the script the link does the same with a reload */
  const go = (e, i) => {
    const target = document.getElementById('familiar');
    if (!target || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; // a new tab or window stays a link
    e.preventDefault();
    choose(i, false);
    document.dispatchEvent(new CustomEvent('serve:sector', { detail: { slug: slugs[i], chosen: true } }));
    history.replaceState(null, '', `?sector=${slugs[i]}#familiar`);
    target.scrollIntoView({ behavior: still ? 'auto' : 'smooth' });
    /* focus follows the visitor down: to the chosen sector's tab, or the section without the script's tabs */
    const tab = target.querySelector('[role="tab"][aria-selected="true"]');
    (tab && !tab.closest('[hidden]') ? tab : target).focus({ preventScroll: true });
  };
  const rest = (el, i) => {
    el.addEventListener('pointerenter', () => {
      clearTimeout(intent);
      intent = setTimeout(() => choose(i, true), 180);
    });
    el.addEventListener('pointerleave', () => clearTimeout(intent));
  };
  names.forEach((n, i) => {
    rest(n, i);
    n.addEventListener('focus', () => choose(i, false));
    n.addEventListener('click', (e) => go(e, i));
  });
  groups.forEach((g) => g.querySelector('a')?.addEventListener('click', (e) => go(e, slugs.indexOf(g.dataset.slug))));
  groups.forEach((g) => rest(g, slugs.indexOf(g.dataset.slug)));

  const sentence = root.querySelector('.who__h1');
  [sentence, root.querySelector('[data-finder]')].forEach((el) => {
    el.addEventListener('pointerenter', () => {
      paused = true;
      stop();
    });
    el.addEventListener('pointerleave', () => {
      paused = false;
      run();
    });
  });
  sentence.addEventListener('focusin', () => {
    paused = true;
    stop();
  });
  sentence.addEventListener('focusout', () => {
    paused = false;
    run();
  });

  if ('IntersectionObserver' in window) {
    new IntersectionObserver((es) => {
      visible = es.some((e) => e.isIntersecting);
      run();
    }).observe(root);
  }
  run();
}

/* reveal once: when a block starts below the fold and motion is allowed, it is armed (armClass) and
   gets is-in when it is half in view; anything already on screen, reduced motion and ?still keep
   the final state, so nothing is hidden without the script */
function reveal(el, armClass, threshold = 0.35) {
  if (!el || still || !('IntersectionObserver' in window)) return;
  if (el.getBoundingClientRect().top < innerHeight * 0.85) return;
  el.classList.add(armClass);
  const io = new IntersectionObserver(
    (es) => {
      if (!es.some((e) => e.isIntersecting)) return;
      io.disconnect();
      requestAnimationFrame(() => el.classList.add('is-in'));
    },
    { threshold },
  );
  io.observe(el);
}

/* Sound familiar?: the pills are tabs. Without the script they stay hidden and every sector's
   problems show; with it, one sector at a time, chosen by click or by the arrow keys, Home and End.
   A sector the visitor chose in the hero is chosen here too until they choose one here. */
function pains() {
  const root = document.querySelector('[data-pains]');
  if (!root) return;
  const pills = root.querySelector('[data-pills]');
  const tabs = [...pills.querySelectorAll('[role="tab"]')];
  const panes = [...root.querySelectorAll('[data-pane]')];
  let own = false;
  pills.hidden = false;
  root.classList.add('pains--ready');

  /* every sector's panel takes the height of the tallest, so nothing below moves on a new choice */
  const fit = () => {
    root.style.removeProperty('--pane-h');
    let h = 0;
    panes.forEach((p) => {
      const was = p.hasAttribute('data-active');
      p.setAttribute('data-active', '');
      h = Math.max(h, p.getBoundingClientRect().height);
      if (!was) p.removeAttribute('data-active');
    });
    root.style.setProperty('--pane-h', `${Math.ceil(h)}px`);
  };
  fit();
  if (document.fonts) document.fonts.ready.then(fit);
  addEventListener('resize', () => requestAnimationFrame(fit));

  /* a tab the visitor chose is kept in the address, so a copied link opens on it */
  const remember = (slug) => history.replaceState(null, '', `?sector=${slug}#familiar`);
  const select = (slug, focus = false, animate = true) => {
    tabs.forEach((t) => {
      const on = t.dataset.slug === slug;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
    });
    panes.forEach((p) => {
      const on = p.dataset.pane === slug;
      p.toggleAttribute('data-active', on);
      p.classList.toggle('is-new', on && animate && !still);
    });
  };

  tabs.forEach((t, i) => {
    t.addEventListener('click', () => {
      own = true;
      select(t.dataset.slug);
      remember(t.dataset.slug);
    });
    t.addEventListener('keydown', (e) => {
      const next = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
      if (next === undefined) return;
      e.preventDefault();
      own = true;
      select(tabs[(next + tabs.length) % tabs.length].dataset.slug, true);
      remember(tabs[(next + tabs.length) % tabs.length].dataset.slug);
    });
  });
  document.addEventListener('serve:sector', (e) => {
    if (e.detail.chosen) own = false; // a name clicked in the hero is the visitor's choice too
    if (!own) select(e.detail.slug ?? e.detail, false, false);
    if (e.detail.chosen) own = true;
  });
  /* a link from elsewhere (the footer, the Insights library, a service page) names its sector:
     /who-we-serve/?sector=funds#familiar opens "Sound familiar?" on it */
  const asked = new URLSearchParams(location.search).get('sector');
  if (asked && tabs.some((t) => t.dataset.slug === asked)) {
    own = true;
    select(asked, false, false);
  }
}

hero();
pains();
/* six doors: the doors rise in one after another */
reveal(document.querySelector('[data-doors]'), 'js-doors', 0.2);

/* somewhere in between: when the dome arrives, the sunrise piece moves through the three middle
   gaps, left to right, then comes back to rest in the middle (where the page draws it without the
   script); the two names either side of it light in ink as it goes, and the line under the dome
   names them. Reduced motion, ?still and a dome already on screen keep it resting. */
function dome() {
  const el = document.querySelector('[data-dome]');
  if (!el || still || !('IntersectionObserver' in window)) return;
  if (el.getBoundingClientRect().top < innerHeight * 0.85) return;
  const gaps = [...el.querySelectorAll('[data-gap]')];
  const names = [...el.querySelectorAll('[data-name]')];
  const you = el.querySelector('[data-dome-you]');
  const label = you.lastChild;
  const rest = gaps.findIndex((g) => g.classList.contains('is-on'));
  const show = (i) => {
    gaps.forEach((g, j) => g.classList.toggle('is-on', j === i));
    names.forEach((n, j) => n.classList.toggle('is-lit', j === i || j === i + 1));
    you.classList.add('is-swapping');
    setTimeout(() => {
      label.textContent = gaps[i].dataset.between;
      you.classList.remove('is-swapping');
    }, 150);
  };
  const io = new IntersectionObserver(
    (es) => {
      if (!es.some((e) => e.isIntersecting)) return;
      io.disconnect();
      const steps = [rest - 1, rest, rest + 1, rest];
      let k = 0;
      show(steps[k]);
      const t = setInterval(() => {
        k += 1;
        show(steps[k]);
        if (k === steps.length - 1) clearInterval(t);
      }, 1100);
    },
    { threshold: 0.5 },
  );
  io.observe(el);
}
dome();
