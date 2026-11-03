// Measures, for every arc group on the About page, how close it comes to text, buttons and links
// (polish rules: 48px, 32px on phones), at seven widths. Usage: node tools/about_clearance.cjs [url]
// every arc group on the page: the closest it comes to text, buttons or links (rule: 48px, 32px under 768px)
// Playwright from the project if it is installed there, else the globally installed one
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(require('path').join(require('child_process').execSync('npm root -g').toString().trim(), 'playwright')); }
const { chromium } = playwright;
const url = process.argv[2] || 'http://localhost:4321/about/?still';
(async () => {
  const b = await chromium.launch();
  for (const w of [1440, 1366, 1280, 1180, 1024, 768, 390]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    await p.goto(url, { waitUntil: 'networkidle' });
    const out = await p.evaluate(() => {
      const res = {};
      document.querySelectorAll('svg.arcs').forEach(svg => {
        const sec = svg.closest('section'), clip = (svg.parentElement).getBoundingClientRect();
        const pts = [];
        svg.querySelectorAll('path, circle').forEach(el => {
          if (el.tagName === 'circle') { const B = el.getBoundingClientRect(); const cx = (B.left + B.right) / 2, cy = (B.top + B.bottom) / 2, r = B.width / 2;
            for (let i = 0; i < 360; i++) pts.push([cx + r * Math.cos(i * Math.PI / 180), cy + r * Math.sin(i * Math.PI / 180)]); return; }
          const L = el.getTotalLength(), M = el.getScreenCTM();
          for (let i = 0; i <= 300; i++) { const q = el.getPointAtLength(L * i / 300); pts.push([M.a * q.x + M.c * q.y + M.e, M.b * q.x + M.d * q.y + M.f]); }
        });
        const vis = pts.filter(([x, y]) => x >= clip.left && x <= clip.right && y >= clip.top && y <= clip.bottom && x >= 0 && x <= innerWidth);
        let min = 1e9, who = '';
        const rects = [];
        const tw = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT);
        while (tw.nextNode()) { const n = tw.currentNode; if (!n.textContent.trim()) continue; const el = n.parentElement;
          if (el.closest('svg') || el.closest('.sr-only') || el.closest('[hidden]')) continue;
          const rg = document.createRange(); rg.selectNodeContents(n); for (const r of rg.getClientRects()) rects.push([r, el]); }
        sec.querySelectorAll('a.btn, button, .person__link').forEach(el => { for (const r of el.getClientRects()) rects.push([r, el]); });
        rects.forEach(([r, el]) => {
          { if (!r.width) return; for (const [x, y] of vis) {
            const d = Math.hypot(Math.max(r.left - x, 0, x - r.right), Math.max(r.top - y, 0, y - r.bottom));
            if (d < min) { min = d; who = (el.className || el.tagName).toString().slice(0, 24); } } }
        });
        res[sec.id || sec.className.split(' ')[1] || 'hero'] = [Math.round(min), who];
      });
      return res;
    });
    console.log(w, JSON.stringify(out));
    await p.close();
  }
  await b.close();
})();
