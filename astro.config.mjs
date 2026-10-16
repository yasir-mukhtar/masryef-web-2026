// @ts-check
import { defineConfig } from 'astro/config';

// A static site: `astro build` writes plain HTML, CSS and JS to dist/, which Cloudflare serves
// as Workers static assets (see wrangler.jsonc).
export default defineConfig({
  site: 'https://masryef.com',
  trailingSlash: 'ignore',
});
