// How much of a page's colour is the logo's light blue, and how much is orange (docs/17, 1.9).
// Screenshots each page at 1440px wide, full height, with reduced motion (every section in its
// final state) and ?still, then counts pixels by area in two bands:
//   blue   = the logo blue family, hue 200-219°, tints included (--sky-tint to --sky-ink)
//   orange = the orange family, hue 12-45°, peach tints included
// Navy and indigo (hue 220° and up, the ink and dark map dots), greys and white are not counted.
// It reports blue / (blue + orange). A report, not a pass/fail gate.
// Usage: node tools/colour_share.cjs [base url] [paths...]   (default http://localhost:4321)
const { chromium } = require('playwright');

const base = process.argv[2] || 'http://localhost:4321';
const paths = process.argv.slice(3).length ? process.argv.slice(3) : ['/', '/about/', '/expertise/', '/who-we-serve/', '/insights/'];

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce', deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const rows = [];
  for (const p of paths) {
    await page.goto(base + p + (p.includes('?') ? '&' : '?') + 'still', { waitUntil: 'networkidle' });
    await page.waitForTimeout(800);
    const png = await page.screenshot({ fullPage: true });
    const counter = await ctx.newPage();
    const res = await counter.evaluate(async (b64) => {
      const img = new Image();
      img.src = 'data:image/png;base64,' + b64;
      await img.decode();
      const c = document.createElement('canvas');
      c.width = img.width;
      c.height = img.height;
      const g = c.getContext('2d');
      g.drawImage(img, 0, 0);
      const d = g.getImageData(0, 0, c.width, c.height).data;
      let blue = 0, orange = 0, total = 0;
      for (let i = 0; i < d.length; i += 4) {
        const r = d[i] / 255, gr = d[i + 1] / 255, bl = d[i + 2] / 255;
        total++;
        const max = Math.max(r, gr, bl), min = Math.min(r, gr, bl), l = (max + min) / 2, dd = max - min;
        if (dd < 0.02 || l > 0.985 || l < 0.2) continue;
        const s = dd / (1 - Math.abs(2 * l - 1));
        if (s < 0.25) continue;
        let h;
        if (max === r) h = 60 * (((gr - bl) / dd) % 6);
        else if (max === gr) h = 60 * ((bl - r) / dd + 2);
        else h = 60 * ((r - gr) / dd + 4);
        if (h < 0) h += 360;
        if (h >= 200 && h < 220) blue++;
        else if (h >= 12 && h <= 45) orange++;
      }
      return { blue, orange, total, w: c.width, h: c.height };
    }, png.toString('base64'));
    await counter.close();
    const share = res.blue + res.orange ? (100 * res.blue) / (res.blue + res.orange) : 0;
    rows.push({ page: p, blueShare: share.toFixed(1) + '%', bluePx: res.blue, orangePx: res.orange, colourOfPage: ((100 * (res.blue + res.orange)) / res.total).toFixed(1) + '%', height: res.h });
  }
  console.table(rows);
  await browser.close();
})();
