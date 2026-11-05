# 13 · Expertise page revamp: the brief, 5 to 6 references per section, and a new design

The Expertise page at [b-masryef.luncur.in/expertise/](https://b-masryef.luncur.in/expertise/) is the hub of the advisory services, the firsts and Fast-Track (site plan, [10](10-site-ia-v2.md), section 6.3). Before this round the page was a low-fidelity wireframe: grey cards in grids, with the plan's content in the plan's order but no design. This round keeps that content and gives each section a design of its own. Two changes to the plan's structure: Fast-Track leaves the services grid for a section of its own, because it is a different offer for a different buyer, with its own way in; and 'Which service do I need?' joins How we work, because its three starting points (an idea, a product, a live product) are places on the same path.

**In Figma** (the Masryef file): page **10.00** holds this brief; pages **10.01** to **10.06** hold one section each: the brief, the references, what makes them good, the design and its critique on the left, and the new section from the code (desktop and phone) on the right.

The Mobbin images are third-party, so they are not committed; every reference keeps its Mobbin link.

## The page

**Its job.** The home page says what Masryef does, and the About page proves who Masryef is. The Expertise page shows what Masryef can do for one product: that it has done this before, and first; what each service delivers; how the work runs and where to join it; and how fast a certificate can come. A buyer leaves it knowing what to ask for.

**Who reads it.**

- Advisory buyers with a product in mind: founders, and product, compliance and business heads at fintechs, banks, funds, digital-asset platforms and corporates. They arrive from the menu, the home page's services, a search for a service or a referral, and ask three things: have you done something like mine, what would I get, and how does it run?
- Fast-Track buyers: Islamic financing providers and Ar-Rahnu operators, often small teams, who need a Shariah certificate quickly for a standard product.
- The people who approve the buyer's choice: boards, Shariah committees, investors, and the partners who introduce Masryef.
- Learners who come looking for the old Training service. They need one clear way to Masryef Academy.

**What they should remember.** From concept to certificate, and after launch. Masryef has done it where nobody had, and there is a clear place for my product to start.

**Six messages, in the order a buyer asks.**

1. **What.** Masryef takes a product from the first idea to the Shariah certificate, and keeps it compliant after launch.
2. **Proof.** It has done this first: 11 first-of-their-kind products, and counting, in fintech, funds, digital assets and banking.
3. **Services.** Four advisory services follow a product's life: shape the business, build the product, certify it, keep it compliant. Each one says what you get. Training is now Masryef Academy.
4. **How.** One path of six steps, from idea to endorsement, each ending in something you hold, then review and audit after launch. You join it where you are.
5. **Speed.** For standard Islamic financing and Ar-Rahnu products, a Shariah certificate in 3 days.
6. **Next step.** Say what you are building, and the form opens ready for the right team.

**What must be true for the whole page: information.**

- Every fact comes from Masryef's brief, today's site (the Our Services page and the FAQ) or the approved site plan (docs/10). Nothing is invented: no case-study results, client quotes, prices, durations or numbers Masryef has not given.
- The firsts are worded the same everywhere (home page, this page, the case studies), and a first names its market (world, Malaysia) only where the brief does.
- Client names are shown as the brief gives them, and Masryef confirms permission before launch.
- Fast-Track: only '3 days' and 'Islamic financing and Ar-Rahnu' come from the brief. How it works and the days are proposed, and the page says so.
- Sections follow the order a buyer asks: what do you do, have you done it, what exactly, how does it run, how fast, what now.
- Services, firsts and steps come from one data file (src/data/site.ts), so every page says the same thing and Masryef can add a first without a redesign.

**What must be true for the whole page: delivery.**

- Skim test: reading only each section's focal point tells the whole story.
- Every section has its own layout and its own focal point. None repeats another section's composition, or a home or About section's layout.
- It belongs to skin B on the polish rules: a white page, ink type in Inter Tight, the orange family, the logo's arc as the one shape, hairlines and pills, and the polish sizes, spacing and corners.
- The About page's colour code holds: orange for the business side (shaping and building the product), light blue for the Shariah side (the certificate, review and audit).
- Rhythm: quiet and bold sections take turns. At most two orange fields, never next to each other.
- One primary action on every screen: Let's talk. Fast-Track has its own clear way in.
- Every service and every first links to its own page.
- Works on a phone at 390px, with each focal point still the first thing you see.
- Motion: one meaningful moment per section. Nothing waits for a scroll to become readable, and reduced motion shows the final state.
- Accessible: text contrast of at least 4.5:1, visible focus, and a filter and choices that work with a keyboard and say what they changed.

| # | Section | The visitor asks | Focal point |
|---|---|---|---|
| 1 | Hero | What can you do for my product? | Every route from concept to certificate, engraved in one figure over the headline. |
| 2 | Our firsts | Have you done something like mine before? | The firsts themselves: eleven products nobody had made Shariah-compliant before, read as one record. |
| 3 | Services | What exactly do you do, and what would I get? | Four services in the order a product needs them, each with what you get. |
| 4 | How we work | What would working with you look like, and where do I start? | One path from idea to endorsement and on past launch, with the three places you can join it. |
| 5 | Fast-Track | I need a certificate, fast. Can you? | '3 days', the promise, as the biggest thing in the section. |
| 6 | Close | How do I start? | The brief's own line, 'Let's talk about what you're building', with the blank filled in by the visitor. |

---

## 1 · Hero

**The visitor asks:** What can you do for my product?

**Job:** Say in one line what Masryef's expertise covers, and let the firsts start inside the first screen.

**Focal point:** Every route from concept to certificate, engraved in one figure over the headline.

**Before this round:** One solid arc over the headline, on an orange and a light blue point. The idea is right, the logo's arc spanning the words, but the arc reads as a plain swoosh, and the designer found the focal point too lazy.

**Earlier round:** First design (replaced at the designer's request, who found its focal point too plain): one solid sunrise arc over the headline, on an orange and a light blue point; its references were Linear, Giga, beehiiv, Intercom, Daylight, TheyDo.

**What must be true: information**

- The headline: From concept to certificate. (site plan, 6.3)
- The line under it: end-to-end Shariah advisory; we shape the business, structure the product, certify it and keep it compliant after launch (today's services intro, as the wireframe rewrote it).
- After launch belongs to the span: review and audit keep a live product compliant.
- Two ways on: Let's talk, and a way straight to Fast-Track for a buyer who only needs a certificate.

**What must be true: delivery**

- The two ends, concept and certificate, are seen as one span before the lede is read.
- Short: the firsts begin inside the first screen at 1440 by 900 (the brief asks the page to open with them).
- Neither the home hero (no globe, no sky) nor the About hero (no name device).
- One primary action, Let's talk.
- On a phone, the headline and both actions fit the first screen.

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Linear (Method page) | On a dark page, a small 'The Linear Method' label, the serif title 'Practices for building' and a short paragraph, centred; under them two large hairline circles overlap, the lens between them filled with fine hatching and one arc picked out in white. | The one picture is pure geometry, two circles and the lens they make, and the fine hatching makes a plain shape look made with care. | Draw the lens between two circles in fine lines, as the hero's one figure. | [Open on Mobbin](https://mobbin.com/sites/sections/66f59864-ae93-419b-89c9-e53fbb46a3f3) |
| 2 | SIGMA (About page) | A quiet centred title, 'ABOUT SIGMA', and one small line, then a large drawing of thin overlapping rings, lens elements in black line on white, filling the rest of the screen. | One delicate line object, drawn from what the company makes, carries the page; the thin lines keep it calm at a large size. | One delicate figure drawn from the brand's own shape, in thin lines, with white around it. | [Open on Mobbin](https://mobbin.com/sites/sections/cc9aa8a6-ff7b-4f0e-a0c7-76f65d0c9576) |
| 3 | Linear (product page) | A centred two-line headline, 'From roadmap to release, all in a single tool.', a short paragraph, and under it one object: a stack of thin outlined layers, each labelled with a stage, with quiet labels at the sides. | The headline names a span and the one object is that span made visible, so the picture explains the words instead of decorating them. | Make the figure the span the headline names: every route from concept to certificate. | [Open on Mobbin](https://mobbin.com/sites/sections/f8b93019-f62b-4e58-8f0d-e577baa204f3) |
| 4 | Spade (risk page) | A headline, 'Confidence in every authorization', with a small label, a paragraph and one button at the left; on the right one large padlock drawn entirely in fine contour lines on white. | Many fine lines make one simple object look engraved and valuable, with no fill and no shading. | Build the figure from many fine lines, like an engraving, so a simple shape looks crafted. | [Open on Mobbin](https://mobbin.com/sites/sections/c2c62fd8-3a53-4d28-9254-ce38c1f51bad) |
| 5 | Altitude (cards page) | On a sky field, a small 'Cards and Spend' label, a centred three-line headline and a short paragraph; below them one card in a thin outline sits on a thin horizon line that runs across the field. | The page has one object and it sits on a line, so it looks placed, not floating; the centred type around it stays quiet. | Stand the figure on its two points, with the type centred and calm under it. | [Open on Mobbin](https://mobbin.com/sites/sections/17dcb2d8-90b9-4815-84e6-e002897057cb) |
| 6 | Headspace (About page) | On a yellow field, 'About Headspace' in large type at the left and a short line on the mission; on the right one large orange sphere, the brand's own dot, with a small smiling face and a soft shadow. | The focal point is the brand's own mark, made large, so the page is recognisably theirs without a new illustration. | Use the logo's own arc as the figure, not a new illustration. | [Open on Mobbin](https://mobbin.com/sites/sections/aa196a75-3bb2-41ea-81ef-26168acdaf9b) |

**What makes them good**

- **One figure, drawn from the brand's own shape.** SIGMA draws its lens elements and Headspace enlarges its dot, so each page is theirs at a glance without a new illustration.
- **Fine lines make a plain shape look crafted.** Linear's hatched lens and Spade's contour padlock are simple shapes, made rich by many thin lines rather than colour or shading.
- **The figure is the span the headline names.** Linear's stack is the road from roadmap to release, so the picture explains the words instead of decorating them.
- **One object, placed, with calm around it.** Altitude's card sits on a line under centred, quiet type, so the one object is unmistakably the focus.

**The design: Every route.** The headline is set like the logo's wordmark and the logo's arc spans it, in the logo's proportion, now engraved: fifteen fine routes, arcs of circles that all leave the same orange point (where the work starts, the business side) and land on the same light blue point (where the certificate lands, the Shariah side). They fill the logo's crescent over a faint flat tint of the crescent itself: one strong outer route, hairlines inside, each a step lighter. One picture: many products, one start and one finish, drawn like the fine engraving on a certificate. It is still the short, centred lockup, so the firsts begin in the first screen, and it shares nothing with the home's globe, its concentric rings or the About page's letters. Under the arc, "certificate." is set in the logo's blue: the logo's two colours, an orange arc over a blue name. The moment: every route is drawn at once from the concept to the certificate, then the light blue point lands.

| Part of the design | From |
|---|---|
| The logo's crescent engraved: fine arcs inside the lens, not under it | Linear (Method page) |
| One delicate figure from the brand's own shape, with white around it | SIGMA, Headspace |
| The figure is the span the headline names: every route from concept to certificate | Linear (product page) |
| One strong outer route and hairlines inside, each a step lighter, like an engraving | Spade, the arc's lighter steps |
| The figure stands on its two points, the type centred and calm under it | Altitude |
| Orange where the routes leave, light blue where they land | The page's two-sides code |

**How it fits the page:** It keeps the page's colour code: every route leaves the orange point and lands on the light blue one, the same light blue point Fast-Track's last hop lands on. It is the logo's own arc, engraved, so it can't be mistaken for the home hero's globe or the About hero's Arabic words, and it shows no certificate document, which the home page's services already do.

**To confirm with Masryef:**

- The headline 'From concept to certificate.' is the site plan's proposal; Masryef confirms or replaces it.

**Design critique** (An independent reviewer (Opus, high effort) checked the live page at 1440, 1199, 1024, 768, 390 and 320px, with motion and with ?still, with zoomed crops of both ends, against the six references and the home and About heroes.)

- The figure is now the first thing seen at 1440, but the first version was the same idea with more lines: twenty routes rising from almost flat to the logo's curve filled a dome, not the logo's crescent, and at a glance it read as a striped dome or a rainbow.
- Major: the dome had lost the logo's lens (about 20% of its width thick) and looked like the home page's striped concentric half-rings; Linear's Method page hatches inside the lens, not under it.
- Major: twenty round-capped strokes piled up at the two points; the right end became a dark orange blob and the left a pale loose wedge.
- Major: the thinning below 1200px kept the top two routes, so the top line looked doubled.
- Major: the opening was one mask sliding across with a straight slanted front, a sweep rather than drawing.
- Minor: at 1440x900 the next heading ended at 904px, cut by the fold; the faintest routes almost vanished; the points disappeared in high-contrast modes.
- Re-check after the changes: all eight fixes work, and it reads as the logo's crescent, engraved, no longer a dome or an echo of the home page's rings; no blockers or majors left. Minor: the routes stopped a few pixels short of the points, the right end was still heavy, the outer route was heavy on phones, and the rules had to record the 12%.

**What changed after it**

- The routes fill only the logo's crescent (4.9 times as wide as tall, 12% of its width thick in the middle, a little fuller than the logo's 8% so the engraving has room), over a faint flat tint of the crescent, so the logo's silhouette reads at a glance.
- Fifteen routes: one strong outer route (2.6px) and 1px hairlines inside at 0.5 to 0.95 opacity; flat ends, every route stopping just short of the points, and a 3px white ring around each point.
- Below 1200px every other route, counted from the outer one, is left out, so eight evenly spaced routes remain.
- Every route is drawn at once on its own stroke, leaving the orange point together and arriving together; then the tint and the light blue point land, and the dashes are dropped.
- The figure is back to 854 by 178px at 1440, so the firsts heading ends at 893px, inside the first screen; the figure keeps its colours in high-contrast modes.
- After the re-check: the routes run into the points' white rings; the hairlines end in the logo's orange rather than the deep end of the sunrise, so the certificate's end is as light as the concept's; the outer route is 2px on phones; the shape rules record the 12%.

---

## 2 · Our firsts

**The visitor asks:** Have you done something like mine before?

**Job:** Prove that Masryef goes first, with products a buyer recognises, and let each buyer find the firsts in their own field.

**Focal point:** The firsts themselves: eleven products nobody had made Shariah-compliant before, read as one record.

**Before this round:** Six cards in a three-by-two grid with sector tags and a link to all 11. The strongest content on the site looks like any card grid, and five of the eleven are hidden.

**What must be true: information**

- All 11 firsts, worded as in the brief, each with its client where the brief names one, and its sector.
- Where it was a first (world, Malaysia) only where the brief says so.
- A filter by sector, with a count for each: fintech, funds, digital assets, banks (site plan, 6.3).
- Each first opens its case study, and one link goes to the page of all firsts.
- 'And counting': the brief says 'and more'. The count of 11 is ours, and Masryef confirms it.

**What must be true: delivery**

- All eleven show at once on a desktop, with nothing behind a carousel or a 'show more'.
- The word 'First' is read eleven times before any detail: the repetition is the proof.
- Client names read as names in type, not as missing logos.
- The filter keeps the visitor's place and says how many firsts it shows. Without JavaScript all 11 show.
- Not About's record (no figure rows, no timeline) and no home section's layout.
- On a phone each first is one block: the product first, then the client and sector.

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Locomotive | Under a small 'Featured work' label, five project names in a very large serif, centred, one per row, each row split from the next by a full-width hairline. | The names are the section. Set this large and stacked on hairlines, the list itself is the picture, and nothing else is needed to decorate it. | The list is the picture: one large line per first, on hairlines. | [Open on Mobbin](https://mobbin.com/sites/sections/d7f7059d-53e2-4055-83e2-4408b715a307) |
| 2 | Locomotive | 'All projects' with its count (43) set small beside it, and under it a plain index in three columns, project, industry and city, one row per project at one small size. | Each column holds one kind of fact, so the eye can run down the industries or the cities without reading the names, and the count says how many there are before the list starts. | Quiet facts at the end of each row, one kind of fact per column. | [Open on Mobbin](https://mobbin.com/sites/sections/280c1a2d-41d4-4495-a4bd-816763c93ad3) |
| 3 | Aino Agency | A long index of client names and years in small monospaced capitals, the current clients in black and the past ones in light grey, all in one list. | Nothing is hidden: the whole list stays on screen, and the colour of the type alone says which rows matter now. | Filter by dimming, not hiding: the chosen field stays dark and the rest fall back, still readable. | [Open on Mobbin](https://mobbin.com/sites/sections/aee9192a-eebd-4223-989c-64543cf5ec44) |
| 4 | Fibery | Filter pills above the customer stories, each with a count beside its name (Product Management 12, Software Development 11), the chosen one filled. | The count on each pill says how much is behind it before it is pressed, so the visitor picks a field that has something for them. | A count on every filter pill. | [Open on Mobbin](https://mobbin.com/sites/sections/bb797393-b368-4916-8b34-9a207a739730) |
| 5 | Retool | 'Customer stories' with a row of industry chips, and the line 'Showing 25 of 41 results' above a grid of stories. | One plain line says what the filter did, so the visitor knows how much of the list they are looking at. | One line that says what the filter shows. | [Open on Mobbin](https://mobbin.com/sites/sections/da031177-f624-4743-94b8-254c6282b647) |
| 6 | TinyWins | A large two-part headline, and under it one row of three short proof lines in small type, among them '7 unicorns and counting'. | The count is stated as a plain fact with 'and counting', so it reads as a record still growing, not a final number. | 'And counting': the count as a record still growing. | [Open on Mobbin](https://mobbin.com/sites/sections/eb379572-6bc5-4f91-8ad9-ef6a2ff09f11) |

**What makes them good**

- **The list is the picture.** Locomotive sets its project names large on hairlines, so the record needs no images, logos or cards.
- **One kind of fact per column.** Locomotive's index keeps the industry and the city in their own columns, so they can be scanned without reading the names.
- **Filters that keep everything in view.** Aino dims instead of hiding, and Fibery and Retool say how much each choice holds and how much is shown.
- **A record still growing.** TinyWins says 'and counting', so the number reads as a floor.

**The design: The record of firsts.** Every first is one row on a hairline, its title set large and starting with the same word, so 'First' stacks into one rust column that is read eleven times before any detail. Where the brief says where it was a first, a small flag follows the title it qualifies. The right column holds one kind of fact per line: the client, where the brief names one, then the field. Pills with a count each pick a field: its rows keep their ink and rust and the others fall back to mist, so all eleven stay in view and nobody loses their place, and one line says how many the field holds. Each row opens its case study. The moment is the filter: as a field is chosen, the rust word stays lit on its rows and fades on the rest.

| Part of the design | From |
|---|---|
| One large row per first, on hairlines | Locomotive (featured work) |
| 'First' at the start of every title, stacked into one rust column | New: the brief's own wording |
| One kind of fact per line at the end of each row: the client, then the field | Locomotive (index) |
| Filter by dimming: the chosen field stays dark, the rest fall back | Aino |
| A count on every pill, and one line that says what is shown | Fibery, Retool |
| 'And counting' in the heading | TinyWins |

**How it fits the page:** Rust, the business side's colour for words, marks the one word that carries the proof. It is a typographic record: no figure rows or timeline as on About, and no home section's layout.

**To confirm with Masryef:**

- The count: 11 is our merge of the brief's two lists, and the brief adds 'and more'.
- Permission to name each client, and the clients behind the five unnamed firsts.
- Where each of the six named firsts was a first (the world or Malaysia), and the years.

**Design critique** (An independent reviewer (Opus, high effort) checked the screenshots, the code and the live page at 1440, 1280, 1024, 768, 390 and 360px, used every filter with the mouse, the keyboard and without JavaScript, and measured contrast in each state.)

- On desktop it works: the eleven rust 'First' words stack into one column read as proof in about three seconds, the dimming filter keeps every row in view, and it looks like nothing on About or the home page.
- Blocker: on phones the filter could not scroll (a fieldset is as wide as its content by default), so 'Digital assets' was cut off and 'Banks' could not be reached.
- Major: the market flags on dimmed rows faded to about 2:1.
- Major: without JavaScript the count line kept saying 'Showing all 11' while a field was chosen.
- Major: the right column mixed two kinds of fact (a client on six rows, a flag on five), so the field landed at a different place on almost every row, and the world firsts were the smallest text on their rows.
- Major: between 768 and 1023px the titles ran to three lines and the section was 2204px tall.
- Minor: about 1.7 screens tall at 1440; a stray dot inside the flags on phones; the rust column started 8px right of the heading; dimmed rows kept their field and arrow in full ink; the flag's padding was off the spacing scale; colour fades still played with reduced motion.

**What changed after it**

- The pill row can scroll on phones, and every field can be reached and chosen.
- On a dimmed row the flag turns to mist type with no fill (5.6:1), and the field and the arrow dim with the title.
- One count line per field sits in the page and CSS shows the chosen one, so it is right without JavaScript; the script only announces it to screen readers.
- The flag moved back beside the title it qualifies, kept on one line with the title's last word; the right column holds the client over the field on every row.
- Below 1024px each first is the phone's single block, its title at 24px, with the client and field beneath (1738px at 768, down from 2204).
- Rows are 16px tighter and the meta column 240px (1502px at 1440); the type starts on the content's left edge and the hover wash bleeds past it; the flag uses 8px padding; with reduced motion nothing fades or moves.
- The per-field rules are written from the data, so a new field needs no CSS.

---

## 3 · Services

**The visitor asks:** What exactly do you do, and what would I get?

**Job:** Present the four advisory services as things you can ask for, each with what you get and when in a product's life you need it, and send training to Masryef Academy.

**Focal point:** Four services in the order a product needs them, each with what you get.

**Before this round:** Seven equal cards: the four services, Fast-Track and Training, each a name and a line. Nothing says what you get or when you need it, and Training looks like a service still sold here.

**What must be true: information**

- The four services and what you get from each, from today's Our Services page (for Strategy: a business model roadmap, governance and compliance alignment, board-level advice, regulatory and market entry).
- For each: one line on what it is, when you need it (an idea, building, ready to launch, live) and a link to its page.
- Training is now Masryef Academy: one line and a link.
- No unconfirmed proof: the plan's pairing of firsts with services is a guess, so it stays off this section.

**What must be true: delivery**

- The four names read in one look, in the order of a product's life.
- What you get is visible on a desktop without opening anything, in short lines.
- The business side (shaping and building) is marked in orange and the Shariah side (certificate, review and audit) in light blue, as on the About page.
- Not the home page's tiles: no illustrated cards, no sample certificate.
- Each service is one clear link to its page, with visible focus.
- On a phone each service stays one block, with its name first.

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Koto | Under 'Our services', one service at a time: its name (Strategy) on the left, a large statement of what it does on the right, and under the statement what it includes (Brand Positioning, Research and Insight and six more) on hairlines. | The statement says what the service is for and the list on hairlines says exactly what you get, so the service can be judged without opening anything. | What you get, as a list on hairlines under each service. | [Open on Mobbin](https://mobbin.com/sites/sections/968754c4-c525-4315-a823-07721be58b1b) |
| 2 | basement.studio | Four services in a two-by-two grid on black, each a small label (Websites & Features, Visual Branding) over one large sentence that starts 'From ... to ...'. | Each service is one sentence that says its range, so all four are understood in the time it takes to read four lines. | One plain line per service, saying what it covers. | [Open on Mobbin](https://mobbin.com/sites/sections/46c7d616-63fa-43e1-9d92-a40549a89e16) |
| 3 | Garden | A dark green band with a two-part switch (Offense, Defense), a title for the chosen side ('Capture Value, Expand Reach'), and that side's four numbered services beside it. | The services are grouped into two named sides, so the visitor picks the side that fits first, then the service. | Two named sides, each holding its own services; both shown at once instead of a switch. | [Open on Mobbin](https://mobbin.com/sites/sections/f4ae711d-b06a-4184-b985-a92c6076d9ee) |
| 4 | Daydream | 'Approach' with four numbered phase cards in four colours (discovery, strategy, execution, optimisation), and one line under them saying each phase builds on the one before. | The phases stand in the order they happen and colour sets them apart, so the order and the differences are seen before any text is read. | The services in the order a product needs them, coloured by side. | [Open on Mobbin](https://mobbin.com/sites/sections/c93f0730-2be5-4d34-b6e6-c7ae4da069b7) |
| 5 | Trawelt | An accordion of four phases, each named twice: a title ('Mapping the Expedition') and a plain gloss in grey ('Planning & Preparation'); the open one lists its services. | The grey gloss says in plain words when each phase applies, so a visitor finds their place without learning the names. | A plain line on when you need each service, above its name. | [Open on Mobbin](https://mobbin.com/sites/sections/4f9e148a-c050-401f-a9f4-0503c6627c79) |
| 6 | Mews | Two wide service cards side by side, each with an icon, a name in heavy capitals, one line, and 'The highlights' as a checklist under a hairline. | Each card ends in a short checklist under the same label, so two services can be compared item by item. | The same 'What you get' label in every column, so the lists compare side by side. | [Open on Mobbin](https://mobbin.com/sites/sections/66a11c93-a0f5-48af-9a22-6743718e03a2) |

**What makes them good**

- **Each service says what you get.** Koto and Mews list what is included under a hairline, so a service can be judged without opening it.
- **One line says the range.** basement.studio puts each service in one sentence of what it covers.
- **Order and sides before details.** Daydream colours four phases in the order they happen, and Garden groups its services into two named sides, so the structure is seen first.
- **Plain words for when.** Trawelt adds a plain gloss to each phase's name, so visitors find their place without learning the names.

**The design: Business savvy, Shariah ready.** The four services stand in four columns in the order a product needs them, under the two halves of the brand line: 'Business savvy' on an orange rule over strategy and building, 'Shariah ready' on a light blue rule over the certificate and the audit. Each column starts with when you need it, in plain words and in its side's colour, then the service's name (the link to its page), one line, and what you get on hairlines. Every part lines up with its neighbours', so the four compare side by side. The heading and its lede stand stacked over the two halves, and one quiet line under the columns sends training to Masryef Academy. On phones the name comes first and what you get runs as wrapped items. The moment: each half's rule draws from left to right as it comes into view.

| Part of the design | From |
|---|---|
| Four columns in the order of a product's life | Daydream |
| Two named halves over them, taken from the brand line | Garden, the brand line |
| When you need it, in plain words, above each name | Trawelt |
| One line per service | basement.studio |
| 'What you get' on hairlines, the same label in every column, lined up | Koto, Mews |
| Orange rule and markers for the business side, light blue for the Shariah side | The page's two-sides code |

**How it fits the page:** It carries the hero's two points into the services: the orange where the work starts becomes the business half, the light blue where the certificate lands becomes the Shariah half. Columns of text on hairlines, not the home page's illustrated tiles.

**To confirm with Masryef:**

- The plain lines on when you need each service are ours.
- Training appears only as the way to Masryef Academy.

**Design critique** (An independent reviewer (Opus, high effort) checked the screenshots, the code and the live page at 1440, 1280, 1200, 1199, 1024, 768, 390 and 360px, with the keyboard, hover, motion, reduced motion and no JavaScript, and measured the contrast of every text colour.)

- The structure is right: the four services read in order in about three seconds, the two halves are clear, the shared grid lines every part up row by row, and every text colour passes 4.5:1, even on the washes.
- Major: each column's box bled 24px into a 24px gap, so the focus ring crossed the next column's text and the hover wash touched it.
- Major: the draw played while the rules were still below the screen (the whole section was the trigger), and on phones the Shariah rule's draw was always missed.
- Major: on phones the section ran to 2262px, more than 2.5 screens, mostly from 14 list rows with a hairline each.
- Minor: on phones the stage line came before the name; an arrow sat alone on a line at 1200px; the Fast-Track link was a 20px target that left '3 days' alone at 390px; four columns of 14px lists under small labels looked like the footer; the gap from rule to stage line was 56px, off the scale.

**What changed after it**

- The columns are 48px apart, so the boxes meet without overlapping, and the focus ring sits inside its own column.
- Each half's rule is its own trigger and draws as it comes into view.
- On phones what you get runs as wrapped items without hairlines, and the section is 1840px.
- On phones the name comes first and the stage line follows it.
- A name's last word and its arrow never part; the Fast-Track link is a normal 44px text link that keeps 'Fast-Track, in 3 days' and its arrow together.
- The lists are 16px on desktop, and the rule sits 48px above the stage lines.

---

## 4 · How we work

**The visitor asks:** What would working with you look like, and where do I start?

**Job:** Show an engagement as one concrete path, with something you hold after each step and review after launch, and show where a buyer joins it.

**Focal point:** One path from idea to endorsement and on past launch, with the three places you can join it.

**Before this round:** Six grey boxes with step names, then 'Which service do I need?' as three separate cards below, though its three starting points are places on the same path.

**What must be true: information**

- The six steps from today's FAQ: idea validation and strategy, Shariah structuring, operational model design, documentation, system integration, final Shariah endorsement.
- What you hold after each step, as on the home page: a feasibility view, the contract structure, the operating model, the product documents, the rules in your system, the endorsement.
- After launch: independent Shariah review and audit.
- Advisory and implementation: Masryef does both (FAQ).
- Three ways in (the plan's 'Which service do I need?'): I have an idea, start at step 1; I have a product, go to the endorsement, or Fast-Track; I'm already live, review and audit. Each links to its service.
- No durations: Masryef has given none.

**What must be true: delivery**

- The path reads in one direction as one line, with the endorsement as its destination and the after-launch loop past it.
- The three ways in are marked on the path itself, so 'where do I start' is answered by looking.
- Not the home page's sun path: no climbing diagonal, no orange field with floating steps.
- The steps are numbered, because their order matters (the polish rules allow numbers only here).
- On a phone the path runs down the screen and the ways in stay on it.

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Wild | 'We build it with you.' over four phases on one thin line, each with a small coloured square on the line, a label ('Phase 1 · Wks 1–4'), a name and a short line on what it produces. | One quiet line holds the whole engagement, and every phase says what it produces in the same place, so the order and the outcomes are read together. | One line, a station per step, and what you get under each. | [Open on Mobbin](https://mobbin.com/sites/sections/1bac0acb-c4fe-46ec-acd7-fe0bf057faf2) |
| 2 | Circle | 'Go live in the app stores in 6 weeks or less' over a track of six weeks, with what happens in boxes hung above and below the track on dashed stems, alternating. | The labels hang off the track on stems at two heights, so neighbours never collide and each label points at its exact place. | Labels standing on the line on stems, at two heights. | [Open on Mobbin](https://mobbin.com/sites/sections/591dfb9b-10ed-43e5-bbf6-bd91f83332bf) |
| 3 | Function | 'How it works' with step 01 open, and beside it a picture of a ruler of ticks with a small 'Month 1' label pinned over one tick by a pointer. | A single label pinned onto one point of a scale says where you are without any other words. | A pin says where you join, right on the line. | [Open on Mobbin](https://mobbin.com/sites/sections/7c72acdf-c8a3-425c-b7a6-2e0c487bb17c) |
| 4 | Patreon | 'Choose your adventure' over three doors, each named by where the visitor is: 'Get started on Patreon', 'Grow your membership', 'Run your creative business'. | The doors are named by the visitor's situation, not by the product's parts, so each visitor finds their own door without knowing the menu. | Ways in named by where the buyer is: an idea, a product, a live product. | [Open on Mobbin](https://mobbin.com/sites/sections/c1c073c4-723f-46a0-a567-54fdca60e5f0) |
| 5 | Gumroad | A loop drawn as a pill-shaped track: 'Open Account', 'Add Product', 'Start Selling' along the top, and 'Get Paid' then 'Repeat' coming back along the bottom. | The last stage turns back on itself, so it reads as work that keeps going rather than a finish line. | After launch is drawn as ongoing: a dashed line and a loop. | [Open on Mobbin](https://mobbin.com/sites/sections/144ef7d0-168b-4ba8-9509-f320e8e6a9c9) |
| 6 | SpaceXAI | 'Our path of progress' over a long dotted track from the first year to the latest, ending in one solid dot, with that milestone named under it. | The track ends in the only solid mark, so the eye goes straight to where the path arrives. | The endorsement as the largest station: the place the line arrives. | [Open on Mobbin](https://mobbin.com/sites/sections/8bd3ce2d-1ae9-4dea-864d-28025bfe2070) |

**What makes them good**

- **One line holds the whole engagement.** Wild and SpaceXAI run every step along one thin line, so order and progress are seen at once.
- **Each step says what it produces.** Wild puts the outcome under every phase in the same place, so steps can be compared by what you hold.
- **Labels point at their exact place.** Circle hangs labels on stems at two heights and Function pins one label onto one tick, so a label belongs to a point on the line.
- **Doors named by the visitor's situation.** Patreon names its ways in by where the visitor is, and Gumroad draws the last stage as a loop that keeps going.

**The design: One path, three ways in.** From 1180px the path is one straight line, built in unequal parts: five narrow steps that shape and build the product, each with its number, its name and what you get; then the endorsement as a wide terminus in larger type, on the line's largest station, with the way to Fast-Track under it; then after launch, past the end of the solid line, where the review and audit repeat. Orange is the focal point and blue the softer accent: the line is light blue through the five build steps that lead up, orange from the hand-over to the endorsement, dashed orange after launch, and the endorsement and 'After launch' are named in rust. Three pins named by where the buyer is stand on their stations on stems: 'I have an idea' on step 01, 'I have a product' on the endorsement, 'I am already live' on review and audit, each a link to the service that starts there. Below 1180px the line runs down the left side, each step is one row with what you get beside it, and each pin sits on its step. The moment: as the path arrives, the pins' stems draw down onto their stations, one after another.

| Part of the design | From |
|---|---|
| One straight line with a station per step and what you get under each | Wild |
| The endorsement as a wide terminus on the largest station, where the line arrives | SpaceXAI |
| After launch past the end of the solid line, dashed, with the loop | Gumroad |
| Pins on stems, each landing on its exact station | Circle, Function |
| The ways in named by where the buyer is | Patreon |
| Light blue line for the steps that lead up, orange from the hand-over to the endorsement | The designer's rule: orange for the focal point, blue for the softer accent |

**How it fits the page:** It follows the page's colours: the steps that lead up are the softer blue and the endorsement, where the path arrives, is the focal orange, named in rust like the firsts' "First". It is straight and on white, so it does not repeat the home page's climbing sun path on an orange field, and the pins answer the plan's 'Which service do I need?' on the path itself.

**To confirm with Masryef:**

- The step names and deliverables are today's site's; the after-launch deliverable is the quarterly compliance report from the FAQ.
- No durations: Masryef has given none for a standard engagement.

**Design critique** (An independent reviewer (Opus, high effort) checked the screenshots, the code and the live page at 1440, 1280, 1100, 1024, 1023, 768, 390 and 360px, measured where the stems and line segments meet the stations, and compared it with About's 'Our story' and the home page's How we work.)

- In about three seconds the section shows one straight line with three pins; the facts, colours, focus, the state without JavaScript and reduced motion are right, and every stem lands on its station's centre within half a pixel.
- Major, close to a blocker: seven equal columns with pins above the line, round stations and labelled columns under it is the same skeleton as About's 'Our story' timeline, and the coloured labels and 'You get' echoed the services section just above.
- Major: the endorsement was not the largest station (the after-launch ring was bigger), and the rings on all three pinned stations marked ways in rather than the destination.
- Major: Fast-Track was missing from 'I have a product', though the brief says 'go to the endorsement, or Fast-Track'.
- Major: from 1024 to 1100px the columns were about 105px wide, names ran to four or five lines, and the 'I am already live' pin ran 48px past the content edge and overlapped its neighbour.
- Major: between 768 and 1023px the section was 1678px tall, one narrow column with half the width empty.
- Minor: on phones the stations sat above the pins' centres; the rings broke the 16px marker rule; the moment barely showed, with 1px stems drawing 32 to 88px.

**What changed after it**

- The columns are unequal: five narrow build steps (number, name, what you get), the endorsement as a wide terminus in larger type, and after launch past the end of the solid line. The one-line descriptions stay only on the endorsement and after launch.
- The endorsement's station is the largest (16px, the others 10px); the rings are gone; after launch is a small open station.
- Under the endorsement: 'Standard financing or Ar-Rahnu? Fast-Track, in 3 days', linking to the Fast-Track section.
- Below 1180px the line runs down the left side, so nothing is cramped; between 768 and 1179px the number and name share a line and what you get sits beside them (1197px at 1024).
- On narrow screens each pin sits on its step and every station lines up with its step's number.
- The stems are 1.5px and longer (about 66px), and draw one after another.
- A vertical version with doors on the right was tried and dropped: 1226px tall at 1440 and mostly empty on the right.

---

## 5 · Fast-Track

**The visitor asks:** I need a certificate, fast. Can you?

**Job:** Present Fast-Track as its own offer: a Shariah certificate in 3 days for standard Islamic financing and Ar-Rahnu products, who it is for and not for, and how to start.

**Focal point:** '3 days', the promise, as the biggest thing in the section.

**Before this round:** One card in the services grid with a '3 days' tag. The newest offer looks like the smallest.

**What must be true: information**

- From the brief: Fast-Track, for Islamic financing and Ar-Rahnu, from product to certificate in 3 days.
- Proposed, and marked so: on day 0 you send a complete pack, day 1 is review, day 2 questions and fixes, day 3 the certificate. Why it is quick is given only in plain terms until Masryef confirms the mechanism.
- Who it is for: Islamic financing providers (money lenders, credit companies, cooperatives) and Ar-Rahnu operators. Who it is not for: new or complex products, which go to a standard engagement.
- Two ways on: Let's talk on the Fast-Track path, and the Fast-Track page.

**What must be true: delivery**

- '3 days' is the first thing seen, larger than the heading.
- The days read as a short countdown, not as another process.
- Clearly a separate way in from the advisory services, with its own action.
- What is still proposed is marked once, plainly, without making the offer look unsure.
- One of the page's two strong colour moments.
- On a phone, the number and the action fit one screen.

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Teak | A small tab 'Integrate in under a week' over the headline 'From setup to launch in 7, 6, 5...', a short paragraph, one button, and three numbered moves on the right. | The time is the headline itself, counting down, so the speed is felt before anything else is read. | The time promise is the heading's first words. | [Open on Mobbin](https://mobbin.com/sites/sections/77605062-d064-422b-875f-7983b9f6351b) |
| 2 | Giga | 'Lightning-quick deployment' over one glowing line, with three stops under it labelled Day 1, Day 6 and Day 12 in orange, each with what happens that day. | The days are the steps, set along one line, so the schedule reads as a short span of time rather than a process. | Days as the steps, on one line. | [Open on Mobbin](https://mobbin.com/sites/sections/b7389e02-f2ea-4571-8b63-fc6667f48528) |
| 3 | Humble | 'What the 2 weeks looks like with humble', then a vertical timeline whose first stop is a large '1–2.' with a small 'Day' tag and a step name. | The day numbers are large and the word 'Day' is small, so the eye counts the days before it reads the steps. | The number large, its unit small. | [Open on Mobbin](https://mobbin.com/sites/sections/9ba75952-a7e5-4c37-bd80-79f22a33f93b) |
| 4 | Cloudstudio | A blunt two-line headline, 'No decks. Three moves.', three numbered cards (scope, build, run) and one small closing line: 'Weeks, not quarters. That's the whole pitch.' | A short promise, three moves and one plain closing line keep the offer feeling simple and certain. | A short promise, a few days, one plain line at the foot. | [Open on Mobbin](https://mobbin.com/sites/sections/02af7de2-404c-4f43-8e02-8e6e2d15d446) |
| 5 | Zaro | 'Start with one thing to prove. Scale when it has.' over two cards: 'Start here: Pilot', tinted, and 'Then: Enterprise', each with what it includes. | The quick, fixed way in and the full engagement sit side by side, so the visitor sees when each one fits. | Fast-Track against the standard engagement: when each one fits. | [Open on Mobbin](https://mobbin.com/sites/sections/0f80e77d-700f-4528-b4f8-86c96fdcc16e) |
| 6 | Front | Two columns under 'Don't let a legacy help desk slow you down': Front's points with green ticks on a tinted panel, and the help desk's points with red crosses. | Ticks and crosses sort the lines before they are read, so a visitor sees at once whether they are on the right side. | Ticks for who it is for, a cross for who it is not for. | [Open on Mobbin](https://mobbin.com/sites/sections/887ca35c-b1cf-4975-82af-c178a50ff4a4) |

**What makes them good**

- **The time is the headline.** Teak counts down in its headline and Humble sets its day numbers large with a small 'Day' tag, so the speed is seen first.
- **Days are the steps.** Giga lays three days along one line, so the schedule reads as a short span of time, not another process.
- **Short and certain.** Cloudstudio keeps to a blunt promise, three moves and one plain closing line.
- **Who it fits, at a glance.** Zaro sets the quick way in beside the full engagement, and Front sorts its lines with ticks and crosses.

**The design: Three hops.** Fast-Track is the page's one orange field, the sunrise running from light gold at the top to deep orange at the foot. '3 days' is the largest thing on it, set at figure size as the first words of the heading, 'to your Shariah certificate.', with the offer's name beside it in a small white tag. One line says who it is for and why it is quick, in plain terms (standard products follow common structures), then Let's talk on the Fast-Track path and a link to the Fast-Track page. Beside the promise (under it below 1100px), a white panel sorts the fit with ticks and a cross and sends new or complex products to a standard engagement. Along the foot, the hero's one long arc becomes three short white hops, one per day, over a countdown of large numerals with a small 'Day' tag, from 0 (you send a complete pack) to 3, where the last hop lands on the same light blue point as the hero: the certificate. One plain line names what is still being confirmed. The moment: the hops draw one after another, day by day, then the light blue point lands. On the narrowest phones the hops run across the field over the days set two by two.

| Part of the design | From |
|---|---|
| '3 days' as the heading's first words, at figure size, with the name beside it | Teak |
| The days as a countdown: numeral large, 'Day' small | Humble, Giga |
| Three short hops landing on the certificate's light blue point | New: the hero's arc, in three days |
| Ticks for who it is for, a cross for who it is not, with the standard engagement as the other way | Front, Zaro |
| One plain line at the foot naming what is still proposed | Cloudstudio |
| The page's one orange field, top to bottom | The polish rules: at most two fields, never neighbours |

**How it fits the page:** The hops answer the hero: the same arc and the same light blue landing point, but three short hops instead of one long span. It is the page's only orange field, so the speed offer is the page's strongest colour moment, and the white sections around it stay quiet.

**To confirm with Masryef:**

- From the brief: Fast-Track, 3 days, Islamic financing and Ar-Rahnu. Proposed: the four days, the pack, and the examples murabahah and tawarruq. The lede gives only the plain reason, that standard products follow common structures; if Masryef confirms that Fast-Track starts from structures it has already approved, the lede can say so.
- When the three days start, which products qualify, and whether to show a price.

**Design critique** (An independent reviewer (Opus, high effort) checked the screenshots, the code and the live page at 1440, 1280, 1024, 768, 480, 479, 390 and 360px, measured the hops against the day points and the text, sampled the colours, and traced the drawing frame by frame.)

- The section works and should stay: '3 days' is the first thing seen at every width, the hops land exactly on their points, the drawing plays in order, ink on the gradient is at least 6.4:1, and it is the page's only orange field.
- Major: at 85% white over orange the hops sampled as #FEF0E1, cream beside the pure white panel: the broken white the client ruled out.
- Major: the day labels started 24px under the hops' tips, inside the 48px clearance.
- Major: the line at the foot questioned the audience and the three-day promise itself, while not naming what is actually proposed (the day plan, the pack, why it is quick).
- Major: white points on a line with labels under them, ending on a light blue point, repeated the grammar of How we work just above; 'Day 0' to 'Day 3' were all one size.
- Minor: day lines stepped out of line when a neighbour wrapped; on phones the certificate was marked only by a thin light blue rule; the fit panel was cramped at 1024; the name 'Fast-Track' appeared only inside the lede; the top half echoed About's Beyond field.

**What changed after it**

- The hops are solid white.
- The days sit 48px under the hops' tips (32px on phones).
- The foot line now reads: 'The day plan, the pack and the approved structures it starts from are being confirmed.'
- The days are a countdown: the numeral at heading size with a small 'Day' tag; only the certificate keeps a point, the light blue one.
- Each day's lines start at the top of its cell; on phones the certificate keeps its light blue point on its rule.
- The fit panel stacks under the promise from 1100px down, which also sets the field further apart from About's Beyond.
- 'Fast-Track' sits beside '3 days' in a small white tag, read by screen readers as part of the heading.

---

## 6 · Close

**The visitor asks:** How do I start?

**Job:** Make the first message easy and specific: let the visitor say what they are building, and open the form ready for the right team.

**Focal point:** The brief's own line, 'Let's talk about what you're building', with the blank filled in by the visitor.

**Before this round:** A grey band with the line, one sentence and one button.

**What must be true: information**

- The line from the brief: Let's talk about what you're building.
- The product types from the brief's call to action, as the plan's form lists them: financing, factoring, Ar-Rahnu, investment or fund, digital asset, P2P or crowdfunding, BNPL or EWA, banking or takaful, something else.
- The other two ways in: Fast-Track and Masryef Academy, and email for anyone who prefers to write.
- No promised reply time: Masryef has not confirmed one.

**What must be true: delivery**

- One primary action, Let's talk. The choice changes what the form says, not where it goes.
- It works without a choice: Let's talk always opens the form.
- Not the About close (no orange tile beside three rows) and not the home contact (no form, no clocks, no orange field).
- The choice is a real form control, so a keyboard and a screen reader can use it.
- On a phone, the line, the choice and the button fit one screen.

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Fiasco | A form that opens with 'Let's talk about your next project...', then asks 'What sort of service?' and the budget and timing as rows of chips to tap, not fields to type. | The first line is about the visitor's project, and the key facts are chosen with one tap each, so the form feels like a conversation, not paperwork. | The visitor's project in the line, and the product type as chips. | [Open on Mobbin](https://mobbin.com/sites/sections/0eedc91f-6597-4066-a19d-bef70f75db55) |
| 2 | Ploy | 'See Ploy in action.' beside a card that asks one question first, 'Which best describes you?', with five options and a '1/4' progress mark. | One easy question comes before any name or email, so starting costs one tap. | One question first, before the form. | [Open on Mobbin](https://mobbin.com/sites/sections/a2d5e64d-e57e-4908-83aa-6eabf7b440a1) |
| 3 | V7 | A centred headline, 'Run reliable AI agents that automate ___ work', where the missing word is typed in colour, letter by letter, inside the sentence. | The changing word sits inside the headline, so the visitor reads their own case as part of the promise. | The blank is part of the headline, and it changes. | [Open on Mobbin](https://mobbin.com/sites/sections/26660d92-77ce-470d-a481-fa9873bd1b3e) |
| 4 | Relume | 'Build a marketing site you'd actually PUBLISH' over a single input that reads 'Tell Relume what you're building...' with a Generate button. | The section asks what you are building in plain words, right under the line, so the first step is to describe your own product. | Ask what they are building, right under the line. | [Open on Mobbin](https://mobbin.com/sites/sections/503169fd-f0a9-49dd-9e68-33d1b8de0e3c) |
| 5 | Fiasco | A yellow band with one line, 'Let's get going on your next project', and one small 'Talk to us' button under it. | One line and one button, so there is nothing to choose between at the end of the page. | One primary action; everything else stays quiet. | [Open on Mobbin](https://mobbin.com/sites/sections/755f3c1e-059d-4997-82bd-dfb55cd761bf) |
| 6 | Samara | 'Want to build something great? Get in touch.' beside a form where one key fact, 'About how many units are you considering?', is three buttons (1–4, 5–20, 20+). | The fact that routes the request is asked as buttons, so it is answered quickly and the same way by everyone. | The fact that routes the request, as buttons. | [Open on Mobbin](https://mobbin.com/sites/sections/eea9720f-8f70-49b7-a3aa-c4038a6b085f) |

**What makes them good**

- **The line is about the visitor's project.** Fiasco opens with 'your next project', and V7 puts the changing word inside its headline, so the visitor reads their own case.
- **One easy question first.** Ploy and Relume ask one plain question before anything else, so starting costs one tap or one line.
- **Choices you tap, not type.** Fiasco and Samara ask the facts that route a request as chips or buttons.
- **One action at the end.** Fiasco's band ends with one line and one button.

**The design: Fill in the blank.** The close is the brief's own line, centred as the page's bookend to the hero (without its arc): 'Let's talk about' on one line and, on the next, the blank, 'what you're building.', standing on a sunrise lens, the logo's arc laid flat. Under it, 'What are you building?' and the product types from the brief's call to action as one row of chips. Picking one rewrites the blank ('your crowdfunding or P2P platform.') and the lens draws itself again under the new words; the sentence keeps its height for every choice. Let's talk is the one primary action: it opens the working form on the home page with the advisory path and the product already set. Under it, three quiet ways in, in the page's one link style: the Fast-Track page, Masryef Academy and email. It is a real form, so the choice travels even without JavaScript.

| Part of the design | From |
|---|---|
| The brief's line as the sentence, the visitor's product as its last words | Fiasco (form), V7 |
| One question first: what are you building? | Ploy, Relume |
| The product types as chips, tapped not typed | Fiasco (form), Samara |
| One primary action, Let's talk; the other ways in as quiet links | Fiasco (band) |
| The sunrise as the blank's underline, a lens laid flat, drawn again on each choice | The page's one gradient, the arc that draws itself |

**How it fits the page:** It closes where the hero opened: a centred, typographic statement with the sunrise as its only colour, but no arc. It is white, with no tile, no form fields and no clocks, so it repeats neither the About close nor the home page's contact field, and the choice made here is the first answer the home page's form needs.

**To confirm with Masryef:**

- The product types are the brief's, as the site plan's form lists them; 'P2P or crowdfunding' reads 'Crowdfunding or P2P', in the sentence's order.
- No reply time is promised; Masryef has not confirmed one.

**Design critique** (An independent reviewer (Opus, high effort) checked the screenshots, the code and the live page at 1440, 1280, 1024, 768, 390 and 360px, chose every product type, used the keyboard, submitted with and without a choice and without JavaScript, and read the home form's About line after each.)

- The close does its job: it uses the brief's line, the choice is a real radio group, submitting works with and without JavaScript, the live text reads the whole sentence, and it repeats neither the About close nor the home contact.
- Major: the section jumped under the pointer: a longer phrase added a line (524 to 576px at 1440), so the chips and Let's talk moved, and on a phone a different chip ended up under the finger.
- Major: the sentence wrapped badly: 'your P2P / or crowdfunding platform.' on desktop, a line ending on 'or' at 390, and 'what' left alone with a stub of underline at 768 and 390.
- Major: left-aligned at heading size with a ragged chip row and about 40% of the width empty, it read as the top of the footer rather than the page's ending.
- Minor: hover stuck on touch; the chip edge is light (about 1.5:1); 'your digital asset' read as one token; the descenders touched the underline.

**What changed after it**

- The close is centred, the page's bookend to the hero without the arc; the chips use the rules' 14px, so all nine sit on one row at desktop.
- 'Let's talk about' has its own line and the blank starts the next, so the sentence keeps one height for every choice at 1440, 1024, 390 and 360px; on phones it keeps room for three lines, and below 375px it steps down to the next type size.
- No line ends on 'or' (a no-break space keeps 'or' with the next word), and the P2P phrase reads 'your crowdfunding or P2P platform'.
- Hover applies only on devices that hover; 'digital asset platform'; 10px between the words and the underline.
- Kept on purpose: the chip edge is the site's own chip edge (as on the firsts' filter and the home page's chips).

---

## The whole page, reviewed

*An independent reviewer (Opus, high effort) read the whole page against the brief, the polish rules, the home page and the About page, at 1440, 1024, 768 and 390px, with and without motion, with ?still and without JavaScript, and checked every link, the heading order, the ids and layout shift.*

**What the review found**

- The page tells one story: the focal points alone (the arc over 'From concept to certificate.', the rust 'First' column, the two halves, the path, '3 days' and the sentence the visitor completes) carry the message. No blockers; the technical checks were clean.
- Major: Firsts, Services and How we work opened the same way (heading left, lede right, white with hairlines), about 3,300px in a row at 1440px before the first bold section, and the home page uses that head three times too.
- Major: four links to Fast-Track, in three styles and four wordings. The Services one sat a screen above How we work's and pointed to the same place; the close's sent visitors back up the page.
- Major: below 1024px the hero moved after loading (layout shift 0.064 at 768px, 0.034 at 390px): the script narrowed the arc once the fonts were in, so the arc got shorter and the headline, lede and buttons jumped up 17 to 36px.
- Minor: below 480px Fast-Track lost its three hops, the section's one moment and the echo of the hero's arc.
- Minor: the close's underline was a straight bar, outside the arc family.
- Minor: link styles drifted: 'See the programmes' in slate, the link on the orange field not written down, one underline 3px from its words instead of 4px.
- Minor: at 1024px the firsts heading broke at a hyphen ('first-of-their- / kind').
- Minor: the Fast-Track lede stated a proposed reason as fact ('structures we have already approved'), with its note 450px lower.
- Minor: the chip said 'P2P or crowdfunding' and the sentence 'crowdfunding or P2P platform'.
- Minor, outside this page: the About close uses the same line, 'Let's talk about what you're building.'
- Outside this page: the language links (/ar/, /uz/, /ru/) gave 404 on a plain file server; on the site and the preview they redirect to the English page, as About's do.

**What changed after it**

- Only the firsts keep the split head. Services and How we work stack theirs, the heading and then the lede; How we work's heading is one line, so the path is the first thing seen. Below 1200px the firsts' head stacks too, so its heading keeps two lines.
- Fast-Track has one label, 'Fast-Track, in 3 days', in the page's one link style: the hero's button, one pointer under the endorsement in How we work, and the close's way in, which now opens the Fast-Track page. The Services pointer is gone.
- Below 1200px the hero's headline is set in two lines by the layout itself, 'From concept' over 'to certificate.', and the arc's width is set in the headline's own type size, so it never follows the measured text. Nothing is measured after load: layout shift is 0 on a normal load at every width, and with the web font held back 1.5s (a slow connection) it is 0.007 to 0.011 on desktop and tablet and 0.052 on a phone, against up to 0.133 before.
- Below 480px the three hops run across the field over the days set two by two, and land on the light blue point.
- The close's blank stands on a sunrise lens, thick in the middle and pointed at both ends, the logo's arc laid flat. It draws again from left to right as a white cover slides away.
- One link style: every text link is ink, the orange field's variant (16px, ink underline) is written into the page's shared styles, and every underline sits 4px below its words. An arrow means the link opens a page or a section; the email link has none.
- The firsts heading stays one run of text, balanced into two even lines ('11 first-of-their-kind / products, and counting.') the same in any font, with plain wrapping on phones so 'first-of-their-kind' stays whole down to 340px. In the ledes, 'Shariah-compliant', 'Shariah-ready' and 'Ar-Rahnu' never break at their hyphen.
- The Fast-Track lede gives only the plain reason: standard products follow common structures, so the review is quick. The foot note now covers the day plan and the pack.
- The chip reads 'Crowdfunding or P2P', in the sentence's order (the other order made the sentence a line taller). Below 1024px the sentence keeps room for three lines, so it holds one height for every choice at 1440, 1024, 768, 390, 360 and 320px.
- Also fixed: two places where words were split only by a visual gap, with no space in the text (the close's ways in, and 'You get' on phones), which screen readers read as one word.
- Kept on purpose: the About close's line (the brief's own line, and the About page is outside this change) and the language links (they redirect on the site).

---

## Later round: The logo's blue as an accent

The designer approved the design and asked for the logo's blue, the light blue of the name under the orange arc, as an accent across the page. The page had used it only for small markers and was carried by orange.

**What changed**

- Hero: "certificate." is set in the logo's blue, under the light blue point where every engraved route lands: an orange arc over a blue name, like the logo.
- Our firsts: the recognition tags ("World first", "First in Malaysia") are light blue with blue text, beside the rust "First" that opens every title.
- Fast-Track: the ticks of who qualifies are blue; the certificate's light blue point was already there.
- A new colour, sky word (#6A96CB): the logo's blue a touch deeper so one large word passes 3:1 on white, used once, for "certificate.". Every other blue word is sky ink (#3D6AA3); light blue still never fills a field.
- After seeing it, the designer set the rule for the two colours: orange is the focal point, blue the softer accent. On the path the five steps that lead up turned light blue; the hand-over, the endorsement and after launch turned orange, the endorsement and 'After launch' named in rust, and the pins follow.

**Reviewed** (An independent reviewer (Opus, high effort) at 1440, 1024, 768 and 390px, with close-ups, contrast ratios and a forced-colours pass.)

- The blue is now a real, meaningful accent in balance with the orange: the hero's word and point, the recognition tags, the Shariah half of the services, the path's blue part and the certificate's point. Orange still leads by mass, as the brand rules want; the close is right to stay orange, since it is about where the work starts.
- "certificate." works: the blue point lands right above it at every width and it reads as an orange arc over a blue name; at 3.07:1 it passes the large-text rule, so it must never be lightened to the logo's exact #709CD0 (2.86:1).
- The endorsement in the lighter blue was the palest name in its section and changed shade on phones.
- The site's header logo sets the name in navy, not the logo's blue, so the echo is not seen in the header.

**What changed after it**

- The endorsement is named in sky ink at every size, so the lighter blue is the headline's one word.
- The header logo is a site-wide choice, put to the designer rather than changed here.

---

## Rebuilding the boards

```bash
python3 -I tools/build_expertise_boards.py <work_dir> out/expertise-boards   # boards for Figma, and this document
```

`<work_dir>` holds the reference images, the before crops and the screenshots of the new sections (see the script's header).
