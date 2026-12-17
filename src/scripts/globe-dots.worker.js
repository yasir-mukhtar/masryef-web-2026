/* Reads the globe's land mask off the page's main thread (see globe-dots.js). In: { blob, specs },
   specs being buildDots' arguments after the mask. Out: { sets } with the dots' typed arrays. */
import { buildDots, maskFromImage } from './globe-dots.js';

self.onmessage = async (e) => {
  try {
    const img = await createImageBitmap(e.data.blob);
    const mask = maskFromImage(img, new OffscreenCanvas(1, 1));
    img.close();
    const sets = e.data.specs.map((p) => buildDots(mask, ...p));
    self.postMessage({ sets }, sets.flatMap((d) => [d.sl.buffer, d.cl.buffer, d.so.buffer, d.co.buffer]));
  } catch (err) {
    self.postMessage({ error: String(err) });
  }
};
