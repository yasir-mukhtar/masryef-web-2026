// Lists internal links in the built site (dist/) that lead nowhere: a path with no built page, or a
// #anchor with no matching id on its page. Paths that public/_redirects sends elsewhere count as
// resolved (the language prefixes and the articles still on masryef.com).
// Usage: node tools/check_links.mjs [dist] > report.txt   (one broken link per line, sorted)
import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join, relative } from 'node:path';

const dist = process.argv[2] || 'dist';
const files = [];
const walk = (d) => {
  for (const f of readdirSync(d)) {
    const p = join(d, f);
    if (statSync(p).isDirectory()) walk(p);
    else if (f.endsWith('.html')) files.push(p);
  }
};
walk(dist);

const redirects = readFileSync('public/_redirects', 'utf8')
  .split('\n')
  .map((l) => l.trim())
  .filter((l) => l && !l.startsWith('#'))
  .map((l) => l.split(/\s+/)[0]);
const redirected = (path) =>
  redirects.some((r) => (r.endsWith('/*') ? path.startsWith(r.slice(0, -1)) || path === r.slice(0, -2) : path === r || path === r + '/'));

const pageOf = (path) => {
  const clean = path.replace(/\/$/, '');
  for (const c of [join(dist, clean, 'index.html'), join(dist, clean + '.html'), join(dist, clean)]) {
    if (existsSync(c) && statSync(c).isFile()) return c;
  }
  return null;
};
const idsCache = new Map();
const idsOf = (file) => {
  if (!idsCache.has(file)) {
    const html = readFileSync(file, 'utf8');
    idsCache.set(file, new Set([...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1])));
  }
  return idsCache.get(file);
};

const broken = new Set();
for (const file of files) {
  const html = readFileSync(file, 'utf8');
  const here = '/' + relative(dist, file).replace(/index\.html$/, '').replace(/\.html$/, '/');
  for (const m of html.matchAll(/\shref="([^"]+)"/g)) {
    let href = m[1].replace(/&amp;/g, '&');
    if (/^(https?:|mailto:|tel:|data:|javascript:)/.test(href) || href.startsWith('//')) continue;
    const [pathAndQuery, hash] = href.split('#');
    let path = pathAndQuery.split('?')[0];
    if (path === '') path = here;
    else if (!path.startsWith('/')) path = new URL(path, 'http://x' + here).pathname;
    if (/\.(css|js|svg|png|jpe?g|webp|ico|woff2?|xml|txt|pdf|json)$/.test(path)) {
      if (!existsSync(join(dist, path))) broken.add(`${here} -> ${href} (missing file)`);
      continue;
    }
    const target = pageOf(path);
    if (!target) {
      if (!redirected(path)) broken.add(`${here} -> ${href} (no page)`);
      continue;
    }
    if (hash && !idsOf(target).has(decodeURIComponent(hash))) broken.add(`${here} -> ${href} (no #${hash})`);
  }
}
const out = [...broken].sort();
console.log(out.join('\n'));
console.error(`${files.length} pages checked, ${out.length} broken links`);
