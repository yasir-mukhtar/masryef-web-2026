// Record the sunrise hero prototypes to MP4, frame by frame (deterministic, no dropped frames).
//
//   node record_hero.js <hero_dir> <out_dir> [a|b|c|d ...]
//
// Each frame is rendered by driving the engine directly (hour, Earth longitude/tilt, dial), with a
// small cursor drawn in where a visitor would drag. Frames are piped as JPEG into ffmpeg (H.264).
const path = require('path');
const fs = require('fs');
const { spawn } = require('child_process');
const { chromium } = require(process.env.PLAYWRIGHT_PATH || '/opt/node22/lib/node_modules/playwright');

const FPS = 30;
const ease = t => t < 0 ? 0 : t > 1 ? 1 : t * t * (3 - 2 * t);
// a drag: ramps an extra rotation in over `dur` seconds, then coasts out (inertia) over `coast`
function dragOffset(t, start, dur, amount, coast) {
  if (t < start) return 0;
  const a = (t - start) / dur;
  if (a <= 1) return amount * ease(a);
  const c = (t - start - dur) / coast;
  return amount + amount * 0.35 * (1 - Math.exp(-3 * Math.min(c, 3)));
}

const CLIPS = {
  // A: one full 60-second day, starting before dawn; a drag on the Earth at 14 s
  a: { file: 'alt-a-horizon.html', w: 1440, h: 860, seconds: 60, startHour: 4.9,
    frame: (t, s) => ({ sec: s.sec0 + t, lon: 112 - 0.35 * t - dragOffset(t, 14, 1.3, 28, 2), cursor: cursorPath(t, 14, 1.3, [820, 760], [1180, 760]) }) },
  // B: predawn to late morning; drag the globe sideways and down at 7 s
  b: { file: 'alt-b-globe.html', w: 1440, h: 860, seconds: 24, startHour: 5.0,
    frame: (t, s) => ({ sec: s.sec0 + t, lon: 100 - 1.2 * t - dragOffset(t, 7, 1.4, 55, 2), tilt: -34 + 10 * Math.sin(Math.PI * ease((t - 7) / 4)), cursor: cursorPath(t, 7, 1.4, [980, 640], [1260, 700]) }) },
  // B2: one full 60-second day without a sun disc; a drag on the globe at 20 s
  e: { file: 'alt-b2-globe.html', w: 1440, h: 860, seconds: 60, startHour: 4.9,
    frame: (t, s) => ({ sec: s.sec0 + t, lon: 100 - 1.2 * t - dragOffset(t, 20, 1.4, 55, 2), tilt: -34 + 10 * Math.sin(Math.PI * ease((t - 20) / 4)), cursor: cursorPath(t, 20, 1.4, [980, 640], [1260, 700]) }) },
  // C: predawn to morning inside the window
  c: { file: 'alt-c-window.html', w: 1440, h: 940, seconds: 20, startHour: 5.0,
    frame: (t, s) => ({ sec: s.sec0 + t, lon: 110 - 0.4 * t }) },
  // D: the opening sweep to "now" (7:42 am here), then a visitor drags the dial to dusk and back
  d: { file: 'alt-d-live.html', w: 1440, h: 860, seconds: 16,
    frame: t => {
      const now = 7.7;
      let hour;
      if (t < 2.6) hour = 5.2 + (now - 5.2) * (1 - Math.pow(1 - t / 2.6, 3));
      else if (t < 4) hour = now;
      else if (t < 9) hour = now + (18.6 - now) * ease((t - 4) / 5);
      else if (t < 10) hour = 18.6;
      else if (t < 14) hour = 18.6 + (6.1 - 18.6) * ease((t - 10) / 4);
      else hour = 6.1;
      const x = 472 + hour / 24 * 848; // dial geometry in the page
      const drag = t >= 3.6 && t < 14.4;
      return { dial: hour, scrubbed: t >= 4, cursor: drag ? [x, 794, true] : (t < 3.6 ? null : [x, 794, false]) };
    } },
};

function cursorPath(t, start, dur, from, to) {
  const pre = 0.5, post = 0.6;
  if (t < start - pre || t > start + dur + post) return null;
  const a = ease((t - start) / dur);
  return [from[0] + (to[0] - from[0]) * a, from[1] + (to[1] - from[1]) * a, t >= start && t <= start + dur];
}

(async () => {
  const [, , heroDir, outDir, ...which] = process.argv;
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM || undefined });
  for (const key of (which.length ? which : Object.keys(CLIPS))) {
    const clip = CLIPS[key];
    const ctx = await browser.newContext({ viewport: { width: clip.w, height: clip.h }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    page.on('pageerror', e => console.error(key, e.message));
    // A-C load playing (so the pill shows the pause icon), then the loop is stopped quietly and
    // every frame is driven from here
    await page.goto('file://' + path.resolve(heroDir, clip.file) + (key === 'd' ? '?h=5.2' : ''));
    await page.evaluate(() => window.__hero.ready);
    await page.evaluate(() => document.fonts.ready);
    const sec0 = clip.startHour !== undefined ? await page.evaluate(h => { const hero = window.__hero; hero.state.playing = false; hero.setHour(h); return hero.state.sec; }, clip.startHour) : 0;
    await page.addStyleTag({ content: '.rec-cursor{position:absolute;left:0;top:0;z-index:50;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;border:2px solid #fff;background:rgba(255,255,255,.18);box-shadow:0 2px 10px rgba(0,0,0,.35);pointer-events:none;transition:none} .rec-cursor.down{background:rgba(255,255,255,.42);transform-origin:center}' });
    await page.evaluate(() => { const c = document.createElement('div'); c.className = 'rec-cursor'; c.style.display = 'none'; document.querySelector('.hero').appendChild(c); });

    const out = path.join(outDir, `hero-${clip.file.replace(/^alt-|\.html$/g, '')}.mp4`);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'slow', '-crf', '21', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    const frames = clip.seconds * FPS;
    for (let f = 0; f < frames; f++) {
      const st = clip.frame(f / FPS, { sec0 });
      await page.evaluate(st => {
        const hero = window.__hero;
        if (st.dial !== undefined) {
          window.__showLive(st.dial);
          document.querySelector('.live').classList.toggle('is-scrubbed', st.scrubbed);
        } else {
          hero.state.sec = st.sec;
          hero.renderAt(hero.hourAt(st.sec), st.lon, st.tilt);
        }
        const c = document.querySelector('.rec-cursor');
        if (st.cursor) { c.style.display = 'block'; c.style.transform = `translate(${st.cursor[0]}px, ${st.cursor[1]}px) scale(${st.cursor[2] ? 0.86 : 1})`; c.classList.toggle('down', !!st.cursor[2]); }
        else c.style.display = 'none';
      }, st);
      const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
    await ctx.close();
    console.log('wrote', out, (fs.statSync(out).size / 1e6).toFixed(1) + ' MB');
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
