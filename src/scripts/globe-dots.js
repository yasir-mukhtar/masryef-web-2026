/* Land and sea dots for the globe (src/scripts/globe.js), sampled from a 1-bit equirectangular
   mask. The mask is 3600 x 1400 px, so reading its pixels takes a phone a good half second; this
   is done in a worker (globe-dots.worker.js) where the browser allows it, so the page and the
   globe keep moving and answering the hand while it loads. */

const D2R = Math.PI / 180;
export const MASK_LAT_TOP = 80,
  MASK_LAT_BOTTOM = -60;

// the mask's pixels from its decoded image (an ImageBitmap or an <img>), one byte per pixel
export function maskFromImage(img, canvas) {
  const w = img.width || img.naturalWidth,
    h = img.height || img.naturalHeight;
  canvas.width = w;
  canvas.height = h;
  const x = canvas.getContext('2d', { willReadFrequently: true });
  x.drawImage(img, 0, 0);
  const data = x.getImageData(0, 0, w, h).data;
  const bits = new Uint8Array(w * h);
  for (let i = 0; i < bits.length; i++) bits[i] = data[i * 4] > 127 ? 1 : 0;
  return { w, h, bits };
}

// land = true keeps the dots on land, false keeps the sea (for the faint grid on the oceans)
export function buildDots(mask, spacing, latMin, latMax, land = true) {
  const out = [];
  let row = 0;
  for (let lat = latMax; lat >= latMin; lat -= spacing, row++) {
    const step = spacing / Math.max(0.25, Math.cos(lat * D2R));
    const inMask = lat <= MASK_LAT_TOP && lat >= MASK_LAT_BOTTOM;
    const py = Math.floor(((MASK_LAT_TOP - lat) / (MASK_LAT_TOP - MASK_LAT_BOTTOM)) * mask.h);
    for (let lon = -180 + (row % 2 ? step / 2 : 0); lon < 180; lon += step) {
      const px = Math.floor(((lon + 180) / 360) * mask.w) % mask.w;
      const isLand = inMask && mask.bits[py * mask.w + px] === 1;
      if (isLand === land) out.push(lat * D2R, lon * D2R);
    }
  }
  const n = out.length / 2,
    sl = new Float32Array(n),
    cl = new Float32Array(n),
    so = new Float32Array(n),
    co = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    sl[i] = Math.sin(out[2 * i]);
    cl[i] = Math.cos(out[2 * i]);
    so[i] = Math.sin(out[2 * i + 1]);
    co[i] = Math.cos(out[2 * i + 1]);
  }
  return { n, sl, cl, so, co };
}
