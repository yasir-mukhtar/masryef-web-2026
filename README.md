# Masryef.com home page redesign (2026)

A proposal for a new home page for [masryef.com](https://masryef.com/). The design work lives in Figma. This repository keeps the written research and the source of the high-fidelity page, so the work can be reviewed, changed and rebuilt.

**Figma file:** https://www.figma.com/design/2kL8SAhMsU5vAjs8qwzu49/Masryef

![Cover of the Figma file](design/previews/cover.jpg)

Full-page previews: [current site](design/previews/current-home-desktop.jpg) · [lo-fi wireframe](design/previews/lofi-home-desktop.jpg) · [hi-fi design](design/previews/hifi-home-desktop.jpg)

## What the client asked for

The client likes [stripe.com](https://stripe.com), [jeton.com](https://www.jeton.com) and [itscraft.com](https://itscraft.com). We read that as: colorful, modern, bold, distinctive and mature.

## The Figma file, page by page

| Page | What it holds |
|---|---|
| Cover | Title and table of contents |
| 01 Current IA | Every section of today's home page in order, with its exact copy, links, images and the problems found, next to a full-page screenshot |
| 02 New IA | The same content reorganised into 12 sections, each answering one visitor question. Every block shows where its content comes from today and why it moved |
| 03 Benchmark | 60 references from Mobbin (5 per section), what the strongest ones share, and the winning pattern for each section |
| 04 Lo-fi wireframe | The 12 winning sections combined into one greyscale page with real content, with notes beside each section |
| 05 Hi-fi design | The finished desktop page (1440px) and a design-system board: concept, color variables, type scale and components |

## This repository

| Folder | Contents |
|---|---|
| [`docs/`](docs) | The research written out: [current IA](docs/01-current-ia.md), [new IA](docs/02-new-ia.md), [benchmark](docs/03-benchmark.md), [design decisions](docs/04-design-decisions.md) |
| [`design/hifi/`](design/hifi) | Source of the hi-fi page (`page.src.html`), the built single-file page (`index.html`, open it in a browser), the Figma cover (`cover.html`), and the assets, fonts and map data they use |
| [`design/previews/`](design/previews) | Full-page images: the current site, the lo-fi wireframe and the hi-fi design |
| [`tools/`](tools) | Small scripts used to capture the live site, extract its copy, draw the dotted map, trace the logo and build the hi-fi page |

## Rebuilding the hi-fi page

The hi-fi page was designed in HTML and imported into Figma as editable layers with Figma's `html_to_figma` tool.

```bash
python3 tools/build_hifi.py design/hifi    # fills page.src.html -> index.html
python3 tools/build_cover.py design/hifi   # writes cover.html
node tools/render.js design/hifi/index.html out/   # full-page screenshot (needs Playwright)
```

`index.html` is self-contained (fonts and images are embedded), so it can be posted straight to `html_to_figma`. See [design decisions](docs/04-design-decisions.md#notes-for-the-figma-import) for the two things the importer needs.

## Before launch

A few facts in the design come from today's FAQ or from images and should be confirmed by Masryef. They are listed in [the new IA](docs/02-new-ia.md#content-to-confirm-with-masryef).
