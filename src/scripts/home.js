import { landDots } from './sunrise.js';

/* Home page sections (Figma pages 08.01 to 08.10): the small interactions that make each one
   more than a picture. Every part checks for its own markup, so the file is safe to load anywhere.
   Without JavaScript the page still reads in full: the first panel, question and award are open,
   the numbers show their final values and the contact form falls back to a mailto: action. */

const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

// the hero globe (src/scripts/hero-globe.js) may start before or after this file
function withHero(fn) {
  if (window.masryefHero) fn(window.masryefHero);
  else document.addEventListener('masryef:hero', e => fn(e.detail), { once: true });
}

/* 01 · Credentials: the hero's globe carries on under the band, turning with it */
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

    // the night side of the planet, with a faint rim (the same paint as the Figma band)
    const body = ctx.createRadialGradient(cx, cy, 0, cx, cy, R);
    body.addColorStop(0, '#12234F');
    body.addColorStop(0.86, '#0A1636');
    body.addColorStop(1, '#0A1636');
    ctx.beginPath();
    ctx.arc(cx, cy, R, 0, Math.PI * 2);
    ctx.fillStyle = body;
    ctx.fill();
    ctx.strokeStyle = 'rgba(44, 74, 138, 0.55)';
    ctx.lineWidth = 1;
    ctx.stroke();

    if (dots) {
      const sl0 = Math.sin(g.lon0), cl0 = Math.cos(g.lon0), st = Math.sin(g.tilt), ct = Math.cos(g.tilt);
      const size = 1.4 * g.scale;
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
        (z > 0.55 ? near : far).rect(x - w / 2, y - h / 2, w, h);
      }
      ctx.fillStyle = 'rgba(79, 111, 176, 0.5)';
      ctx.fill(far);
      ctx.fillStyle = 'rgba(111, 143, 208, 0.62)';
      ctx.fill(near);
    }

    // fade into the band's navy towards the bottom
    const fade = ctx.createLinearGradient(0, 0, 0, H);
    fade.addColorStop(0, 'rgba(7, 17, 42, 0)');
    fade.addColorStop(0.55, 'rgba(7, 17, 42, 0.35)');
    fade.addColorStop(1, 'rgba(7, 17, 42, 0.85)');
    ctx.fillStyle = fade;
    ctx.fillRect(0, 0, W, H);
  };
  const queue = () => { if (visible && !queued) queued = requestAnimationFrame(draw); };

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(es => { visible = es[0].isIntersecting; queue(); }).observe(canvas);
  }
  new ResizeObserver(() => { size(); queue(); }).observe(canvas);
  hero.on('frame', queue);
  landDots(root.dataset.mask, hero.scene.earth.spacing || 1.05).then(d => { dots = d; queue(); });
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

/* 03 · Who we work with: one sky open at a time */
function skies() {
  const panels = $$('[data-sky-panel]');
  const stacked = window.matchMedia('(max-width: 1199px)');
  panels.forEach(p => {
    const head = p.querySelector('.sky__head');
    head.addEventListener('click', () => {
      if (p.classList.contains('is-open')) return;
      const before = head.getBoundingClientRect().top;
      panels.forEach(q => {
        const on = q === p;
        q.classList.toggle('is-open', on);
        q.querySelector('.sky__head').setAttribute('aria-expanded', String(on));
        q.querySelector('.sky__body').hidden = !on;
      });
      // stacked panels: keep the tapped heading where it was while the one above closes
      if (stacked.matches) window.scrollBy(0, head.getBoundingClientRect().top - before);
    });
  });
}

/* 06 · Impact: the numbers count up once, the first time they come into view */
function countUp() {
  const els = $$('[data-count]');
  if (reduce || !els.length || !('IntersectionObserver' in window)) return;
  const run = el => {
    const to = +el.dataset.count, suffix = el.dataset.suffix || '', t0 = performance.now();
    const step = now => {
      const t = Math.min(1, (now - t0) / 1400);
      el.textContent = Math.round(to * (1 - Math.pow(1 - t, 3))) + suffix;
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
    if (el.getBoundingClientRect().top > window.innerHeight) el.textContent = '0' + (el.dataset.suffix || '');
    io.observe(el);
  });
}

/* 07 · Awards: the row under the pointer lights up and shows its photo */
function awards() {
  const rows = $$('[data-roll-row]');
  rows.forEach(r => r.addEventListener('mouseenter', () => rows.forEach(x => x.classList.toggle('is-active', x === r))));
}

/* 08 · FAQ: topics filter the suggestions; a suggestion becomes the open question */
function faq(prefill) {
  const root = document.querySelector('[data-faq]');
  if (!root) return;
  const qas = $$('[data-qa]', root);
  const items = $$('[data-topics]', root);
  const topics = $$('[data-topic]', root);
  let topic = 'popular', current = 0;
  const inTopic = i => items[i].dataset.topics.split(' ').includes(topic);
  const filter = () => items.forEach((li, i) => { li.hidden = i === current || !inTopic(i); });
  const show = (i, focus) => {
    current = i;
    qas.forEach((q, j) => { q.hidden = j !== i; });
    filter();
    if (!focus) return;
    qas[i].focus({ preventScroll: true });
    const top = qas[i].getBoundingClientRect().top;
    if (top < 0 || top > window.innerHeight * 0.6) {
      window.scrollTo({ top: window.scrollY + top - 96, behavior: reduce ? 'auto' : 'smooth' });
    }
  };
  topics.forEach(b => b.addEventListener('click', () => {
    topic = b.dataset.topic;
    topics.forEach(t => t.setAttribute('aria-pressed', String(t === b)));
    if (!inTopic(current)) show(items.findIndex((_, i) => inTopic(i)));
    else filter();
  }));
  $$('[data-ask]', root).forEach(b => b.addEventListener('click', () => show(+b.dataset.ask, true)));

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
    about.hidden = !text;
    aboutText.textContent = text;
    aboutInput.value = text;
  };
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

  // the FAQ's "Ask a Shariah advisor" hands its question to this form
  return (topic, message) => {
    setAbout(topic);
    field('message').value = message;
    root.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    field('name').focus({ preventScroll: true });
  };
}

/* 10 · Footer: a greeting for the hour in Kuala Lumpur, and "Back to sunrise" */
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
    hero.renderAt(reduce ? hero.scene.stillHour || 6.15 : hero.scene.startHour ?? 5.4);
    if (!reduce) hero.play();
    const title = document.getElementById('hero-title');
    if (title) {
      title.setAttribute('tabindex', '-1');
      title.focus({ preventScroll: true });
    }
  }));
}

fitArtboards();
skies();
countUp();
awards();
faq(contact());
footer();
withHero(credentialsGlobe);
