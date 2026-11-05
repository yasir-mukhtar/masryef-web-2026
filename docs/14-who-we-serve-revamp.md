# 14 · Who we serve revamp: the brief, 5 to 6 references per section, and a new design

The Who we serve page at [b-masryef.luncur.in/who-we-serve/](https://b-masryef.luncur.in/who-we-serve/) is the hub of the six sector pages (site plan, [10](10-site-ia-v2.md), section 6.4). Before this round it was a low-fidelity wireframe: a heading ("Pick the one closest to you."), six grey cards and a grey call to action. This round keeps the plan's content and gives the page a job, a story and a design of its own, section by section, the same way the About page ([12](12-about-revamp.md)) and the Expertise page ([13](13-expertise-revamp.md)) were done.

After the first preview the client asked for a second round: the logo's arc only once (in the close), a hero headline the size of the other pages' heroes, ticks in the table, and a review of the whole design against the benchmark. Each section below describes the design as it is now, then what round 1 was and what changed; [Round 2](#round-2-the-clients-review) sums it up.

**In Figma** (the Masryef file): page **11.00** holds this brief; pages **11.01** to **11.05** hold one section each: the brief, the references, what makes them good, the design, the client's review and the critiques on the left, and the section from the code (desktop, round 1 where it changed, and phone) on the right.

The Mobbin images are third-party, so they are not committed; every reference keeps its Mobbin link.

## The page

**Its job.** The home page says what Masryef does, the About page proves who Masryef is, and the Expertise page shows what Masryef can do for a product. The Who we serve page answers the question a buyer asks before any of that: **is Masryef for someone like me?** It has to make every kind of buyer recognise their own business on the page within seconds, show that Masryef already knows their world (their products, their problems, their regulator, work like theirs that it has done before), and send them on: to their own sector page, or straight to Let's talk.

**Who reads it.**

- Advisory buyers sorting themselves: founders and product, compliance and business heads at banks, fintechs, funds, digital-asset platforms, financing providers, cooperatives, corporates and technology vendors. They arrive from the menu's "Who we serve", from the home page's "Who we work with", from a search ("Shariah adviser for BNPL") or a referral. Most will spend seconds here before choosing a door.
- Buyers who straddle two sectors (a bank launching a digital product, a software vendor selling to Islamic banks) or fit none exactly. They need to be told that is normal, and where to go.
- Fast-Track buyers (financing and Ar-Rahnu providers, often small teams) who need to see quickly that there is a fast, simple way in for them.
- The people who approve the choice: boards, Shariah committees, investors, partners.

**What they should remember.** Masryef speaks my business. Someone like me has already been here, and there is a page made for me.

**Five messages, in the order a buyer asks.**

1. **Relevance.** Masryef serves the whole of Islamic finance, from licensed banks to fintech startups, in more than ten countries, and it speaks each one's language: their products, their regulator, their pace.
2. **Find yourself.** Six kinds of clients, each named by what they run. Pick the one closest to you; each has its own page.
3. **We know your problem.** Each sector has its own Shariah problems, and Masryef has an answer for each, in the buyer's words.
4. **What we'd do, and proof.** For each sector: the services that fit, in order, the regulator that matters, and the firsts already done there. One team covers all six, so a buyer who straddles two is not split between advisers.
5. **Next step.** Not sure where you fit? Say what you're building, and the right team picks it up.

**What must be true for the whole page: information.**

- Every fact comes from Masryef's brief, today's site, the approved site plan (docs/10) or the shared data file (`src/data/site.ts`). Nothing is invented: no client names beyond the brief's, no quotes, no numbers Masryef has not given.
- Sectors, firsts, services and regulators read the same as everywhere else on the site, because they come from the same data. Masryef can add a sector, a first or a product type without a redesign.
- The firsts carry the brief's own wording, and client names still need Masryef's permission before launch.
- Where the page proposes words that are new (how we answer each challenge, the product list in the hero), they are drawn from the services' own descriptions and marked for Masryef to review.
- The sectors are in one fixed order everywhere on the page (the plan's order), so a visitor who finds theirs once finds it again.

**What must be true for the whole page: delivery.**

- **Relevance in the first screen.** A visitor sees their own kind of business, by name, before they read a sentence. The hero is the most compelling moment on the page.
- The hero's headline is the heading size the other pages' heroes use (48px), so it never competes with the home page's.
- **Skim test.** Reading only each section's focal point tells the whole story: you're here → pick yours → we know your problem → we've done it, and we know your regulator → talk to us.
- Every section has its own layout and its own focal point. None repeats another section's composition, or a home, About or Expertise section's layout (in particular, not the home page's six orange accordion panels, the About page's list-of-names-with-a-card, or Expertise's rows of firsts).
- It belongs to skin B on the polish rules ([09](09-polish-rules.md)): a white page, ink type in Inter Tight, the orange family, hairlines and pills, the polish type sizes, spacing and corners. The logo's arc appears once, as the close's picture; everywhere else the page speaks with type, colour and plain marks.
- The colour code holds: orange for the business side (strategy, building the product), light blue for the Shariah side (the certificate, review and audit).
- Rhythm: quiet and bold sections take turns. At most two orange fields, never next to each other.
- One primary action on every screen: Let's talk. Every sector links to its own page.
- Works on a phone at 390px, with each focal point still the first thing you see.
- Motion: one meaningful moment per section. Nothing waits for a scroll to become readable, and reduced motion shows the final state.
- Accessible: text contrast of at least 4.5:1, visible focus, interactive parts that work with a keyboard and tell a screen reader what changed.

| # | Section | The visitor asks | Focal point |
|---|---|---|---|
| 1 | Hero | Is Masryef for someone like me? | The visitor's own business, named: the lit name in the sentence, and its words lit in the panel beside it. |
| 2 | Six sectors | Which one am I, and where do I go? | Six doors, each one recognisable at a glance: the visitor's own word, a small drawing, one proof. |
| 3 | Your challenges | Do you understand my problem? | The problem, stated in the buyer's own words, large. |
| 4 | Fit and proof | What would you do for me, and have you done it before? | One table of six sectors, read as a pattern of ticks: where each service fits, and where the firsts are. |
| 5 | Close | I don't fit neatly. What now? | One clear next step, Let's talk, for the in-between buyer. |

---
## 1 · Hero

**The visitor asks:** Is Masryef for someone like me?

**Job:** Make every kind of buyer find their own business on the page before they read a sentence, and set up the rest of the page: you're here, and there's a page for you.

**Focal point:** The visitor's own business, named: the lit name in the sentence, and its words lit in the panel beside it.

**Before this round:** "Pick the one closest to you." over a one-line lede. It asks the visitor to do the work, names no one, and the six sectors only appear below the first screen, in grey cards.

**What must be true: information**

- All six kinds of client, named the way a buyer names their own business (Islamic banks, fintechs, funds, digital assets, Ar-Rahnu & co-ops, corporates), in the same order as everywhere else.
- For each, the plan's "for you if" line, so a visitor can check they are in the right place.
- Reach and breadth in one line: six kinds of clients, more than ten countries, each with its own products, regulators and pace; each has its own page.
- Two ways on: Let's talk, and Find your sector.

**What must be true: delivery**

- The names are the biggest thing on the screen, and a visitor finds theirs in about three seconds.
- One name stands out at a time, so the eye has a place to land and the six don't blur into a list.
- It is unmistakably Masryef: the brand's orange marks the lit client, in the brand's type (round 1 used the logo's arc; round 2 keeps the arc for the close).
- It is not the home hero (no globe, no sky), not the About hero (no Arabic letters) and not the Expertise hero (no engraved routes over a centred wordmark).
- Every name is a link to its sector page, and a keyboard or screen reader gets the whole sentence.
- On a phone the sentence still reads first, and no name breaks in the middle.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Amperos | A centred serif headline, "Built for your specialty", and one line under it: "We know the payors, denial patterns, and collections complexity that define your world." | It speaks to the reader as one of a kind, and proves it with the reader's own words for their problems, not the seller's words for its product. | Name the visitor's world in their words. | [Open on Mobbin](https://mobbin.com/sites/sections/482dc765-0fbb-4212-8b79-83bdd1930a2b) |
| 2 | Maze | A field of large white pills on lime, each naming one thing the product does ("Interview clips", "AI moderator", "Prototype testing"), in two rows that run sideways. | The reader scans a vocabulary and stops at the word they use; the words do the persuading, at a size that can be read across a room. | The names of the clients' businesses are the picture. | [Open on Mobbin](https://mobbin.com/sites/sections/fe0015a5-5f19-4189-a3cb-fb499bf3031e) |
| 3 | Linear | "Meet our customers", centred on a dark page, over a faint arc of light like a horizon, with "From next-gen startups … to established greats" as the line under it. | The arc gives the whole range of customers one shape, and the line names the two ends of the range. | One shape holds the whole range: one panel holds every client's words. | [Open on Mobbin](https://mobbin.com/sites/sections/be38879c-76c1-4eac-891f-61f1bb330704) |
| 4 | Aurora | "Coming together across" in navy and the next word, "engineering", in bright blue, with small photos round it. The blue word changes. | Colour lifts the one word that changes, so the eye reads the constant part once and then follows the word. | One name lit at a time inside a sentence that stays. | [Open on Mobbin](https://mobbin.com/sites/sections/67805fd8-a745-4bd0-a9c4-f27f2b3730c7) |
| 5 | Lovart | "Built for various professionals", a stack of photos, and under it one profession, "Marketers ↗", as a link with one line on what they get. | The audience is named as a link and given one sentence of its own, so naming it is also the way in. | Every name is a link; the lit one gets its own line. | [Open on Mobbin](https://mobbin.com/sites/sections/ed5de920-551e-4cbf-a82c-1e1c960c540e) |
| 6 | TinyWins | Six light grey words ("Radiant", "Happy", "Committed", "Immersed", "Elevated", "Restored") set on a circle, in the middle of a white screen. | A few words placed on one curve read as one idea, not a list; the shape holds them together. | A few words gathered in one place read as one idea, not a list. | [Open on Mobbin](https://mobbin.com/sites/sections/faea2177-48c8-4af1-9acb-7853910ea9bf) |

**What makes them good**

- **The reader's words, not the seller's.** Amperos and Maze win by using the words the buyer would use for themselves.
- **One thing lit.** Aurora lifts one word by colour and keeps the rest of the line still, so the change is seen, not read.
- **Naming is the way in.** Lovart turns the named audience into the link.
- **A shape holds the range.** Linear's horizon and TinyWins' circle make a range of people read as one group.

**The design: Find your business.** The headline is one sentence that names everyone Masryef serves, at the page's heading size (48px, the size of the Academy page's hero heading): "Shariah advice for Islamic banks, fintechs, funds, digital assets, Ar‑Rahnu & co‑ops and corporates." The six names rest in mist; one at a time is lit in ink, with a gold marker drawn under it. Beside the sentence, a sand panel, "What our clients run and build", lists the words each kind of client uses for its own business, one group per kind, in the sentence's order (Islamic windows, digital banks, takaful; P2P, crowdfunding, BNPL…; asset managers, private credit…; exchanges, IEO platforms…; credit companies, Ar‑Rahnu operators…; core-banking and software vendors). The lit name's group turns the logo's orange, so the sentence and the panel point at the same client, and each group opens its sector page. Below 1280px the panel moves under the sentence. The moment: every 3.2 seconds the next name and its group light, once through the six, then the first rests lit; pointing at a name or a group lights it at once.

| Part of the design | From |
|---|---|
| The clients' own names as the headline | Amperos |
| One name lit in ink, the rest in mist, a marker under it | Aurora |
| What each kind of client runs and builds, as a field of their own words | Maze, Square |
| One panel holds every client's words, grouped in the sentence's order | Linear, TinyWins |
| Each name, and each group of words, a link to its page | Lovart |

**How it fits the page:** The hero lights one name and its words; the close lights the two names either side of a gap. It is typographic like the About hero, but a sentence and a field of words, not a name; and it shares nothing with the home page's globe or the Expertise page's routes.

**To confirm with Masryef:**

- The short names: "Islamic banks" stands for banks and Islamic financial institutions, takaful included; "corporates" includes technology providers; "digital assets" stands for exchanges, IEO platforms and tokenisation.

**Round 1 was:** Under the arc: the sentence at the hero's display size (76px), with the logo's arc drawn over the lit name and, from 1200px, a large group of the logo's arcs at the right edge of the screen.

**Round 2: what the client asked**

- The arcs are overused and annoying: keep the arc only in the close, and find another solution here.
- The headline feels too big and competes with the home page: make it about the size of the Academy page's hero heading.
- Review the whole design against the benchmark and improve it.

**What changed in round 2**

- The headline is 48px (34px on phones), the Academy hero heading's size and every section heading's.
- No arc: the lit name is ink with a gold marker drawn under it.
- With a smaller headline the hero needed a picture, and the strongest hero reference was Maze's field of the buyer's own words: so a panel beside the sentence lists what each kind of client runs and builds, and the lit name's words light with it.
- The round 2 review found that the panel's first version (an orange field with each sector's words scattered, and dark pills like the tabs in "Sound familiar?") took the focus from the sentence, read as a tag cloud and repeated "Sound familiar?"'s look. The panel is now sand, with one group per kind of client in the sentence's order and only the lit group in orange; words that restated a sector's name ("Islamic banks and windows", "Fund and asset managers", "Corporates entering Islamic finance") became the words that add something ("Islamic windows", "Asset managers") or were left out; each group opens its sector page.
- Below 1280px the panel moves under the sentence, where two columns had made it a narrow tower; the sentence and the panel start on one line.
- The "for you if" line under the sentence is gone (the doors carry it for all six); each name still carries it for screen readers.

**Design critique** (An independent reviewer (Opus, high effort) checked the code and the page at 1440, 1280, 1024, 768, 390 and 360px, by pointer, keyboard, with reduced motion and with `?still`.)

- Works: all six kinds of business are named before anything else at every width, the arc over the visitor's business is clearly Masryef and shares nothing with the home globe or the About letters, the heading reads as one sentence with six links, and the round stops off screen and with reduced motion.
- Major: on phones (390 and 360px) "Ar‑Rahnu & co‑ops" broke over two lines and its arc landed between them, like an underline.
- Major: moving the pointer down from a name to the link under the sentence crossed other names and changed where the link went.
- Major: not yet the page's most compelling moment. Five names in mist made a heavy grey block, the lit one differed by a single shade, and the arc was a thin sliver.
- Major: the round never stopped, which fails the rule on content that changes on its own (WCAG 2.2.2).
- Minor: the bottom line moved when the "for you if" line changed length; the "for you if" line was hidden from screen readers; the arc drew in 700ms (the rules say 1200ms); the focus ring cut through the arc; the arc's shape changed with the name's width; two names could be ink at once (one focused, one pointed at).

**What changed after it**

- The unlit names rest in a lighter mist (#8A91A6, 3.1:1, enough for type this large and used only at display size), so the lit name in ink stands clear and the sentence no longer reads as a grey block.
- The arc has more body, and its height follows its name's width in the logo's proportion, up to what fits between the lines.
- On phones "Ar‑Rahnu" and "& co‑ops" break on purpose and the arc sits over "Ar‑Rahnu".
- A pointed name lights only after the pointer rests on it for 180ms, so crossing the sentence doesn't change the link; a name reached by keyboard lights at once.
- The round runs once through the six and rests on the first name; once the visitor points at or tabs to a name, it doesn't start again.
- The "for you if" line keeps the height of its longest version, so nothing under it moves.
- Each name carries its full sector name and "for you if" line as a description for screen readers, without changing how the heading reads.
- The arc draws in 1200ms; keyboard focus is a tangerine line under the name; only the lit name is ink.
- Kept on purpose: the sentence's line height is 1.3 rather than the display's 1.0, because the arc needs room between the lines; the arc sits close to the words because it belongs to them, the way the logo's arc belongs to the wordmark (the 48px clearance is for loose shapes). The bottom line (lede left, actions right, under a hairline) is shared with the About hero as a small pattern.

---

## 2 · Six sectors

**The visitor asks:** Which one am I, and where do I go?

**Job:** Give each of the six kinds of client a clear way in to its own page, and let a buyer recognise themselves by their product, not only by a sector name.

**Focal point:** Six doors, each one recognisable at a glance: the visitor's own word, a small drawing, one proof.

**Before this round:** Six grey cards with a name and a "for you if" sentence, in a plain grid. They worked as links but looked like a placeholder, and the buyer had to read a sentence to recognise themselves.

**What must be true: information**

- All six sectors with the plan's full names, in the same order as the hero.
- What each one covers, word for word from the plan: the kinds of business and the products (P2P, BNPL, EWA, takaful, private credit, IEO platforms, Ar-Rahnu operators, core-banking vendors…).
- Fast-Track shown where it belongs: a Shariah certificate in 3 days, for the financing and Ar-Rahnu door.
- Each door says what is on the page behind it, and opens it.

**What must be true: delivery**

- The six weigh the same: no sector looks more important than another.
- A buyer finds their own product word by scanning, without reading sentences.
- The six line up: names on one line, ways in on one line.
- It does not look like the home page's six orange accordion panels or the Expertise page's service columns.
- One small moment, and every door works with a keyboard.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Spade | "Built for every layer of modern finance" on the left, and two tall cards on the right, "[FINTECHS]" and "[BANKS]", each with a one-line promise, a "Learn more" link and its own engraved drawing. | A finance brand gives each kind of client the same card and one drawing in one style, so the set looks deliberate and each card is still its own. | One shape, repeated, for every kind of client. | [Open on Mobbin](https://mobbin.com/sites/sections/24be4dcb-f6d5-4d86-96fb-eac6eb912911) |
| 2 | Giga | "Support that speaks every vertical" over a row of dark cards (Fintech, Banking, Technology, Retail, Telecom), each with one short line in that industry's own terms; the pointed card brightens and gains an arrow. | Each card speaks in its industry's words, and pointing at one lights it, so the row feels alive without moving. | Each door in the buyer's own vocabulary; pointing lights it. | [Open on Mobbin](https://mobbin.com/sites/sections/3d319855-f6a3-4f40-ab76-cf4cc860b765) |
| 3 | Square | "Created for all types of community staples": five photo cards (Clothing, Home & gift, Wine & liquor…) and, under them, a running line of more kinds of shop (Arts & crafts, Pet shops, Book stores…). | The big categories are doors, and the long tail of sub-types is shown as plain words, so a shop that isn't a category still finds itself. | The long tail of products as plain words: in the hero's panel. | [Open on Mobbin](https://mobbin.com/sites/sections/d2ad9c26-9acf-4f2a-b735-fe3652bff0f7) |
| 4 | Square | "Keep your business growing": one wide card for Food + Beverage with "450,000+ food and beverage sellers using Square globally", and narrow cards for Retail, Beauty and Services. | One fact inside the door tells the reader this category is real business, not a marketing label. | One fact in every door, the one that proves the work. | [Open on Mobbin](https://mobbin.com/sites/sections/fbd8d166-72c5-4f4b-8838-b690309c6aee) |
| 5 | Canva | "Industries": eleven white cards in a grid, each with a small icon, a name and one line, all the same size. | Equal cards on one grid make a directory you can scan in seconds; nothing competes. | Six equal doors on one grid. | [Open on Mobbin](https://mobbin.com/sites/sections/b327a861-bba9-43fb-afdc-b0b7cc063088) |
| 6 | Deel | Industry cards (Marketing and Advertising, E-Sports, Computer Software, Crypto, Consumer Goods), each topped by its own illustration on a coloured field, with "Read more". | The top of each card is a picture that sets it apart, while the text below follows one pattern. | A small drawing at the top of each door; the text below follows one pattern. | [Open on Mobbin](https://mobbin.com/sites/sections/6b61f809-2362-4009-9fec-a87b443ebf06) |

**What makes them good**

- **Equal, then distinct.** Canva and Spade give every category the same card; Spade and Deel then give each one a top of its own, so the set is calm and each card is still a place.
- **The buyer's words.** Giga writes each card in its industry's terms; Square lists the long tail of sub-types as plain words.
- **One fact where it matters.** Square puts one number in one door, the one that proves that category is real.
- **Pointing lights it.** Giga's row comes alive under the pointer without anything moving on its own.

**The design: Six doors.** Six equal cards on a grid of three. Each door has a small line drawing of its kind of business on a sand tile (a bank, a phone, a chart, a token, gold bars, an office), then the visitor's own word for their business at 32px, the same word the hero's sentence uses ("Fintechs", "Funds"), then its "for you if" line in the plan's words. At its foot, under a hairline, one fact that proves this is real work for that kind of client, worked out from the data: its firsts ("6 firsts, among them earned wage access and BNPL"), Fast-Track for financing and Ar‑Rahnu ("a Shariah certificate in 3 days") or its registration ("On MDEC's Shariah adviser panel"), proof in ink and the Shariah side in light blue. The whole door opens the sector page; pointing washes it in sand and fills its arrow with the sunrise. The moment: the doors rise in one after another as they arrive.

| Part of the design | From |
|---|---|
| Six equal doors on one grid | Canva, Spade |
| A small drawing to tell them apart at a glance | Canva, Deel |
| The visitor's own word, large, then the "for you if" line in the buyer's terms | Giga |
| One fact per door that proves the work | Square |
| Pointing washes the door and fills its arrow | Giga |

**How it fits the page:** The doors repeat the hero's words (Fintechs, Funds), so the way from "that's me" to "go in here" uses the same word. The hero's panel carries the products; the doors carry who each one is for, and one proof.

**Round 1 was:** six cards with their tops cut to the logo's arc (arched doorways), a gold arc over each that turned to the sunrise on pointing, and the products as small tags.

**Round 2: what the client asked**

- The arcs are overused: find another solution.
- Review the design against the benchmark and improve it.

**What changed in round 2**

- The arched tops and their arcs are gone: the doors are plain equal cards with the site's 24px corners.
- Each door leads with the visitor's own word, large, then the "for you if" line; the product tags moved to the hero's panel, where a visitor finds them by product rather than by sector.
- Each door ends on one fact that proves the work (Square's one fact per door), worked out from the record of firsts, Fast-Track and the registrations, so a new first updates it without an edit.
- The round 2 review found the six identical without the arches, so each has a small line drawing of its kind of business, drawn in the site's icon style (Canva's directory).

**Design critique** (An independent reviewer (Opus, high effort) checked the section at 1440, 1280, 1024, 768, 390 and 360px, by pointer and keyboard, scrolling in, with reduced motion and loading straight to it.)

- Works: the arched door appears nowhere else on the site; the product tags scan quickly; pointing draws the hero's sunrise arc over the door; text is never held back for the moment; each door is one link and one tab stop.
- Major: on phones "Ar‑Rahnu" broke at its hyphen in the full name.
- Major: at 1024px three columns were too narrow (names on three lines, 200px of empty card).
- Major: at rest the pale peach arcs over a 72px dome didn't read as doors; only hovering did, and phones never hover.
- Minor: the focus ring made a second orange curve 4px outside the arc, and the arrow filled on hover but not on focus; tags and feet didn't line up across a row; "3 days" split across lines; the phone layout was about 2,000px tall; every door said the same "See the page".

**What changed after it**

- "Ar‑Rahnu" doesn't break anywhere on the page, and "3 days" stays together.
- Two columns below 1200px, one below 600px.
- The dome follows the door's width (28% of it, the logo's proportion), and the resting arc is gold, so the six read as doorways without hovering; pointing still turns the arc to the sunrise.
- Keyboard focus is an ink ring 8px out, and it fills the arrow like pointing does.
- Names keep two lines' room, so the tags start level across a row.
- On phones the arrow sits beside the name, the dome is lower and the foot line is gone.
- Each door's way in names its page ("Fintechs page", "Ar‑Rahnu & co‑ops page").

---

## 3 · Your challenges

**The visitor asks:** Do you understand my problem?

**Job:** Show each kind of client that Masryef knows the Shariah problems of their world, and how it answers each, so the buyer feels understood before they read about services.

**Focal point:** The problem, stated in the buyer's own words, large.

**Before this round:** Not on the hub. The plan lists three challenges per sector for the sector pages, where they sat as grey cards with "How we help, in one line (to write)".

**What must be true: information**

- The plan's three challenges per sector, word for word.
- For each, one line on how Masryef answers it, drawn only from the services' own descriptions and the registrations (for Masryef to review), and the service that does it, linked.
- Nothing presented as a quote or a testimonial: these are the plan's problems, not a client's words.

**What must be true: delivery**

- The problem is the first thing read, larger than the answer.
- Choosing a sector is one tap, and the names match the hero's.
- The page's colour code holds: the service that answers is marked orange (business side) or light blue (Shariah side).
- It is a bold section after the quiet doors, but not the home page's "Why Masryef" (two cards, "the usual way" against "with Masryef", row by row).
- Works without the script (all sectors shown), and the choice works with a keyboard and says what changed.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Speakeasy | "From hand-coded to handled": two columns under small headings, "Where teams struggle" and "How Speakeasy helps", one problem and its answer per row. | Each problem sits beside its own answer, so the reader matches them without searching. | Each problem with its own answer under it. | [Open on Mobbin](https://mobbin.com/sites/sections/bccea9d2-3ece-41dd-a7a4-e1efd5bc08ef) |
| 2 | Vizcom | "Unblocking the process": "Where vision gets lost" with red crosses and "How Vizcom unblocks it" with green ticks, four pairs. | A small mark tells the reader which side a line is on before they read it. | A coloured mark tells which side answers: business or Shariah. | [Open on Mobbin](https://mobbin.com/sites/sections/8e366fff-c7d7-4507-8825-41521a460209) |
| 3 | Front | "Does this sound familiar?" over four short cards, each one problem in the reader's own voice ("We're overwhelmed with too many inbound messages"). | The heading is a question the reader answers with a nod, and each card is short enough to read in a glance. | The heading as a question; one problem per card. | [Open on Mobbin](https://mobbin.com/sites/sections/fdeb0c2b-6196-4d02-b036-9b4c03badce5) |
| 4 | Ease | "The problem" in a small tag and one large serif sentence: "Fragmented CRM, EHR, and RCM systems are inefficient…", on an otherwise empty screen. | The problem, set large and alone, is read as a statement of fact, and the reader recognises their world in its nouns. | The problem set large, in the sector's own nouns. | [Open on Mobbin](https://mobbin.com/sites/sections/2f4189b4-a5f0-4ce2-8030-2cdb5e54f0f9) |
| 5 | Intercom | A panel with three pill tabs, "Support teams", "Sales teams", "Marketing teams"; the chosen one is filled and the panel shows that team's heading, line and link. | One panel serves every audience; the pills name them, and choosing one is a single tap. | Pills that name the six kinds of client. | [Open on Mobbin](https://mobbin.com/sites/sections/b9f7dbfa-d550-49d2-a17a-a4d00d6c626f) |
| 6 | Lightdash | "Things you won't hear anymore": a wall of chat messages ("Let me just Slack the data team…"), each with a name and an avatar. | The problems are in the words people actually use, so the reader hears their own team. | The plan's problems in plain words, never dressed up. | [Open on Mobbin](https://mobbin.com/sites/sections/9ab78327-1415-47b0-9df7-8a4cbe5d074c) |

**What makes them good**

- **The problem first, in the reader's nouns.** Ease and Front lead with the problem, short and large, so the reader recognises it before they read anything about the product.
- **Each answer beside its problem.** Speakeasy and Vizcom pair them, so nothing has to be matched up.
- **One panel, many audiences.** Intercom's pills make one section serve everyone without repeating itself.

**The design: Sound familiar?** The page's first orange field, the sunrise from light gold to deep orange. The heading asks "Sound familiar?", and a row of pills names the six kinds of client as the hero does. Choosing one shows its three problems as rows on hairlines straight on the field: the problem at Title L size on the left, and on the right one line on how Masryef answers it and the service that does it, on a white pill marked with a dot in its side's colour (logo orange for the business side, sky for the Shariah side, ink for the record of firsts). A name the visitor pointed at in the hero is chosen here too, until they choose one here. The moment: on a new choice the three rows rise in one after another.

| Part of the design | From |
|---|---|
| The question as the heading | Front |
| The problem large, in the plan's words | Ease, Lightdash |
| Each answer under its problem | Speakeasy |
| The side's colour marks the service | Vizcom; the page's colour code |
| Pills that name the six kinds of client | Intercom |

**How it fits the page:** It turns the hero's "that's me" into "they know my problem". It is the bold section after the quiet doors, and the hero's choice carries into it.

**Design critique** (An independent reviewer (Opus, high effort) checked the section at 1440 to 360px, by pointer, keyboard (Tab, arrows, Home, End), with reduced motion and with JavaScript off, and checked every answer against the data.)

- Works: clearly the page's bold section; all text on the field passes contrast (the weakest, ink on the deep orange corner, is about 6.4:1); the pills work as tabs with arrows, Home and End; the hero's choice carries over; without the script all six sectors show under their full names.
- Major: tabbing through the hero's sentence chose "Corporates" here, the last name a keyboard user passed.
- Major: no focal point of its own: three white cards in a row straight after six white cards in rows of three; at 1024px the cards were 226px wide.
- Major: several proposed answers overclaimed: the fintech line implied Masryef built the EWA and BNPL firsts (the data records certification for those), two said a certificate "can be checked" (nothing on file shows how), funds promised cover "as long as the fund runs", digital assets promised investors would know "exactly what they hold", and corporates linked to a service the data doesn't list for them.
- Minor: some of the plan's problems read like services ("Independent Shariah review"); one answer repeated the home page's line about problems surfacing before launch; Ar‑Rahnu's second answer didn't answer its problem; some panels linked the same service twice; Fast‑Track carried the business colour though it is a Shariah certificate; on phones the pills ran off the side and hid Ar‑Rahnu; the section changed height between sectors.

**What changed after it**

- The three problems are rows on hairlines straight on the orange field: the problem large on the left, the answer and its service on a white pill on the right. Nothing in it looks like the doors above.
- Every answer now uses the services' own wording and the data: the fintech line names only the firsts the data records as product work (commission-based and revenue-based financing); "can be checked" and the open-ended promises are gone; corporates' third answer is governance and board-level advice from an adviser on MDEC's panel (a service the data lists for them); the digital-assets proof links to the record of firsts; Ar‑Rahnu's second answer is the review service's help applying the guidelines day to day.
- Fast‑Track is on the Shariah side, in light blue, here and in the table.
- Only a name the visitor rests the pointer on carries over from the hero; tabbing through only lights it.
- On phones the pills wrap onto two rows, so all six show.
- Every sector's panel keeps the height of the tallest, so nothing below moves.
- To confirm with Masryef: whether "Independent Shariah review" and "Disclosure for Muslim investors" (the plan's words) can be phrased as problems.

**Round 2: what the client asked**

- Review the whole design against the benchmark and improve it.

**What changed in round 2**

- Nothing in the section itself. Its look is its own again: in the first round-2 version the hero's panel was an orange field with pale pills and a dark active pill, the same recipe as this section; the panel is now sand, so "Sound familiar?" is the page's one orange field.

---

## 4 · Fit and proof

**The visitor asks:** What would you do for me, and have you done it before?

**Job:** Show, for all six at once, which services fit each kind of client, the firsts already done there and the regulator that matters, and that one team covers them all, so a buyer between two sectors isn't split between advisers.

**Focal point:** One table of six sectors, read as a pattern of ticks: where each service fits, and where the firsts are.

**Before this round:** Not on the hub. The sector pages list services, firsts and regulators one sector at a time, so a buyer could not compare or see the whole range.

**What must be true: information**

- For each sector, the services that fit (from the plan), Fast-Track for financing and Ar-Rahnu, the firsts done there (from the plan, each a link to its case study) and the regulators the plan names.
- Where a sector has no firsts yet, it says so plainly; nothing is padded.
- The six countries as one team: Kuala Lumpur, Dubai and four more.

**What must be true: delivery**

- The pattern is seen before a word is read: which services are everywhere, which are specific.
- The colour code holds: business-side services in orange, Shariah-side in light blue.
- It is the quiet section between two bold ones: white, hairlines, small type.
- Every service, sector and first links on.
- On a phone each sector is a card that lists only what fits; nothing scrolls sideways.
- It is a real table for screen readers, with headings for rows and columns.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Zaro | A grid of five kinds of tool down the side and five qualities across, with small ticks and crosses; the last two rows, "All three together" and "Zaro: One product", are shaded and the last one is lit in lilac. | The grid makes a fragmented market visible, and the shaded last row answers it: one product covers every column. | The last row: one team across all six. | [Open on Mobbin](https://mobbin.com/sites/sections/362c2b0a-fe43-4351-9b65-959b2c91a0ac) |
| 2 | Figma | "Compare all features": plan names across the top, features down the side in groups, and a green tick or a grey dash in each cell, on thin rules. | Two kinds of mark, strong and faint, so the eye sees where the ticks are without reading a row. | A strong mark where a service fits, a faint dash where it doesn't. | [Open on Mobbin](https://mobbin.com/sites/sections/4bd2639f-6606-4ccc-be23-b8bfe524e453) |
| 3 | 1Password | A comparison of two plans, with one column framed in orange and topped with a tag, "Best value for up to 10 users". | One coloured line on a column tells the reader how to read it before the rows begin. | A short coloured rule over each service's column for its side. | [Open on Mobbin](https://mobbin.com/sites/sections/134bb37a-7cf0-46f3-8f06-0668e83eb5d5) |
| 4 | Dollar Shave Club | Three products side by side, each with a column of "Good for…" lines marked with a green tick or a red cross. | Colour-coded marks make a fit table readable as a pattern. | The mark's colour says which side the service is on. | [Open on Mobbin](https://mobbin.com/sites/sections/593c88fa-0cee-477f-8e08-b8223f34e3f7) |
| 5 | Retool | "Built for—and proven by—businesses of all sizes": a grid of cells, each a result ("$6M and 36,000+ hours saved") over a client's logo. | Proof sits in the grid as named work, not as a claim beside it. | The firsts sit in the table as named work, each a link. | [Open on Mobbin](https://mobbin.com/sites/sections/5f2851eb-7ce8-449e-bbc1-440c7925ce1f) |
| 6 | ElevenLabs | Case-study cards, each tagged with its industry ("Technology", "BFSI", "Healthcare") and a filter by industry. | The work is filed by the reader's industry, so they find work like theirs first. | Firsts filed by sector, beside the sector's name. | [Open on Mobbin](https://mobbin.com/sites/sections/2baf9c59-18a0-41f7-b38d-909a7ef97bfa) |

**What makes them good**

- **A pattern before words.** Figma and Dollar Shave Club use strong and faint marks, so the table is read as a shape first.
- **Colour tells you how to read a column.** 1Password's framed column, Dollar Shave Club's coloured ticks.
- **The proof is in the grid.** Retool and ElevenLabs file named work by the reader's kind of business.
- **The last row answers the grid.** Zaro lights the one row that covers every column.

**The design: One team, all six.** One table. Down the side, the six sectors, each a link to its page. Across, the four advisory services and Fast-Track, each heading under a short rule in its side's colour. Where a service fits, a tick in a tinted circle: peach with a rust tick for the business side, light blue with a blue tick for the Shariah side; a faint dash where it doesn't. Then the firsts done in that sector (three at most, then "and N more"; each a link to its case study) and the regulators that matter there. The last row is on sand and answers the grid: every service ticked, 11 firsts, a team in six countries. From 900px down each sector stands on a hairline with its five ticks in one labelled row. The moment: as the table arrives, its ticks draw themselves row by row.

| Part of the design | From |
|---|---|
| The table, strong and faint marks | Figma |
| Ticks coloured by side | Dollar Shave Club, Vizcom; the page's colour code |
| A coloured rule over each column | 1Password |
| Firsts as named work, filed by sector | Retool, ElevenLabs |
| The last row: every service ticked, one team across all six | Zaro |

**How it fits the page:** After the orange field it is the quiet, factual section: the hero said "you're here", the doors "go in here", the field "we know your problem", and the table "here is what we'd do, and what we've done".

**Design critique** (An independent reviewer (Opus, high effort) checked the table at 1440 to 360px, hovering rows, by keyboard, scrolling in, with reduced motion, and read what a screen reader hears; every fact was checked against the data.)

- Works: the table reads as a pattern before any words (Endorsement almost everywhere, Fast‑Track in one row); the logo's arc as the mark ties it to the brand; services, regulators and "four more countries" match the data; screen readers get a real table with a caption, row and column headings and "No" in empty cells.
- Major: between about 1024 and 1250px the column headings collided ("EndorsemenReview") and cells ran to five to seven lines.
- Major: corporates disagreed between this table and "Sound familiar?" (fixed by the copy changes in section 3: corporates' answers now name only services the data lists for them).
- Major: in the tablet and phone cards the service names were plain text, not links.
- Minor: the empty firsts cells weren't plain ("Fast‑Track is the way in", "Being added"); one first (asset-based P2P, filed under fintech) was missing; row hover used the closing row's sand; the coloured rules over the headings had different widths; the "All six" row was one sentence instead of answering the grid; "advisor" against "adviser" elsewhere; the section was long on phones.

**What changed after it**

- The table becomes cards below 1200px, so no heading collides.
- In the cards every service is a link to its page, and the regulators sit on one line.
- The firsts column takes each sector's firsts from the record of firsts itself, so all 11 show and a new one appears on its own; empty cells say "None yet".
- Rows no longer change colour on hover (only the sector name is a link); the rules over the headings are all 32px, centred.
- The "All six" row marks every service, counts the firsts (11) and the countries (six), with the sentence under it.
- "adviser" throughout.

**Round 1 was:** the logo's arc as the mark where a service fits, a faint dot where it doesn't.

**Round 2: what the client asked**

- The arcs are overused: would checkmarks be enough here? If yes, change it.

**What changed in round 2**

- Yes: a tick is the mark every comparison table in the benchmark uses (Figma, 1Password, Dollar Shave Club), so it is read without being learned, and its tinted circle still carries the side's colour. Empty cells have a faint dash, as in Figma's table.
- The ticks draw themselves row by row as the table arrives.
- The round 2 review found the fintech row three times taller than the others (six firsts on six lines), so a cell shows three firsts, then "and 3 more", which opens the sector's page.

---

## 5 · Close

**The visitor asks:** I don't fit neatly. What now?

**Job:** Catch the buyer who sits between two sectors, or in none, and give them one clear next step.

**Focal point:** One clear next step, Let's talk, for the in-between buyer.

**Before this round:** A grey band: "Not sure where you fit? Tell us what you're building and we'll point you to the right team." and a Let's talk button.

**What must be true: information**

- It says plainly that crossing sectors is normal, with examples a buyer recognises, and that one team brings the right people.
- One primary action, Let's talk, and a quieter way to write instead.

**What must be true: delivery**

- The last thing on the page before the footer, and a bookend to the hero.
- Not the About page's close (an orange tile with three routes) and not the Expertise page's (a centred sentence with chips).
- One small moment, and nothing waits on it.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Homerun | A centred question, "Need help understanding if Homerun is the right fit for you?", a short paragraph about the in-house team, and one dark button, "Book a call with an expert". | The heading is the doubt the reader has, word for word, and there is exactly one thing to do about it. | The question as the heading; one primary action. | [Open on Mobbin](https://mobbin.com/sites/sections/b7a716d6-746b-40e1-a687-387623c5856a) |
| 2 | Mailchimp | "Need help deciding?" on a full yellow band, one line and one "Contact Us" button. | Short enough to read in one look; the band says "last stop" without a word. | Short; the close is the last stop before the footer. | [Open on Mobbin](https://mobbin.com/sites/sections/6ba8536b-9d13-43b4-9638-8efb1d985238) |
| 3 | Biograph | One white strip: two small portraits, "Not sure which membership is right for you?", "Send a message to our membership team or schedule a call", and a "Schedule a call" button. | Two ways to reach a person, one quiet (a message) and one primary (a call), side by side. | Let's talk, with email beside it for those who would rather write. | [Open on Mobbin](https://mobbin.com/sites/sections/53cf83ce-e691-4598-ab1e-7f72d5e9bfcf) |
| 4 | Intercom | Two short blocks split by a thin line: "Need more than one solution?" with "Chat with us", and "Early stage company?" with "Apply now". | It names the reader who doesn't fit one product, and gives them their own door. | Name the in-between buyer. | [Open on Mobbin](https://mobbin.com/sites/sections/d5a0d65c-2bac-4f50-9264-5b1dcdb7c974) |
| 5 | Ada | A centred two-line sentence, "let's talk—book a free [Get a demo →] consultation", with the button set inside the line. | The action is part of the sentence, so the close reads as one thought. | The close as one thought: question, line, action. | [Open on Mobbin](https://mobbin.com/sites/sections/719dadf3-2b7e-44b1-81f2-1492ae96ca6b) |
| 6 | Complex Law | "Ready to move from guesswork to clarity?" with one word in colour, a short paragraph, two buttons, and a drawing of a path up a mountain in a pale panel. | A picture on the right says the promise (from unclear to clear) while the text on the left asks for the step. | Text and action on the left, a picture of the idea on the right. | [Open on Mobbin](https://mobbin.com/sites/sections/0df389cf-a3fd-41c2-a865-ebd343fe5ac4) |

**What makes them good**

- **The reader's doubt as the heading.** Homerun, Mailchimp and Intercom ask the question the reader is asking.
- **One thing to do.** Every one has a single primary action; Biograph adds a quieter second way.
- **A picture of the idea.** Complex Law draws the promise beside the ask.

**The design: Somewhere in between?** On the left, the question, one line ("Many products cross the lines: a digital bank, a tokenised fund, software sold to Islamic banks. Tell us what you are building and we will bring the right people from all six sectors.") and Let's talk, with email beside it. On the right, the logo's arc drawn large as a dome standing on a hairline, with the six kinds of client named round its rim as the hero names them. It is the page's only arc. Its sunrise piece sits in the gap between two names, those two light in ink while the other four rest in mist, and a line under the horizon names them ("Between funds and digital assets"). The moment: when the dome arrives the sunrise piece moves through the three middle gaps and comes back to rest in the middle.

| Part of the design | From |
|---|---|
| The doubt as the heading; one primary action | Homerun, Mailchimp |
| Email beside Let's talk | Biograph |
| Naming the in-between buyer | Intercom |
| Text on the left, the idea drawn on the right | Complex Law |
| The two names either side of the gap lit, as the hero lights one | The hero |

**How it fits the page:** The page opens by lighting one name and closes by lighting the two either side of a gap: you're one of these, or somewhere in between, and either way the next step is the same. The dome is the page's one arc, so it lands as the close's own picture.

**Design critique** (An independent reviewer (Opus, high effort) checked the close at 1440 to 360px, scrolling in, with reduced motion and `?still`, and by keyboard.)

- Works: the heading puts the reader's doubt into words and the line under it gives examples a buyer recognises; one dark Let's talk with a quieter email beside it; it is neither the About close nor the Expertise close; the dome keeps 48px from the text and buttons at every width; the moment plays once and rests.
- Major: the picture didn't explain itself: a thin pale dome read like a protractor, and the two names either side of the sunrise piece looked like the other four, so only the small caption said "between these two".
- Major: on phones the picture was cramped: the caption filled the dome, wrapped at 360px, and two names sat on the rim.
- Minor: the names were drawn as pills like the clickable tabs above but weren't links; they stood at uneven distances from the rim; the moment swung out to the far ends like a gauge needle; at 1024px the buttons stacked and the dome sat low; the 11px phone label isn't one of the nine sizes.

**What changed after it**

- The hero's own move: the two names either side of the sunrise piece are lit in ink, the other four rest in the hero's light mist, and they change as the piece moves. The rim has more body.
- The names are plain words, not pills, each standing the same distance from the rim.
- The caption sits under the horizon, centred.
- The moment moves only through the three middle gaps and comes back to rest in the middle.
- At 1024 to 1279px the two halves are equal; on tablets the dome is narrower so its names keep room; on phones the four lower names sit just inside the rim and the top two above it, at 12px.

**Round 2: what the client asked**

- Keep the arc here, and only here.

**What changed in round 2**

- The dome is now the page's only arc; the hero, the doors and the table have none.
- The round 2 review found the quiet names in a grey below the palette (3.1:1) and "Corporates" passing the content's edge at 1440px: the names use mist (5.6:1), and the dome keeps 56px in from its column's sides.

---

## Round 2: the client's review

**What the client asked**

- Add the benchmark and design boards to Figma.
- The arcs are overused and annoying: keep the arc only in "Somewhere in between", and find another solution for the other sections.
- For "One team, all six": would checkmarks be enough? If yes, change it.
- The hero's headline feels too big and competes with the home page: make it about the size of the Academy page's hero heading.
- Review the overall design against the benchmark and improve it.

**What changed**

- The hero headline is 48px, the Academy hero heading's size, and the hero's picture is a panel of what each kind of client runs and builds, with the lit name's words in orange.
- The logo's arc appears once, as the close's dome. The hero marks the lit name with a gold marker, the doors are plain cards with a small drawing each, and the table uses ticks.
- Ticks were enough, and better: they are the mark every comparison table in the benchmark uses.
- From the benchmark: the hero's words come from Maze's field of the buyer's vocabulary and Square's long tail; the doors lead with the buyer's own word (Giga, Canva) and end on one fact that proves the work (Square).
- The boards are on Figma pages 11.00 to 11.05.

**What the round 2 review found**

- Every ask landed: the dome is the only arc, the headline is 48px (34px on phones), the ticks read as a pattern at a glance. The lit name is easy to see, the round runs once and rests, a screen reader hears one sentence with six links, and nothing scrolls sideways.
- Major: the hero's focus had moved to its orange panel, brighter than anything else on the screen; at 1024px two columns made the panel a 945px tower and pushed the buttons below the first screen, and at 1280px its foot was cut off.
- Major: the panel read as a tag cloud: each sector's words were scattered on purpose, some restated the sector names, and its dark pills looked like the tabs in "Sound familiar?" but did nothing when clicked.
- Minor: the hero's panel and "Sound familiar?" shared one recipe (a sunrise field, pale pills, a dark active pill).
- Minor: without the arched tops the six doors were identical.
- Minor: the dome's quiet names were a grey outside the palette (3.1:1), and "Corporates" passed the content's edge at 1440px.
- Minor: the fintech row in the table was three times taller than the others.

**What changed after the round 2 review**

- The panel is sand, with one group per kind of client in the sentence's order and only the lit group in orange; words that restated a sector were cut or left out; each group opens its sector page; the line at its foot was dropped, so it is shorter; below 1280px it moves under the sentence, and the sentence and the panel start on one line.
- Each door has a small line drawing of its kind of business.
- The dome's names use mist (5.6:1) and stay inside the column.
- The table shows three firsts a cell, then "and N more".

## The whole page, reviewed

*An independent reviewer (Opus, high effort) read the whole page at 1440, 1024, 768 and on an iPhone 13, with and without motion: console, failed requests, sideways scrolling, layout shift, every link target, and keyboard focus.*

**What the review found**

- Nothing is broken: no console errors or failed requests, no sideways scrolling, layout shift close to zero, all 34 links on the page open real pages, keyboard order follows the reading order. (The footer's language links, /ar/, /uz/ and /ru/, are missing on every page of the site, not only this one.)
- The skim test holds, relevance is clear within a second at every width, each section has its own shape on desktop, the six sectors keep one order and a consistent two-level naming (short in the hero, pills and dome; full in the doors and table), and the copy matches the data.
- Major: the hero was not the page's strongest moment: white with grey type and one thin arc, outweighed by the orange field, and the palest hero in the site's family.
- Major: below 1200px the table turned into six white rounded cards, which looked like the doors again and lost the field of marks.
- Major: "one team" was said three times (the table's lede, its last row, and the close), so the close landed as a repeat.
- Minor: Fast‑Track's note in the doors was business orange while the rest of the page marks it light blue; "six" meant both sectors and countries; "the three we hear most" claimed a ranking the data doesn't hold; on phones "Digital assets" touched the sunrise piece and the close had a large gap; two firsts shared a line in the table; Let's talk went to the plain form rather than the advisory path, unlike the About page.

**What changed after it**

- The hero has its picture: from 1200px the sentence keeps to eight columns and the logo's arc stands large at the right edge of the screen, in three steps (sunrise, gold, peach), facing the sentence. The arc over the lit name reads as a piece of it. It stays more than 48px clear of the words and ends above the bottom line.
- The table stays a table down to 900px (smaller headings, and each sector's regulators under its name). Below 900px each sector stands on a hairline, with no box, and its five marks in one labelled row, so the pattern still reads; the section is about 900px shorter on phones.
- The table keeps to proof: its lede no longer makes the cross-sector point and its last row is the marks, "11 firsts" and "A team in six countries". "Somewhere in between?" makes the point once.
- Fast‑Track's note in its door is sky ink on sky tint; the close says "from all six sectors"; "Sound familiar?" says "three of them"; each first has its own line; both Let's talk buttons open the form on the advisory path; on phones the top names stand clear of the sunrise piece and the gap is closed.
- Kept on purpose: the doors and the "Sound familiar?" pills both name the six, because one leads to a page and the other changes what the section shows.

---

## Rebuilding the boards

```bash
python3 -I tools/build_serve_boards.py <work_dir> out/serve-boards   # the Figma boards, from this document
```

`<work_dir>` holds the Mobbin images, the wireframe's sections, round 1's sections and the screenshots of the page now (see the script's header). The boards are imported into Figma with `html_to_figma`, one page each (11.00 to 11.05).
