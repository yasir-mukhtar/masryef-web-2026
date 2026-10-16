// Render the sunrise hero prototypes with Playwright.
//
//   node render_hero.js shots   <hero_dir> <out_dir> [dpr]        screenshots of every alternative at key hours
//   node render_hero.js contrast <hero_dir> <out_json>            worst-case text contrast over 24 h
//   node render_hero.js figma   <hero_dir> <out_dir>              import-ready HTML (canvas -> image, no scripts)
//   (videos: see record_hero.js)
//
// Uses the globally installed playwright and the pre-installed Chromium.
const path = require('path');
const fs = require('fs');
const { chromium } = require(process.env.PLAYWRIGHT_PATH || '/opt/node22/lib/node_modules/playwright');

const ALTS = {
  a: { file: 'alt-a-horizon.html', w: 1440, h: 860, lon: 112 },
  b: { file: 'alt-b-globe.html', w: 1440, h: 860, lon: 100 },
  e: { file: 'alt-b2-globe.html', w: 1440, h: 860, lon: 100 },   // B2 · Globe, iteration 2
  c: { file: 'alt-c-window.html', w: 1440, h: 940, lon: 110 },
  d: { file: 'alt-d-live.html', w: 1440, h: 860, lon: null },
};
const PHASES = [
  ['predawn', 5.35], ['sunrise', 6.15], ['morning', 7.6], ['midday', 12], ['golden', 16.5],
  ['sunset', 17.75], ['dusk', 18.55], ['night', 22],
];

const [, , mode, heroDir, out, ...rest] = process.argv;

async function open(browser, alt, query, dpr = 1) {
  const a = ALTS[alt];
  const ctx = await browser.newContext({ viewport: { width: a.w, height: a.h }, deviceScaleFactor: dpr, reducedMotion: 'no-preference' });
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error') console.error(`[${alt}] console:`, m.text()); });
  page.on('pageerror', e => console.error(`[${alt}] pageerror:`, e.message));
  await page.goto('file://' + path.resolve(heroDir, a.file) + (query || ''));
  await page.evaluate(() => window.__hero.ready);
  await page.evaluate(() => document.fonts.ready);
  if (dpr > 1 || process.env.HQ) await page.evaluate(() => window.__hero.setQuality('hq'));
  return { ctx, page };
}

async function setHour(page, alt, h) {
  if (alt === 'd') {
    await page.evaluate(h => window.__showLive(h), h);
  } else {
    await page.evaluate(([h, lon]) => window.__hero.renderAt(h, lon), [h, ALTS[alt].lon]);
  }
  await page.waitForTimeout(60);
}

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM || undefined });
  fs.mkdirSync(out.endsWith('.json') ? path.dirname(out) : out, { recursive: true });
  const which = (rest.find(r => /^[abcde]+$/.test(r)) || 'abcde').split('');

  if (mode === 'shots') {
    const dpr = +(rest.find(r => /^\d(\.\d+)?$/.test(r)) || 1);
    for (const alt of which) {
      const { ctx, page } = await open(browser, alt, '?h=6.15', dpr);
      for (const [name, h] of PHASES) {
        await setHour(page, alt, h);
        await page.screenshot({ path: path.join(out, `${alt}-${name}.png`) });
      }
      await ctx.close();
      console.log('shots', alt);
    }
  }

  if (mode === 'contrast') {
    // For each text element over the sky, find the brightest background behind it (98th percentile,
    // so a single star pixel does not count) across 96 moments of the day, and report the contrast.
    const report = {};
    for (const alt of which) {
      const { ctx, page } = await open(browser, alt, '?h=6', 1);
      const rows = {};
      for (let i = 0; i < 96; i++) {
        const h = i / 4;
        await setHour(page, alt, h);
        const r = await page.evaluate(async () => {
          const lum = (r, g, b) => { const f = c => { c /= 255; return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
          const parse = s => { const m = s.match(/[\d.]+/g).map(Number); return m; };
          const live = document.querySelector('canvas.sky');
          const cr = live.getBoundingClientRect();
          const flat = new Image(); flat.src = window.__hero.snapshot('image/png');
          const canvas = document.createElement('canvas'); canvas.width = live.width; canvas.height = live.height;
          const c2 = canvas.getContext('2d');
          await flat.decode(); c2.drawImage(flat, 0, 0);
          const sx = canvas.width / cr.width;
          const targets = [...document.querySelectorAll('.nav__links a, .nav__lang, .label, .display, .lede, .proof, .btn--ghost, .hint, .live > span, .live__time, .track__ticks span, .window__proof, .pin em, .chip__name')]
            .filter(el => el.closest('.hero') && getComputedStyle(el).opacity !== '0' && el.offsetParent !== null);
          const out = {};
          for (const el of targets) {
            const rg = document.createRange(); rg.selectNodeContents(el);
            const rs = [...rg.getClientRects()];
            const b = el.matches('.btn') || !rs.length ? el.getBoundingClientRect()
              : rs.reduce((u, r) => ({ left: Math.min(u.left, r.left), top: Math.min(u.top, r.top), right: Math.max(u.right, r.right), bottom: Math.max(u.bottom, r.bottom) }), { left: 1e9, top: 1e9, right: -1e9, bottom: -1e9 });
            const x0 = Math.max(0, Math.floor((b.left - cr.left) * sx)), y0 = Math.max(0, Math.floor((b.top - cr.top) * sx));
            const x1 = Math.min(canvas.width, Math.ceil((b.right - cr.left) * sx)), y1 = Math.min(canvas.height, Math.ceil((b.bottom - cr.top) * sx));
            if (x1 <= x0 || y1 <= y0) continue;
            const d = c2.getImageData(x0, y0, x1 - x0, y1 - y0).data;
            // backgrounds the text sits on inside the hero (a pill, a label backdrop) are composited
            // over the sky, outermost first, the way the browser paints them
            const layers = [];
            for (let n = el; n && !n.classList.contains('hero'); n = n.parentElement) {
              const m = (getComputedStyle(n).backgroundColor.match(/[\d.]+/g) || []).map(Number);
              if (m.length >= 3 && (m.length === 3 || m[3] > 0)) layers.unshift([m[0], m[1], m[2], m.length > 3 ? m[3] : 1]);
            }
            const ls = [];
            for (let i = 0; i < d.length; i += 16) {
              let r = d[i], g = d[i + 1], bl = d[i + 2];
              for (const [lr, lg, lb, la] of layers) { r = lr * la + r * (1 - la); g = lg * la + g * (1 - la); bl = lb * la + bl * (1 - la); }
              ls.push(lum(r, g, bl));
            }
            ls.sort((a, b) => a - b);
            const bg = ls[Math.floor(ls.length * 0.98)];
            const col = parse(getComputedStyle(el).color);
            const fg = lum(col[0], col[1], col[2]);
            const key = (el.className || el.tagName).toString().split(' ')[0] + (el.textContent.trim().slice(0, 14) ? ':' + el.textContent.trim().slice(0, 14) : '');
            const ratio = (Math.max(fg, bg) + 0.05) / (Math.min(fg, bg) + 0.05);
            out[key] = ratio;
          }
          return out;
        });
        for (const [k, v] of Object.entries(r)) {
          if (!rows[k] || v < rows[k].min) rows[k] = { min: +v.toFixed(2), at: h };
        }
      }
      report[alt] = rows;
      await ctx.close();
      console.log('contrast', alt, JSON.stringify(rows));
    }
    fs.writeFileSync(out, JSON.stringify(report, null, 2));
  }

  if (mode === 'figma') {
    // Each phase becomes a static, script-free page: the canvas is swapped for a 2x JPEG of itself.
    const list = rest.includes('all') ? PHASES : PHASES.filter(p => ['sunrise'].includes(p[0]));
    for (const alt of which) {
      const { ctx, page } = await open(browser, alt, '?h=6.15', 2);
      for (const [name, h] of list) {
        await setHour(page, alt, h);
        const html = await page.evaluate(() => {
          const doc = document.documentElement.cloneNode(true);
          const live = document.querySelector('canvas.sky');
          const img = document.createElement('img');
          img.className = 'sky';
          img.alt = '';
          img.src = window.__hero.snapshot('image/jpeg', 0.9);
          doc.querySelector('canvas.sky').replaceWith(img);
          doc.querySelectorAll('script, .sky-grain, .sky-layer, .sr-only').forEach(s => s.remove());
          // the day dial: a native range input does not convert, so draw its thumb as a plain element
          const dial = doc.querySelector('#dial');
          if (dial) {
            const pct = (+document.getElementById('dial').value / 1439 * 100).toFixed(2);
            const thumb = document.createElement('span');
            thumb.className = 'thumb';
            thumb.style.left = pct + '%';
            dial.replaceWith(thumb);
            const st = document.createElement('style');
            st.textContent = '.track .thumb{position:absolute;top:6px;width:16px;height:16px;margin-left:-8px;border-radius:50%;background:#FFFFFF;border:3px solid #07112A;box-shadow:0 0 0 1px rgba(255,255,255,.6)}';
            doc.querySelector('head').appendChild(st);
          }
          doc.querySelectorAll('.pin').forEach(p => { if (p.style.opacity === '0') p.remove(); });
          return '<!doctype html>\n' + doc.outerHTML;
        });
        fs.writeFileSync(path.join(out, `${alt}-${name}.html`), html);
        const jpg = await page.evaluate(() => window.__hero.snapshot('image/jpeg', 0.92));
        fs.writeFileSync(path.join(out, `${alt}-${name}-sky.jpg`), Buffer.from(jpg.split(',')[1], 'base64'));
      }
      await ctx.close();
      console.log('figma', alt);
    }
  }

  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
