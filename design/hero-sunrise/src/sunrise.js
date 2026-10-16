/* Sunrise hero engine.
   A canvas sky over a slowly turning, dotted Earth. The sun rises from behind the Earth's limb,
   climbs a gentle arch that leans right, and sets again; the sky moves through night, predawn,
   sunrise, morning, midday, golden hour, sunset and dusk. The Earth can be dragged to spin it.

   No dependencies. Usage:
     const hero = Sunrise.create(canvas, scene);   // scene: see the alt-*.html templates
     hero.play(); hero.pause(); hero.setHour(6.2); hero.renderAt(hour, lon0);
*/
(function () {
  'use strict';

  /* ---------- colour: hex -> OKLab; keyframes are mixed in OKLab so blends stay clean ---------- */
  function toLin(c) { c /= 255; return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }
  function toSrgb(c) {
    c = c <= 0.0031308 ? 12.92 * c : 1.055 * Math.pow(Math.max(c, 0), 1 / 2.4) - 0.055;
    return Math.max(0, Math.min(255, Math.round(c * 255)));
  }
  function oklab(hex) {
    const n = parseInt(hex.slice(1), 16);
    const r = toLin((n >> 16) & 255), g = toLin((n >> 8) & 255), b = toLin(n & 255);
    const l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b);
    const m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b);
    const s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
    return [0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
      1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
      0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s];
  }
  function srgb(lab) {
    const L = lab[0], a = lab[1], b = lab[2];
    const l = Math.pow(L + 0.3963377774 * a + 0.2158037573 * b, 3);
    const m = Math.pow(L - 0.1055613458 * a - 0.0638541728 * b, 3);
    const s = Math.pow(L - 0.0894841775 * a - 1.2914855480 * b, 3);
    return [toSrgb(4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s),
      toSrgb(-1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s),
      toSrgb(-0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)];
  }
  function rgba(lab, a) {
    const c = srgb(lab);
    return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + (a === undefined ? 1 : Math.max(0, Math.min(1, a)).toFixed(3)) + ')';
  }
  const mix = (x, y, t) => x + (y - x) * t;
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const smooth = (e0, e1, x) => { const t = clamp((x - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t); };

  /* ---------- palettes ----------
     Each key is a moment of the day (hour, 0-24). Colours run from the Earth's horizon up:
     band = the thin layers of atmosphere hugging the limb nearest the sun (orange, yellow, white,
     light blue at sunrise), wing = the same band far from the sun, sky = zenith / mid / horizon. */
  const DEEP = [
    { h: 0, name: 'night', zen: '#040A1C', mid: '#07112A', hor: '#0F1E48', glow: '#3E4FB8', glowA: 0, glowR: 700,
      band: ['#4A5BC4', '#3348A6', '#1E2F78', '#132258'], bandH: 30, bandA: 0.7, spread: 1500,
      wing: ['#3A4CB0', '#24378A', '#16245E'], wingA: 0.55,
      sun: '#FFFFFF', sunEdge: '#FFFFFF', earthTop: '#0A1638', earthBot: '#050D24', sheen: '#3E4FB8', sheenA: 0.06,
      land: '#8C98B5', landA: 0.12, lit: '#B6C1D9', litA: 0.0, stars: 1 },
    { h: 4.6, name: 'night', zen: '#040A1C', mid: '#07112A', hor: '#0F1E48', glow: '#3E4FB8', glowA: 0, glowR: 700,
      band: ['#4A5BC4', '#3348A6', '#1E2F78', '#132258'], bandH: 30, bandA: 0.7, spread: 1500,
      wing: ['#3A4CB0', '#24378A', '#16245E'], wingA: 0.55,
      sun: '#FFFFFF', sunEdge: '#FFFFFF', earthTop: '#0A1638', earthBot: '#050D24', sheen: '#3E4FB8', sheenA: 0.06,
      land: '#8C98B5', landA: 0.12, lit: '#B6C1D9', litA: 0.0, stars: 1 },
    { h: 5.35, name: 'predawn', zen: '#050C22', mid: '#0B1840', hor: '#22307A', glow: '#7A62D6', glowA: 0.30, glowR: 760,
      band: ['#C46A9E', '#9A64D2', '#6466D0', '#2E3F98'], bandH: 64, bandA: 0.85, spread: 820,
      wing: ['#7A5CC8', '#4650B0', '#22307E'], wingA: 0.55,
      sun: '#FFE7C4', sunEdge: '#F49830', earthTop: '#0B1840', earthBot: '#060E28', sheen: '#9A64D2', sheenA: 0.12,
      land: '#8C98B5', landA: 0.14, lit: '#C890FF', litA: 0.24, stars: 0.75 },
    { h: 6.05, name: 'sunrise', zen: '#08143A', mid: '#132864', hor: '#2C4895', glow: '#FFB45C', glowA: 0.22, glowR: 560,
      band: ['#F49830', '#FFC46B', '#FFF1DC', '#9CC3F0'], bandH: 96, bandA: 1, spread: 760,
      wing: ['#C2569A', '#7A5BC0', '#3B4FA8'], wingA: 0.6,
      sun: '#FFF8EC', sunEdge: '#FFC46B', earthTop: '#0C1B44', earthBot: '#060E28', sheen: '#F49830', sheenA: 0.20,
      land: '#8C98B5', landA: 0.16, lit: '#FFC46B', litA: 0.6, stars: 0.3 },
    { h: 7.4, name: 'morning', zen: '#0A2054', mid: '#18418A', hor: '#4C84CC', glow: '#FFF0D6', glowA: 0.34, glowR: 600,
      band: ['#FFF4E0', '#FFFFFF', '#CFE6FF', '#7FB2EA'], bandH: 150, bandA: 0.9, spread: 1000,
      wing: ['#BFE1FF', '#8CC1F3', '#4F86CF'], wingA: 0.45,
      sun: '#FFFFFF', sunEdge: '#FFF0D0', earthTop: '#10275C', earthBot: '#081638', sheen: '#BFE1FF', sheenA: 0.12,
      land: '#B6C1D9', landA: 0.18, lit: '#FFF3E0', litA: 0.45, stars: 0 },
    { h: 9.6, name: 'midday', zen: '#0B275F', mid: '#174A9C', hor: '#3F7CC8', glow: '#FFFFFF', glowA: 0.30, glowR: 520,
      band: ['#EAF4FE', '#FFFFFF', '#D4E9FF', '#8CC1F3'], bandH: 170, bandA: 0.85, spread: 980,
      wing: ['#D4E9FF', '#ADD3FF', '#579FDD'], wingA: 0.5,
      sun: '#FFFFFF', sunEdge: '#FFF7E6', earthTop: '#12306A', earthBot: '#0A1A42', sheen: '#ADD3FF', sheenA: 0.13,
      land: '#C9D5EA', landA: 0.2, lit: '#FFFFFF', litA: 0.34, stars: 0 },
    { h: 14.6, name: 'midday', zen: '#0B275F', mid: '#174A9C', hor: '#3F7CC8', glow: '#FFFFFF', glowA: 0.30, glowR: 520,
      band: ['#EAF4FE', '#FFFFFF', '#D4E9FF', '#8CC1F3'], bandH: 170, bandA: 0.85, spread: 980,
      wing: ['#D4E9FF', '#ADD3FF', '#579FDD'], wingA: 0.5,
      sun: '#FFFFFF', sunEdge: '#FFF7E6', earthTop: '#12306A', earthBot: '#0A1A42', sheen: '#ADD3FF', sheenA: 0.13,
      land: '#C9D5EA', landA: 0.2, lit: '#FFFFFF', litA: 0.34, stars: 0 },
    { h: 16.5, name: 'golden', zen: '#0A2154', mid: '#1C4A92', hor: '#5A88C8', glow: '#FFD089', glowA: 0.34, glowR: 560,
      band: ['#F7BA64', '#FFE2B0', '#FFF3DE', '#BAD7F4'], bandH: 130, bandA: 0.95, spread: 900,
      wing: ['#9FC3EA', '#6F9FDB', '#3B6BB8'], wingA: 0.6,
      sun: '#FFFBF0', sunEdge: '#FFD58F', earthTop: '#0F2456', earthBot: '#081536', sheen: '#F7BA64', sheenA: 0.15,
      land: '#B6C1D9', landA: 0.18, lit: '#FFD089', litA: 0.55, stars: 0 },
    { h: 17.75, name: 'sunset', zen: '#0A1745', mid: '#262F78', hor: '#6A5AB0', glow: '#FF9E6E', glowA: 0.38, glowR: 540,
      band: ['#F57F4F', '#FCA479', '#F89695', '#E0AAFA'], bandH: 104, bandA: 1, spread: 800,
      wing: ['#E695D7', '#9A7BE0', '#4A4FB0'], wingA: 0.6,
      sun: '#FFF1DE', sunEdge: '#FFB074', earthTop: '#0D1A45', earthBot: '#070F2A', sheen: '#FC8F5E', sheenA: 0.2,
      land: '#8C98B5', landA: 0.16, lit: '#FCA479', litA: 0.55, stars: 0.15 },
    { h: 18.55, name: 'dusk', zen: '#060E28', mid: '#121E52', hor: '#383C8E', glow: '#7E6BD8', glowA: 0.24, glowR: 720,
      band: ['#B8649E', '#8A63D2', '#5866C8', '#2B3C8F'], bandH: 70, bandA: 0.8, spread: 800,
      wing: ['#6D5BC4', '#3F4BA8', '#22307A'], wingA: 0.5,
      sun: '#FFE7C4', sunEdge: '#F49830', earthTop: '#0B1840', earthBot: '#060E28', sheen: '#8A63D2', sheenA: 0.1,
      land: '#8C98B5', landA: 0.14, lit: '#C890FF', litA: 0.22, stars: 0.6 },
    { h: 19.6, name: 'night', zen: '#040A1C', mid: '#07112A', hor: '#0F1E48', glow: '#3E4FB8', glowA: 0, glowR: 700,
      band: ['#4A5BC4', '#3348A6', '#1E2F78', '#132258'], bandH: 30, bandA: 0.7, spread: 1500,
      wing: ['#3A4CB0', '#24378A', '#16245E'], wingA: 0.55,
      sun: '#FFFFFF', sunEdge: '#FFFFFF', earthTop: '#0A1638', earthBot: '#050D24', sheen: '#3E4FB8', sheenA: 0.06,
      land: '#8C98B5', landA: 0.12, lit: '#B6C1D9', litA: 0.0, stars: 1 },
  ];

  /* Light variant for a sky that sits in a window on a white page (no text over it), so midday
     may go bright the way Stripe's panel does. Built from DEEP with brighter skies by day. */
  function lighten(keys) {
    const day = { zen: '#4F97E0', mid: '#8CC1F3', hor: '#D4E9FF' };
    const over = {
      morning: { zen: '#2E6FC0', mid: '#79AEE6', hor: '#CFE6FF' },
      midday: day,
      golden: { zen: '#3D7CC8', mid: '#8DB8E8', hor: '#E9D2AE' },
      sunset: { zen: '#26398A', mid: '#7A6FC4', hor: '#F2A7B0' },
      sunrise: { zen: '#14286A', mid: '#3E5BAE', hor: '#C9A6D8' },
    };
    return keys.map(k => Object.assign({}, k, over[k.name] || {}));
  }

  const COLOR_KEYS = ['zen', 'mid', 'hor', 'glow', 'sun', 'sunEdge', 'earthTop', 'earthBot', 'sheen', 'land', 'lit'];
  function compile(keys) {
    return keys.map(k => {
      const o = Object.assign({}, k);
      COLOR_KEYS.forEach(c => { o[c] = oklab(k[c]); });
      o.band = k.band.map(oklab);
      o.wing = k.wing.map(oklab);
      return o;
    });
  }
  const RAW = { deep: DEEP, light: lighten(DEEP) };
  const PALETTES = { deep: compile(RAW.deep), light: compile(RAW.light) };

  function samplePalette(keys, h) {
    h = ((h % 24) + 24) % 24;
    let i = 0;
    while (i < keys.length - 1 && keys[i + 1].h <= h) i++;
    const a = keys[i], b = i < keys.length - 1 ? keys[i + 1] : Object.assign({}, keys[0], { h: 24 });
    const t = smooth(0, 1, (h - a.h) / Math.max(1e-6, b.h - a.h));
    const out = { name: t < 0.5 ? a.name : b.name };
    for (const key in a) {
      if (key === 'name' || key === 'h') continue;
      const x = a[key], y = b[key];
      if (typeof x === 'number') out[key] = mix(x, y, t);
      else if (Array.isArray(x[0])) out[key] = x.map((c, j) => [mix(c[0], y[j][0], t), mix(c[1], y[j][1], t), mix(c[2], y[j][2], t)]);
      else out[key] = [mix(x[0], y[0], t), mix(x[1], y[1], t), mix(x[2], y[2], t)];
    }
    return out;
  }

  /* ---------- phase names shown in the time chip ---------- */
  function phaseOf(h) {
    h = ((h % 24) + 24) % 24;
    if (h >= 4.8 && h < 5.75) return 'Predawn';
    if (h >= 5.75 && h < 6.75) return 'Sunrise';
    if (h >= 6.75 && h < 10) return 'Morning';
    if (h >= 10 && h < 15.5) return 'Midday';
    if (h >= 15.5 && h < 17.25) return 'Golden hour';
    if (h >= 17.25 && h < 18.25) return 'Sunset';
    if (h >= 18.25 && h < 19.5) return 'Dusk';
    return 'Night';
  }

  /* ---------- time-lapse: loop seconds -> hour of day, slower around sunrise and sunset ---------- */
  // knots: [seconds, hour]. Monotone cubic (Fritsch-Carlson) so the pace never jumps.
  const LOOP = [[0, 4.4], [6, 5.3], [16, 6.45], [22, 8.6], [29, 15.0], [35, 17.2], [44, 18.3], [50, 19.6], [60, 28.4]];
  function makeWarp(knots) {
    const n = knots.length, xs = knots.map(k => k[0]), ys = knots.map(k => k[1]);
    const d = [], m = [];
    for (let i = 0; i < n - 1; i++) d.push((ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]));
    m[0] = d[0]; m[n - 1] = d[n - 2];
    for (let i = 1; i < n - 1; i++) m[i] = d[i - 1] * d[i] <= 0 ? 0 : (d[i - 1] + d[i]) / 2;
    for (let i = 0; i < n - 1; i++) {
      if (d[i] === 0) { m[i] = m[i + 1] = 0; continue; }
      const a = m[i] / d[i], b = m[i + 1] / d[i], s = a * a + b * b;
      if (s > 9) { const t = 3 / Math.sqrt(s); m[i] = t * a * d[i]; m[i + 1] = t * b * d[i]; }
    }
    const period = xs[n - 1];
    return {
      period,
      hour(sec) {
        sec = ((sec % period) + period) % period;
        let i = 0;
        while (i < n - 2 && xs[i + 1] <= sec) i++;
        const hgt = xs[i + 1] - xs[i], t = (sec - xs[i]) / hgt;
        const t2 = t * t, t3 = t2 * t;
        const y = (2 * t3 - 3 * t2 + 1) * ys[i] + (t3 - 2 * t2 + t) * hgt * m[i] + (-2 * t3 + 3 * t2) * ys[i + 1] + (t3 - t2) * hgt * m[i + 1];
        return y % 24;
      },
      seconds(hour) { // inverse by bisection, for starting the loop at a given hour
        let lo = 0, hi = period;
        const target = hour < ys[0] ? hour + 24 : hour;
        for (let k = 0; k < 40; k++) {
          const mid = (lo + hi) / 2;
          let i = 0;
          while (i < n - 2 && xs[i + 1] <= mid) i++;
          const hgt = xs[i + 1] - xs[i], t = (mid - xs[i]) / hgt, t2 = t * t, t3 = t2 * t;
          const y = (2 * t3 - 3 * t2 + 1) * ys[i] + (t3 - 2 * t2 + t) * hgt * m[i] + (-2 * t3 + 3 * t2) * ys[i + 1] + (t3 - t2) * hgt * m[i + 1];
          if (y < target) lo = mid; else hi = mid;
        }
        return (lo + hi) / 2;
      },
    };
  }

  /* ---------- land: dots on a sphere, sampled from a 1-bit equirectangular mask ---------- */
  let maskCache = null;
  function loadMask(src) {
    if (maskCache) return maskCache;
    maskCache = new Promise((resolve, reject) => {
      const img = new Image();
      img.onload = () => {
        const c = document.createElement('canvas');
        c.width = img.naturalWidth; c.height = img.naturalHeight;
        const x = c.getContext('2d');
        x.drawImage(img, 0, 0);
        const data = x.getImageData(0, 0, c.width, c.height).data;
        const bits = new Uint8Array(c.width * c.height);
        for (let i = 0; i < bits.length; i++) bits[i] = data[i * 4] > 127 ? 1 : 0;
        resolve({ w: c.width, h: c.height, bits });
      };
      img.onerror = reject;
      img.src = src;
    });
    return maskCache;
  }
  const MASK_LAT_TOP = 80, MASK_LAT_BOTTOM = -60;

  function buildDots(mask, spacing, latMin, latMax) {
    const D2R = Math.PI / 180, out = [];
    let row = 0;
    for (let lat = latMax; lat >= latMin; lat -= spacing, row++) {
      if (lat > MASK_LAT_TOP || lat < MASK_LAT_BOTTOM) continue;
      const step = spacing / Math.max(0.25, Math.cos(lat * D2R));
      const py = Math.floor((MASK_LAT_TOP - lat) / (MASK_LAT_TOP - MASK_LAT_BOTTOM) * mask.h);
      for (let lon = -180 + (row % 2 ? step / 2 : 0); lon < 180; lon += step) {
        const px = Math.floor((lon + 180) / 360 * mask.w) % mask.w;
        if (mask.bits[py * mask.w + px]) out.push(lat * D2R, lon * D2R);
      }
    }
    const n = out.length / 2, sl = new Float32Array(n), cl = new Float32Array(n), so = new Float32Array(n), co = new Float32Array(n);
    for (let i = 0; i < n; i++) {
      sl[i] = Math.sin(out[2 * i]); cl[i] = Math.cos(out[2 * i]);
      so[i] = Math.sin(out[2 * i + 1]); co[i] = Math.cos(out[2 * i + 1]);
    }
    return { n, sl, cl, so, co };
  }

  /* ---------- stars: fixed, seeded so every render matches ---------- */
  function rng(seed) { return () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; }; }
  function buildStars(w, h, count) {
    const r = rng(7), s = [];
    for (let i = 0; i < count; i++) {
      const y = Math.pow(r(), 1.5) * h;
      s.push({ x: r() * w, y, size: r() < 0.12 ? 1.6 : 0.6 + r() * 0.7, a: 0.35 + r() * 0.65 });
    }
    return s;
  }

  /* ---------- noise tile to dither the gradients (no banding) ---------- */
  function noiseTile() {
    const c = document.createElement('canvas');
    c.width = c.height = 128;
    const x = c.getContext('2d'), img = x.createImageData(128, 128), r = rng(3);
    for (let i = 0; i < img.data.length; i += 4) {
      const v = r() < 0.5 ? 0 : 255;
      img.data[i] = img.data[i + 1] = img.data[i + 2] = v;
      img.data[i + 3] = 5;
    }
    x.putImageData(img, 0, 0);
    return c;
  }

  /* ======================================================================================== */
  function create(canvas, scene) {
    const ctx = canvas.getContext('2d');
    const W = scene.width, H = scene.height;
    const E = scene.earth, S = scene.sun;
    // a scene may retune moments of the day by name, e.g. { midday: { zen: '#1A63D6' } }
    const keys = scene.tweak
      ? compile(RAW[scene.palette || 'deep'].map(k => Object.assign({}, k, scene.tweak[k.name] || {})))
      : PALETTES[scene.palette || 'deep'];
    const warp = makeWarp(scene.loop || LOOP);
    const D2R = Math.PI / 180;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    let dpr = 1, dots = null, stars = buildStars(W, Math.max(0, E.cy - E.r), scene.stars || 150);
    // Three stacked layers. The soft ones (sky + sun, and the Earth's shading) are painted small and
    // scaled up by the browser, the Earth's one clipped to a crisp circle with CSS. Only the crisp
    // details (stars, dots, the lit edge) are drawn at full resolution, into the page's own canvas.
    const sky = document.createElement('canvas'), sctx = sky.getContext('2d');
    const earth = document.createElement('canvas'), ectx = earth.getContext('2d');
    const band = document.createElement('canvas'), bctx = band.getContext('2d');
    for (const c of [sky, earth]) {
      c.className = 'sky-layer';
      c.setAttribute('aria-hidden', 'true');
      c.style.cssText = 'position:absolute;left:0;top:0;width:' + W + 'px;height:' + H + 'px;pointer-events:none';
      canvas.before(c);
    }
    earth.style.clipPath = 'circle(' + E.r + 'px at ' + E.cx + 'px ' + E.cy + 'px)';
    const noise = noiseTile();
    let noisePattern = null, k = 1, hq = false;
    const lastSoft = { at: -1e9, h: null };

    // reduced motion: hold the sunrise itself (the brand moment) instead of the pre-dawn start
    const firstHour = reduce && !scene.clock && scene.autoplay !== false ? (scene.stillHour || 6.15) : (scene.startHour !== undefined ? scene.startHour : 5.4);
    const state = {
      sec: warp.seconds(firstHour),
      hour: firstHour,
      lon0: E.lon0 * D2R,           // longitude facing the viewer
      tilt: E.tilt * D2R,           // latitude of the point facing the viewer
      spin: (E.spin || 0.35) * D2R, // radians per second the Earth turns on its own
      vel: null,                    // drag inertia (radians per second), decays back to spin
      playing: !reduce && scene.autoplay !== false,
      dragging: false,
      clockDriven: !!scene.clock,   // hour comes from outside (live clock / scrubber)
    };
    const listeners = {};
    function emit(type, detail) { (listeners[type] || []).forEach(f => f(detail)); }

    function sizeLayers() {
      k = hq ? dpr : Math.min(dpr, scene.skyScale || 0.6);
      for (const c of [sky, earth, band]) { c.width = Math.max(1, Math.round(W * k)); c.height = Math.max(1, Math.round(H * k)); }
      lastSoft.h = null;
    }
    function resize() {
      dpr = Math.min(2, window.devicePixelRatio || 1) * (scene.scale || 1);
      canvas.width = Math.round(W * dpr);
      canvas.height = Math.round(H * dpr);
      sizeLayers();
      noisePattern = ctx.createPattern(noise, 'repeat');
    }

    /* the sun's arch: x moves steadily right, y follows a sine, so it rises, peaks and sets */
    function sunAt(h) {
      let s = (((h - 6) % 24) + 24) % 24;          // hours since sunrise, 0..24
      if (s > 18) s -= 24;                          // -6..18
      s /= 12;                                      // day runs 0..1
      const xs = clamp(s, -0.25, 1.25);
      const x = mix(S.x0, S.x2, xs);
      const base = mix(S.y0, S.y2, clamp(s, 0, 1));
      const lift = (S.y0 + S.y2) / 2 - S.y1;
      const e = Math.sin(Math.PI * s);              // elevation -1..1
      const y = base - (e > 0 ? lift * e : (S.below || 260) * e);
      return { x, y, e };
    }

    function limbFoot(x, y) { // nearest point on the Earth's limb to (x, y)
      const dx = x - E.cx, dy = y - E.cy, d = Math.hypot(dx, dy) || 1;
      return { x: E.cx + dx / d * E.r, y: E.cy + dy / d * E.r };
    }

    function drawBand(foot, colors, alpha, spread, thick) {
      // concentric layers of atmosphere around the Earth, masked to fade away from the sun
      const top = Math.max(0, E.cy - E.r - thick - 40);
      bctx.setTransform(k, 0, 0, k, 0, 0);
      bctx.globalCompositeOperation = 'source-over';
      bctx.clearRect(0, 0, W, H);
      const g = bctx.createRadialGradient(E.cx, E.cy, E.r - 1, E.cx, E.cy, E.r + thick);
      const n = colors.length;
      g.addColorStop(0, rgba(colors[0], alpha));
      for (let i = 1; i < n; i++) g.addColorStop(Math.pow(i / n, 1.35), rgba(colors[i], alpha * (1 - 0.25 * i / n)));
      g.addColorStop(1, rgba(colors[n - 1], 0));
      bctx.fillStyle = g;
      bctx.fillRect(0, top, W, H - top);
      bctx.globalCompositeOperation = 'destination-in';
      const m = bctx.createRadialGradient(foot.x, foot.y, 0, foot.x, foot.y, spread);
      m.addColorStop(0, 'rgba(0,0,0,1)');
      m.addColorStop(0.35, 'rgba(0,0,0,0.75)');
      m.addColorStop(0.7, 'rgba(0,0,0,0.25)');
      m.addColorStop(1, 'rgba(0,0,0,0)');
      bctx.fillStyle = m;
      bctx.fillRect(0, top, W, H - top);
      sctx.drawImage(band, 0, 0, W, H);
    }

    function paintSoft(P, sun, foot, horizonY, glowAt) {
      // sky layer: gradient, glow, atmosphere, scrim
      sctx.setTransform(k, 0, 0, k, 0, 0);
      sctx.globalCompositeOperation = 'source-over';
      let g0;
      if (scene.skyMode === 'halo') { // deep sky; the glow is added below as rings around the globe
        g0 = rgba(P.zen);
      } else if (scene.skyMode === 'radial') { // a whole globe: the sky brightens towards its limb all round
        g0 = sctx.createRadialGradient(E.cx, E.cy, E.r, E.cx, E.cy, E.r + (scene.skyReach || 900));
        g0.addColorStop(0, rgba(P.hor));
        g0.addColorStop(1 - (scene.midStop || 0.55), rgba(P.mid));
        g0.addColorStop(1, rgba(P.zen));
      } else {
        g0 = sctx.createLinearGradient(0, 0, 0, Math.max(horizonY + 40, H * 0.6));
        g0.addColorStop(0, rgba(P.zen));
        g0.addColorStop(scene.midStop || 0.55, rgba(P.mid));
        g0.addColorStop(1, rgba(P.hor));
      }
      sctx.fillStyle = g0;
      sctx.fillRect(0, 0, W, H);
      if (scene.skyMode === 'halo') {
        // an atmosphere that hugs the globe: rings centred on the Earth, fading away from the light,
        // so the glow keeps the planet's round shape and the far side of the sky stays deep
        const reach = scene.haloReach || 420;
        bctx.setTransform(k, 0, 0, k, 0, 0);
        bctx.globalCompositeOperation = 'source-over';
        bctx.clearRect(0, 0, W, H);
        const ring = bctx.createRadialGradient(E.cx, E.cy, E.r - 2, E.cx, E.cy, E.r + reach);
        ring.addColorStop(0, rgba(P.hor, 1));
        ring.addColorStop(scene.haloMid || 0.35, rgba(P.mid, 0.85));
        ring.addColorStop(1, rgba(P.mid, 0));
        bctx.fillStyle = ring;
        bctx.fillRect(0, 0, W, H);
        bctx.globalCompositeOperation = 'destination-in';
        const lr = E.r * (scene.haloLight || 1.7);
        const m = bctx.createRadialGradient(foot.x, foot.y, 0, foot.x, foot.y, lr);
        m.addColorStop(0, 'rgba(0,0,0,1)');
        m.addColorStop(0.5, 'rgba(0,0,0,0.7)');
        m.addColorStop(1, 'rgba(0,0,0,0)');
        bctx.fillStyle = m;
        bctx.fillRect(0, 0, W, H);
        sctx.drawImage(band, 0, 0, W, H);
      }
      if (P.glowA > 0.005) { // broad glow around the sun, already visible while it is below the limb
        const gx = glowAt ? glowAt.x : sun.x, gy = glowAt ? glowAt.y : Math.max(sun.y, horizonY - 400);
        const r = P.glowR * (1.15 - 0.3 * clamp(sun.e, 0, 1));
        const g = sctx.createRadialGradient(gx, gy, 0, gx, gy, r);
        g.addColorStop(0, rgba(P.glow, P.glowA));
        g.addColorStop(0.4, rgba(P.glow, P.glowA * 0.45));
        g.addColorStop(1, rgba(P.glow, 0));
        sctx.globalCompositeOperation = 'screen';
        sctx.fillStyle = g;
        sctx.fillRect(0, 0, W, H);
        sctx.globalCompositeOperation = 'source-over';
      }
      const bs = scene.bandScale || 1; // wide cool wings, then the bright layers nearest the sun
      drawBand(foot, P.wing, P.wingA, Math.max(W, 1400) * 0.8 * bs, P.bandH * 0.55 * bs);
      drawBand(foot, P.band, P.bandA, P.spread * bs, P.bandH * bs);
      if (scene.scrim) { // the copy's side stays a little deeper (the sky is darker away from the sun)
        const sc = sctx.createLinearGradient(scene.scrim.x0 || 0, 0, scene.scrim.x1, 0);
        sc.addColorStop(0, rgba(P.zen, scene.scrim.a));
        sc.addColorStop(scene.scrim.hold || 0.55, rgba(P.zen, scene.scrim.a * (scene.scrim.mid || 0.6)));
        sc.addColorStop(1, rgba(P.zen, 0));
        sctx.fillStyle = sc;
        sctx.fillRect(0, 0, W, H);
      }
      if (scene.scrimTop) { // and the top of the sky (where the menu sits) stays deeper, like a real zenith
        const st = sctx.createLinearGradient(0, 0, 0, scene.scrimTop.y1);
        st.addColorStop(0, rgba(P.zen, scene.scrimTop.a));
        st.addColorStop(0.5, rgba(P.zen, scene.scrimTop.a * 0.55));
        st.addColorStop(1, rgba(P.zen, 0));
        sctx.fillStyle = st;
        sctx.fillRect(0, 0, W, scene.scrimTop.y1);
      }
      if (scene.sunDisc !== false && sun.e > -0.08) { // the sun disc and its bloom; the Earth layer hides what is below the limb
        const sr = S.r || 12;
        const bloom = sctx.createRadialGradient(sun.x, sun.y, 0, sun.x, sun.y, sr * 9);
        bloom.addColorStop(0, rgba(P.sun, 0.95));
        bloom.addColorStop(0.11, rgba(P.sun, 0.9));
        bloom.addColorStop(0.16, rgba(P.sunEdge, 0.55));
        bloom.addColorStop(0.4, rgba(P.sunEdge, 0.14));
        bloom.addColorStop(1, rgba(P.sunEdge, 0));
        sctx.fillStyle = bloom;
        sctx.beginPath(); sctx.arc(sun.x, sun.y, sr * 9, 0, Math.PI * 2); sctx.fill();
      }
      // earth layer: body and the warm sheen where the light grazes it (edge is clipped later)
      ectx.setTransform(k, 0, 0, k, 0, 0);
      ectx.clearRect(0, 0, W, H);
      ectx.save();
      ectx.beginPath(); ectx.arc(E.cx, E.cy, E.r + 3, 0, Math.PI * 2);
      const eg = ectx.createLinearGradient(0, horizonY, 0, Math.min(H, horizonY + (E.shade || 260)));
      eg.addColorStop(0, rgba(P.earthTop));
      eg.addColorStop(1, rgba(P.earthBot));
      ectx.fillStyle = eg;
      ectx.fill();
      ectx.clip();
      ectx.translate(foot.x, foot.y);
      ectx.scale(1, 0.32);
      const sh = ectx.createRadialGradient(0, 0, 0, 0, 0, 640);
      sh.addColorStop(0, rgba(P.sheen, P.sheenA));
      sh.addColorStop(1, rgba(P.sheen, 0));
      ectx.fillStyle = sh;
      ectx.fillRect(-1600, -1200, 3200, 2400);
      ectx.restore();
    }

    function render(h, lon0, tilt, force) {
      const P = samplePalette(keys, h);
      const sun = sunAt(h);
      // where the light meets the Earth's edge: follows the sun, or stays put behind the globe
      // (scene.light = { angle: degrees clockwise from the top, depth: how far behind the edge })
      let foot = limbFoot(sun.x, sun.y), glowAt = null;
      if (scene.light) {
        const a = scene.light.angle * D2R, d = E.r - (scene.light.depth || 60);
        foot = { x: E.cx + E.r * Math.sin(a), y: E.cy - E.r * Math.cos(a) };
        glowAt = { x: E.cx + d * Math.sin(a), y: E.cy - d * Math.cos(a) };
      }
      const horizonY = E.cy - E.r;
      const now = performance.now();
      if (force || hq || lastSoft.h === null || Math.abs(h - lastSoft.h) > 0.04 || now - lastSoft.at > (scene.softInterval || 33)) {
        paintSoft(P, sun, foot, horizonY, glowAt);
        lastSoft.at = now; lastSoft.h = h;
      }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.globalCompositeOperation = 'source-over';
      ctx.globalAlpha = 1;
      ctx.clearRect(0, 0, W, H);

      // stars, dimmed near the sun's glow and never in front of the Earth
      if (P.stars > 0.01) {
        ctx.fillStyle = '#FFFFFF';
        for (const st of stars) {
          if (Math.hypot(st.x - E.cx, st.y - E.cy) < E.r + 2) continue;
          const d = Math.hypot(st.x - foot.x, st.y - foot.y);
          const a = st.a * P.stars * smooth(120, 520, d) * smooth(0, 60, horizonY - st.y + 40);
          if (a < 0.02) continue;
          ctx.globalAlpha = a;
          ctx.fillRect(st.x, st.y, st.size, st.size);
        }
        ctx.globalAlpha = 1;
      }

      // the land dots (all on the visible face, so inside the Earth's circle)
      drawLand(P, lon0, tilt, foot);

      // a crisp lit edge on the limb, brightest under the sun
      const rim = ctx.createRadialGradient(foot.x, foot.y, 0, foot.x, foot.y, Math.max(P.spread * 1.2, 500));
      rim.addColorStop(0, rgba(P.band[1], 0.95 * P.bandA));
      rim.addColorStop(0.45, rgba(P.band[2], 0.4 * P.bandA));
      rim.addColorStop(1, rgba(P.wing[0], 0.18));
      ctx.strokeStyle = rim;
      ctx.lineWidth = 1.4;
      ctx.beginPath(); ctx.arc(E.cx, E.cy, E.r - 0.5, 0, Math.PI * 2); ctx.stroke();

      return { palette: P, sun };
    }

    const BUCKETS = 10;
    const buckets = [];
    for (let i = 0; i < BUCKETS * 2; i++) buckets.push([]);
    function drawLand(P, lon0, tilt, foot) {
      if (!dots) return;
      const sl0 = Math.sin(lon0), cl0 = Math.cos(lon0), st = Math.sin(tilt), ct = Math.cos(tilt);
      const R = E.r, cx = E.cx, cy = E.cy, size = E.dot || 1.2;
      const fadeX = E.fadeX; // optional: hide dots left of this x (text sits there)
      for (const b of buckets) b.length = 0;
      for (let i = 0; i < dots.n; i++) {
        const sinD = dots.so[i] * cl0 - dots.co[i] * sl0;   // sin(lon - lon0)
        const cosD = dots.co[i] * cl0 + dots.so[i] * sl0;   // cos(lon - lon0)
        const z1 = dots.cl[i] * cosD;
        const z = dots.sl[i] * st + z1 * ct;
        if (z <= 0.02) continue;
        const y = cy - R * (dots.sl[i] * ct - z1 * st);
        if (y > H + 4 || y < cy - R - 2) continue;
        const x = cx + R * dots.cl[i] * sinD;
        if (x < -4 || x > W + 4) continue;
        let a = P.landA * (E.landBoost || 1) * smooth(0.02, 0.3, z);
        let lit = P.litA * (1 - smooth(0, 520, Math.hypot(x - foot.x, (y - foot.y) * 1.6))) * smooth(0.02, 0.2, z);
        if (fadeX) { const f = smooth(fadeX[0], fadeX[1], x); a *= f; lit *= f; }
        const useLit = lit > a;
        const v = useLit ? lit : a;
        if (v < 0.015) continue;
        const k = Math.min(BUCKETS - 1, Math.floor(v / 0.6 * BUCKETS));
        buckets[(useLit ? BUCKETS : 0) + k].push(x, y, z);
      }
      for (let j = 0; j < BUCKETS * 2; j++) {
        const list = buckets[j];
        if (!list.length) continue;
        const isLit = j >= BUCKETS, k = j % BUCKETS;
        ctx.fillStyle = rgba(isLit ? P.lit : P.land, ((k + 0.5) / BUCKETS) * 0.6);
        ctx.beginPath();
        for (let i = 0; i < list.length; i += 3) {
          const z = list[i + 2], w = size * 2 * (0.55 + 0.45 * z), hgt = Math.max(0.7, size * 2 * Math.max(0.35, z));
          ctx.rect(list[i] - w / 2, list[i + 1] - hgt / 2, w, hgt);
        }
        ctx.fill();
      }
    }

    /* ---------- interaction: drag the Earth to spin it (and tilt it, for the globe) ---------- */
    let last = null, samples = [];
    function onEarth(ev) {
      const r = canvas.getBoundingClientRect();
      const x = (ev.clientX - r.left) * W / r.width, y = (ev.clientY - r.top) * H / r.height;
      return { x, y, inside: Math.hypot(x - E.cx, y - E.cy) < E.r + (E.grabPad || 0) };
    }
    if (scene.drag !== false) {
      canvas.addEventListener('pointerdown', ev => {
        const p = onEarth(ev);
        if (!p.inside) return;
        state.dragging = true; state.vel = 0; last = p; samples = [];
        canvas.setPointerCapture(ev.pointerId);
        canvas.style.cursor = 'grabbing';
        emit('interact');
      });
      canvas.addEventListener('pointermove', ev => {
        const p = onEarth(ev);
        if (!state.dragging) { canvas.style.cursor = p.inside ? 'grab' : ''; return; }
        const k = E.dragScale || 1;
        const dLon = -(p.x - last.x) / (E.r * k);
        state.lon0 += dLon;
        if (E.tiltRange) state.tilt = clamp(state.tilt + (p.y - last.y) / E.r, (E.tilt - E.tiltRange) * D2R, (E.tilt + E.tiltRange) * D2R);
        samples.push({ t: performance.now(), d: dLon });
        if (samples.length > 6) samples.shift();
        last = p;
        if (!state.playing) draw();
      });
      const end = ev => {
        if (!state.dragging) return;
        state.dragging = false;
        canvas.style.cursor = onEarth(ev).inside ? 'grab' : '';
        const span = samples.length > 1 ? (samples[samples.length - 1].t - samples[0].t) / 1000 : 0;
        const sum = samples.slice(1).reduce((s, x) => s + x.d, 0);
        state.vel = span > 0.01 ? clamp(sum / span, -3, 3) : 0;
        if (!state.playing) coast();
      };
      canvas.addEventListener('pointerup', end);
      canvas.addEventListener('pointercancel', end);
    }

    /* ---------- loop ---------- */
    let raf = 0, prev = 0, visible = true, coastRaf = 0;
    function tick(now) {
      raf = 0;
      if (!state.playing) return;
      const dt = prev ? Math.min(0.1, (now - prev) / 1000) : 0;
      prev = now;
      advance(dt);
      draw();
      if (state.playing && visible) raf = requestAnimationFrame(tick);
    }
    function advance(dt) {
      if (!state.clockDriven) {
        state.sec += dt;
        state.hour = warp.hour(state.sec);
      }
      if (!state.dragging) {
        if (state.vel !== null) {
          state.vel = state.spin + (state.vel - state.spin) * Math.exp(-dt / 1.1);
          if (Math.abs(state.vel - state.spin) < 1e-4) state.vel = null;
        }
        state.lon0 -= (state.vel !== null ? state.vel : state.spin) * dt;
        if (E.tiltRange) state.tilt += (E.tilt * D2R - state.tilt) * (1 - Math.exp(-dt / 2.5));
      }
    }
    function coast() { // after a drag while paused: let the inertia play out, then stop
      cancelAnimationFrame(coastRaf);
      let p = 0;
      const step = now => {
        const dt = p ? Math.min(0.1, (now - p) / 1000) : 0;
        p = now;
        if (state.playing || state.vel === null) return;
        state.vel *= Math.exp(-dt / 0.9);
        state.lon0 -= state.vel * dt;
        if (Math.abs(state.vel) < 0.002) { state.vel = null; draw(); return; }
        draw();
        coastRaf = requestAnimationFrame(step);
      };
      coastRaf = requestAnimationFrame(step);
    }
    let lastPhase = '';
    function draw(force) {
      const out = render(state.hour, state.lon0, state.tilt, force);
      const ph = phaseOf(state.hour);
      emit('frame', { hour: state.hour, sun: out.sun, lon0: state.lon0, tilt: state.tilt });
      if (ph !== lastPhase) { lastPhase = ph; emit('phase', { name: ph, hour: state.hour }); }
    }
    function start() { if (!raf && visible) { prev = 0; raf = requestAnimationFrame(tick); } }

    if ('IntersectionObserver' in window) {
      new IntersectionObserver(es => {
        visible = es[0].isIntersecting;
        if (visible && state.playing) start();
      }).observe(canvas);
    }
    document.addEventListener('visibilitychange', () => {
      visible = !document.hidden;
      if (visible && state.playing) start();
    });
    window.addEventListener('resize', () => { resize(); draw(true); });

    const api = {
      scene, state, phaseOf, sunAt, hourAt: sec => warp.hour(sec), period: warp.period,
      on(type, f) { (listeners[type] = listeners[type] || []).push(f); return api; },
      play() { state.playing = true; start(); emit('play', true); },
      pause() { state.playing = false; emit('play', false); },
      toggle() { state.playing ? api.pause() : api.play(); },
      setHour(h) { state.hour = ((h % 24) + 24) % 24; state.sec = warp.seconds(state.hour); draw(true); },
      snapshot(type, quality) {
        const out = document.createElement('canvas');
        out.width = canvas.width; out.height = canvas.height;
        const o = out.getContext('2d');
        o.drawImage(sky, 0, 0, out.width, out.height);
        o.save();
        o.scale(dpr, dpr);
        o.beginPath(); o.arc(E.cx, E.cy, E.r, 0, Math.PI * 2); o.clip();
        o.drawImage(earth, 0, 0, W, H);
        o.restore();
        o.drawImage(canvas, 0, 0);
        o.fillStyle = o.createPattern(noise, 'repeat');
        o.fillRect(0, 0, out.width, out.height);
        return out.toDataURL(type || 'image/jpeg', quality || 0.9);
      },
      setQuality(q) { hq = q === 'hq'; sizeLayers(); if (grain) grain.style.display = hq ? 'none' : ''; draw(true); },
      project(latDeg, lonDeg) { // screen position of a place on the Earth, z > 0 when facing us
        const la = latDeg * D2R, d = lonDeg * D2R - state.lon0;
        const z1 = Math.cos(la) * Math.cos(d), st = Math.sin(state.tilt), ct = Math.cos(state.tilt);
        return { x: E.cx + E.r * Math.cos(la) * Math.sin(d), y: E.cy - E.r * (Math.sin(la) * ct - z1 * st), z: Math.sin(la) * st + z1 * ct };
      },
      renderAt(h, lonDeg, tiltDeg) {
        state.hour = h;
        if (lonDeg !== undefined) state.lon0 = lonDeg * D2R;
        if (tiltDeg !== undefined) state.tilt = tiltDeg * D2R;
        draw(true);
      },
      ready: null,
    };

    // film-grain layer over the canvas: dithers the gradients without costing a canvas pass
    let grain = null;
    if (scene.grain !== false) {
      grain = document.createElement('div');
      grain.className = 'sky-grain';
      grain.setAttribute('aria-hidden', 'true');
      grain.style.cssText = 'position:absolute;left:0;top:0;width:' + W + 'px;height:' + H + 'px;pointer-events:none;background-image:url(' + noise.toDataURL() + ')';
      canvas.after(grain);
    }

    resize();
    api.ready = loadMask(scene.mask).then(mask => {
      dots = buildDots(mask, E.spacing || 0.5, E.latBand ? E.latBand[0] : -60, E.latBand ? E.latBand[1] : 80);
      draw(true);
      if (state.playing) start();
      return api;
    });
    draw();
    return api;
  }

  window.Sunrise = { create, phaseOf, css: rgba, palettes: { DEEP }, samplePalette: (name, h) => samplePalette(PALETTES[name], h) };
})();
