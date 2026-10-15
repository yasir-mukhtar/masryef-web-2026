// Render a local HTML page at 1440px wide and save a full-page screenshot,
// plus the position of every [data-section] element.
// Usage: node tools/render.js design/hifi/index.html out/
// Set CHROMIUM_PATH to use a specific Chromium build.
const fs = require('fs');
const path = require('path');

let playwright;
try {
  playwright = require('playwright');
} catch (e) {
  playwright = require('/opt/node22/lib/node_modules/playwright');
}

(async () => {
  const [html, out] = process.argv.slice(2);
  if (!html || !out) {
    console.error('Usage: node tools/render.js <page.html> <outdir>');
    process.exit(1);
  }
  fs.mkdirSync(out, { recursive: true });
  const browser = await playwright.chromium.launch(
    process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {}
  );
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  await page.goto('file://' + path.resolve(html), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(600);
  await page.screenshot({ path: path.join(out, 'full.png'), fullPage: true });
  const sections = await page.$$eval('[data-section]', (els) =>
    els.map((e) => {
      const r = e.getBoundingClientRect();
      return { name: e.dataset.section, y: Math.round(r.top + window.scrollY), h: Math.round(r.height) };
    })
  );
  fs.writeFileSync(path.join(out, 'sections.json'), JSON.stringify(sections, null, 1));
  console.log(sections.map((s) => `${s.name}:${s.y}+${s.h}`).join(' '));
  await browser.close();
})();
