/* The logo's arc, drawn as geometry (polish rules, docs/09): a lens between two circles, thick in
   the middle and pointed at both ends. It lies on the edge of the circle it belongs to (the globe,
   the sun) and repeats outwards in lighter steps. Used by the hero (src/scripts/polish/hero.js),
   the arc groups (src/components/polish/Arcs.astro, src/scripts/polish/arcs.js) and anything else
   that draws the arc. Pure functions, so they run at build time and in the browser alike. */

/* The lens between the circle of radius rho round (cx, cy) and a second circle through its two tips
   that bulges out by t at the middle. phi is the middle's direction (radians, clockwise from the
   top) and half is half the span (radians). Returns the SVG path and the tips' x positions. */
export function lens(cx, cy, rho, t, phi, half) {
  const at = (a) => [cx + rho * Math.sin(a), cy - rho * Math.cos(a)];
  const [ax, ay] = at(phi - half),
    [bx, by] = at(phi + half);
  if (t < 0.01) return { d: '', ax, bx };
  // the outer circle's centre sits on the line from c through the middle, k from c
  const k = (2 * rho * t + t * t) / (2 * (rho * (1 - Math.cos(half)) + t));
  const R = rho + t - k;
  const f = (n) => n.toFixed(2);
  return {
    d: `M${f(ax)} ${f(ay)}A${f(rho)} ${f(rho)} 0 0 1 ${f(bx)} ${f(by)}A${f(R)} ${f(R)} 0 0 0 ${f(ax)} ${f(ay)}Z`,
    ax,
    bx,
  };
}

/* An arc group: arcs stacked outwards from a circle. Each arc is { gap, t, span } in units of the
   circle's radius (gap before it, thickness at its middle) and degrees (half its span); progress
   (0..1 per arc, default 1) grows each one from its middle as it draws. */
export function arcGroup({ cx, cy, r }, arcs, light = 0, progress = []) {
  const D = Math.PI / 180;
  let rho = r;
  return arcs.map((a, i) => {
    rho += a.gap * r;
    const p = progress[i] ?? 1;
    const e = p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; // the draw curve
    const out = lens(cx, cy, rho, a.t * r * e, light * D, a.span * D * (0.35 + 0.65 * e));
    rho += a.t * r;
    return out;
  });
}
