# Masryef.com home page redesign (2026)

A proposal for a new home page for [masryef.com](https://masryef.com/). The design work lives in Figma. This repository keeps the written research and the source of the high-fidelity page, so the work can be reviewed, changed and rebuilt.

**Figma file:** https://www.figma.com/design/2kL8SAhMsU5vAjs8qwzu49/Masryef

![Cover of the Figma file](design/previews/cover-v2.jpg)

Full-page previews: [current site](design/previews/current-home-desktop.jpg) · [lo-fi wireframe](design/previews/lofi-home-desktop.jpg) · [hi-fi v1](design/previews/hifi-home-desktop.jpg) · [hi-fi v2](design/previews/hifi-v2-home-desktop.jpg) · [sections v3](design/previews/sections-v3-home-desktop.jpg)

**Latest: the section benchmark.** Every section after the locked hero, benchmarked on Mobbin (60 references) and redesigned with a layout of its own, on Figma pages 08.00 to 08.10: [notes](docs/07-section-benchmark.md) · [full page preview](design/previews/sections-v3-home-desktop.jpg).

**Before that: B2, an iteration on the globe hero** (no sun disc, a brighter noon): [`design/hero-sunrise/alt-b2-globe.html`](design/hero-sunrise/alt-b2-globe.html) · [notes](docs/06-hero-sunrise.md#7-iteration-b2--globe).

**The sunrise hero, four alternatives.** The sky moves through a whole day and the Earth turns (you can drag it). Open [`design/hero-sunrise/index.html`](design/hero-sunrise/index.html) in a browser to try them, or read [the notes](docs/06-hero-sunrise.md).

![Alternative A, Horizon, through the day](design/previews/hero-a-horizon-day.jpg)

## The website

The new site is being built in this repository with [Astro](https://astro.build) and deployed to Cloudflare. The home page is complete: the hero, **Hero v3.1 · B2 · Globe · iteration 2** from Figma (page 07, frames `B2 · Globe / 01 Sunrise` to `/ 08 Predawn`), followed by the ten sections of the page rhythm (Figma page 08.00, one section per page 08.01 to 08.10).

The sections read as one day: the sun marker beside each section label climbs from sunrise under the hero to night in the footer, and the backgrounds follow it from navy to midday blue, dusk and night. The globe under the hero carries on beneath the credentials band, turning with the hero. Other interactions: the audience panels open one at a time, the FAQ is a chat where the questions are chips, its "Ask a Shariah advisor" box fills in the contact form, the contact section shows the time in each office, the impact numbers count up once, and "Back to sunrise" in the footer scrolls to the top and starts the day again. The contact form opens the visitor's email app until a form service is connected.

Motion is kept for moments that mean something, and each plays once. The one signature moment is the sun's path in "How we work": as it comes into view the line climbs from step 01, each step appears as the line reaches it, then the sun glows for the endorsement and the after-launch loop draws in. On phones the line fills as you scroll down the steps. Smaller touches: the audience panels glide to their new widths (and fold open on phones, keeping the tapped heading still on screen); the sample certificate in Services is signed and stamped; each impact picture fills in with its number; pointing at a row in "Why Masryef" brings its counterpart forward; the award photo follows the pointer up or down the list; a picked FAQ question travels into the thread; and the contact form's About line folds in. Moments that hold content back only arm when the section starts below the fold, so nothing is hidden without JavaScript, and people who ask for reduced motion see everything in its final state.

The sky is drawn live, so the eight Figma frames are eight moments of one 60-second day. The globe turns on its own and can be dragged. People who ask their device for reduced motion see a still sunrise. On screens narrower than 1024px the text sits above the globe, and the sky behind the text stays deep so it reads at every hour.

```bash
npm install
npm run dev       # local site at http://localhost:4321
npm run build     # static site in dist/
npm run deploy    # build and publish to Cloudflare (needs a Cloudflare login or API token)
```

Add `?h=12` to the address to hold a moment of the day (any hour from 0 to 24), for reviews and screenshots.

| Path | What it holds |
|---|---|
| [`src/components/HeroGlobe.astro`](src/components/HeroGlobe.astro) | The hero section: sky, city pins and copy |
| [`src/components/SiteNav.astro`](src/components/SiteNav.astro) | The navigation, with the language menu and a menu panel for small screens |
| [`src/scripts/sunrise.js`](src/scripts/sunrise.js) | The sky and globe engine, ported from the prototype so it fits any screen size |
| [`src/scripts/hero-globe.js`](src/scripts/hero-globe.js) | The B2 scene settings, where the globe sits at each screen size, and the pins |
| [`src/components/home/`](src/components/home) | The ten home page sections, from `Credentials.astro` to `SiteFooter.astro` |
| [`src/scripts/home.js`](src/scripts/home.js) | The section interactions listed above |
| [`src/styles/home.css`](src/styles/home.css) | What the sections share: section label, type sizes, chips, section head |
| [`src/data/art.json`](src/data/art.json) | Positions for the process steps and the map labels, written with the artwork |
| [`src/styles/tokens.css`](src/styles/tokens.css) | Colours, spacing and type from the Figma variables |
| [`public/`](public) | Fonts, icons and images exported from Figma, the land map, and the section artwork in `public/art/` |
| [`wrangler.jsonc`](wrangler.jsonc) | Cloudflare settings: the built site is served as static files |

Pages that are not built yet (About, Services, and so on) show a short "still being built" page.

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
| 08.00 Page rhythm (all sections) | The whole proposed page, the locked hero (cloned from page 07) then the ten new sections, next to the rules that keep it one brand: one day from sunrise to night, the logo's arc, the globe's dots, the v2 tokens |
| 08.01 to 08.10 | One page per section after the hero: today's section, six Mobbin references, what makes them good, which part of the proposal comes from which reference, and the proposed section at 1440px |

## This repository

| Folder | Contents |
|---|---|
| [`docs/`](docs) | The research written out: [current IA](docs/01-current-ia.md), [new IA](docs/02-new-ia.md), [benchmark](docs/03-benchmark.md), [design decisions (v1)](docs/04-design-decisions.md), [visual style benchmark and v2](docs/05-visual-style-benchmark.md), [sunrise hero](docs/06-hero-sunrise.md), [section benchmark](docs/07-section-benchmark.md) |
| [`design/hifi/`](design/hifi) | Version 1: source of the hi-fi page (`page.src.html`), the built single-file page (`index.html`, open it in a browser), the v1 cover (`cover.html`), and the assets, fonts and map data they use |
| [`design/hifi-v2/`](design/hifi-v2) | Version 2: page source, design tokens (`tokens.json`), the built page (`index.html`), the current Figma cover (`cover.html`), assets, fonts and map data |
| [`design/style-benchmark/`](design/style-benchmark) | Data and styles for the visual style benchmark board (page 06) |
| [`design/section-boards/`](design/section-boards) | The section benchmark (pages 08.00 to 08.10): references and synthesis (`boards.json`), the ten proposed sections (`sections/`), their styles (`kit.css`) and the benchmark sheet styles (`board.css`) |
| [`design/hero-sunrise/`](design/hero-sunrise) | The sunrise hero: single-file prototypes (`alt-a-horizon.html` … `alt-d-live.html`, plus `alt-b2-globe.html`), an overview page (`index.html`), the engine (`src/sunrise.js`), the land map and Funnel Sans |
| [`design/previews/`](design/previews) | Full-page images: the current site, the lo-fi wireframe, hi-fi v1 and hi-fi v2, both covers, and the hero alternatives (key frame and a day of eight moments each) |
| [`src/`](src), [`public/`](public) | The website (see [The website](#the-website)) |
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

The section benchmark (pages 08.00 to 08.10):

```bash
python3 -I tools/build_section_boards.py <refs> <before> <hero.png> out/sections   # boards, stacked page, docs/07
node tools/render_sections.cjs out/sections/page.html out/sections/png             # one PNG per section
```

The Mobbin reference images are third-party, so they are not committed; `boards.json` lists each one with its Mobbin link.

The site's section artwork (`public/art/*.svg`, the regulator logos, the award photos and `src/data/art.json`) comes from the same drawing code as the boards (`tools/sectionscenes.py`):

```bash
python3 -I tools/build_site_art.py
```

## Before launch

A few facts in the design come from today's FAQ or from images and should be confirmed by Masryef. They are listed in [the new IA](docs/02-new-ia.md#content-to-confirm-with-masryef).

On the home page, also:

- **Connect a form service.** The contact form and the FAQ's "Ask a Shariah advisor" box open the visitor's email app, addressed to info@masryef.com.
- **Confirm the new copy.** The audience panels, process steps and "You get" labels, the comparison in Why Masryef and the award captions were written for the redesign.
- **Check the register links.** Each regulator cell links to the regulator's home page; a link to Masryef's own entry would be better.
- **Add the privacy and terms pages** linked from the footer.
