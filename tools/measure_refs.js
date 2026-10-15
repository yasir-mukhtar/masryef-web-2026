// Measure the visual system of live reference sites (or a local page): type, colour, buttons,
// corners, shadows and spacing, plus a first-screen and a full-page screenshot per site.
// Usage: node tools/measure_refs.js <outdir> <url> [<url> ...]   (file:// URLs work for local pages)
// Set CHROMIUM_PATH to use a specific Chromium build.
let chromium;
try {
  ({ chromium } = require('playwright'));
} catch (e) {
  ({ chromium } = require('/opt/node22/lib/node_modules/playwright'));
}
const fs = require('fs');
const path = require('path');
const OUT = process.argv[2];
const sites = process.argv.slice(3);

function slug(url) {
  const u = new URL(url);
  if (u.protocol === 'file:') return 'local-' + require('path').basename(u.pathname, '.html');
  return (u.hostname.replace(/^www\./, '').split('.')[0] + u.pathname.replace(/\/+$/, '').replace(/\//g, '-')).replace(/-+$/, '');
}

const probe = () => {
  const vis = (el) => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && parseFloat(s.opacity) > 0.05;
  };
  const absTop = (el) => el.getBoundingClientRect().top + window.scrollY;
  const ownText = (el) => Array.from(el.childNodes).filter(n => n.nodeType === 3).map(n => n.textContent).join('').replace(/\s+/g, ' ').trim();
  const first = (f) => f.split(',')[0].replace(/["']/g, '').trim();

  // 1. text styles weighted by characters
  const styles = new Map();
  const heads = [];
  const textColors = new Map();
  document.querySelectorAll('body *').forEach(el => {
    if (['SCRIPT', 'STYLE', 'NOSCRIPT', 'SVG', 'PATH'].includes(el.tagName)) return;
    const t = ownText(el);
    if (!t || t.length < 2) return;
    if (!vis(el)) return;
    const s = getComputedStyle(el);
    const key = [first(s.fontFamily), s.fontSize, s.fontWeight, s.lineHeight, s.letterSpacing, s.textTransform].join('|');
    const v = styles.get(key) || { n: 0, chars: 0, sample: t.slice(0, 60) };
    v.n++; v.chars += t.length; styles.set(key, v);
    textColors.set(s.color, (textColors.get(s.color) || 0) + t.length);
    const fs = parseFloat(s.fontSize);
    if (/^H[1-4]$/.test(el.tagName) || fs >= 28) {
      heads.push({ tag: el.tagName, y: Math.round(absTop(el)), x: Math.round(el.getBoundingClientRect().left), w: Math.round(el.getBoundingClientRect().width), text: (el.innerText || t).replace(/\s+/g, ' ').trim().slice(0, 90), font: first(s.fontFamily), size: s.fontSize, weight: s.fontWeight, lh: s.lineHeight, ls: s.letterSpacing, color: s.color, tt: s.textTransform });
    }
  });

  // 2. buttons / CTAs
  const btns = [];
  document.querySelectorAll('a, button').forEach(el => {
    if (!vis(el)) return;
    const s = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    const t = (el.innerText || '').replace(/\s+/g, ' ').trim();
    if (!t || t.length > 40 || r.height < 28 || r.height > 72 || r.width > 420) return;
    const bg = s.backgroundColor;
    const hasBg = bg && !/rgba\(0, 0, 0, 0\)|transparent/.test(bg);
    const hasBorder = parseFloat(s.borderTopWidth) > 0 && !/rgba\(0, 0, 0, 0\)/.test(s.borderTopColor);
    if (!hasBg && !hasBorder) return;
    btns.push({ y: Math.round(absTop(el)), text: t, bg, color: s.color, border: hasBorder ? `${s.borderTopWidth} ${s.borderTopColor}` : '', radius: s.borderTopLeftRadius, h: Math.round(r.height), w: Math.round(r.width), pad: `${s.paddingTop} ${s.paddingRight}`, size: s.fontSize, weight: s.fontWeight, font: first(s.fontFamily) });
  });

  // 3. cards / surfaces: radii, shadows, borders
  const radii = new Map(), shadows = new Map(), borders = new Map(), bgs = new Map();
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 160 || r.height < 100) return;
    if (!vis(el)) return;
    const s = getComputedStyle(el);
    const area = Math.round(r.width * r.height / 1000);
    const bg = s.backgroundColor;
    const hasBg = bg && !/rgba\(0, 0, 0, 0\)/.test(bg);
    if (hasBg) bgs.set(bg, (bgs.get(bg) || 0) + area);
    if (s.backgroundImage && s.backgroundImage.includes('gradient')) bgs.set('GRADIENT ' + s.backgroundImage.slice(0, 160), (bgs.get('GRADIENT ' + s.backgroundImage.slice(0, 160)) || 0) + area);
    const rad = s.borderTopLeftRadius;
    if (rad !== '0px' && (hasBg || s.boxShadow !== 'none' || parseFloat(s.borderTopWidth) > 0 || el.tagName === 'IMG' || el.tagName === 'VIDEO')) radii.set(rad, (radii.get(rad) || 0) + 1);
    if (s.boxShadow !== 'none') shadows.set(s.boxShadow.slice(0, 220), (shadows.get(s.boxShadow.slice(0, 220)) || 0) + 1);
    if (parseFloat(s.borderTopWidth) > 0 && !/rgba\(0, 0, 0, 0\)/.test(s.borderTopColor)) borders.set(`${s.borderTopWidth} ${s.borderTopStyle} ${s.borderTopColor}`, (borders.get(`${s.borderTopWidth} ${s.borderTopStyle} ${s.borderTopColor}`) || 0) + 1);
  });

  // 4. layout: left edges of text blocks -> page margin / container
  const lefts = new Map(), rights = new Map();
  document.querySelectorAll('h1,h2,h3,p').forEach(el => {
    if (!vis(el)) return;
    const r = el.getBoundingClientRect();
    if (r.width < 120) return;
    const l = Math.round(r.left), rr = Math.round(window.innerWidth - r.right);
    lefts.set(l, (lefts.get(l) || 0) + 1);
    rights.set(rr, (rights.get(rr) || 0) + 1);
  });

  // 5. vertical rhythm: gaps between headings and following text; section paddings
  const rhythm = [];
  document.querySelectorAll('h1,h2').forEach(h => {
    if (!vis(h)) return;
    const hr = h.getBoundingClientRect();
    // next text block below the heading
    let next = null, nextTop = Infinity;
    document.querySelectorAll('p, h3, a, button, ul').forEach(el => {
      if (el === h || h.contains(el) || !vis(el)) return;
      const r = el.getBoundingClientRect();
      if (r.top >= hr.bottom - 1 && r.top < nextTop && r.left < hr.right && r.right > hr.left) { nextTop = r.top; next = el; }
    });
    // enclosing section-like ancestor
    let a = h.parentElement, sec = null;
    while (a && a !== document.body) {
      const r = a.getBoundingClientRect();
      if (r.width >= window.innerWidth * 0.85 && r.height > hr.height + 120) { sec = a; break; }
      a = a.parentElement;
    }
    const sr = sec ? sec.getBoundingClientRect() : null;
    const ss = sec ? getComputedStyle(sec) : null;
    rhythm.push({ tag: h.tagName, text: h.innerText.replace(/\s+/g, ' ').trim().slice(0, 50), size: getComputedStyle(h).fontSize, gapToNext: next ? Math.round(nextTop - hr.bottom) : null, nextTag: next ? next.tagName : null, sectionTopToHeading: sr ? Math.round(hr.top - sr.top) : null, sectionH: sr ? Math.round(sr.height) : null, sectionPad: ss ? `${ss.paddingTop} / ${ss.paddingBottom}` : null, sectionBg: ss ? ss.backgroundColor : null });
  });

  const top = (m, n) => Array.from(m.entries()).sort((a, b) => b[1] - a[1]).slice(0, n);
  const stylesArr = Array.from(styles.entries()).map(([k, v]) => ({ style: k, ...v })).sort((a, b) => b.chars - a.chars).slice(0, 40);
  return {
    title: document.title, height: document.documentElement.scrollHeight,
    bodyBg: getComputedStyle(document.body).backgroundColor, htmlBg: getComputedStyle(document.documentElement).backgroundColor,
    textStyles: stylesArr, headings: heads.slice(0, 60), textColors: top(textColors, 12),
    buttons: btns.slice(0, 30), radii: top(radii, 12), shadows: top(shadows, 10), borders: top(borders, 10), bgs: top(bgs, 16),
    lefts: top(lefts, 8), rights: top(rights, 8), rhythm: rhythm.slice(0, 30),
  };
};

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
  for (const url of sites) {
    const name = slug(url);
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36' });
    const page = await ctx.newPage();
    try {
      await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
      await page.waitForTimeout(5000);
      // dismiss common cookie banners
      for (const sel of ['button:has-text("Accept all")', 'button:has-text("Accept All")', 'button:has-text("Accept")', 'button:has-text("I agree")', 'button:has-text("Allow all")', 'button:has-text("Got it")', '#onetrust-accept-btn-handler']) {
        try { const b = page.locator(sel).first(); if (await b.isVisible({ timeout: 300 })) { await b.click({ timeout: 1000 }); await page.waitForTimeout(600); break; } } catch (e) {}
      }
      await page.screenshot({ path: path.join(OUT, `${name}-fold.png`) });
      await page.evaluate(async () => {
        for (let y = 0; y < document.documentElement.scrollHeight; y += 500) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 180)); }
        window.scrollTo(0, 0);
      });
      await page.waitForTimeout(2500);
      const info = await page.evaluate(probe);
      info.url = url;
      fs.writeFileSync(path.join(OUT, `${name}.json`), JSON.stringify(info, null, 1));
      // full page (capped) for palette + sheets
      const H = Math.min(info.height, 16000);
      await page.setViewportSize({ width: 1440, height: 900 });
      await page.screenshot({ path: path.join(OUT, `${name}-full.png`), fullPage: true, clip: { x: 0, y: 0, width: 1440, height: H } });
      console.log(name, 'ok', info.height);
    } catch (e) {
      console.log(name, 'ERR', e.message.split('\n')[0]);
    }
    await ctx.close();
  }
  await browser.close();
})();
