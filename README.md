# Masryef.com home page redesign (2026)

> **This is the v2.0 site in skin B, "Orbit"**, the look the client chose: a light page where orange lives in soft moving fields and in shapes cut from the logo's arc, with type in Inter Tight (the free face closest to Sequel Sans). `main` is the only long-lived branch; both Cloudflare Workers build from it, `masryef-web-2026-b` for **b-masryef.luncur.in** and `masryef-web-2026` for masryef.luncur.in. See [Branches and publishing](#branches-and-publishing).

A proposal for a new home page for [masryef.com](https://masryef.com/). The design work lives in Figma. This repository keeps the written research and the source of the high-fidelity page, so the work can be reviewed, changed and rebuilt.

**Figma file:** https://www.figma.com/design/2kL8SAhMsU5vAjs8qwzu49/Masryef

![Cover of the Figma file](design/previews/cover-v2.jpg)

Full-page previews: [current site](design/previews/current-home-desktop.jpg) · [lo-fi wireframe](design/previews/lofi-home-desktop.jpg) · [hi-fi v1](design/previews/hifi-home-desktop.jpg) · [hi-fi v2](design/previews/hifi-v2-home-desktop.jpg) · [sections v3](design/previews/sections-v3-home-desktop.jpg)

**Open items:** everything still waiting on Masryef, the designer or us is in [docs/OPEN-ITEMS.md](docs/OPEN-ITEMS.md), a checklist kept across sessions.

**Latest: Masryef's answers of 8 December** ([docs/19](docs/19-answers-8-dec.md)): the two Abdullas named (Abdulla Mohamed Aljaberi in Dubai, Abdulla Butaev in Uzbekistan, whose number is a WhatsApp button), an email for every place on About, the leaders' own photos and bios, a six-step dated timeline, dates on the news (the Fast-Track item hidden), a "Where we've been" gallery on Insights from their event photos, the Fast-Track "being confirmed" line hidden, the home hero's new headline "Your next move in Islamic finance", "Provided by Masryef Academy" on the Training tile, "Islamic financing & Ar-Rahnu" as the sixth group on Home (and the sector's new name everywhere), sukuk and equities indented under screening, System Development's four new points, a wider System providers description, and the "draft" mark off the privacy policy and terms (Masryef has no lawyer yet).

**Before it, the whole-site review after Masryef's answers** ([docs/18](docs/18-review-after-answers.md)): Perth is shown as a representative, not a third office; fund management reaches the FAQ, the contact form, the Strategy tile and the Insights library; Asset Management reads as advisory to asset managers; sector names and the order of the representatives agree everywhere; placeholders are gone and the wireframe pages are out of the build (their links and old addresses go to the built sections); and blue and orange now mix in one dawn field (`--grad-dawn`) instead of sitting side by side.

**Before it, Masryef's feedback of 24 November**, worked through page by page: the plan, the decisions and the open questions for Masryef are in [docs/17](docs/17-feedback-24-nov.md). MDEC is gone everywhere; Perth is a representative, not an office (two offices: Kuala Lumpur and Dubai); the hero globe pins the six places; fund management is put forward (a wide Fund & Asset Management service, funds second in every list, the Funds panel open, a Funds FAQ topic); System Development stands apart from Product Development; the Shariah Committee sits level with the Board; the Impact map is a world map of the 13+ client countries (`tools/countrymap.py`); About loses its figures, "Who checks the Shariah" and "Registered with three regulators"; Expertise loses its list of firsts; Who we serve's cards are no longer links, "Corporates" became "System providers" and the comparison table is gone. Light blue, the Shariah side, now reaches the home page, Expertise and the other pages (measured by `tools/colour_share.cjs`). Academy is on hold until mid-December. Then Masryef's answers to our questions (docs/17, section 9): Fund Development and Asset Management as two services, and the Expertise page with all seven; the 40+ figure, the years of experience and the Shariah audit claims gone; the firsts' pages and the six sector pages taken down, their links now opening the right sector on Who we serve (`/who-we-serve/?sector=funds#familiar`); "Business Savvy, Shariah Ready." in title case on About.

**Before it, the Masryef Academy page**, at `/academy/`, revamped on the polish rules section by section, like the About, Expertise and Who we serve pages before it: a brief of what the page and each section must do, six Mobbin references per section, a design, and an independent review before the next section ([docs/15](docs/15-academy-revamp.md)). The hero asks "Who's learning?" and answers with the programme that fits, lighting the four programmes in four bands of time; the choice carries down to four programme tickets on the same terms; the Micro‑Credential's fintech syllabus is drawn joined to the firsts Masryef advised on; the trainers stand as a bill of names; the study week is one span of about six days on the page's orange field, "or we come to you"; an intern's own words; and a short brief that opens the home page's form with the answers filled in. Page: [`src/pages/academy/index.astro`](src/pages/academy/index.astro) · sections: [`src/components/academy/`](src/components/academy) · data: [`src/data/academy.ts`](src/data/academy.ts).

**Before that, the Insights page**, at `/insights/`, revamped the same way, section by section: a brief of what the page and each section must do, six Mobbin references per section, a design, and an independent review before the next ([docs/16](docs/16-insights-revamp.md)). It opens like a front page: "Know what's changing before it reaches your product.", the lead article on a cover (light blue since docs/17, section 10) whose picture is the guide's own idea (capital, technology and governance overlapping on 2026), and the three other articles beside it, each led by the reader it is for ("If you lend to consumers in Malaysia"). Then a library in two shelves: tabs for the six kinds of client, one line in words ("3 articles written for fintechs"), the reader's own pieces under tangerine rules, and one dated index of everything else, the news included; the filter is CSS, so it works without JavaScript, and `?for=fintech` links straight to a kind's pieces. Then calendar pages, the next public date and three ways to have Masryef in the room; and a close where a sample of the email rises out of the second sunrise field and follows the library's choice. The four articles are today's masryef.com articles, at their old addresses (sent to masryef.com by `public/_redirects` until they move here); every piece lives in [`src/data/insights.ts`](src/data/insights.ts). Page: [`src/pages/insights/index.astro`](src/pages/insights/index.astro) · sections: [`src/components/insights/`](src/components/insights) · boards: Figma pages 13.00 to 13.04 (`tools/build_insights_boards.py`).

**Before that, the Expertise page**, at `/expertise/`, revamped on the polish rules section by section: a brief of what the page and each section must do, six Mobbin references per section, a design, and an independent review before the next section ([docs/13](docs/13-expertise-revamp.md)). The logo's own arc spans "From concept to certificate."; the eleven firsts stack their rust "First" into one record you can filter by field; the four services stand under the two halves of "Business savvy, Shariah ready"; one path shows three ways in; Fast-Track is the same span in three hops; and the close lets the visitor finish "Let's talk about what you're building" with their own product, which the home page's form then carries. Page: [`src/pages/expertise/index.astro`](src/pages/expertise/index.astro) · sections: [`src/components/expertise/`](src/components/expertise) · direction: [`.impeccable/surfaces/src-pages-expertise-index-astro.md`](.impeccable/surfaces/src-pages-expertise-index-astro.md). The Who we serve page followed the same way ([docs/14](docs/14-who-we-serve-revamp.md)).

**Before that: the About page**, at `/about/`, built on the polish rules from the plan's section 6.2. It opens on the name: Masryef's two Arabic root words, مصرف (masraf, bank) and مشرف (mushrif, principal), are one letter apart and line up with the two halves of "Business savvy, Shariah ready." Then the record since 2018, the four ways Masryef goes beyond the expected role, the leaders, a globe that turns to each of the six countries, the Shariah officers, registrations and awards, and the close. Light blue, the logo's wordmark blue, marks the Shariah side. Page: [`src/pages/about.astro`](src/pages/about.astro) · sections: [`src/components/about/`](src/components/about) · direction: [`.impeccable/surfaces/src-pages-about-astro.md`](.impeccable/surfaces/src-pages-about-astro.md).

**Before that: the whole-site plan for v2.0.** Masryef's content brief studied, its gaps filled, and every page of the site structured on skin B: [`docs/10-site-ia-v2.md`](docs/10-site-ia-v2.md).

**Before that: the skin B polish.** Skin B's structure and content stay; its looks, motion and interaction are being finished section by section. Every section was benchmarked again (6 Mobbin references each, plus the live Stripe and Jeton pages), one page of rules was fixed before anything was built, and the hero is the first section rebuilt on them. Rebuilt sections are shown at `/polish/` (kept out of search) until the client approves them; the home page does not change until then. [Benchmark notes](docs/08-polish-benchmark.md) · [the rules](docs/09-polish-rules.md) · rules in code: [`src/styles/polish.css`](src/styles/polish.css) · hero: [`src/components/polish/Hero.astro`](src/components/polish/Hero.astro), [`src/scripts/polish/hero.js`](src/scripts/polish/hero.js).

**Before that: the section benchmark.** Every section after the locked hero, benchmarked on Mobbin (60 references) and redesigned with a layout of its own, on Figma pages 08.00 to 08.10: [notes](docs/07-section-benchmark.md) · [full page preview](design/previews/sections-v3-home-desktop.jpg).

**Before that: B2, an iteration on the globe hero** (no sun disc, a brighter noon): [`design/hero-sunrise/alt-b2-globe.html`](design/hero-sunrise/alt-b2-globe.html) · [notes](docs/06-hero-sunrise.md#7-iteration-b2--globe).

**The sunrise hero, four alternatives.** The sky moves through a whole day and the Earth turns (you can drag it). Open [`design/hero-sunrise/index.html`](design/hero-sunrise/index.html) in a browser to try them, or read [the notes](docs/06-hero-sunrise.md).

![Alternative A, Horizon, through the day](design/previews/hero-a-horizon-day.jpg)

## The website

The new site is being built in this repository with [Astro](https://astro.build) and deployed to Cloudflare. This section describes the first (dark) proposal; the site now wears skin B (see [Skin B](#skin-b-orbit)), so where the two differ (the sky, the colours, the fonts) skin B wins. The home page is complete: the hero, **Hero v3.1 · B2 · Globe · iteration 2** from Figma (page 07, frames `B2 · Globe / 01 Sunrise` to `/ 08 Predawn`), followed by the ten sections of the page rhythm (Figma page 08.00, one section per page 08.01 to 08.10).

The sections read as one day: the sun marker beside each section label climbs from sunrise under the hero to night in the footer, and the backgrounds follow it from navy to midday blue, dusk and night. The globe under the hero carries on beneath the credentials band, turning with the hero. Other interactions: the audience panels open one at a time, the FAQ is a chat where the questions are chips, its "Ask a Shariah advisor" box fills in the contact form, the contact section shows the time in each office, the impact numbers count up once, and "Back to sunrise" in the footer scrolls to the top and starts the day again. The contact form opens the visitor's email app until a form service is connected.

Motion is kept for moments that mean something, and each plays once. The one signature moment is the sun's path in "How we work": as it comes into view the line climbs from step 01, each step appears as the line reaches it, then the sun glows for the endorsement and the after-launch loop draws in. On phones the line fills as you scroll down the steps. Smaller touches: the audience panels glide to their new widths (and fold open on phones, keeping the tapped heading still on screen); the sample certificate in Services is signed and stamped; each impact picture fills in with its number; pointing at a row in "Why Masryef" brings its counterpart forward; the award photo follows the pointer up or down the list; a picked FAQ question travels into the thread; and the contact form's About line folds in. Moments that hold content back only arm when the section starts below the fold, so nothing is hidden without JavaScript, and people who ask for reduced motion see everything in its final state.

The sky is drawn live, so the eight Figma frames are eight moments of one 60-second day. The globe turns on its own and can be dragged. People who ask their device for reduced motion see a still sunrise. On screens narrower than 1024px the text sits above the globe, and the sky behind the text stays deep so it reads at every hour.

```bash
npm install
npm run dev       # local site at http://localhost:4321
npm run build     # static site in dist/
npm run deploy    # build and publish skin B to its own Worker (needs a Cloudflare login or API token)
```

On the main proposal, add `?h=12` to the address to hold a moment of the day. On skin B, add `?still` to hold the globe.

| Path | What it holds |
|---|---|
| [`src/components/HeroGlobe.astro`](src/components/HeroGlobe.astro) | The hero section: the orange field, the sun, the floating shapes, city pins and copy |
| [`src/components/SiteNav.astro`](src/components/SiteNav.astro) | The navigation, with the language menu and a menu panel for small screens |
| [`src/scripts/globe.js`](src/scripts/globe.js) | Skin B's light globe engine: dots, orbits, flight paths, dragging (it replaces the main proposal's `sunrise.js`) |
| [`src/scripts/hero-globe.js`](src/scripts/hero-globe.js) | The hero's scene settings, where the globe sits at each screen size, the pins, the sun's rise and the pointer drift |
| [`src/components/Ornament.astro`](src/components/Ornament.astro), [`src/scripts/motion.js`](src/scripts/motion.js) | Skin B's shapes and the motion every section shares |
| [`src/components/home/`](src/components/home) | The ten home page sections, from `Credentials.astro` to `SiteFooter.astro` |
| [`src/scripts/home.js`](src/scripts/home.js) | The section interactions listed above |
| [`src/styles/home.css`](src/styles/home.css) | What the sections share: section label, type sizes, chips, section head |
| [`src/pages/about.astro`](src/pages/about.astro), [`src/components/about/`](src/components/about) | The About page and its eight sections, on the polish rules |
| [`src/pages/expertise/index.astro`](src/pages/expertise/index.astro), [`src/components/expertise/`](src/components/expertise) | The Expertise page and its six sections, on the polish rules; the product types its close asks about are in [`src/data/products.js`](src/data/products.js) |
| [`src/pages/insights/index.astro`](src/pages/insights/index.astro), [`src/components/insights/`](src/components/insights) | The Insights page and its four sections; every article, news item, event and in-person session is in [`src/data/insights.ts`](src/data/insights.ts), its script is [`src/scripts/polish/insights.js`](src/scripts/polish/insights.js) |
| [`src/components/polish/`](src/components/polish) | Pieces built on the polish rules: the hero, `Arcs.astro` (the logo's arc and its echoes, drawn from [`src/scripts/polish/lens.js`](src/scripts/polish/lens.js)) and the site footer from the plan |
| [`src/scripts/polish/`](src/scripts/polish) | The polish hero, the arcs that draw themselves (`arcs.js`), the About page (`about.js`) and its globe of the six countries (`presence.js`) |
| [`src/data/art.json`](src/data/art.json) | Positions for the process steps and the map labels, written with the artwork |
| [`src/styles/tokens.css`](src/styles/tokens.css) | Colours, spacing and type (skin B's light palette and Inter Tight) |
| [`public/`](public) | Fonts, icons and images exported from Figma, the land map, and the section artwork in `public/art/` |
| [`wrangler.jsonc`](wrangler.jsonc) | Cloudflare settings: the built site is served as static files; environment `b` is skin B's own Worker |

The navigation now follows the plan's sections (About, Expertise, Who we serve, Academy, Insights). Pages that are not built yet show a short "still being built" page.

## Wireframes for the rest of the site

Every page in the site plan (`docs/10-site-ia-v2.md`, sections 5 and 6) now exists as a low-fidelity wireframe, so the structure, the content and the links can be reviewed before design rounds. The home page and About stay high fidelity.

- **Pages:** Expertise and its 7 service pages, Fast-Track; Who we serve (its sector pages and the firsts' pages were taken down after Masryef's answers, docs/17); Masryef Academy and its 4 programme pages; Insights, News, Events and a sample article; Our people; Careers; Contact; FAQ.
- **How they are built:** `src/layouts/WireLayout.astro` (the real navigation and footer, a "wireframe" banner), the pieces in `src/components/wire/`, greys from `src/styles/wire.css`. All content comes from one file, `src/data/site.ts` (FAQ answers in `src/data/faqs.json`), so a service, sector, first or programme reads the same everywhere. Each section carries a note with its name and the visitor question it answers; anything still to come from Masryef is marked "to confirm".
- **The form:** the Contact page has the one inquiry form (docs/10, section 7). Links with `?path=advisory`, `fast-track`, `academy` or `other` open it on that path. Nothing is sent yet.
- **Languages and old links:** `public/_redirects` sends `/ar`, `/uz` and `/ru` addresses to the English page until translations exist, and today's `/about-us/`, `/our-services/` and `/contact-us/` to their new pages.
- **Turning a wireframe into a designed page:** build it on the polish rules like `src/pages/about.astro`, keeping the section order and content from the wireframe.

## Skin B, "Orbit"

**Brief:** keep the structure of masryef.luncur.in, but make it light; use orange in decorative backgrounds and ornaments; playful and animated, with thoughtful animation and ornament placement; modern abstract; typography close to Sequel Sans. References: [stripe.com](https://stripe.com) and [jeton.com](https://www.jeton.com).

**What changed from the main proposal**

- **Light page.** Pure white ground (no broken white), navy ink for all text. No dark sections.
- **Orange as fields and ornaments.** Soft orange gradients drift behind the hero and fill a few panels; ornaments are shapes cut from the logo's arc: discs, half discs, quarter discs, rings, thick arcs, concentric arcs, plus the globe's dots. They are built by one component, [`src/components/Ornament.astro`](src/components/Ornament.astro).
- **Type.** Jeton sets everything in Sequel Sans Display, a paid font. We measured 16 free fonts against it letter by letter; Inter Tight was by far the closest (about twice as similar as the next one, with the same width). It is self-hosted from `public/fonts/` under the SIL Open Font License.
- **Hero.** The globe stays, with Masryef's six places pinned (Kuala Lumpur, Dubai, Perth, Tashkent, Singapore, Jakarta), but it is light: orange dots for land, a faint dot grid for the sea, two orbits with satellites, and dotted flight paths from Kuala Lumpur to each of the others. An orange sun rises from behind it when the page opens. Floating shapes lean towards the pointer. The globe can still be dragged.
- **Motion.** One grammar for the whole page ([`src/scripts/motion.js`](src/scripts/motion.js) and [`src/styles/home.css`](src/styles/home.css)): as a section arrives its shapes pop in with a small spring, its arcs draw themselves and its heading rises from behind a line, the way the sun does. Shapes float on slow loops and drift a little with the scroll. Each section keeps its own moment from the main proposal (the certificate being endorsed, the path being drawn, the numbers counting up, the award photo following the pointer, the FAQ question travelling). People who ask for reduced motion see everything still, in its final state.

## Branches and publishing

**One branch: `main`.** All finished work lives on `main`. For a new round of work (for example the client's feedback), branch from `main`, open a pull request back into `main`, and delete the branch once it is merged. Until 30 November 2026 the v2.0 work was gathered on `claude/amazing-brahmagupta-lulbvb`; pull request #2 brought it into `main` and the old branches were removed.

**Two Cloudflare Workers, both built from `main`:**

| Worker | Address | Deploy command |
|---|---|---|
| `masryef-web-2026-b` | **b-masryef.luncur.in** (the one the client reviews) | `npx wrangler deploy --env b` |
| `masryef-web-2026` | masryef.luncur.in | `npx wrangler deploy` |

Both have **Production branch** set to `main` (Cloudflare: the Worker, then **Settings**, then **Build**, then **Branch control**), so every merge into `main` updates both addresses. A pull request gets a preview link from the `masryef-web-2026` Worker without touching either address. In `wrangler.jsonc` skin B's Worker is the environment `b`; the top level is `masryef-web-2026`.

From a computer signed in to Cloudflare, `npm run deploy` publishes to b-masryef.luncur.in by hand (it runs `wrangler deploy --env b`).

Add `?still` to the address to hold the globe still, for screenshots.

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
| [`docs/`](docs) | The research written out: [current IA](docs/01-current-ia.md), [new IA](docs/02-new-ia.md), [benchmark](docs/03-benchmark.md), [design decisions (v1)](docs/04-design-decisions.md), [visual style benchmark and v2](docs/05-visual-style-benchmark.md), [sunrise hero](docs/06-hero-sunrise.md), [section benchmark](docs/07-section-benchmark.md), [polish benchmark](docs/08-polish-benchmark.md), [polish rules](docs/09-polish-rules.md), [whole-site plan for v2.0](docs/10-site-ia-v2.md), [About benchmark](docs/11-about-benchmark.md), [About revamp](docs/12-about-revamp.md), [Expertise revamp](docs/13-expertise-revamp.md), [Who we serve revamp](docs/14-who-we-serve-revamp.md), [Insights revamp](docs/16-insights-revamp.md), [Academy revamp](docs/15-academy-revamp.md) |
| [`design/hifi/`](design/hifi) | Version 1: source of the hi-fi page (`page.src.html`), the built single-file page (`index.html`, open it in a browser), the v1 cover (`cover.html`), and the assets, fonts and map data they use |
| [`design/hifi-v2/`](design/hifi-v2) | Version 2: page source, design tokens (`tokens.json`), the built page (`index.html`), the current Figma cover (`cover.html`), assets, fonts and map data |
| [`design/style-benchmark/`](design/style-benchmark) | Data and styles for the visual style benchmark board (page 06) |
| [`design/polish/`](design/polish) | The polish benchmark: every reference with its Mobbin link and notes, and the Stripe and Jeton notes per section (`benchmark.json`) |
| [`design/section-boards/`](design/section-boards) | The polish review page (references, notes, rules and the rebuilt sections) and docs/08. The page `/polish/` is out of the build since docs/20 (`src/pages/polish/_index.astro`); to remake the review, rename it back to `index.astro` for the build:

```bash
npm run build
python3 -I tools/bundle_page.py dist/polish/index.html <work>/review/hero.html   # the rebuilt section as one file
python3 -I tools/build_polish_review.py <work> <out>                            # review.html + images, and docs/08
```

`<work>` holds the captures the script lists at its top (Mobbin images, Stripe and Jeton screens, today's sections, the rebuilt section); they are not committed.

The section benchmark (pages 08.00 to 08.10): references and synthesis (`boards.json`), the ten proposed sections (`sections/`), their styles (`kit.css`) and the benchmark sheet styles (`board.css`) |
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
- **Have the privacy policy and terms of use reviewed.** Both pages now carry general text written for the new site (`src/pages/privacy-policy.astro`, `src/pages/terms-of-use.astro`, on `src/layouts/LegalLayout.astro`), including the Shariah disclaimer; Masryef's legal adviser should check it, especially retention periods, cookies or analytics, the governing law, the regime that applies to the Dubai entity, the name of the Data Protection Officer, and whether a Bahasa Malaysia version is needed (PDPA s7(3)), before launch. When it is approved, remove `draft` from both pages.
