# 17 · Masryef's feedback of 24 November: implementation plan

Source: `Feedback & Review.pdf` (10 pages, screenshots of b-masryef.luncur.in taken on 24 November, with notes and hand markings). This plan says what each note asks for, how we read it, what changes on the site and in which files, and how we check it. Decisions taken with the designer on 30 November are marked **(decided)**.

Academy is on hold until mid-December (client's note), so nothing on `/academy/` changes. The `/polish/` page is an internal review page and is left as it is.

---

## 0. Decisions taken on 30 November

| Question | Decision |
|---|---|
| Perth: "we only have 2 offices", yet Perth is in the list of representatives and in the order of countries | **Perth is a representative, not an office.** It stays where representatives are shown (hero globe, About's list of places, the polish footer with the role "Representative"). It goes from every place that calls it an office: home contact clocks, home footer, Impact copy and map, FAQ answer, the "Perth" step of About's timeline. |
| "75% orange, 25% light blue accent" | **The whole site** (except Academy, on hold). Light blue keeps the job it has on About: it marks the Shariah side. |
| Why heading | **"Islamic finance that's dynamic, smart, and built for the future."** (The red mark written before "Islamic finance" on page 3 reads as an "A" or "M", possibly "Make…"; we chose the "that's" reading, which keeps the client's own words and needs no new verb. Told to Masryef in section 7.) |
| Why card title and the struck "Digital-first" | **"Masryef Approach"**, and the Digital-first point is removed (two points remain). |
| The 13 countries of the Impact map | **Malaysia, Singapore, Indonesia, Philippines, Hong Kong, China, South Korea, Japan, India, Saudi Arabia, United Kingdom, United States, Russia** (read from the flags on the "Who We Are?" slide). "10+ countries" becomes "13+ countries" wherever it appears; the form is always **"13+"**, in figures and in sentences alike. |
| About "Since 2018…" "Remove this part" | **Only the three figures** (200+, 100+, 10+) go; the heading and paragraph stay to introduce the timeline. |
| Struck "FINTECH VERTICALS WE ADVISE" label | **The label goes, the chips stay.** |
| Credentials claim, with "three Malaysian" struck | **"A registered Shariah adviser, recognised by regulators."** (decided 30 November: the literal "…adviser with regulators." does not read as English) |
| "Should we add gallery here?" (Insights) | **A proposal only** this round (section 6); nothing is built until Masryef sends event photos. |

---

## 1. Cross-cutting changes

These touch several pages, so they are listed once and referred to below.

### 1.1 MDEC is removed everywhere
"Wherever MDEC mentioned please remove."

| File | Change |
|---|---|
| `src/components/home/Credentials.astro` | Delete the MDEC cell (see 2.2). |
| `src/components/home/Faq.astro`, `src/data/faqs.json` | Rewrite the regulators answer (see 2.10). |
| `src/components/about/Registered.astro` | The whole section goes (see 3.4), so the MDEC line goes with it. |
| `src/data/site.ts` | Fintech sector `regulators`: drop `'MDEC Shariah advisor panel'`. Corporates sector is replaced (1.5), so its MDEC line goes. |
| `src/data/serve.ts` | The corporates answer that cites "MDEC's Shariah adviser panel" goes with the sector (1.5). In `proofOf`, remove the `.replace(/^MDEC /…)` special case (and `proofOf` itself if nothing uses it after 4.1). |

Check: `grep -rni "mdec\|digital economy" src` returns nothing outside `src/pages/polish` and `src/components/polish/Hero.astro`.

### 1.2 The Fintech Association becomes FAOM
"Fintech association change to FAOM – Fintech Association of Malaysia", with a link. The cell in the credentials band reads **FAOM** as its word mark, "Associate member" as its role and "Fintech Association of Malaysia" as its organisation, and becomes a link like the regulator cells (opens in a new tab). Link: `https://fintechmalaysia.org/` (**to confirm**: the PDF shows the link text only, not the address). The FAQ answer uses the same name.

### 1.3 Perth is a representative, not an office (decided)

| Place | Change |
|---|---|
| Home hero globe (`src/components/HeroGlobe.astro`, `src/scripts/hero-globe.js`) | Pins become the six places of "Office & Representatives": **Kuala Lumpur (HQ), Dubai (Hub), Perth, Tashkent, Singapore, Jakarta**. Small role tags as today's "HQ" (HQ for Kuala Lumpur, Hub for Dubai; the four others are plain city pins). Flights run from Kuala Lumpur to each of the five others, staggered so no more than two fly at once. Kuala Lumpur, Singapore (about 300 km away) and Jakarta (about 9° south-east of Singapore) crowd one corner: each of the three gets its own label side (KL left, Singapore right, Jakarta below) so no two labels overlap; check the three together at 1024, 1280, 1440 and 390 px wide (the globe is smallest at 390) and while the globe turns. Pins on the far side of the globe already hide; check the four new ones do too. |
| Home hero copy | "Trusted by 100+ clients across 10+ countries" becomes "**13+ countries**" (1.4). |
| Home Contact clocks (`src/components/home/Contact.astro`) | Two clocks only: Kuala Lumpur (HQ) and Dubai. `.offices` grid from `repeat(3, minmax(0,180px))` to `repeat(2, minmax(0,180px))` (line ~271). |
| Home footer (`src/components/home/SiteFooter.astro`) | Offices: Kuala Lumpur (HQ) and Dubai only; `.offices` grid from `repeat(3, …)` to `repeat(2, …)` (line ~276). The header comment says the planet shows "the three offices lit orange", but the art does not (`art_s10_earth` in `tools/sectionscenes.py` lights KL and other Asian cities, not Dubai or Perth): only the comment is corrected. **The footer and contact art are not regenerated** (see 2.9 on why `tools/build_site_art.py` must not be rerun). |
| Polish footer (`src/components/polish/SiteFooter.astro`, used on About, Expertise, Who we serve, Academy, Insights and every wireframe page) | Keep Perth with its role "Representative" (it is already labelled so). No change. |
| Impact (`src/components/home/Impact.astro`) | See 2.9: the city map becomes a country map, so the Perth label goes. |
| FAQ "Where is Masryef based?" (`Faq.astro`, `faqs.json`) | "Masryef is headquartered in Kuala Lumpur, Malaysia, with a hub in Dubai and representatives in Australia, Uzbekistan, Singapore and Indonesia." |
| Home "3 offices" fact (`Why.astro`) | Removed with the facts row (2.6). |
| About timeline (`src/components/about/Story.astro`) | The "Perth" step goes (3.2). |
| About places (`src/components/about/Presence.astro`) | Perth stays, as a representative; the order changes (3.3). |
| About Beyond (`src/components/about/Beyond.astro`) | "One team across Malaysia, the GCC, Asia and Australia, for clients in more than ten countries." becomes "…for clients in **13+ countries**." |
| `src/data/site.ts` `definition` (lines 8–9, not imported anywhere today) | "…representatives across Asia and Australia…more than ten countries" → "…representatives in Australia, Uzbekistan, Singapore and Indonesia…13+ countries", so it agrees if it is used later. |
| `src/data/site.ts` `places` (wireframe Contact page) | Perth stays, role "Representative" (already). No change. |

### 1.4 "13+ countries" everywhere (decided)
Replace "10+ countries" and "more than ten countries" with 13+ in: `HeroGlobe.astro` (hero proof line), `Impact.astro` (2.9), `about/Beyond.astro` and `site.ts` `definition` (1.3), `serve/Hero.astro` ("Six kinds of clients in more than ten countries" → "Six kinds of clients in 13+ countries"; "Six kinds" stays, see 4.4), and the stale comment in `about/Story.astro`. The insights news item "Masryef now works in six countries" is about the team, not the clients, and stays.

### 1.5 "Corporates" becomes "System providers" (Who we serve)
"Replace corporate with system provider." The shared sector list in `src/data/site.ts` changes, so every page that reads it follows:

- slug `corporates` → `system-providers`; name **"System & technology providers"**; short word on the doors **"System providers"**.
- `forYou`: "For you if you build core-banking, payment or other software that Islamic financial institutions run on."
- `includes`: "Core-banking vendors, payment and software providers, system integrators".
- `challenges`: "Making software Shariah-ready for clients", "Shariah rules that live inside the system", "Explaining compliance to buyers".
- `services`: `['product-system-development', 'strategy']`; `firsts: []`; `regulators: []` (the sector page hides "Regulators we work with" when the list is empty).
- `src/data/serve.ts` extra for the new slug: `short: 'System providers'`, `inline: 'system providers'` (used by the serve hero sentence and the Insights library), chips "Core‑banking vendors", "Payment providers", "Software vendors", "System integrators"; three answers: system development (`by: 'product-system-development'`), Shariah rules in the workflow (`by: 'product-system-development'`), and governance advice buyers can be shown (`by: 'strategy'`). None cites MDEC, and each `by` is one of the sector's own `services`. Copy is proposed, for Masryef to review.
- `src/data/glyphs.ts`: key the existing office drawing (or a new "server/stack" line drawing in the same style) to `system-providers`.
- Other places that name the old key or label: `site.ts` services' `sectors` arrays (strategy and product-system-development: `'corporates'` → `'system-providers'`, matching the new sector's own `services`), and the polish footer's "Who we serve" links (`src/components/polish/SiteFooter.astro`: "Corporates & technology providers" → "System & technology providers", new URL, and the links reordered as 1.6).
- The old URL `/who-we-serve/corporates/` is live only on the review preview (b-masryef.luncur.in, built from `main`), not on masryef.com, so no redirect is needed; confirm with `grep -rn "corporates" src public` after the change (only commented history may remain).

### 1.6 Sector order: Banks → Funds → Fintech
Asked on the home audience cards and shown by the arrow on the Who we serve doors. Reorder `sectors` in `src/data/site.ts` to: Banks, **Funds**, **Fintech**, Digital assets, Financing & Ar‑Rahnu, System providers. Everything that maps over `sectors` (Who we serve hero pills, doors, "Sound familiar?" pills, sector pages, footer if listed, Insights library tabs if they read it) follows. Check the Insights library (`src/data/insights.ts`, `src/components/insights/`) — if its tabs read `sectors` or hard-code `corporates`, update the key and label there too.

### 1.7 "Startup" goes from every card and line
"Remove start up in the card, ditto for all cards." Replace in: home Services intro (2.4), home Audience title and fintech panel name (2.5), FAQ "Can Masryef help fintech startups?" → "Can Masryef help fintechs?" and the "Who does Masryef work with?" answer (reordered banks, funds, fintechs as 1.6; "fintech startups (P2P…)" → "fintechs (P2P…)"; "corporates entering Islamic finance" → "system and technology providers") in `Faq.astro` and `faqs.json`. Check: `grep -rni "start-\?up" src` returns nothing outside `pages/polish`.

### 1.8 Fund management, more visible
"Need to highlight more on Fund management." Done through: the new Fund & Asset Management service tile on the home page, made a wide tile (2.4); funds moved to second place in every sector list (1.6); the Funds panel open by default on the home audience cards (2.5); the hero lede naming funds (2.1); three new FAQ answers and a "Funds" topic (2.10); the services intro naming fund and asset management (2.4).

### 1.9 Light blue, 25% of the colour, site-wide (decided)
The rule stays the one `src/styles/polish.css` already writes down: orange marks the business side, the logo's light blue marks the Shariah side. Today only About carries it well; Home has 2 uses and Insights none.

1. **Tokens.** Move `--sky`, `--sky-ink`, `--sky-tint`, `--sky-word` from `polish.css` into `src/styles/tokens.css` so the home page (which does not load `polish.css`) can use them. `polish.css` keeps referring to the same names. **Name clash:** the home Audience panels set their own `--sky` (a gradient, `style="--sky:…"`, read by `background: var(--sky)`, `Audience.astro` ~lines 100 and 195) and `--sky-base`; rename those two to `--field` and `--field-base` in the same change (2.5), before the token moves, so no panel can pick up the blue token or the token a gradient.
2. **Home**, where blue goes (each is a Shariah-side element):
   - Credentials band: the regulator cells' hover sun becomes a light-blue rise; the "Shariah adviser" role line in `--sky-ink`; the section's sun mark stays orange.
   - Services: the Shariah Endorsement stage and the Shariah Review & Audit stage move from peach to a `--sky-tint` → pale blue field; their check icons and the report's "Compliant" pill in `--sky-ink`; the SGF tile's "Shariah Committee" node outlined in blue. Business tiles (strategy, product, system, fund, training) stay peach, except the Fund tile's screening sheet: screening is Shariah work, so its "Passed" marks and purification line are blue on the peach stage.
   - Process: the endorsement step (the one where "the sun glows for the endorsement") and the review loop after launch drawn in blue; the other steps stay orange. Done in CSS on `.ps-loop` and the inlined SVG in `Process.astro`; `public/art/path-sun.svg` is not edited (the art check in section 8 relies on it).
   - Why: the "Masryef Approach" card stays orange; its two check icons stay ink.
   - Impact stays orange (none of its figures is a Shariah-side outcome).
   - FAQ: the advisor's answer bubble on `--sky-tint` with a blue edge instead of peach (the advisor is the Shariah voice); the "Ask a Shariah Advisor" card stays orange.
   - Contact and footer stay orange.
3. **Expertise**: the Shariah Endorsement, Review & Audit and Fast-Track pieces already use blue in places (13 uses); bring Fast-Track's certificate marks and the "Shariah ready" half of Services to the same strength as About.
4. **Who we serve**: Challenges already marks Shariah answers blue; after the Fit table and proof lines go (4.1, 4.3) the page would lose most of its blue, so the doors' glyph tiles for the Shariah-led sectors (Ar‑Rahnu & co‑ops, Banks) and the "Sound familiar?" Shariah answer markers carry it.
5. **Insights**: the topic chips for "Regulation" and "Shariah contracts" and the calendar's Shariah-audit/training dates in blue.

**Measured, as a report, not a pass/fail gate.** A script (`tools/colour_share.cjs`, Playwright) screenshots each page at 1440 px wide, full height, and counts by area only two colour bands: the **logo blue** band (hue about 200–225°, from `--sky-tint` through `--sky-word` to `--sky-ink`, tints included however pale, so the blue fields count) and the **orange family** (hue about 15–45°, peach tints included). Navy and indigo (the ink, the dark map dots `#3B5288`, night skies) fall outside the blue band and are not counted; neither are greys and whites. It reports blue ÷ (blue + orange) per page. It is **calibrated on About as it is today** (the page the client already accepted as the reference for the blue) before anything changes, so the numbers mean the same thing on every page. Before/after numbers for Home, About, Expertise, Who we serve and Insights go in the PR description, next to the 25% the client named. Home is mostly orange by nature (hero globe and sun, Audience, Process, Contact field), so if the accents above leave it well under 25%, the PR says so and the designer decides whether to add more blue, rather than the script forcing it.

### 1.10 Firsts
The client removed the firsts from Expertise (5.1) and from Who we serve (doors, sector pages and table, 4.1–4.4). This round removes exactly those. The `/expertise/firsts/` pages, the polish footer's "Our firsts" link and Academy's firsts (on hold) stay, and are listed as an open question (section 7). Where a remaining section points at "Our firsts" as its answer (Who we serve "Sound familiar?", digital assets, second answer), the answer keeps answering its challenge ("New asset classes with no precedent": `answers` follow `challenges` in order) and points at Product & System Development instead of the firsts: "Where no precedent exists yet, such as tokenised real-world assets and IEO platforms, we work out the Shariah structure from first principles." The claim "We have done it where nobody had…" comes back only if Masryef confirms (section 7). The now-dead `by === 'firsts'` branch in `src/components/serve/Challenges.astro` (~line 22) and its "Our firsts" link go.

---

## 2. Home page

### 2.1 Hero (`src/components/HeroGlobe.astro`)
- Pins and flights: see 1.3.
- Lede: "Tailored Shariah solutions for fintechs, banks and businesses…" → "Tailored Shariah solutions for **banks, funds and fintechs**, backed by a proven track record and industry recognition." Same text in `src/pages/index.astro`'s meta description.
- Proof line: 13+ countries (1.4).

### 2.2 Credentials band (`src/components/home/Credentials.astro`)
- Claim, with "three Malaysian" struck as marked: "**A registered Shariah adviser, recognised by regulators.**" (decided; the literal "A registered Shariah adviser with regulators." does not read as English).
- Cells: SC, Labuan FSA, SKM, FAOM (1.2). MDEC cell deleted (1.1). Grid goes from 5 to 4 columns (`.cred__cells { grid-template-columns: repeat(4, …) }`). Below 1024 px it is 3 columns today (`Credentials.astro` ~line 213), which would orphan the fourth cell: make it **2 × 2**, with the `3n` / `3n + 1` border and padding rules rewritten as `2n` / `2n + 1`. Check the stacked layout below 768 px too.
- Blue: 1.9.

### 2.3 Services, SGF chart (`src/components/home/Services.astro`)
"Under SGF the Shariah Committee is not under director, it's on the same level with director." Redraw the "Shariah governance framework" artboard:
- Top row: **Board of directors** and **Shariah Committee** side by side, joined by a level line (equal standing).
- Second row: **Management**, under the Board.
- Foot: the four control functions **Shariah Review, Shariah Compliance, Risk, Audit**; Review and Compliance connect up to the Shariah Committee, Risk and Audit up to Management.
- The connector path in the SVG is rewritten to match; the nodes keep their sizes and styles (Board dark, Shariah Committee keyed — in blue per 1.9). Check it at the artboard's designed size and scaled (`data-fit`).

### 2.4 Services, copy and two new tiles (`src/components/home/Services.astro`)
- Intro: "Whether you're launching a fintech startup or enhancing your banking products…" → "We're here to guide you with a customised approach tailored to your goals. Whether you're launching a fintech, **managing a fund or a portfolio**, or enhancing your banking products, we're with you every step of the way."
- "System development → separate it with product development": the "Product & System Development" tile splits in two:
  - **Product Development** — "Islamic finance products structured for scale, from the contract to the documents." Keeps the Murabahah contract artboard, without the dark "Rules in your system" chip.
  - **System Development** — "Shariah rules built into your systems, workflows and integrations." New small artboard in the same family: a system screen with three rule rows ("Profit rate locked at signing", "Late charges routed to charity", "Shariah check before release") each with a check, plus an "Integrated" pill.
- "Fund Management → add, include screening": new tile **Fund & Asset Management** — "Shariah advisory for Islamic funds and portfolios, including compliance screening, fund structuring and ongoing review." Its artboard: a screening sheet with four holdings, three "Passed" and one "Excluded", and a purification line. It is a **wide tile** (`tile--wide`, 2 columns) to put fund management forward (1.8).
- New bento order, per layout (the source order is the 3-column one; the 2-column order is set with `order` inside the `max-width: 1023px` rule):

  | Layout | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
  |---|---|---|---|---|---|
  | 3 columns (≥ 1024 px) | Endorsement (wide) · Strategy | **Fund & Asset Mgmt (wide)** · Product | System · Review & Audit · Training | CTA bar | |
  | 2 columns (768–1023 px) | Endorsement (wide) | Strategy · Product | Fund & Asset Mgmt (wide) | System · Review & Audit | Training (spans 2 at this width only) · then the CTA bar |
  | 1 column (< 768 px) | source order, one tile per row | | | | |

  Five single tiles in two columns would always leave a hole, hence Training spanning both columns at 768–1023 px only (its stage keeps its designed size, centred). Once any tile has an `order` in that rule, the CTA bar needs one too, higher than every tile's, or it keeps `order: 0` and jumps to the top. Acceptance: **no empty grid cell at 1440, 1100, 900 and 390 px**.
- Stage heights: today `.tile:first-of-type + .tile .stage` (lines ~345 and ~807) gives the tall stage only to the tile after the first wide one. Generalise it to `.tile--wide + .tile .stage`, so Product (after the Fund tile) gets the same height as Strategy in the 3-column layout; in the 2-column layout the rule applies to the tile pairs as they sit (Strategy · Product share one row and both get the tall stage). The wide tile's stage is sized for the 420 × 536 certificate (`.artboard--cert`); the Fund artboard gets its own size, `.artboard--fund` 420 × 360 with `data-fit="420"`, and the wide stage's min-height follows its artboard rather than the certificate's.
- The Expertise page and `site.ts` keep their four services for now (section 7 asks whether Expertise should split System Development out and add Fund Management too).

### 2.5 Who we work with (`src/components/home/Audience.astro`)
- Title: "From licensed banks to fintech startups." → "**From licensed banks and funds to fintechs.**" (the client's words "Licence banks, Funds, to fintechs", made into a sentence).
- Panels: five, in this order: Banks & Islamic financial institutions; Fund & asset management companies; **Fintechs** (was "Fintech startups"); Digital exchanges & regulated digital asset platforms; Digital platforms & technology providers. "Corporates entering Islamic finance" (no. 5) is removed.
- The orange ramp stays tied to position, not to the panel: the five panels take five steps of today's six (drop the step between the 4th and the deepest so the last panel keeps the deep rust with white type). Move `sky`/`base`/`light`/`shape` out of the panel data into a position list, and **rename the CSS variables `--sky` → `--field` and `--sky-base` → `--field-base`** (inline style and every `var(--sky…)` in the component), because 1.9 brings a global `--sky` token.
- Fintech panel: the "Fintech verticals we advise" label goes; the chips stay (decided). Its description loses nothing (it does not say "startup").
- Default open panel: **Funds** (index 1), for 1.8. Update the comment ("without JS the fintech panel is open") and `OPEN`.
- Widths: CSS `--closed: clamp(84px, (100% - 580px) / 5, 112px)` and `--open: calc(100% - 5 * (var(--closed) + 12px))` assume five closed panels; with five panels there are four closed: change both `5`s to `4`. Check `src/scripts/home.js` `skies()` has no hard-coded count (it reads the panels), and the stacked layout below 1200 px.

### 2.6 Why Masryef (`src/components/home/Why.astro`)
- Heading: "**Islamic finance that's dynamic, smart, and built for the future.**" (decided).
- Intro: drop the comparison sentence: "Every solution is tailored to your needs and challenges."
- "Remove the approach": the "The usual way" card and the arrow between the cards go.
- The orange card's title: "With Masryef" → "**Masryef Approach**" (decided). Points: Holistic approach, Dynamic solutions (Digital-first removed, decided).
- Layout: the single orange card spans the container; title and its arc on the left, the two points side by side on the right (each point: check icon, key, text). Below 768 px the points stack. The two ornaments stay.
- "50+ years / 3 offices / Diverse scholars": the whole facts row goes, with its CSS and its count-up targets.
- The row-pairing hover (pointing at a row brought its counterpart forward) is pure CSS (`.versus:has(.way__row:hover)…`, `Why.astro` ~lines 232–241) and goes with the `.versus` styles; the header comment is rewritten. `home.js` needs no change: its `[data-count]` handling stays for Impact and simply finds no facts here.

### 2.7 How we work (`src/data/art.json`)
Step 01's deliverable: "You get Feasibility view" → "You get **Business review**". (Sentence case as the other deliverables: "Contract structure", "Operating model".)

### 2.8 (no change) Process otherwise, Awards.

### 2.9 Impact and reach (`src/components/home/Impact.astro`, new map art)
- Title: "Proven across 10+ countries." → "**Proven across multiple countries.**"
- Intro, with "From Kuala Lumpur, Dubai and Perth," struck: "We advise banks, funds and fintechs across Malaysia, the GCC and wider Asia." → since clients now include the UK, US and Russia: "**We advise banks, funds and fintechs across Asia, the GCC and beyond.**"
- Map tile: number "**13+**", caption "**countries our clients come from.**" The map becomes a **world** dot map (today's covers only 28°E–152°E, too narrow for the UK, US and Russia) with the 13 countries' dots in deep orange and the rest of the land in pale peach, same dot style and tile size. No city labels; Kuala Lumpur's beacon stays as the home mark. The tile is a fixed 520 px tall (two 248 px rows plus the gap), with no room for a list of 13 names under the number, caption and 330 px map; so the 13 names are the map's accessible text (a visually hidden list inside the tile) rather than visible type. Visibly, the number and caption say what the orange dots are.
  - **Do not rerun `tools/build_site_art.py`.** It rewrites the whole of `src/data/art.json` from `tools/sectionscenes.py` (whose `S04_STEPS` still says "Feasibility view", undoing 2.7), keeps only pins named `kl`, `du`, `pe`, and re-exports every SVG and the regulator and award images. Instead:
  - Art: a new standalone `tools/countrymap.py`, modelled on `tools/dotmap.py`, to read a world-atlas *countries* TopoJSON (world-atlas@2 `countries-110m.json` or `-50m`), take a world window that fits the 588 × 330 tile (about 130°W–160°E, 62°N–40°S; Russia's far east may be clipped), and mark dots inside the 13 countries (ISO numeric ids: 458, 702, 360, 608, 344, 156, 410, 392, 356, 682, 826, 840, 643). Hong Kong and Singapore are too small to hold a dot at this step: give each a single forced dot at its centre. It writes only `public/art/impact-map.svg` and edits only `art.json`'s `map` key (`map.pins` becomes `{ "kl": [...] }`; `du` and `pe` dropped), leaving `path` untouched. For consistency, also change `S04_STEPS` step 01 in `sectionscenes.py` to "Business review", and make `build_site_art.py` safe to run again: remove `"impact-map"` from its `files` dict and have it keep the existing `map` key of `art.json` when it writes the file, so a later run cannot bring back the old map or the `du`/`pe` pins.
  - If the CDN for world-atlas cannot be reached from the build machine, use the TopoJSON already used for `land-mask.png` if it has country borders; otherwise download once and commit it under `tools/data/` (licence: public domain, Natural Earth).
- The circled "40+ Malaysian financial institutions" tile: no instruction was written beside the circle; it stays as is and is listed in section 7.
- "Remove: RM15bn+": the wide RM 15bn+ tile goes. The grid's third row (`grid-template-rows: 248px 248px auto`) becomes two rows; check the responsive grid below 1024 px has no gap where the tile was. Its sunburst art is no longer used (leave the file; remove its `<img>` and its reveal CSS).
- FAQ "track record" answer: drop the "more than RM 15 billion…" sentence (2.10).

### 2.10 FAQ (`src/components/home/Faq.astro`, mirror in `src/data/faqs.json`)
- Topic groups: the new "Funds" topic must exist in three places or it will not show: the `Topic` union and `topicName` in `Faq.astro`, the topic chips list there, and `faqGroups` in `src/data/site.ts` (`{ id: 'funds', name: 'Funds' }`, after Regulation), which is what the wireframe `/faq/` page renders by. The funds sector page (`[sector].astro`, ~line 106, which today shows the `fintech` group on fintech and digital assets and `services` elsewhere) shows the `funds` group instead.
- Regulators answer: "Yes. Masryef is a registered Shariah adviser with the **Securities Commission Malaysia (SC), the Labuan Financial Services Authority (Labuan FSA) and Suruhanjaya Koperasi Malaysia (SKM)**. It is also an associate member of the **Fintech Association of Malaysia (FAOM)**."
- "Ask a Shariah advisor" → "Ask a Shariah **Advisor**" (capital A, as marked).
- The card's byline "Masryef Advisory, Kuala Lumpur" → "Masryef Advisory".
- "What is Masryef?" answer says "based in Kuala Lumpur": unchanged (only the card's byline was marked).
- "Where is Masryef based?": see 1.3. "Can Masryef help fintech startups?" and "Who does Masryef work with?": see 1.7. "Track record": drop the RM 15 billion sentence (2.9).
- "FAQ: add more about Fund management": a new topic chip **Funds** (between Regulation and Services) and three questions, proposed copy for Masryef to review:
  1. *Does Masryef advise Islamic funds and asset managers?* — "Yes. We advise fund and asset management companies on Shariah-compliant funds and portfolios, from structuring the fund and its documents to the Shariah endorsement investors ask for, and independent review while the fund runs." (popular)
  2. *Do you provide Shariah screening for funds and portfolios?* — "Yes. We screen investments against Shariah criteria before they enter a fund and keep screening them while they are held, with guidance on purifying any income that falls outside the rules." (popular)
  3. *Can Masryef act as the Shariah adviser for a fund in Malaysia or Labuan?* — "Yes. Masryef is a registered Shariah adviser with the Securities Commission Malaysia and the Labuan Financial Services Authority, so we can be appointed as the Shariah adviser for funds under either."
- The "All N" count updates itself (`faqs.length`). Check the "People also ask" list still fits with two more popular questions (it shows the popular ones; if the list grows past its design, mark only question 1 as popular).

### 2.11 Contact (`src/components/home/Contact.astro`)
Two office clocks (1.3). Intent chip "Launching a fintech" stays (it does not say startup).

### 2.12 Home footer (`src/components/home/SiteFooter.astro`)
Two offices (1.3).

---

## 3. About (`src/pages/about.astro`)

### 3.1 Record figures (`src/components/about/Story.astro`)
Remove the three rows (200+, 100+, 10+), the `rows` data and the `.rec` CSS; heading and paragraph stay (decided). Check the gap between the paragraph and the timeline is one section rhythm step (`--head-to-content`), not the old figures' spacing.

### 3.2 Timeline (`Story.astro`)
- Remove the "Perth" step: five steps remain (Founded · Registered · A first of its kind · Dubai · Today).
- "Change city to countries": the stacked tags name countries: Founded adds **Malaysia**; Dubai adds **UAE**; Today adds **Australia, Uzbekistan, Singapore, Indonesia** (the client's order). The stack therefore reads from the foot: Malaysia, UAE, Australia, Uzbekistan, Singapore, Indonesia.
- Today's text: "Representatives in **Australia, Uzbekistan, Singapore and Indonesia**, and Masryef Academy."
- The track grid is `grid-template-columns: repeat(6, …)` (`Story.astro` ~line 147): change it to `repeat(5, …)`, and any narrow-screen variant of it likewise. Check the tallest stack (six tags) still fits above the track on the narrowest layout and the stack-rise motion still plays in order.
- Rewrite the header comment (lines 2–17): it still describes the figures, six steps and "more than ten countries".

### 3.3 Places (`src/components/about/Presence.astro`)
Order: **Kuala Lumpur, Dubai, Perth, Uzbekistan, Singapore, Indonesia** (as given). The lede follows: "Country directors look after the UAE, Australia, Uzbekistan, Singapore and Indonesia." Nothing else depends on the order (there is no presence globe script; `Presence.astro` opens `i === 0`, and Kuala Lumpur stays first).

### 3.4 Remove "Who checks the Shariah" and "Registered with three regulators"
- Remove `<Governance />` and `<Registered />` and their imports from `about.astro`. Delete `src/components/about/Governance.astro` and `Registered.astro` (git keeps them), and remove `chain()` (the Governance line draw) and any Registered/awards-photo script from `src/scripts/polish/about.js`, plus their CSS in `src/styles/about.css` if any lives there.
- Meta description: "…who leads us, where we are and who checks the Shariah." → "…who leads us and where we are."
- **Dead link:** the Insights news item "six-awards" (`src/data/insights.ts` ~line 218, button "Registered and recognised") links to `/about/#registered`. Point it at the home page's awards, `/#awards` (`home/Awards.astro` has `id="awards"`), with the button "Our awards".
- The page's blue (1.9) was carried in part by these two sections: re-measure About after removal and report it.

### 3.5 Footer line, two lines (`src/components/polish/SiteFooter.astro`)
"Business savvy, Shariah ready." → two lines, title case as the client wrote it: "**Business Savvy,**" / "**Shariah Ready.**" (a `<br />`, or two spans that each stay on one line). This footer is shared by About, Expertise, Who we serve, Academy, Insights and every wireframe page, so the change shows on all of them; it is a footer-only change, so it does not touch Academy's own sections. The About hero and the About page title keep sentence case ("Business savvy, Shariah ready."): the footer will differ from them in case. That is accepted, because the client asked for this line in title case; section 7 asks whether the hero should follow.

---

## 4. Who we serve (`src/pages/who-we-serve/index.astro`)

### 4.1 Doors (`src/components/serve/Sectors.astro`)
- "No need to be clickable": each door becomes a plain card (`<div class="door">` inside the `<li>`, not `<a>`); the arrow (`.door__go`) and the hover wash and its arrow fill go. Keep the rise-in motion.
- The struck foot lines (the firsts / Fast-Track / registration proof line on every card) go, with `proofOf` and its CSS if nothing else uses them.
- Order and the sixth card: 1.5, 1.6.
- Heading: "Pick the one closest to you." asks for a choice the cards no longer act on → "**Who we work with.**"
- Lede: "Each has a page of its own: the problems we solve there, the services that fit, the firsts and the regulators." → "**Each kind of client meets its own Shariah questions. Below are the ones we hear most.**" (the doors no longer lead anywhere, so the lede stops promising a page, and it hands over to "Sound familiar?" instead of repeating the hero lede).
- The sector pages stay reachable: the hero's sector names (`serve/Hero.astro` ~line 32) and its finder groups (~line 66) link to `/who-we-serve/<slug>/`, so do the Insights library's "X page" links (`insights/Library.astro` ~line 55) and the polish footer. Only the doors stop linking, as asked. Section 7 asks whether the other links should go too.

### 4.2 Sector pages (`src/pages/who-we-serve/[sector].astro`)
"Remove first in the sector": delete the "Firsts in this sector" block (and the `firstBy`/`Box` imports if unused). Hide "Regulators we work with" when a sector has no regulators (System providers, 1.5).

### 4.3 The table "One team, all six" (`src/components/serve/Fit.astro`)
"Remove this part": remove `<Fit />` and its import from the page, delete `Fit.astro`, and remove `reveal(document.querySelector('[data-fit]'), …)` from `src/scripts/polish/serve.js` (the function already returns on a missing element, but the dead line goes), plus Fit CSS in `src/styles/serve.css` if any. The yellow marks on the earlier screenshot of this table (ticks for Fintech and Digital assets under Review & audit, firsts and regulators struck) are made moot by its removal; but the two added ticks say Masryef also reviews and audits for fintechs and digital-asset platforms, so `shariah-review-audit` is added to the fintech and digital-assets sectors' `services` in `site.ts` (neither has it today), and `'digital-assets'` is added to the `shariah-review-audit` service's own `sectors` list (it has banks, funds, fintech) so the service page agrees. This is an inference from two ticks and is listed in section 7 to confirm. Fintech then has four services; "Services that fit" on the sector page is a 3-column grid (`--cols:3`), so it uses `--cols:2` when a sector has four (two even rows) and 3 otherwise. The yellow X also runs over the whole "Regulators" column, which the sector pages still show ("Regulators we work with"); whether that X means "remove from the table" or "these mappings are wrong" is asked in section 7, and the sector pages keep their lists until then.
- `firstShort` / `firstsOf` in `serve.ts` go if unused afterwards.

### 4.4 Hero and Challenges
- Hero lede (`serve/Hero.astro` ~lines 51–52): "Six kinds of clients in more than ten countries, each with its own products, regulators and pace. We work in all six, and each has a page of its own." → "Six kinds of clients in **13+ countries**, each with its own products, regulators and pace. **We work in all six.**" ("Six kinds" stays: still six sectors after the swap.) Its sector names follow the new order.
- Challenges: pills follow the new order; the digital-assets answer pointing at "Our firsts": 1.10. The fintech answer "We did it first for commission-based and revenue-based financing." stays (it is a claim about work, not a link to the firsts) unless Masryef says otherwise (section 7).
- Page meta description: "…digital assets, Ar-Rahnu and cooperatives, and corporates: find your sector, the problems we solve in it and the work we have done." → "…digital assets, Ar-Rahnu and cooperatives, and system providers: find your sector and the problems we solve in it."

---

## 5. Expertise (`src/pages/expertise/index.astro`)

### 5.1 Remove the firsts list
Remove `<Firsts />` and its import; delete `src/components/expertise/Firsts.astro`; remove the "2 · Our firsts" block from `src/scripts/polish/expertise.js` (it is guarded by `if (firsts)`, but the dead code goes) and Firsts CSS from `src/styles/expertise.css`. Meta description: drop "the firsts we advised on". Check the Hero → Services spacing and that section numbering comments in `expertise.js` still make sense.

### 5.2 Fast-Track
"Maintain as per now (but will check after the regulator comes with the update)." No change.

---

## 6. Insights: the gallery question (proposal only, decided)
Masryef asked: "Should we add gallery here? To update our event update?" Our answer to send back:

> Yes, it fits. Insights already has the calendar of coming events; a gallery would sit right after it as **"Where we've been"**: a row of event photos, each with the event name, the date and one line on Masryef's part (a talk, a panel, a training). The newest four show on the page, the rest open on the Events page. To build it we need, per event: 3–6 photos you have the right to publish, the event name, the date and one line. Until the photos arrive, the section stays out of the page.

---

## 7. Open questions for Masryef (sent with the next preview)
1. (Decided on 30 November: "A registered Shariah adviser, recognised by regulators.")
2. FAOM link address: is `https://fintechmalaysia.org/` the one to use?
3. The circled "40+ Malaysian financial institutions" on Impact: keep, change, or remove?
4. Expertise: should it also split System Development from Product Development and add Fund Management as services, as on the home page?
5. Firsts: with the lists gone from Expertise and Who we serve, should the `/expertise/firsts/` pages and the footer's "Our firsts" link go too? And may the site still say "first" in sentences: the Who we serve fintech answer ("We did it first for…"), About's timeline step "A first of its kind", the About hero lede ("many of them the first of their kind", `AboutHero.astro` ~line 56), the Insights hero ("Notes from the advisers behind 11 first-of-their-kind products", `insights/Hero.astro` ~line 55)? Also: may the digital-assets answer say again "We have done it where nobody had…"?
6. Sector pages: the doors are no longer clickable, as asked. The sector pages are still linked from the Who we serve hero, the Insights library and the footer. Should those links and the six pages stay, or go?
7. Who we serve table: the yellow X over the "Regulators" column — did it only mean "take it out of the table" (the table is gone), or are the regulators listed per sector wrong? The sector pages still list them. And the two yellow ticks: we read them as "we also do review and audit for fintechs and digital assets" and added that service to both sectors; is that right?
8. "50+ years", "3 offices" and "Who checks the Shariah" were removed. The same claims appear elsewhere: "over 50 years of combined senior experience" (FAQ "What makes Masryef different…"), "more than five decades" (About story paragraph and Leaders), and the FAQ "How do you ensure regulatory compliance in Malaysia?" repeats the governance claims (independent Shariah audit, documented references, quarterly reports). Keep them, or remove them too?
9. Why heading: the red mark before "Islamic finance" read as an "A" or "M" (perhaps "Make…"); we used "Islamic finance that's dynamic, smart, and built for the future." Is that what you meant?
10. "Business Savvy, Shariah Ready." is now title case in the footer, as asked; should the About hero and page title follow?
11. New copy for review: the three Fund FAQ answers, the two new service tiles (System Development, Fund & Asset Management), the System providers sector, the Who we serve ledes.

---

## 8. Order of work and checks

**Order** (each step builds and is looked at before the next):
1. Data and tokens: `site.ts` (order, System providers, MDEC, review-audit, `faqGroups`, `definition`), `serve.ts`, `glyphs.ts`, `faqs.json`, `insights.ts` (awards link), `art.json` step 01, the Audience `--field` rename, then blue tokens into `tokens.css`.
2. Removals: About Governance + Registered + figures, Expertise Firsts, Who we serve Fit, home Why "usual way" + facts, Impact RM15bn, Credentials MDEC, Perth office entries.
3. Edits: copy changes, Credentials 4 cells + FAOM, SGF chart, Services split + Fund tile + new order, Audience 5 panels, Why single card, Story timeline, Presence order, doors as cards, sector page firsts, footer line, contact clocks.
4. New art: world country map for Impact; hero globe six pins and flights.
5. Light blue pass (1.9) and the colour-share measurement (calibrated on About before step 1, so the "before" numbers are true).
6. Repo docs, so they no longer state removed facts as current: `PRODUCT.md` "Evidence on Hand" (lines ~52–54: drop the MDEC panel, RM 15bn+; "10+ or 13 countries" → 13+; registrations add FAOM; firsts kept as evidence but no longer a page pillar — line ~21 "a pioneer (a list of first-of-their-kind products)" rewritten to match what the site now shows); `DESIGN.md` (~lines 381 and 389: the hero globe's three pins → six places; the record's figure rows removed); `README.md` (~line 93: hero pins and the "three offices"; add a "Latest" paragraph for this round pointing at docs/17).

**Checks before the PR:**
- `npm run build` passes with no warnings about missing imports (it also fails on a leftover `corporates` slug, because `[service].astro` calls `sectorBy`).
- Greps **over `src/` only** (`tools/` and `docs/` keep history) return nothing outside `src/pages/polish` and `src/components/polish/Hero.astro`: `mdec`, `digital economy`, `start-\?up`, `RM *15`, `Feasibility`, `three regulators`, `three Malaysian`, `corporates`, `10+ countries`, `more than ten countries`, `#registered`, `#governance`.
- **Link crawl of `dist/`:** a small script lists every internal `href` (and `#anchor`) in the built HTML and reports any that does not resolve to a built page, an existing `id` on it, or a source path in `public/_redirects` (the language prefixes `/ar/`, `/uz/`, `/ru/` and the four masryef.com articles resolve that way on purpose). It is run first on a build of `main` as it is, and only failures that are new on this branch count. It catches the old awards link, the polish footer's sector links and anything pointing at removed sections.
- `dist/who-we-serve/system-providers/index.html` exists and `dist/who-we-serve/corporates/` does not.
- `git diff src/data/art.json` touches only `map` and step 01's `get`; `git status public/` shows only `public/art/impact-map.svg` changed (no regulator, award or other art re-exported).
- Screenshots at 1440, 1024, 768 and 390 px of every changed section, on Home, About, Expertise, Who we serve, one sector page and Insights, checked for overlap, orphans and empty grid cells; the hero globe checked while turning (KL, Singapore and Jakarta labels together).
- No console errors on any page (removed sections' scripts are guarded or removed).
- Reduced motion: removed and new sections show their final state.
- Colour share per page (1.9), before and after, in the PR description.
- Keyboard: the home audience panels still open with Enter/Space; the doors are no longer in the tab order (they are not links).

---

## 9. Round 2: Masryef's answers to the open questions

The questions in section 7 went to Masryef as a short list (Google Doc, "Masryef – Pertanyaan konfirmasi feedback 24 Nov"). Their answers, how we read them, and what changed:

| # | Question | Answer | What changed |
|---|---|---|---|
| 1 | FAOM link: fintechmalaysia.org? | Yes | Nothing; the link stays. |
| 2 | The circled "40+ Malaysian financial institutions" | Remove | The 40+ tile is gone from Impact; client retention spans the two columns under clients and products. The FAQ "track record" answer no longer gives a number. |
| 3 | Should Expertise split System Development out and add fund management, as on the home page? | Yes | `site.ts` services: Product & System Development becomes **Product Development** and **System Development**; **Fund Development** and **Asset Management** are added (seven services, seven service pages). Expertise ("Seven services, from the first idea to a fund that stays compliant.") shows them in two halves, one above the other: Business Savvy (strategy, product, system, fund development) and Shariah Ready (endorsement, review and audit, asset management). Footers, About, sector data and the sample article follow the new addresses. |
| 4 | Take down the firsts' pages and the footer link? Is the word "first" still fine? | Yes; the word is fine, the lists of firsts are not | `/expertise/firsts/` and its eleven pages are gone, with the footer link and the service pages' "Related firsts". The Insights hero no longer counts them ("many first-of-their-kind products"). Academy's list of firsts stayed as text, without links (since hidden altogether, section 10), until Academy is reviewed in mid-December. Sentences such as "many of them the first of their kind" stay. The one sentence that named two specific firsts (Who we serve, fintech: "We did it first for commission-based and revenue-based financing") now reads "…help build it into products such as commission-based and revenue-based financing", since it repeated the list Masryef wants out. The Insights page description no longer counts the firsts either. Old addresses of the removed pages redirect (`public/_redirects`). |
| 5 | Keep the sector pages? | Take them down unless they matter for search | They do not matter yet (grey wireframes with "to write" and "to confirm", on a site not yet at masryef.com), so the six pages are gone. Every link to them now opens Who we serve on that sector's "Sound familiar?" tab: `/who-we-serve/?sector=funds#familiar` (footer, Insights library, service pages); the hero's names jump there in place. They can come back as real pages if search needs them later. |
| 6 | The struck Regulators column | Remove the whole table; the service is mostly the same for every client | Already done in round 1. The per-sector regulator lists went with the sector pages, and the sectors' unused `services`, `firsts` and `regulators` fields were dropped from `site.ts`. |
| 7 | The Review & Audit ticks for fintech and digital assets | Same as above | Kept as done in round 1. |
| 8 | "Over 50 years", "five decades" and the Shariah audit claims in the FAQ | Remove | FAQ "What makes Masryef different" and About's story and leaders no longer give years; the FAQ on regulatory compliance keeps the framework and the standards and drops the audit functions, fatwa procedures and quarterly reports. |
| 9 | The Why heading | "Which heading?" | Answered: the heading of the home page's "Why Masryef" section, which read "Islamic finance should be dynamic, smart, and built for the future." and now reads "Islamic finance that's dynamic, smart, and built for the future." |
| 10 | Title case on the About heading too? | Yes | About's hero and page title read "Business Savvy, Shariah Ready."; the Expertise halves use the same case. |
| 11 | Check the new copy | Listed the cards as "Fund Development", "Asset Management", "System Development" | The home page's wide Fund & Asset Management tile becomes two tiles, **Fund Development** (a fund structure sheet, on peach) and **Asset Management** (the screening sheet, on light blue); the bento is now three rows of three. The three fund FAQ answers and the System Providers sector stay as written. |
| 12 | Event photos for an Insights gallery | Yes, they will send them | Nothing yet; the gallery is built when the photos arrive (section 6). |

Still open from round 1: the light blue share on About, Who we serve and Insights (section 1.9), a decision for the designer.

## 10. The light blue on About, Who we serve and Insights (decided 1 December)

Measured with `tools/colour_share.cjs` (blue ÷ blue + orange, 1440px, full page):

| Page | Before | After | What changed |
|---|---|---|---|
| About | 3.3% | 21.4% | The close ("Let's talk about what you're building.") is a light-blue field, so the page's two fields are one of each colour. |
| Who we serve | 2.2% | 15.8% | The hero's panel ("What our clients run and build") is a light-blue field. Turning "Sound familiar?" blue instead, as first proposed, was tried and measured 82% blue (it is nearly all of the page's colour), so it stays orange. |
| Insights | 1.3% | 44.2% | The lead article's cover is a light-blue field. Over the 25% Masryef named; the cover can go back to the sunrise if the page should stay mostly orange. |

All three use one new token, `--grad-sky-field` (the same light-blue field as the home page's "Ask a Shariah Advisor" card). Academy's "Taught from the work we do", which joins the syllabus to the firsts, is hidden (`SHOW_PRACTICE` in `src/pages/academy/index.astro`) until Academy is reviewed in mid-December.
