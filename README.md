# Masryef.com home page redesign (2026)

A proposal for a new home page for [masryef.com](https://masryef.com/). The design work lives in Figma. This repository keeps the written research and the source of the high-fidelity page, so the work can be reviewed, changed and rebuilt.

**Figma file:** https://www.figma.com/design/2kL8SAhMsU5vAjs8qwzu49/Masryef

![Cover of the Figma file](design/previews/cover-v2.jpg)

Full-page previews: [current site](design/previews/current-home-desktop.jpg) · [lo-fi wireframe](design/previews/lofi-home-desktop.jpg) · [hi-fi v1](design/previews/hifi-home-desktop.jpg) · [hi-fi v2](design/previews/hifi-v2-home-desktop.jpg)

**Latest: B2, an iteration on the globe hero** (no sun disc, a brighter noon): [`design/hero-sunrise/alt-b2-globe.html`](design/hero-sunrise/alt-b2-globe.html) · [notes](docs/06-hero-sunrise.md#7-iteration-b2--globe).

**The sunrise hero, four alternatives.** The sky moves through a whole day and the Earth turns (you can drag it). Open [`design/hero-sunrise/index.html`](design/hero-sunrise/index.html) in a browser to try them, or read [the notes](docs/06-hero-sunrise.md).

![Alternative A, Horizon, through the day](design/previews/hero-a-horizon-day.jpg)

## What the client asked for

The client likes [stripe.com](https://stripe.com), [jeton.com](https://www.jeton.com) and [itscraft.com](https://itscraft.com). We read that as: colorful, modern, bold, distinctive and mature.

After the first hi-fi design, the feedback was: the direction is right, but the taste is sloppy; play it safe, start fresh and don't use broken white. Version 2 answers that with a measured visual-style benchmark and a refined page (pages 06 and 07).

Next, the hero: keep the sunrise, but make it move. The sun rises from behind the Earth, the sky brightens and runs through a whole day, the Earth turns and can be dragged, and body text moves to a typeface like Stripe's Söhne. Four alternatives are on page 07 and in [`design/hero-sunrise/`](design/hero-sunrise).

## The Figma file, page by page

| Page | What it holds |
|---|---|
| Cover | Title and table of contents (redrawn in the v2 style) |
| 01 Current IA | Every section of today's home page in order, with its exact copy, links, images and the problems found, next to a full-page screenshot |
| 02 New IA | The same content reorganised into 12 sections, each answering one visitor question. Every block shows where its content comes from today and why it moved |
| 03 Benchmark | 60 references from Mobbin (5 per section), what the strongest ones share, and the winning pattern for each section |
| 04 Lo-fi wireframe | The 12 winning sections combined into one greyscale page with real content, with notes beside each section |
| 05 Hi-fi design | Version 1: the desktop page (1440px) and its design-system board: concept, color variables, type scale and components |
| 06 Visual style benchmark | Nine finance sites measured (type, colour, corners, spacing, how much of each page is white, dark or accent), what they share, six Mobbin references and the rules for v2 |
| 07 Hi-fi v2 | Version 2: the same page rebuilt on those rules, with the v2 components beside it. Built from the **Masryef v2** variables and **v2/** text styles. To the right: **the sunrise hero, four alternatives**, eight moments of the day each, with a playable prototype, hero components and the new **v2.1/** body styles in Funnel Sans. Below them, the section **Hero v3.1 · B2 · Globe · iteration 2** |

## This repository

| Folder | Contents |
|---|---|
| [`docs/`](docs) | The research written out: [current IA](docs/01-current-ia.md), [new IA](docs/02-new-ia.md), [benchmark](docs/03-benchmark.md), [design decisions (v1)](docs/04-design-decisions.md), [visual style benchmark and v2](docs/05-visual-style-benchmark.md), [sunrise hero](docs/06-hero-sunrise.md) |
| [`design/hifi/`](design/hifi) | Version 1: source of the hi-fi page (`page.src.html`), the built single-file page (`index.html`, open it in a browser), the v1 cover (`cover.html`), and the assets, fonts and map data they use |
| [`design/hifi-v2/`](design/hifi-v2) | Version 2: page source, design tokens (`tokens.json`), the built page (`index.html`), the current Figma cover (`cover.html`), assets, fonts and map data |
| [`design/style-benchmark/`](design/style-benchmark) | Data and styles for the visual style benchmark board (page 06) |
| [`design/hero-sunrise/`](design/hero-sunrise) | The sunrise hero: single-file prototypes (`alt-a-horizon.html` … `alt-d-live.html`, plus `alt-b2-globe.html`), an overview page (`index.html`), the engine (`src/sunrise.js`), the land map and Funnel Sans |
| [`design/previews/`](design/previews) | Full-page images: the current site, the lo-fi wireframe, hi-fi v1 and hi-fi v2, both covers, and the hero alternatives (key frame and a day of eight moments each) |
| [`tools/`](tools) | Small scripts used to capture the live site, extract its copy, draw the dotted map, trace the logo, build the hi-fi pages and covers, measure reference sites and build the benchmark board |

## Rebuilding the hi-fi pages

The hi-fi pages were designed in HTML and imported into Figma as editable layers with Figma's `html_to_figma` tool.

```bash
python3 tools/build_hifi_v2.py design/hifi-v2   # v2: page.src.html + tokens.json -> index.html
python3 tools/build_cover_v2.py design/hifi-v2  # v2 cover
python3 tools/build_hifi.py design/hifi         # v1: page.src.html -> index.html
python3 tools/build_cover.py design/hifi        # v1 cover
node tools/render.js design/hifi-v2/index.html out/   # full-page screenshot (needs Playwright)
```

`index.html` is self-contained (fonts and images are embedded), so it can be posted straight to `html_to_figma`. See [design decisions](docs/04-design-decisions.md#notes-for-the-figma-import) for the two things the importer needs.

The sunrise hero:

```bash
python3 tools/build_hero_sunrise.py .                              # engine + fonts + land map -> four prototypes
node tools/render_hero.js shots design/hero-sunrise out/           # eight moments per alternative
node tools/render_hero.js contrast design/hero-sunrise out/c.json  # text readability across a full day
node tools/render_hero.js figma design/hero-sunrise out/ all       # still frames for Figma (sky as an image, everything else editable)
node tools/record_hero.js design/hero-sunrise out/                 # motion videos (needs ffmpeg)
```

## Before launch

A few facts in the design come from today's FAQ or from images and should be confirmed by Masryef. They are listed in [the new IA](docs/02-new-ia.md#content-to-confirm-with-masryef).
