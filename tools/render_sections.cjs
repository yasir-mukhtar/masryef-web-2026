// Screenshot every [data-section] (and every .board) in a built page, one PNG each.
// Usage: node tools/render_sections.cjs <page.html> <outdir> [scale]
const fs = require('fs');
const path = require('path');

let playwright;
try {
  playwright = require('playwright');
} catch (e) {
  playwright = require('/opt/node22/lib/node_modules/playwright');
}

(async () => {
  const [html, out, scale] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const browser = await playwright.chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: Number(scale || 1) });
  await page.goto('file://' + path.resolve(html), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  const els = await page.$$('[data-section], .board');
  let i = 0;
  for (const el of els) {
    const name = (await el.getAttribute('data-section')) || (await el.getAttribute('data-frame')) || `el${i}`;
    const box = await el.boundingBox();
    await el.screenshot({ path: path.join(out, `${name}.png`) });
    console.log(name, Math.round(box.width), 'x', Math.round(box.height));
    i++;
  }
  await browser.close();
})();
