// Capture a live page as a full-page screenshot at 1440px, scrolling slowly first
// so lazy images and scroll animations finish loading.
// Usage: node tools/capture-site.js https://masryef.com/ out/current-home.png
// Set CHROMIUM_PATH to use a specific Chromium build.
let playwright;
try {
  playwright = require('playwright');
} catch (e) {
  playwright = require('/opt/node22/lib/node_modules/playwright');
}

(async () => {
  const [url, out] = process.argv.slice(2);
  if (!url || !out) {
    console.error('Usage: node tools/capture-site.js <url> <out.png>');
    process.exit(1);
  }
  const browser = await playwright.chromium.launch(
    process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {}
  );
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  await page.goto(url, { waitUntil: 'networkidle', timeout: 90000 });
  const height = await page.evaluate(() => document.body.scrollHeight);
  for (let y = 0; y < height; y += 300) {
    await page.evaluate((yy) => window.scrollTo(0, yy), y);
    await page.waitForTimeout(450);
  }
  await page.evaluate(() => window.scrollTo(0, 0));
  await page.waitForTimeout(1500);
  await page.screenshot({ path: out, fullPage: true });
  console.log('saved', out);
  await browser.close();
})();
