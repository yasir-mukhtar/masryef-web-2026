import { landDots } from './globe.js';

/* Home page sections, skin B: the small interactions that make each one more than a picture. Every part checks for its own markup, so the file is safe to load anywhere.
   Without JavaScript the page still reads in full: the first panel, question and award are open,
   the numbers show their final values and the contact form falls back to a mailto: action. */

const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

// the hero globe (src/scripts/hero-globe.js) may start before or after this file
function withHero(fn) {
  if (window.masryefHero) fn(window.masryefHero);
  else document.addEventListener('masryef:hero', e => fn(e.detail), { once: true });
}

/* A moment that plays once, the first time something comes into view. It is only armed (.is-pending,
   which may hold parts back) when the element starts below the fold, so nothing is ever hidden
   from visitors without JS, with reduced motion, or who land on the page mid-way. */
function armOnce(el, play, { target = el, ...io } = {}) {
  if (reduce || !el || !('IntersectionObserver' in window)) return;
  if (el.getBoundingClientRect().top < window.innerHeight) return;
  el.classList.add('is-pending');
  const obs = new IntersectionObserver(es => {
    if (!es.some(e => e.isIntersecting)) return;
    obs.disconnect();
    play();
  }, io);
  obs.observe(target);
}

/* 01 · Credentials: the hero's globe carries on under the band, turning with it, and fades into
   the white page */
function credentialsGlobe(hero) {
  const canvas = document.querySelector('[data-cred-globe]');
  const root = document.querySelector('[data-hero-globe]');
  const sky = root && root.querySelector('[data-sky]');
  if (!canvas || !sky) return;
  const ctx = canvas.getContext('2d');
  let dots = null, W = 0, H = 0, dpr = 1, visible = true, queued = 0;

  const size = () => {
    const r = canvas.getBoundingClientRect();
    W = r.width; H = r.height;
    dpr = Math.min(2, window.devicePixelRatio || 1);
    canvas.width = Math.max(1, Math.round(W * dpr));
    canvas.height = Math.max(1, Math.round(H * dpr));
  };
  const draw = () => {
    queued = 0;
    if (!W || !H) return;
    const g = hero.geometry();
    const a = canvas.getBoundingClientRect(), b = sky.getBoundingClientRect();
    const cx = g.cx + b.left - a.left, cy = g.cy + b.top - a.top, R = g.r;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    if (cy + R < 0) return;

    // the lower half of the light planet: peach body, a hairline rim
    const body = ctx.createRadialGradient(cx, cy - R, 0, cx, cy - R, R * 1.9);
    body.addColorStop(0, '#FFF3E8');
    body.addColorStop(0.6, '#FFE6D2');
    body.addColorStop(1, '#FFDCC0');
    ctx.beginPath();
    ctx.arc(cx, cy, R, 0, Math.PI * 2);
    ctx.fillStyle = body;
    ctx.fill();
    ctx.strokeStyle = 'rgba(232, 80, 28, 0.22)';
    ctx.lineWidth = 1.2;
    ctx.stroke();

    if (dots) {
      const sl0 = Math.sin(g.lon0), cl0 = Math.cos(g.lon0), st = Math.sin(g.tilt), ct = Math.cos(g.tilt);
      const size = 1.5 * g.scale;
      const near = new Path2D(), far = new Path2D();
      for (let i = 0; i < dots.n; i++) {
        const sinD = dots.so[i] * cl0 - dots.co[i] * sl0;
        const cosD = dots.co[i] * cl0 + dots.so[i] * sl0;
        const z1 = dots.cl[i] * cosD;
        const z = dots.sl[i] * st + z1 * ct;
        if (z <= 0.02) continue;
        const y = cy - R * (dots.sl[i] * ct - z1 * st);
        if (y < -4 || y > H + 4) continue;
        const x = cx + R * dots.cl[i] * sinD;
        if (x < -4 || x > W + 4) continue;
        const w = size * 2 * (0.55 + 0.45 * z), h = Math.max(0.7, size * 2 * Math.max(0.35, z));
        const path = z > 0.55 ? near : far;
        path.moveTo(x + w / 2, y);
        path.ellipse(x, y, w / 2, h / 2, 0, 0, Math.PI * 2);
      }
      ctx.fillStyle = 'rgba(238, 106, 26, 0.38)';
      ctx.fill(far);
      ctx.fillStyle = 'rgba(238, 106, 26, 0.6)';
      ctx.fill(near);
    }

    // fade into the white page towards the bottom
    const fade = ctx.createLinearGradient(0, 0, 0, H);
    fade.addColorStop(0, 'rgba(255, 255, 255, 0)');
    fade.addColorStop(0.5, 'rgba(255, 255, 255, 0.55)');
    fade.addColorStop(1, 'rgba(255, 255, 255, 0.95)');
    ctx.fillStyle = fade;
    ctx.fillRect(0, 0, W, H);
  };
  const queue = () => { if (visible && !queued) queued = requestAnimationFrame(draw); };

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(es => { visible = es[0].isIntersecting; queue(); }).observe(canvas);
  }
  new ResizeObserver(() => { size(); queue(); }).observe(canvas);
  hero.on('frame', queue);
  landDots(root.dataset.mask, hero.scene.earth.spacing || 1.1).then(d => { dots = d; queue(); });
  size();
  queue();
}

/* 02 · Services: the small artboards keep their designed size and scale down in narrow tiles */
function fitArtboards() {
  const fit = stage => {
    const board = stage.querySelector('[data-fit]');
    if (!board) return;
    const w = +board.dataset.fit, h = board.offsetHeight, sw = stage.clientWidth;
    const k = Math.min(1, sw / w);
    board.style.setProperty('--fit', k.toFixed(4));
    board.style.setProperty('--fit-x', `${Math.max(0, (sw - w * k) / 2).toFixed(1)}px`);
    stage.style.height = k < 1 ? 'auto' : '';
    stage.style.minHeight = k < 1 ? `${Math.ceil(h * k)}px` : '';
  };
  const ro = new ResizeObserver(es => es.forEach(e => fit(e.target)));
  $$('[data-fit-stage]').forEach(s => { fit(s); ro.observe(s); });
}

/* Keep an element where it is on screen while the layout above it animates: every frame, scroll by
   however far it has moved. Stops early if the visitor scrolls, so it never fights them, and a new
   hold replaces the one before. */
let releaseHold = () => {};
function holdInPlace(el, ms) {
  releaseHold();
  const html = document.documentElement;
  const top = el.getBoundingClientRect().top, t0 = performance.now();
  let stopped = false;
  const stop = () => { stopped = true; };
  releaseHold = stop;
  const inputs = ['wheel', 'touchstart', 'keydown'];
  inputs.forEach(t => window.addEventListener(t, stop, { passive: true }));
  html.style.scrollBehavior = 'auto'; // the page's smooth scrolling would turn each step into a glide
  const frame = now => {
    const d = el.getBoundingClientRect().top - top;
    if (!stopped && Math.abs(d) >= 0.5) window.scrollBy(0, d);
    if (!stopped && now - t0 < ms) return requestAnimationFrame(frame);
    html.style.scrollBehavior = '';
    inputs.forEach(t => window.removeEventListener(t, stop));
  };
  requestAnimationFrame(frame);
}

/* 02 · Services: the first time the certificate comes into view it is signed, stamped and marked
   ready (Services.astro) */
function endorse() {
  const cert = document.querySelector('[data-endorse]');
  armOnce(cert, () => cert.classList.add('is-endorsed'), { threshold: 0.5 });
}

/* 03 · Who we work with: one sky open at a time. Wide screens always keep one open and the columns
   glide to their new widths; stacked, a sky folds open under its heading, the open one can be
   closed, and the tapped heading stays still while a sky above it folds away. */
function skies() {
  const list = document.querySelector('[data-skies]');
  if (!list) return;
  const panels = $$('[data-sky-panel]', list);
  const stacked = window.matchMedia('(max-width: 1199px)');
  let last = panels.find(p => p.classList.contains('is-open')) || panels[0];

  const set = open => {
    panels.forEach(q => {
      const on = q === open;
      q.classList.toggle('is-open', on);
      if (!on) q.classList.remove('is-entering');
      q.querySelector('.sky__head').setAttribute('aria-expanded', String(on));
    });
    if (open) {
      open.classList.add('is-entering');
      last = open;
    }
    list.style.setProperty('--cols', panels.map(q => (q === last ? 'var(--open)' : 'var(--closed)')).join(' '));
  };

  // every body stays rendered from now on, so it can fade and fold; the CSS hides the closed ones
  panels.forEach(p => { p.querySelector('.sky__body').hidden = false; });
  list.classList.add('is-live');

  panels.forEach(p => {
    const head = p.querySelector('.sky__head');
    head.addEventListener('click', () => {
      const open = p.classList.contains('is-open');
      if (open && !stacked.matches) return;
      if (stacked.matches) holdInPlace(head, 650);
      set(open ? null : p);
    });
  });
  // back on a wide screen with every sky closed: reopen the last one
  stacked.addEventListener('change', e => {
    if (!e.matches && !panels.some(p => p.classList.contains('is-open'))) set(last);
  });
}

/* 04 · How we work, the sun's path. Wide screens: drawn once as the arc comes into view; the line
   climbs from 01 at the sun's pace, each dot and step lights as the line reaches it (its data-k is
   its share of the arc), then the sun takes its glow and the after-launch loop follows. Stacked:
   the line down the steps fills to the point the visitor is reading, and each dot lights as the
   line reaches it. */
function sunPath() {
  const sec = document.querySelector('[data-sun-path]');
  if (!sec || reduce) return;
  const wide = window.matchMedia('(min-width: 1200px)');
  const arc = sec.querySelector('.ps-arc');
  const marks = $$('[data-k]', sec).map(el => ({ el, k: +el.dataset.k }));

  if (arc && wide.matches) {
    armOnce(sec, () => {
      const t0 = performance.now();
      const frame = now => {
        const t = Math.min(1, (now - t0) / 1800);
        const p = 0.5 - Math.cos(Math.PI * t) / 2;
        arc.style.strokeDashoffset = (1 - p).toFixed(4);
        marks.forEach(m => m.el.classList.toggle('is-lit', p >= m.k - 0.005));
        if (t < 1) requestAnimationFrame(frame);
        else sec.classList.add('is-endorsed');
      };
      requestAnimationFrame(frame);
    }, { target: arc, threshold: 0.7 });
  }

  const list = sec.querySelector('.steps');
  const items = $$('.step', list);
  let queued = 0;
  const update = () => {
    queued = 0;
    if (wide.matches) return;
    const r = list.getBoundingClientRect();
    const reading = window.innerHeight * 0.62 - r.top;
    list.style.setProperty('--fill', Math.min(1, Math.max(0, reading / r.height)).toFixed(4));
    items.forEach(li => li.classList.toggle('is-reached', li.offsetTop + 12 <= reading));
  };
  const queue = () => { if (!queued) queued = requestAnimationFrame(update); };
  sec.classList.add('is-tracking');
  update();
  new IntersectionObserver(es => {
    if (es[0].isIntersecting) {
      window.addEventListener('scroll', queue, { passive: true });
      queue();
    } else window.removeEventListener('scroll', queue);
  }).observe(list);
  window.addEventListener('resize', queue);
}

/* 06 · Impact: the numbers count up once, the first time they come into view, and each number's
   picture fills in with it (--p, 0 to 1; the masks are in Impact.astro) */
function countUp() {
  const els = $$('[data-count]');
  if (reduce || !els.length || !('IntersectionObserver' in window)) return;
  const pictureOf = el => el.closest('.tile')?.querySelector('[data-reveal]');
  const run = el => {
    const to = +el.dataset.count, suffix = el.dataset.suffix || '', t0 = performance.now();
    const pic = pictureOf(el);
    const step = now => {
      const t = Math.min(1, (now - t0) / 1400);
      const e = 1 - Math.pow(1 - t, 3);
      el.textContent = Math.round(to * e) + suffix;
      if (pic) pic.style.setProperty('--p', e.toFixed(3));
      if (t < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    io.unobserve(e.target);
    run(e.target);
  }), { threshold: 0.6 });
  els.forEach(el => {
    if (el.getBoundingClientRect().top > window.innerHeight) {
      el.textContent = '0' + (el.dataset.suffix || '');
      pictureOf(el)?.style.setProperty('--p', '0');
    }
    io.observe(el);
  });
}

/* 07 · Awards: the row under the pointer lights up and shows its photo. The photo travels with the
   pointer: moving down the list, the old one sinks away and the new one arrives from above
   (--dir, used in Awards.astro), so it reads as one photo following along. */
function awards() {
  const roll = document.querySelector('[data-roll]');
  const rows = $$('[data-roll-row]');
  let at = rows.findIndex(r => r.classList.contains('is-active'));
  rows.forEach((r, i) => r.addEventListener('mouseenter', () => {
    if (i === at) return;
    roll.style.setProperty('--dir', i > at ? '1' : '-1');
    rows.forEach(x => x.classList.toggle('is-active', x === r));
    at = i;
  }));
}

/* 08 · FAQ: topics filter the suggestions; a suggestion becomes the open question. Where the
   browser has view transitions, the picked chip travels up into the thread as the asked question
   and the remaining chips slide to their new places (the styles are in home.css); elsewhere, and
   when the thread has to scroll into view first, the question simply appears. */
function faq(prefill) {
  const root = document.querySelector('[data-faq]');
  if (!root) return;
  const qas = $$('[data-qa]', root);
  const items = $$('[data-topics]', root);
  const topics = $$('[data-topic]', root);
  let topic = 'popular', current = 0;
  const inTopic = i => items[i].dataset.topics.split(' ').includes(topic);
  const filter = () => items.forEach((li, i) => { li.hidden = i === current || !inTopic(i); });
  const swap = i => {
    current = i;
    qas.forEach((q, j) => { q.hidden = j !== i; });
    filter();
  };
  // names are given only for the length of a transition, and one list is kept across them, so a
  // transition cut short by the next click never leaves a name behind
  let named = [], latest = null;
  const name = (el, n) => { el.style.viewTransitionName = n; named.push(el); };
  const unname = () => { named.forEach(el => { el.style.viewTransitionName = ''; }); named = []; };
  const nameChips = () => items.forEach((li, i) => { if (!li.hidden) name(li, `faq-chip-${i}`); });
  const morph = (update, chip) => {
    if (reduce || !document.startViewTransition) return update();
    unname();
    nameChips();
    if (chip) name(chip, 'faq-question');
    const vt = document.startViewTransition(() => {
      unname();
      update();
      nameChips();
      if (chip) name(qas[current].querySelector('.bubble-q'), 'faq-question');
    });
    latest = vt;
    vt.finished.finally(() => { if (latest === vt) unname(); });
  };
  const ask = (i, chip) => {
    // the new question takes the place of the one on screen
    const top = qas[current].getBoundingClientRect().top;
    const inView = top >= 0 && top <= window.innerHeight * 0.6;
    const update = () => {
      swap(i);
      qas[i].focus({ preventScroll: true });
    };
    if (inView) return morph(update, chip);
    update();
    window.scrollTo({ top: window.scrollY + top - 96, behavior: reduce ? 'auto' : 'smooth' });
  };
  topics.forEach(b => b.addEventListener('click', () => morph(() => {
    topic = b.dataset.topic;
    topics.forEach(t => t.setAttribute('aria-pressed', String(t === b)));
    if (!inTopic(current)) swap(items.findIndex((_, i) => inTopic(i)));
    else filter();
  })));
  $$('[data-ask]', root).forEach(b => b.addEventListener('click', () => ask(+b.dataset.ask, b)));

  const form = root.querySelector('[data-ask-form]');
  form && form.addEventListener('submit', e => {
    e.preventDefault();
    const q = form.elements.namedItem('question').value.trim();
    if (!q) return;
    prefill('A question for an advisor', q);
    form.reset();
  });
}

/* 09 · Contact: topic chips, office clocks and the form */
function contact() {
  const root = document.querySelector('[data-contact]');
  if (!root) return () => {};
  const chips = $$('[data-intent]', root);
  const about = root.querySelector('[data-about]');
  const aboutText = root.querySelector('[data-about-text]');
  const aboutInput = root.querySelector('[data-about-input]');
  const form = root.querySelector('[data-contact-form]');
  const field = name => form.elements.namedItem(name);
  const setAbout = text => {
    chips.forEach(c => c.setAttribute('aria-pressed', String(c.dataset.intent === text)));
    about.classList.toggle('is-off', !text);
    if (text) aboutText.textContent = text; // a clearing line keeps its words while it folds away
    aboutInput.value = text;
  };
  // the About line stays in the page from now on and folds open and shut (Contact.astro)
  about.classList.add('is-off');
  about.hidden = false;
  chips.forEach(c => c.addEventListener('click', () => setAbout(c.getAttribute('aria-pressed') === 'true' ? '' : c.dataset.intent)));
  root.querySelector('[data-about-clear]').addEventListener('click', () => {
    setAbout('');
    field('message').focus();
  });

  // the time in each office, with a sunrise, sun, sunset or moon for the hour
  const offices = $$('[data-clock]', root).map(el => ({
    el,
    time: el.querySelector('[data-clock-time]'),
    clock: new Intl.DateTimeFormat('en-US', { timeZone: el.dataset.clock, hour: 'numeric', minute: '2-digit', hour12: true }),
    hour: new Intl.DateTimeFormat('en-GB', { timeZone: el.dataset.clock, hour: 'numeric', hourCycle: 'h23' }),
  }));
  const tick = () => {
    const now = new Date();
    for (const o of offices) {
      const p = Object.fromEntries(o.clock.formatToParts(now).map(x => [x.type, x.value]));
      const small = document.createElement('small');
      small.textContent = (p.dayPeriod || '').toLowerCase();
      o.time.replaceChildren(`${p.hour}:${p.minute}`, small);
      const h = +o.hour.format(now);
      o.el.dataset.ph = h >= 5 && h < 7 ? 'rise' : h >= 7 && h < 17 ? 'sun' : h >= 17 && h < 19 ? 'set' : 'moon';
    }
  };
  tick();
  setInterval(tick, 15000);

  // until a form service is connected, a valid form opens the visitor's email app
  const error = root.querySelector('[data-form-error]');
  const done = root.querySelector('[data-form-done]');
  ['name', 'email', 'message'].forEach(n => field(n).addEventListener('input', () => field(n).removeAttribute('aria-invalid')));
  form.addEventListener('submit', e => {
    e.preventDefault();
    const val = n => field(n).value.trim();
    const bad = ['name', 'email', 'message'].filter(n => !val(n) || !field(n).validity.valid);
    ['name', 'email', 'message'].forEach(n => {
      if (bad.includes(n)) field(n).setAttribute('aria-invalid', 'true');
      else field(n).removeAttribute('aria-invalid');
    });
    if (bad.length) {
      error.textContent = 'Please add your name, a valid email address and a message.';
      done.textContent = '';
      field(bad[0]).focus();
      return;
    }
    error.textContent = '';
    const topic = aboutInput.value;
    const lines = [`Name: ${val('name')}`, `Email: ${val('email')}`];
    if (val('company')) lines.push(`Company: ${val('company')}`);
    if (topic) lines.push(`About: ${topic}`);
    lines.push('', val('message'));
    const subject = topic ? `Website enquiry: ${topic}` : 'Website enquiry';
    window.location.href = `mailto:info@masryef.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join('\n'))}`;
    done.textContent = `Thanks, ${val('name').split(' ')[0]}. Your email app should open with your message to info@masryef.com; press send there and an advisor will reply.`;
  });

  // the FAQ's "Ask a Shariah advisor" hands its question to this form; the message box glows once
  // the page has scrolled down to it
  const message = field('message');
  message.addEventListener('animationend', () => message.classList.remove('is-handed'));
  return (topic, text) => {
    setAbout(topic);
    message.value = text;
    message.classList.remove('is-handed');
    void message.offsetWidth; // restart the glow for a second question
    message.classList.add('is-handed');
    root.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    field('name').focus({ preventScroll: true });
  };
}

/* 10 · Footer: a greeting for the hour in Kuala Lumpur, and "Back to sunrise", which scrolls to the
   top and lets the hero's sun rise again */
function footer() {
  const greet = document.querySelector('[data-greeting]');
  if (greet) {
    const h = +new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Kuala_Lumpur', hour: 'numeric', hourCycle: 'h23' }).format(new Date());
    greet.textContent = h >= 5 && h < 12 ? 'Good morning' : h >= 12 && h < 18 ? 'Good afternoon' : h >= 18 && h < 22 ? 'Good evening' : 'Good night';
  }
  $$('[data-sunrise]').forEach(a => a.addEventListener('click', e => {
    const hero = window.masryefHero;
    if (!hero) return; // the link still goes to the top of the page
    e.preventDefault();
    window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
    if (hero.rise) setTimeout(hero.rise, reduce ? 0 : 450);
    const title = document.getElementById('hero-title');
    if (title) {
      title.setAttribute('tabindex', '-1');
      title.focus({ preventScroll: true });
    }
  }));
}

fitArtboards();
endorse();
skies();
sunPath();
countUp();
awards();
faq(contact());
footer();
withHero(credentialsGlobe);
