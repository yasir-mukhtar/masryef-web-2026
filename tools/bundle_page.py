"""Pack one built page into a single self-contained HTML file, for review pages that cannot load
the site's own files: stylesheets, scripts (with their imported chunks), fonts, icons and images
are inlined, and links to other pages become "#".

Usage: python3 -I tools/bundle_page.py dist/<page>/index.html out/hero.html
Run `npm run build` first. (`/polish/` is out of the build since docs/20; see the README.) Only the shapes Astro emits are handled: <link rel=stylesheet>,
<script type=module src>, one level of `import{x as y}from"./chunk.js"`, url(/...) in CSS and
src/href/data-mask attributes pointing at /icons, /images or /fonts.
"""
import base64
import mimetypes
import pathlib
import re
import sys

src, out = map(pathlib.Path, sys.argv[1:3])
dist = next(p for p in src.resolve().parents if p.name == 'dist')
html = src.read_text()

MIME = {'.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg'}


def data_uri(path):
    f = dist / path.lstrip('/')
    mime = MIME.get(f.suffix) or mimetypes.guess_type(f.name)[0] or 'application/octet-stream'
    return f'data:{mime};base64,' + base64.b64encode(f.read_bytes()).decode()


def inline_css(m):
    css = (dist / m.group(1).lstrip('/')).read_text()
    css = re.sub(r'url\((/(?:fonts|icons|images)/[^)]+)\)', lambda u: f'url({data_uri(u.group(1))})', css)
    return f'<style>{css}</style>'


html = re.sub(r'<link rel="stylesheet" href="(/_astro/[^"]+\.css)"\s*/?>', inline_css, html)


def inline_module(m):
    code = (dist / m.group(1).lstrip('/')).read_text()
    parts = []

    def chunk(i):
        name, alias, path = i.group(1), i.group(2), i.group(3)
        dep = (dist / '_astro' / pathlib.Path(path).name).read_text()
        exp = re.search(r'export\{([^}]*)\};?\s*$', dep)
        names = dict(reversed(p.strip().split(' as ')) if ' as ' in p else (p.strip(), p.strip()) for p in exp.group(1).split(','))
        body = dep[: exp.start()]
        var = f'__chunk{len(parts)}'
        parts.append(f'const {var}=(()=>{{{body};return {{{",".join(f"{k}:{v}" for k, v in names.items())}}};}})();')
        return f'const {alias}={var}.{name};'

    code = re.sub(r'import\{(\w+) as (\w+)\}from"(\./[^"]+\.js)";', chunk, code)
    return '<script type="module">' + ''.join(parts) + '{' + code + '}</script>'


html = re.sub(r'<script type="module" src="(/_astro/[^"]+\.js)"></script>', inline_module, html)
html = re.sub(r'(src|data-mask)="(/(?:icons|images|fonts)/[^"]+)"', lambda m: f'{m.group(1)}="{data_uri(m.group(2))}"', html)
html = re.sub(r'<link rel="preload"[^>]*>', '', html)
html = re.sub(r'href="/[^"#]*(#[^"]*)?"', lambda m: f'href="{m.group(1) or "#"}"', html)

out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html)
print(out, len(html) // 1024, 'KB')
