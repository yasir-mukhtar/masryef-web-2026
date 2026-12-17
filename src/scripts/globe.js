/* Orbit globe engine, skin B: a light, dotted Earth that turns slowly, with two orbits and the
   flight arcs between the offices. The sun behind it is HTML (HeroGlobe.astro), so this canvas
   only draws what sits in front of the sun: the back halves of the orbits, the globe and its dots,
   the flight arcs, then the front halves of the orbits and their satellites.

   The scene numbers are written for a 1440 x 860 design frame; scene.layout(width, height) places
   the globe in the real canvas ({ cx, cy, r } in CSS px) and everything is drawn through that
   mapping. The globe can be dragged to turn and tilt it.

   No dependencies. Usage:
     const globe = createGlobe(canvas, scene);
     globe.play(); globe.pause(); globe.on('frame' | 'interact', fn);
     globe.project(lat, lon); globe.geometry(); globe.size(); globe.setFlights([...]);
*/

import { buildDots, maskFromImage } from './globe-dots.js';

const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const smooth = (e0, e1, x) => {
  const t = clamp((x - e0) / (e1 - e0), 0, 1);
  return t * t * (3 - 2 * t);
};
const D2R = Math.PI / 180;

/* ---------- land: dots on a sphere, sampled from a 1-bit equirectangular mask ---------- */
// One load per mask and set of spacings, shared by every globe on the page. The mask is fetched
// here (so a <link rel="preload" as="fetch"> in the page can start it early) and read in a worker;
// browsers without OffscreenCanvas in workers read it on the page instead.
const dotSets = new Map();
function loadDots(src, specs) {
  const key = src + JSON.stringify(specs);
  if (!dotSets.has(key)) {
    const viaPage = () =>
      new Promise((resolve, reject) => {
        const img = new Image();
        img.onload = () => {
          const mask = maskFromImage(img, document.createElement('canvas'));
          resolve(specs.map((p) => buildDots(mask, ...p)));
        };
        img.onerror = reject;
        img.src = src;
      });
    const viaWorker = () =>
      fetch(src)
        .then((r) => {
          if (!r.ok) throw new Error(`${src}: ${r.status}`);
          return r.blob();
        })
        .then(
          (blob) =>
            new Promise((resolve, reject) => {
              const w = new Worker(new URL('./globe-dots.worker.js', import.meta.url), { type: 'module' });
              w.onmessage = (e) => {
                w.terminate();
                if (e.data.error) reject(new Error(e.data.error));
                else resolve(e.data.sets);
              };
              w.onerror = (e) => {
                w.terminate();
                reject(e);
              };
              w.postMessage({ blob, specs });
            }),
        );
    const canWork = typeof Worker !== 'undefined' && typeof OffscreenCanvas !== 'undefined' && 'createImageBitmap' in window;
    dotSets.set(key, canWork ? viaWorker().catch(viaPage) : viaPage());
  }
  return dotSets.get(key);
}

/* a point on the unit sphere, turned so lon0 faces the viewer and tilted by tilt:
   returns [x, y, z] with y up and z towards the viewer */
function turn(lat, lon, lon0, tilt) {
  const d = lon - lon0;
  const z1 = Math.cos(lat) * Math.cos(d);
  const st = Math.sin(tilt),
    ct = Math.cos(tilt);
  return [Math.cos(lat) * Math.sin(d), Math.sin(lat) * ct - z1 * st, Math.sin(lat) * st + z1 * ct];
}

/* ======================================================================================== */
export function createGlobe(canvas, scene) {
  const host = canvas.parentElement;
  const ctx = canvas.getContext('2d');
  const E = scene.earth;
  const BASE_W = scene.width || 1440,
    BASE_H = scene.height || 860;
  const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const pal = scene.palette;

  let VW = 1,
    VH = 1,
    s = 1,
    ox = 0,
    oy = 0,
    dpr = 1;
  const view = { x0: 0, y0: 0, x1: BASE_W, y1: BASE_H, w: BASE_W, h: BASE_H };
  let land = null,
    sea = null;

  const state = {
    lon0: E.lon0 * D2R, // longitude facing the viewer
    tilt: E.tilt * D2R, // latitude of the point facing the viewer
    spin: (E.spin || 0.35) * D2R, // radians per second the Earth turns on its own
    vel: null, // drag inertia (radians per second, same sign as spin), decays back to spin
    playing: !reduce && scene.autoplay !== false,
    dragging: false,
    t: scene.t0 || 0, // seconds, for the satellites and the flights
  };
  const listeners = {};
  const emit = (type, detail) => (listeners[type] || []).forEach((f) => f(detail));

  function measure() {
    const r = host.getBoundingClientRect();
    VW = Math.max(1, r.width);
    VH = Math.max(1, r.height);
    const g = scene.layout ? scene.layout(VW, VH) : { cx: E.cx, cy: E.cy, r: E.r };
    s = g.r / E.r;
    ox = g.cx - E.cx * s;
    oy = g.cy - E.cy * s;
    view.x0 = -ox / s;
    view.y0 = -oy / s;
    view.x1 = (VW - ox) / s;
    view.y1 = (VH - oy) / s;
    view.w = view.x1 - view.x0;
    view.h = view.y1 - view.y0;
    dpr = Math.min(2, window.devicePixelRatio || 1);
    canvas.width = Math.round(VW * dpr);
    canvas.height = Math.round(VH * dpr);
  }

  // where the light comes from: degrees clockwise from the top of the globe
  const la = (scene.light || 34) * D2R;
  const foot = { x: E.cx + E.r * Math.sin(la), y: E.cy - E.r * Math.cos(la) };

  /* ---------- orbits: tilted circles round the globe, each with a satellite ---------- */
  function orbitPoint(o, a) {
    // a circle of radius o.r (in globe radii) in a plane tipped by o.inc, then rolled by o.roll
    const x = Math.cos(a) * o.r,
      y0 = Math.sin(a) * o.r;
    const y = y0 * Math.cos(o.inc * D2R),
      z = y0 * Math.sin(o.inc * D2R);
    const cr = Math.cos(o.roll * D2R),
      sr = Math.sin(o.roll * D2R);
    return [x * cr - y * sr, x * sr + y * cr, z];
  }
  function drawOrbits(front) {
    for (const o of scene.orbits || []) {
      const N = 160;
      ctx.beginPath();
      let pen = false;
      for (let i = 0; i <= N; i++) {
        const p = orbitPoint(o, (i / N) * Math.PI * 2);
        const isFront = p[2] >= 0;
        const x = E.cx + p[0] * E.r,
          y = E.cy - p[1] * E.r;
        if (isFront === front) {
          if (!pen) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
          pen = true;
        } else pen = false;
      }
      ctx.setLineDash(o.dash ? o.dash.map((d) => d / s) : []);
      ctx.strokeStyle = front ? o.color : o.colorBack || o.color;
      ctx.lineWidth = (o.width || 1.2) / s;
      ctx.stroke();
      ctx.setLineDash([]);
      // the satellite
      const a = o.phase + state.t * o.speed;
      const p = orbitPoint(o, a);
      if (p[2] >= 0 !== front) continue;
      const x = E.cx + p[0] * E.r,
        y = E.cy - p[1] * E.r,
        rad = (o.sat || 5) / s;
      ctx.beginPath();
      ctx.arc(x, y, rad + 2.2 / s, 0, Math.PI * 2);
      ctx.fillStyle = '#FFFFFF';
      ctx.fill();
      ctx.beginPath();
      ctx.arc(x, y, rad, 0, Math.PI * 2);
      ctx.fillStyle = o.satColor || o.color;
      ctx.fill();
    }
  }

  /* ---------- flights: great-circle arcs lifted off the surface, with a travelling dot ---------- */
  function flightPoint(f, t) {
    const a = f.a,
      b = f.b; // unit vectors in Earth coordinates
    const dot = clamp(a[0] * b[0] + a[1] * b[1] + a[2] * b[2], -1, 1);
    const om = Math.acos(dot),
      so = Math.sin(om) || 1;
    const ka = Math.sin((1 - t) * om) / so,
      kb = Math.sin(t * om) / so;
    const lift = 1 + (f.lift || 0.14) * Math.sin(Math.PI * t);
    const v = [(a[0] * ka + b[0] * kb) * lift, (a[1] * ka + b[1] * kb) * lift, (a[2] * ka + b[2] * kb) * lift];
    // Earth coordinates -> lat/lon -> turned view
    const r = Math.hypot(v[0], v[1], v[2]);
    const lat = Math.asin(v[1] / r),
      lon = Math.atan2(v[0], v[2]);
    const q = turn(lat, lon, state.lon0, state.tilt);
    return [q[0] * r, q[1] * r, q[2] * r];
  }
  const prepFlight = (f) => {
    const vec = ([lat, lon]) => [Math.cos(lat * D2R) * Math.sin(lon * D2R), Math.sin(lat * D2R), Math.cos(lat * D2R) * Math.cos(lon * D2R)];
    return { ...f, a: vec(f.from), b: vec(f.to) };
  };
  // a scene can swap its flights later (api.setFlights), e.g. to show only the routes it is about
  let flights = (scene.flights || []).map(prepFlight);
  // a lifted point is visible when it faces us or stands clear of the globe's disc
  const seen = (p) => p[2] > 0 || Math.hypot(p[0], p[1]) > 1.002;
  function drawFlights() {
    for (const f of flights) {
      const N = 64,
        pts = [];
      for (let i = 0; i <= N; i++) pts.push(flightPoint(f, i / N));
      ctx.setLineDash([5 / s, 6 / s]);
      ctx.lineDashOffset = (-state.t * 14) / s;
      ctx.strokeStyle = pal.flight;
      ctx.lineWidth = 1.6 / s;
      ctx.beginPath();
      let pen = false;
      for (const p of pts) {
        const x = E.cx + p[0] * E.r,
          y = E.cy - p[1] * E.r;
        if (seen(p)) {
          if (!pen) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
          pen = true;
        } else pen = false;
      }
      ctx.stroke();
      ctx.setLineDash([]);
      // the plane: a dot that flies the arc and rests at each end
      const cycle = f.every || 5,
        u = (((state.t + (f.offset || 0)) % cycle) + cycle) % cycle / cycle;
      const k = smooth(0.08, 0.92, u);
      const p = flightPoint(f, k);
      if (!seen(p)) continue;
      const x = E.cx + p[0] * E.r,
        y = E.cy - p[1] * E.r;
      if (pal.planeGlow !== false) {
        const glow = ctx.createRadialGradient(x, y, 0, x, y, 14 / s);
        glow.addColorStop(0, 'rgba(255, 196, 107, 0.75)');
        glow.addColorStop(1, 'rgba(255, 196, 107, 0)');
        ctx.fillStyle = glow;
        ctx.fillRect(x - 14 / s, y - 14 / s, 28 / s, 28 / s);
      }
      ctx.beginPath();
      ctx.arc(x, y, 3.4 / s, 0, Math.PI * 2);
      ctx.fillStyle = pal.flight;
      ctx.fill();
    }
  }

  /* ---------- the globe ---------- */
  const BUCKETS = 8;
  const buckets = [];
  for (let i = 0; i < BUCKETS * 3; i++) buckets.push([]);
  function drawDots(dots, kind, size) {
    if (!dots) return;
    const sl0 = Math.sin(state.lon0),
      cl0 = Math.cos(state.lon0),
      st = Math.sin(state.tilt),
      ct = Math.cos(state.tilt);
    const R = E.r,
      cx = E.cx,
      cy = E.cy;
    const base = kind === 'sea' ? 0 : BUCKETS,
      maxA = kind === 'sea' ? pal.seaA : pal.landA;
    for (let j = 0; j < BUCKETS * 3; j++) buckets[j].length = 0;
    for (let i = 0; i < dots.n; i++) {
      const sinD = dots.so[i] * cl0 - dots.co[i] * sl0;
      const cosD = dots.co[i] * cl0 + dots.so[i] * sl0;
      const z1 = dots.cl[i] * cosD;
      const z = dots.sl[i] * st + z1 * ct;
      if (z <= 0.02) continue;
      const y = cy - R * (dots.sl[i] * ct - z1 * st);
      if (y > view.y1 + 4 || y < view.y0 - 4) continue;
      const x = cx + R * dots.cl[i] * sinD;
      if (x < view.x0 - 4 || x > view.x1 + 4) continue;
      const a = maxA * smooth(0.02, 0.45, z);
      // dots near the light turn gold
      const lit = kind === 'land' && Math.hypot(x - foot.x, (y - foot.y) * 1.4) < pal.litR * (0.75 + 0.25 * z);
      const b = Math.min(BUCKETS - 1, Math.floor((a / maxA) * BUCKETS));
      buckets[(lit ? 2 * BUCKETS : base) + b].push(x, y, z);
    }
    const color = kind === 'sea' ? pal.sea : pal.land;
    for (let j = 0; j < BUCKETS * 3; j++) {
      const list = buckets[j];
      if (!list.length) continue;
      const isLit = j >= 2 * BUCKETS,
        b = j % BUCKETS;
      ctx.fillStyle = isLit ? pal.lit : color;
      ctx.globalAlpha = ((b + 0.5) / BUCKETS) * maxA;
      ctx.beginPath();
      for (let i = 0; i < list.length; i += 3) {
        const z = list[i + 2],
          w = size * 2 * (0.55 + 0.45 * z),
          h = Math.max(0.7, size * 2 * Math.max(0.35, z));
        // round dots: the arc's family, not the night globe's squares
        ctx.moveTo(list[i] + w / 2, list[i + 1]);
        ctx.ellipse(list[i], list[i + 1], w / 2, h / 2, 0, 0, Math.PI * 2);
      }
      ctx.fill();
    }
    ctx.globalAlpha = 1;
  }

  function render() {
    ctx.setTransform(dpr * s, 0, 0, dpr * s, dpr * ox, dpr * oy);
    ctx.clearRect(view.x0, view.y0, view.w, view.h);
    const { cx, cy, r: R } = E;

    // a warm haze round the planet (a scene without pal.haze keeps a crisp edge)
    if (pal.haze) {
      const haze = ctx.createRadialGradient(cx, cy, R * 0.98, cx, cy, R * 1.42);
      haze.addColorStop(0, pal.haze);
      haze.addColorStop(1, 'rgba(255, 223, 196, 0)');
      ctx.fillStyle = haze;
      ctx.beginPath();
      ctx.arc(cx, cy, R * 1.42, 0, Math.PI * 2);
      ctx.fill();
    }

    drawOrbits(false);

    // the body: white where the light falls, warming to peach on the far side
    const lx = cx + (foot.x - cx) * 0.55,
      ly = cy + (foot.y - cy) * 0.55;
    const body = ctx.createRadialGradient(lx, ly, R * 0.05, lx, ly, R * 1.75);
    pal.body.forEach(([o, c]) => body.addColorStop(o, c));
    ctx.beginPath();
    ctx.arc(cx, cy, R, 0, Math.PI * 2);
    ctx.fillStyle = body;
    ctx.fill();

    drawDots(sea, 'sea', E.seaDot || 1.1);
    drawDots(land, 'land', E.dot || 1.5);

    // the rim: a hairline, brightest under the light
    const rim = ctx.createRadialGradient(foot.x, foot.y, 0, foot.x, foot.y, R * 1.6);
    rim.addColorStop(0, pal.rimLit);
    rim.addColorStop(0.5, pal.rim);
    rim.addColorStop(1, pal.rim);
    ctx.strokeStyle = rim;
    ctx.lineWidth = 1.6 / s;
    ctx.beginPath();
    ctx.arc(cx, cy, R - 0.6 / s, 0, Math.PI * 2);
    ctx.stroke();

    drawFlights();
    drawOrbits(true);
  }

  /* ---------- interaction: drag the globe to turn and tilt it ---------- */
  // Signs: a drag adds to lon0 (dragging right lowers it, so the face follows the hand), while
  // the clock subtracts spin and vel from it. A positive vel or spin therefore turns the face to
  // the right, like a drag to the right.
  let last = null,
    dragLon = 0, // how far this drag has turned the globe so far (radians, lon0's sign)
    samples = [], // { t, lon }: dragLon at each move, stamped with the event's own time
    lastDir = 0; // the way the hand was last going: +1 right, -1 left, 0 not moved yet
  function onEarth(ev) {
    const r = canvas.getBoundingClientRect();
    const x = (ev.clientX - r.left - ox) / s,
      y = (ev.clientY - r.top - oy) / s;
    return { x, y, inside: Math.hypot(x - E.cx, y - E.cy) < E.r + (E.grabPad || 0) };
  }
  canvas.addEventListener('pointerdown', (ev) => {
    const p = onEarth(ev);
    if (!p.inside) return;
    state.dragging = true;
    state.vel = 0;
    last = p;
    dragLon = 0;
    samples = [{ t: ev.timeStamp, lon: 0 }];
    lastDir = 0;
    canvas.setPointerCapture(ev.pointerId);
    canvas.style.cursor = 'grabbing';
    emit('interact');
  });
  canvas.addEventListener('pointermove', (ev) => {
    const p = onEarth(ev);
    if (!state.dragging) {
      canvas.style.cursor = p.inside ? 'grab' : '';
      return;
    }
    const dx = p.x - last.x,
      dLon = -dx / E.r;
    state.lon0 += dLon;
    dragLon += dLon;
    if (Math.abs(dx) > 0.5) lastDir = Math.sign(dx);
    if (E.tiltRange) state.tilt = clamp(state.tilt + (p.y - last.y) / E.r, (E.tilt - E.tiltRange) * D2R, (E.tilt + E.tiltRange) * D2R);
    // the event's own time, not the time it is handled: on a busy phone moves arrive late and
    // in bunches, and timing them on arrival would make a flick look still or far too fast
    samples.push({ t: ev.timeStamp, lon: dragLon });
    while (samples.length > 2 && ev.timeStamp - samples[0].t > 300) samples.shift();
    last = p;
    if (!state.playing) draw();
  });
  const end = (ev) => {
    if (!state.dragging) return;
    state.dragging = false;
    canvas.style.cursor = onEarth(ev).inside ? 'grab' : '';
    let v = 0;
    if (ev.type === 'pointerup' && lastDir) {
      // the flick: how fast the hand was going over the last ~100ms before letting go. A hand
      // that stopped first throws nothing. With sparse moves, the one before the window is used.
      const tEnd = ev.timeStamp,
        b = samples[samples.length - 1];
      if (tEnd - b.t < 100) {
        let i = samples.findIndex((x) => tEnd - x.t < 100);
        if (i === samples.length - 1 && i > 0) i--;
        const a = samples[i],
          span = (b.t - a.t) / 1000;
        if (span > 0.004) v = clamp(-(b.lon - a.lon) / span, -3, 3);
      }
      // After a drag the globe always goes on the way the hand went: its own turn takes that
      // direction too, so a thrown globe slows to its usual speed and a gently placed one picks
      // its usual speed up again, both without turning back.
      if (Math.sign(v) === -lastDir) v = 0;
      state.spin = lastDir * Math.abs(state.spin);
    }
    state.vel = v;
    if (!state.playing) coast();
  };
  canvas.addEventListener('pointerup', end);
  canvas.addEventListener('pointercancel', end);

  /* ---------- loop ---------- */
  let raf = 0,
    prev = 0,
    visible = true,
    coastRaf = 0;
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
    state.t += dt;
    if (!state.dragging) {
      if (state.vel !== null) {
        state.vel = state.spin + (state.vel - state.spin) * Math.exp(-dt / 1.1);
        if (Math.abs(state.vel - state.spin) < 1e-4) state.vel = null;
      }
      state.lon0 -= (state.vel !== null ? state.vel : state.spin) * dt;
      // an optional slow sway back and forth (E.sway: { amp: degrees, period: seconds }), so the
      // places a scene pins stay in view instead of turning away
      if (E.sway) {
        const w = (2 * Math.PI) / E.sway.period;
        state.lon0 += E.sway.amp * D2R * (Math.sin(w * state.t) - Math.sin(w * (state.t - dt)));
      }
      if (E.tiltRange) state.tilt += (E.tilt * D2R - state.tilt) * (1 - Math.exp(-dt / 2.5));
    }
  }
  function coast() {
    // after a drag while still: let the inertia play out, then stop
    cancelAnimationFrame(coastRaf);
    let p = 0;
    const step = (now) => {
      const dt = p ? Math.min(0.1, (now - p) / 1000) : 0;
      p = now;
      if (state.playing || state.vel === null) return;
      state.vel *= Math.exp(-dt / 0.9);
      state.lon0 -= state.vel * dt;
      if (Math.abs(state.vel) < 0.002) {
        state.vel = null;
        draw();
        return;
      }
      draw();
      coastRaf = requestAnimationFrame(step);
    };
    coastRaf = requestAnimationFrame(step);
  }
  function draw() {
    render();
    emit('frame', { lon0: state.lon0, tilt: state.tilt });
  }
  function start() {
    if (!raf && visible) {
      prev = 0;
      raf = requestAnimationFrame(tick);
    }
  }

  if ('IntersectionObserver' in window) {
    new IntersectionObserver((es) => {
      visible = es[0].isIntersecting;
      if (visible && state.playing) start();
    }).observe(canvas);
  }
  document.addEventListener('visibilitychange', () => {
    visible = !document.hidden;
    if (visible && state.playing) start();
  });
  let resizeRaf = 0;
  new ResizeObserver(() => {
    cancelAnimationFrame(resizeRaf);
    resizeRaf = requestAnimationFrame(() => {
      measure();
      draw();
    });
  }).observe(host);

  const api = {
    scene,
    state,
    on(type, f) {
      (listeners[type] = listeners[type] || []).push(f);
      return api;
    },
    play() {
      state.playing = true;
      start();
    },
    pause() {
      state.playing = false;
    },
    size() {
      return { width: VW, height: VH };
    },
    geometry() {
      // the globe in the canvas (CSS px) and how it is turned, for scenes that continue it
      return { cx: E.cx * s + ox, cy: E.cy * s + oy, r: E.r * s, scale: s, lon0: state.lon0, tilt: state.tilt, light: la };
    },
    project(latDeg, lonDeg) {
      // where a place on the Earth sits in the canvas (CSS px); z > 0 when it faces us
      const q = turn(latDeg * D2R, lonDeg * D2R, state.lon0, state.tilt);
      return { x: (E.cx + E.r * q[0]) * s + ox, y: (E.cy - E.r * q[1]) * s + oy, z: q[2] };
    },
    redraw: () => draw(),
    setFlights(list) {
      flights = (list || []).map(prepFlight);
      draw();
    },
    ready: null,
  };

  measure();
  const band = E.latBand || [-60, 80];
  api.ready = loadDots(scene.mask, [
    [E.spacing || 1.05, band[0], band[1], true],
    [E.seaSpacing || 2.4, -80, 82, false],
  ]).then(([l, sv]) => {
    land = l;
    sea = sv;
    draw();
    if (state.playing) start();
    return api;
  });
  draw();
  return api;
}
