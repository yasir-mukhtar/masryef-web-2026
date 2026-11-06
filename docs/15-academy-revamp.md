# 15 · Masryef Academy revamp: the brief, 5 to 6 references per section, and a new design

The Academy page at [b-masryef.luncur.in/academy/](https://b-masryef.luncur.in/academy/) is the front door of Masryef's second line of business, and the hub of its four programme pages (site plan, [10](10-site-ia-v2.md), sections 4.5 and 6.5). Before this round it was a low-fidelity wireframe: a grey hero with a placeholder picture, then nine grey sections in the plan's order (who it's for, programmes, how we teach, trainers, study visits, upcoming dates, stories, led by, enquire). This round keeps the plan's content and gives the page a job, a story and a design of its own, section by section, the same way the About ([12](12-about-revamp.md)), Expertise ([13](13-expertise-revamp.md)) and Who we serve ([14](14-who-we-serve-revamp.md)) pages were done: a brief, five or six Mobbin references per section, a design, and an independent review before the next section.

**In Figma** (the Masryef file): page **12.00** holds this brief; pages **12.01** to **12.07** hold one section each: the brief, the references, what makes them good, the design and its critique on the left, and the section from the code (desktop and phone) on the right.

The Mobbin images are third-party, so they are not committed; every reference keeps its Mobbin link.

## The page

**Its job.** The home page says what Masryef does, the About page proves who Masryef is, the Expertise page shows what Masryef can do for a product, and Who we serve tells a buyer of advice that Masryef knows their world. The Academy page speaks to someone else: people and institutions who want to **learn** Islamic finance. It has to make a university, an institution or an individual see within seconds that Masryef Academy has a programme for someone like them, in a format that fits their calendar, taught by people who do the work every day; show them what they would learn and from whom; and send them to their programme's page or straight to Let's talk.

**Who reads it.**

- **Universities**, often outside Malaysia: deans, heads of programme, international offices and lecturers looking to add Islamic finance to what they teach (a credit-bearing elective, short certificates for their students, masterclasses for their staff and PhD candidates, a study week in Malaysia). The Academy deck itself was written for a university partnership in Uzbekistan. They decide in committees, so they need the facts in a form they can pass on: hours and weeks, how it is assessed, what certificate or credit comes at the end.
- **Institutions and their teams**: banks, regulators, and the people who train their staff or lead them (learning and development, HR, senior management). They want sessions that go deep on one subject (treasury, takaful, dual banking) for busy people, on site or in a study visit.
- **Individuals starting in Islamic finance**: students and people changing career, who need a way in without a background in the field, and who may ask about an internship.
- Masryef's advisory clients who want their own team trained (the Expertise page sends them here: "Training is now part of Masryef Academy").

**What they should remember.** Masryef Academy teaches Islamic finance from practice. There is a format for us, from a three-hour masterclass to an eighteen-week course, in Malaysia or in our country, and the people teaching it do the job.

**Six messages, in the order a learner or a buyer of training asks.**

1. **Relevance.** Masryef Academy, Masryef's training and talent arm, develops future-ready Islamic finance talent for universities, institutions and individuals.
2. **Choice.** Four programmes, from a 2.5-hour masterclass to an 18-week elective, each with its audience, length, format and what you leave with.
3. **Practice.** It is taught from practice: what is on the syllabus is what Masryef works on, including products it was the first to advise on.
4. **People.** Four practitioners teach it, and the Academy has its own director.
5. **Place.** Come to Malaysia for a study week, or Masryef's experts come to you.
6. **Next step.** Tell us who it's for and what interests you, and the Academy team plans it with you.

**What must be true for the whole page: information.**

- Every fact comes from the Academy deck as summarised in the site plan (docs/10, 4.5 and 6.5), the shared data file (`src/data/site.ts`), Masryef's brief or today's masryef.com. Nothing is invented: no fees, dates, partner names, numbers of learners, testimonials, bios or photos.
- What the plan keeps off the website stays off: the deck's fee, cost and profit pages, the personal phone number on its last page, and the universities and banks it names, which are proposed or visited partners, not confirmed ones.
- Programme names, audiences, formats and certificates read the same here as on the programme pages and in the footer, because they come from the same data. Masryef can add a programme, a module, a trainer or a date without a redesign.
- Open questions stay marked for Masryef, not filled in: which version of Applied Islamic Finance's second module is current, the masterclass certificate, consent to show the trainers, fees (on request until Masryef decides) and dates (none yet).

**What must be true for the whole page: delivery.**

- **Relevance in the first screen.** A visitor sees their own kind of learner and something they could take before they read a paragraph. The hero is the most compelling moment on the page.
- **The Academy reads as its own line of business, inside Masryef.** Its name leads, and the page wears more of the logo's light blue than the other pages do, because light blue is the Academy's colour (its wordmark, site plan 5.3). It stays an accent: orange still marks what each section is about, and light blue never fills a field.
- The hero's headline is the heading size the other menu pages' heroes use (48px, 34px on phones), so it never competes with the home page (the client's decision on Who we serve, docs/14 round 2).
- **Skim test.** Reading only each section's focal point tells the whole story: there's a programme for you → here are the four, side by side → it's taught from live work, some of it done first by Masryef → by these practitioners → in Malaysia or in your country → plan it with us.
- **Every section has its own layout and its own focal point.** None repeats another section's composition, or a layout from the home, About, Expertise or Who we serve pages: not the home page's globe, orange accordion panels, sun's path or services bento; not About's Arabic name device, figure rows, timeline of stacked pills, labelled arcs, split monogram cards, stacked place names or orange close tile; not Expertise's engraved arc, rows of firsts with a rust "First", four columns under the brand line, path with pins, three hops or centred fill-in-the-blank close; not Who we serve's lit-name sentence with its panel of chips, six doors, problem rows on an orange field, table of ticks or dome. Small shared patterns (buttons, links, the hero's bottom line, hairlines) are fine.
- It belongs to skin B on the polish rules ([09](09-polish-rules.md)): a white page, ink type in Inter Tight, the orange family, hairlines and pills, the nine type sizes, the 8px spacing and the three corner sizes. The logo's arc appears once at most (the client found the arcs overused on Who we serve); everywhere else the page speaks with type, colour and plain marks.
- **Rhythm.** Quiet and bold sections take turns. At most two orange fields, never next to each other (in the end one: the study week; the hero's panel is white with the sunrise faint in one corner, the client's call in round 2).
- One primary action on every screen: Let's talk, which leads to the brief at the foot of the page, the form's Academy path, so the whole enquiry happens on the page it is about. Every programme links to its own page.
- Works on a phone at 390px, with each focal point still the first thing you see.
- Motion: one meaningful moment per section. Nothing waits for a scroll to become readable, and reduced motion shows the final state.
- Accessible: text contrast of at least 4.5:1, visible focus, interactive parts that work with a keyboard and tell a screen reader what changed.

| # | Section | The visitor asks | Focal point (what it must make the visitor see) |
|---|---|---|---|
| 1 | Hero | Is there a programme here for me? | Their own kind of learner, matched to something they could take. |
| 2 | Programmes | Which one fits us, and what does it take? | The four programmes on the same terms, so the right one stands out by who it's for and how long it takes. |
| 3 | Taught from practice | Why learn it from Masryef? | The syllabus meeting the record of firsts: what is taught is what Masryef has done. |
| 4 | Trainers | Who will teach us? | Practitioners, each named with the field they teach from. |
| 5 | Study week | Can we come to Malaysia, or can you come to us? | The week itself, from the first session to the certificates. |
| 6 | In their words | What is it like to learn at Masryef? | One learner's own words. |
| 7 | Close | How do we start? | One next step that already knows who it's for and what they want. |

**What happened to the wireframe's other sections.** "Who it's for" became the hero's job and the programmes' first line. "How we teach" became "Taught from practice". "Led by" joined the trainers, because the director runs the people who teach. "Upcoming dates" has no dates yet, so it is not shown; when Masryef adds dates to the data, each programme shows its next one. "Stories" is "In their words", with the one real learner's story on file (today's intern story, as the plan asks).

---

## 1 · Hero

**The visitor asks:** Is there a programme here for me (or for my students, or my team)?

**Job:** Make a university, an institution or an individual see within seconds that Masryef Academy trains people like them, in a format that fits, taught by practitioners; and send them to their programme or to Let's talk.

**Focal point:** Their own kind of learner, matched to something they could take.

**Before this round:** "Developing future-ready Islamic finance talent." over one line and two buttons, beside a grey box for "Masryef Academy wordmark and a session photo". The audiences only appear in the next section, as three grey cards, and the programmes below that.

**What must be true: information**

- Masryef Academy by name, as Masryef's training and talent arm, with its line from the deck: "Developing future-ready Islamic finance talent."
- The three kinds of learner the deck names, in the words they would use for themselves: universities (students, lecturers, PhD candidates), institutions (banks, regulators, senior management and their teams), and individuals starting in Islamic finance.
- What sets it apart, in one line: taught by the practitioners who do Masryef's advisory work.
- The span of what is on offer, in the deck's own terms: four programmes, from a masterclass of a few hours to an 18-week course; face to face, hybrid or online; in Malaysia or in your country.
- Two ways on: Let's talk (the form, on the Academy path) and See the programmes.

**What must be true: delivery**

- A visitor finds their own kind of learner, and one programme for them, in about three seconds, before reading a paragraph.
- It is the page's most compelling moment, and unmistakably the Academy: its own name, and its colour (the logo's light blue, which the Academy's wordmark uses) beside the brand's orange.
- The headline is at the heading size (48px; 34px on phones).
- It is not the home hero (globe and sun), not About's (Arabic letters), not Expertise's (an engraved arc over a centred headline) and not Who we serve's (a sentence of lit names beside a panel of chips).
- Every way in is a link; a keyboard and a screen reader get the whole meaning.
- On a phone the focal point is still the first thing you see.
- One moment, and no text waits for it.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Canva Education | "Inspiring teachers and engaging students", and right under it three equal tiles, Teachers, Schools and Students, each with its own button. | The visitor finds their own word in the first screen, and each kind of reader gets its own way in. | Name the three kinds of learner in the first screen, each with its own answer. | [Open on Mobbin](https://mobbin.com/sites/sections/be9d5304-c893-476f-9947-f3fe71a49e08) |
| 2 | Amplemarket | "Built to power revenue heroes like you": five role tiles (Sellers, Sales Leaders, Founders, RevOps, Marketers); the chosen one changes the panel under it to that role's headline and two results. | One choice, and the answer is written for that role, so the page answers "what's in it for me" without a paragraph. | One question, "Who's learning?", and an answer that changes with it. | [Open on Mobbin](https://mobbin.com/sites/sections/85de217d-baba-4edb-8805-3d2a76f2244b) |
| 3 | Wispr Flow | "For every team" and a cloud of role pills; the chosen role rewrites the right side, "Flow for Consultants", with one paragraph and a button. | The answer opens by naming the reader, so the choice is confirmed before it is explained. | The answer opens with who it is for ("Students, lecturers and PhD candidates"). | [Open on Mobbin](https://mobbin.com/sites/sections/8f78fc28-846d-49eb-b83a-ad0e63278b4f) |
| 4 | Teachable for Business | The headline beside a picture where a course card lists real items, each with a type tag (Live event, PDF, Lesson). | The offer is shown as a real thing with real contents, not as a slogan. | The answer is a concrete programme: its name, its real length, who it is for, and the other programmes beside it. | [Open on Mobbin](https://mobbin.com/sites/sections/47e666d6-bb2d-4f58-bf4c-b26436a70635) |
| 5 | monday U | "The free program at a glance": 8 weeks, 32 hours, 1 day per week, 21 student spots, each a large number over a short label. | The commitment is read as numbers before any sentence, which is what a busy reader checks first. | The programme's length set large: the first thing a buyer of training weighs. | [Open on Mobbin](https://mobbin.com/sites/sections/9dd549b9-6095-4562-a91c-c3d568fc2524) |
| 6 | Shopify Learn | "Business courses. On demand." over a wall of instructor portraits and "90+ Verified Instructors". | The teachers are the proof, and they are in the first screen. | The practitioners in the first screen: a line with their monograms under the actions. | [Open on Mobbin](https://mobbin.com/sites/sections/51526c18-b826-4f91-a2a2-80b1ae4e3852) |

**What makes them good**

- **The reader names themselves.** Canva, Amplemarket and Wispr Flow put the kinds of reader in the first screen as things to choose, so relevance is a click, not a paragraph.
- **The answer is concrete.** Teachable and monday U answer with a real thing and its numbers (a course, its length), not with a promise.
- **The people are the proof.** Shopify Learn shows who teaches before anything else.

**The design: Three learners, four bands of time.** The headline carries the Academy's name in the logo's blue over its line from the deck: "Masryef Academy / Developing future‑ready Islamic finance talent.", at the heading size the other menu pages use. Under it, one line says what the Academy is and the span of what it offers (four programmes, from a few hours to 18 weeks, taught by the practitioners who do our advisory work; face to face, hybrid or online, in Malaysia or in your own country), with Let's talk and See the programmes at the right. Then the hero's picture, on its own white panel with a hairline edge and the sunrise rising faintly in its top right corner: "Who's learning?" and the three kinds of learner the deck names, set large (Universities, Institutions, Individuals), each with who that means under it; the chosen one is ink over the sunrise line, the mark the page carries down. Under a hairline, on the left, the answer: the length of the programme that fits that learner best at heading size, its name, who it is for (opening with that learner) and a link to its page; on the right, all four programmes in four plain bands of time, named above them (a few hours, a few days, about a week, a semester): each programme is a pill in its band, so the four step down from the shortest to the longest without being drawn to any scale. The pills that fit the chosen learner are lit in their band's part of the sunrise, warmer the longer they run, the lead one ringed in ink; the others are white outlines. At 1280×800 the matched programme is in the first screen. The choice carries down to the programmes section and into the brief. It works without JavaScript (radio buttons and :has()). The moment: the pills step in down the bands once as the page opens; a new choice relights them.

| Part of the design | From |
|---|---|
| The three kinds of learner, named large, as the thing to choose | Canva Education, Amplemarket |
| The answer opens by naming who it is for | Wispr Flow |
| The answer is a real programme with its real length, set large | Teachable, monday U |
| All four programmes in bands of time, the fitting ones lit | Amplemarket's panel, set out by time |
| The practitioners named in the first screen (in the line under the headline) | Shopify Learn |

**How it fits the page:** The hero answers "which one is for us, and how long is it?"; the programmes section underneath answers "what is in each, where does it run and what do we leave with?", so neither repeats the other's facts as its picture. The scale's order (shortest first) is the order of every list of programmes on the page.

**To confirm with Masryef:**

- Which programmes suit which learner: worked out from each programme's "for" line in the deck (universities: all four; institutions: the masterclasses and the study visit; individuals: the Micro‑Credential).
- The Academy's own wordmark: the hero sets "Masryef Academy" in type, in the logo's blue, until the file arrives.

**Round 1 was:** the Academy's line on the left at 48px, and on the right a sky-tint panel: "Who's learning?" as three small tabs, the lead programme in a white card with its length large and an 18-week strip filled in the sunrise for its share of a semester, the other three programmes listed under it, and the practitioners' initials under the buttons.

**Design critique** (An independent reviewer (Opus, high effort) checked the hero at 1440, 1280, 1024, 768, 390 and 360px, with each learner chosen, by keyboard, with reduced motion, `?still` and JavaScript off, and checked every fact against the data.)

- Works: one question with a concrete answer (a real programme, its real length); every fact traces to the deck; the tabs had the right roles and keys; the panel kept one height for every learner; one moment, final with reduced motion.
- Major: the learner was not the focal point: the three kinds of learner were 14px tabs, while the eye landed on the 96px figure.
- Major: orange vanished for two of three learners: a 3-hour masterclass or a 3-day course filled a sliver of the 18-week strip, so for institutions and individuals the picture was an almost empty peach bar (and "a semester" means nothing to a bank), while the big sky-tint panel made blue the dominant colour.
- Major: it repeated Who we serve's composition: headline left, a tinted 24px panel right, a small label in its corner, content that changes with a choice.
- Major: on phones the answer started below the first screen; the Academy's name did not lead (only in the lede); without JavaScript only the universities' answer showed, and institutions and individuals were never named.
- Minor: "2.5 to 3 hours" without "a session"; every row ticked for universities, so the tick said nothing; short programme names that differed from the footer's; the span line was missing; mixed voice; 32px from headline to lede; the initials read as placeholder avatars; 300px of empty space at the bottom left at 1440.

**What changed after it**

- The composition is new: the headline and its bottom line across the top, and the picture as a full-width band under a hairline, so there is no side panel.
- The three kinds of learner are set large (32px, 18px on phones), the chosen one in ink over a sunrise line, each with who that means under it (on phones the chosen one's line shows under the three).
- One scale of time for all four programmes replaces the 18-week strip, so every learner sees their programmes lit in the sunrise and the whole range stays in view; blue is the accent (the name, the who-lines).
- "Masryef Academy" leads the headline in the logo's blue.
- It works without JavaScript (radio buttons and :has()); the script only draws the bars and tells a screen reader what changed.
- Full programme names, "hours a session", the span line in the lede, one voice, 24px (16px on phones) from headline to lede, no initials.
- On phones the two buttons share a row, so the three learners and the answer's figure are in the first screen.

**Re-check** (The reviewer of section 2 (Opus, high effort) re-checked the rebuilt hero at 1440 and 390, with each learner chosen, by keyboard and without JavaScript.)

- Most fixes landed: the learners at 32px, the name in the logo's blue, no initials, works without JavaScript, the answer's figure in the first screen on phones, one voice.
- Major: the bars still misled. They started at "1 hour" on a logarithmic scale, so "about 3 days" filled 53% of the 18-week bar and "about 6 days" 62% (their real shares are 2.4% and 4.8%): read as lengths, a 3-day course looked like half a semester, and the axis that explained it was small and at the fold.
- Minor: the screen-reader message ran words together ("About3days"); the masterclass figure put only the upper bound large; with Universities chosen on load all four light, so the first view shows no match.

**What changed after the re-check**

- No bar is drawn to a scale any more: four plain bands, a few hours, a few days, about a week and a semester, named above the rows, and each programme a pill in its band. The lit pills take their band's part of the sunrise, so the four still warm from the shortest to the longest.
- The message is written from the data ("Elective Islamic Finance Course, 18 weeks. 4 of 4 programmes fit universities."); the masterclass figure is the whole range, "2.5–3 hours a session".
- Below 1200px the answer sits over the bands, so the bands keep the full width; on phones the band lines run only through each pill's line, never through a name.
- Kept on purpose: Universities is chosen on load, as the deck's first audience, and all four do fit it; the lead programme is ringed and shown large, so the first view still has one answer.


**Round 2: what the client asked**

- The "Who's learning?" panel felt too heavy as a block of yellow: make it white, with a subtle orange at the right side, near the top.

**What changed in round 2**

- The panel is white on a hairline edge, with the sunrise rising faintly in its top right corner: a straight fade from tangerine at about 16% to nothing by the middle, not a glow (docs/09 keeps radial glows out).
- On white, the chosen learner is ink over the sunrise line again, the same mark sections 2 and 7 carry; the pills that fit are lit in their band's part of the sunrise, the lead one ringed in ink, and the others are white outlines (so a fitting gold pill and a resting one no longer look alike); the names that do not fit rest in mist.
- The study week's field is the page's one orange field again.

---

## 2 · Programmes

**The visitor asks:** Which programme fits us, and what does it take?

**Job:** Lay the four programmes out so they can be compared on the same terms, and open each one's page.

**Focal point:** The four programmes on the same terms, so the right one stands out by who it's for and how long it takes.

**Before this round:** Four grey cards, two by two: the name, the overview, "For:" and the format as small lines of text in different lengths.

**What must be true: information**

- The four programme families under their full names (from `site.ts`): Islamic Finance Micro-Credential; Islamic Finance Masterclass Series; Elective Islamic Finance Course ("Islamic Finance 101"); University & industry engagement.
- For each, from the deck: who it is for; how long (about 3 days or as agreed; sessions of 2.5 to 3 hours; 18 weeks over 3 to 4 months; about 6 days); where and how (face to face, hybrid or online; on site; online or hybrid with a partner university; in Malaysia or in your country); how it is assessed, where the deck says (60% class activity, 40% final exam); what you leave with (a certificate of completion; a certificate of attendance, to confirm; university credit with the partner university; a certificate at the end of the visit); and its scope (three certificates of seven modules; four masterclasses; eight subject areas; a sample week).
- Fees on request until Masryef decides whether to show them. Dates only when Masryef has them; no empty "dates" block.

**What must be true: delivery**

- The four weigh the same, and each fact sits in the same place in each, so a visitor compares across rather than reading down.
- A visitor can find theirs by who they are, or by how much time they have.
- Each programme opens its page, as one link.
- Not Expertise's services (four columns under the brand line), not Who we serve's doors (cards with an icon tile) and not the home page's services bento.
- Still comparable on a phone, with nothing scrolling sideways.
- It does not repeat the hero's picture: the hero compares the four by length and by who they fit, so this section compares them on their other facts.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Stripe Sessions | The registration page's ticket: "Ticket $499" and four ticked facts (the date, in person, the city, the venue), under a dashed perforation, with an engraved wave on the stub. | The facts of attending sit on a ticket behind a perforation, so the card reads as admission, not as a list of features. | Each programme as a ticket: the perforation divides what it is from the facts of attending. | [Open on Mobbin](https://mobbin.com/sites/sections/27695537-33f2-4d1a-91ac-ae09544f7842) |
| 2 | Browserbase | "Four plans. One platform.": four plan cards whose details line up row by row under small group labels, each value in a tinted tag. | Four equal cards with the same rows at the same height, so the eye compares across instead of reading down. | The same three facts in the same columns on all four tickets. | [Open on Mobbin](https://mobbin.com/sites/sections/a9d551b4-6806-424e-bde5-18445e17de4c) |
| 3 | Cloudflare | "Program tiers": three cards, each with "Criteria" (who qualifies, as checkboxes) and "Benefits" (what you get). | Who it is for and what you get are kept apart inside every card, in the same order. | Who it is for on the left of the ticket, what you get on the stub. | [Open on Mobbin](https://mobbin.com/sites/sections/01d9761d-3fbd-461e-9e25-306380dde88d) |
| 4 | Leonardo AI | Four plan cards with short label and value rows ("Fast Tokens 150 / day", "Token Bank 150") aligned across the cards. | Small labels over values, in the same place on every card, make a table without looking like one. | A small label over each fact: Inside, Where, You leave with. | [Open on Mobbin](https://mobbin.com/sites/sections/d8309ba1-6670-4457-bf39-945aa509a2be) |
| 5 | Revolut | "Get to know our plans": four cards, each topped with its own card (Plus, Premium, Metal, Ultra), then a name and a paragraph. | Each plan is an object of its own, so four look like four things, not four boxes. | The ticket is the object each programme is. | [Open on Mobbin](https://mobbin.com/sites/sections/3e5806d2-ff17-40b6-9743-5f611167786a) |
| 6 | Shopify Academy | Featured course cards: a category tag, the title, one line, and a hairline footer with the lessons and minutes. | The length is a small fact on the card, not its headline. | The length as a small tag over the name; the hero already set it large. | [Open on Mobbin](https://mobbin.com/sites/sections/ec3671d7-72ba-4a35-8611-3606f063295a) |

**What makes them good**

- **The same facts in the same place.** Browserbase and Leonardo put each fact at the same height on every card, so four cards read as one comparison.
- **Who it is for, apart from what you get.** Cloudflare splits criteria from benefits inside every card.
- **Each one an object.** Revolut and Stripe Sessions make each offer a thing you could hold: a card, a ticket.

**The design: Four tickets.** "Four programmes, on the same terms." over one line: what is inside each one, where it runs and what you leave with; fees on request. A status line carries the hero's choice ("For universities, all four fit."), with a link back to change it. Then the four programmes as four tickets, shortest first, the hero's order. On the left of each ticket: who it fits, in the hero's three words, the chosen learner's word marked with a sunrise line where it fits; the programme's full name, which is the ticket's link; and who it is for. A dashed perforation, with a bite out of the top and bottom edges, divides it from the stub, on sand, which holds the programme's length as a title and the same three facts in the same columns on all four: Inside (four masterclasses on dual banking, treasury, Islamic banking and takaful; three certificates of seven modules each, assessed by 60% class activity and a 40% final exam; a sample week of knowledge-sharing sessions, visits to Islamic banks and universities and a strategy workshop; "Islamic Finance 101", eight subject areas from Islamic economics to fintech), Where and You leave with. Tickets that do not fit the chosen learner fall back to mist. Pointing darkens a ticket's edge and fills its arrow with the sunrise. Below 1200px the perforation runs across and the stub sits under the name, with "See the programme" at its foot. The moment: as the tickets arrive, the marks draw under the chosen learner's word, one ticket after another; a new choice in the hero moves them.

| Part of the design | From |
|---|---|
| Each programme a ticket, a perforation between what it is and the facts of attending | Stripe Sessions, Revolut |
| The same three facts in the same columns on all four | Browserbase, Leonardo AI |
| Who it is for on the left, what you get on the stub | Cloudflare |
| The length as a fact on the stub, not the headline | Shopify Academy |
| The hero's choice marked on the tickets that fit | Amplemarket (one choice, the answer written for it) |

**How it fits the page:** The hero ranks the four by time and lights the ones for you; the tickets carry that choice and say what each one holds, so the two read as one story. The stub is sand, the tint behind the site's artefacts; blue stays an accent (the facts' labels).

**Round 1 was:** four tickets with a small sand tag for the length, the name and who it is for on the left, and the facts on a sky-tint stub (How long, Where, You leave with); the moment drew each perforation down its length.

**Design critique** (An independent reviewer (Opus, high effort) checked the section at 1440, 1280, 1024, 768, 390 and 360px, by pointer and keyboard, scrolling in, with reduced motion, `?still` and JavaScript off, and checked every fact against the data.)

- Works: one link per programme in a list, shortest first like the hero; the facts in the same columns at 1440 and 1280; nothing scrolls sideways; every fact matches the data, with "to confirm" kept; contrast passes everywhere.
- Major: the moment drew the perforation with a clip that also cut off the two bites for good, so most visitors never saw the ticket's shape; and the drawing itself was a faint 154px line nobody would notice.
- Major: no focal point and no orange: the length was a 12px tag, the audience a grey sentence, and four large sky-tint stubs made blue the section's main colour, though sky tint belongs to Shariah artefacts.
- Major: at 1024px the stub's columns were about 105px wide (the masterclass "Inside" ran to seven lines) and "Micro-Credential" broke at its hyphen.
- Minor: no link cue on phones; each link's name was the whole ticket (about 300 characters); 12px labels (a size kept for tags), 24px body lines; the assessment sat under "You leave with"; some facts less precise than the deck ("or as agreed", "in Malaysia", "Islamic Finance 101"); the audience worded two ways between the hero and the tickets.
- Strongest suggestion: carry the hero's choice down the page without JavaScript, so the tickets that fit are marked and the others dim.

**What changed after it**

- The hero's choice carries down: each ticket names who it fits in the hero's three words, the chosen one marked with a sunrise line, and the tickets that do not fit fall back to mist; a status line says how many fit, with a way back to change it.
- The length is the stub's title; the stub is sand; the facts' labels are 14px in sky ink, the values 16px on 26px lines.
- The perforation no longer moves; the moment is the marks drawing under the chosen word.
- Below 1200px the stub sits under the name, with "See the programme" at its foot; "Micro‑Credential" no longer breaks.
- The name is the link, stretched over the ticket, so a screen reader hears the name; focus is an ink ring round the ticket.
- One "for" line from the deck, used by the hero too; the assessment sits under Inside; "or as agreed", "in Malaysia", "a sample week" and "Islamic Finance 101" are in.

---

## 3 · Taught from practice

**The visitor asks:** Why learn it from Masryef? What's in it?

**Job:** Show that the Academy teaches from live work: what is on the syllabus, and where it comes from, the products Masryef advises on, several of them the first of their kind.

**Focal point:** The syllabus meeting the record of firsts: what is taught is what Masryef has done.

**Before this round:** "How we teach" as three grey cards: Practitioner-led, Lectures and discussion, Here or there.

**What must be true: information**

- The deck's syllabus, grouped as the deck groups it: the three certificates of the Micro-Credential (seven modules each), the four masterclasses and their topics, and the elective's subject areas.
- Where a module is a product Masryef was the first to advise on, it says so and links to that first: earned wage access, BNPL, revenue-based financing, P2P, IEO, the Islamic digital bank. Only exact matches; nothing stretched.
- How it is taught, from the deck: practitioner-led, with lectures, discussion and real cases; face to face, hybrid or online.
- Which real cases are used in class is for Masryef to confirm; the page shows the overlap between the syllabus and the record of firsts, which is a fact, and does not claim more.

**What must be true: delivery**

- The overlap between the syllabus and the firsts is seen at a glance, before the module names are read.
- The modules read as a real syllabus (grouped and in order), not a cloud of tags.
- Not Expertise's record of firsts (rows that start with a rust "First") and not Who we serve's panel of chips.
- Each marked first links to its story.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Intercom Academy | A sand panel, "Curriculum": the lessons grouped under small bold headings, each with a small mark for its kind, beside "About this course". | A real syllabus, grouped the way the course runs, read in seconds. | The fourteen modules as the deck groups them, under their certificates' names. | [Open on Mobbin](https://mobbin.com/sites/sections/604c631e-60b1-4561-83d5-65fc16918ce4) |
| 2 | Discord Moderator Academy | "The Curriculum": articles grouped by level, each a plain link with its course number ("100: An Intro to the DMA", "103: Basic Channel Setup"). | A plain list of real topic names reads as a course, not as a claim. | The modules' own names, in the deck's words, as a plain list on hairlines. | [Open on Mobbin](https://mobbin.com/sites/sections/37b9a536-cc5b-48cf-af9c-88fdc4734ac7) |
| 3 | Sketch | Course lessons: chapters of numbered lessons on hairlines, each with its length and an orange play mark at its end. | A mark at the end of a row says which items carry something more, without a legend. | A sunrise dot at the end of each module that leads to a first. | [Open on Mobbin](https://mobbin.com/sites/sections/c6fdb3c9-c8dc-4758-a1ac-fbbfae854618) |
| 4 | Braintrust Academy | The course's lessons on the left; on the right "Created with experts from" and the logos of Google, Airbnb and Audible. | The proof that it comes from practice sits next to the syllabus, not on another page. | The firsts beside the syllabus, as its proof. | [Open on Mobbin](https://mobbin.com/sites/sections/3f96c79a-7be7-4558-9a25-05e214c850aa) |
| 5 | Fibery | A workspace map: boxes of tags (Idea, Feature, Release, Story, Bug) joined across boxes by thin lines. | The lines show which item belongs to which before anything is read. | A line from each module to the first it names. | [Open on Mobbin](https://mobbin.com/sites/sections/a8126226-fe5d-45fd-8309-b3bd9687d4dc) |
| 6 | Clay | Linked lists: the item picked in one list leads by a drawn line to the next list. | The connection is drawn, so cause and effect are seen. | The lines run from the syllabus to the record, one way. | [Open on Mobbin](https://mobbin.com/sites/sections/9091205d-4de7-47ed-b246-23bd792f416b) |

**What makes them good**

- **A real syllabus.** Intercom and Discord list the actual topics, grouped as the course runs, in plain words.
- **A mark where there is more.** Sketch's play mark sits only on the rows that carry something.
- **The proof beside the syllabus, joined by a line.** Braintrust puts the experts next to the course; Fibery and Clay draw the link.

**The design: The syllabus, joined to the record.** "Taught from the work we do." over one line: practitioners lead the classes, in lectures, discussion and real cases, and in the Micro‑Credential's two fintech certificates six modules are products we advised on when they were first in their market. Then a board in three columns. On the left, "On the syllabus": the two certificates, Islamic Finance Innovation, Investments & Fintech and Digital Solutions & Fintech, each with its seven modules on hairlines; the six that name a product Masryef advised on are in ink and end in a tangerine dot, the others rest in slate. On the right, "Firsts we advised on": the seven firsts those modules lead to, each starting with the rust "First" the firsts carry on the Expertise page, with where it was a first in the record's sky tag (World first, First in Malaysia) and the client where the brief names one; each opens its case study. Between them, a 2px tangerine line from each module to its first (P2P leads to two). Pointing at a first, or at its module, turns its line rust and fades the others. Under the board, one line, built from the data, names the rest of the syllabus: Applied Islamic Finance, the four masterclasses and the elective's eight subject areas. Below 1024px, and without the script, the board turns on its side: each certificate leads with its linked modules, a short tangerine line running down from each to the firsts under it, and names its other modules in one line. The moment: the lines draw themselves from the syllabus to the record, a certificate at a time as each arrives.

| Part of the design | From |
|---|---|
| The modules in the deck's groups and words, on hairlines | Intercom Academy, Discord |
| A dot at the end of the modules that lead somewhere | Sketch |
| The firsts beside the syllabus as its proof | Braintrust Academy |
| A drawn line from each module to its first | Fibery, Clay |
| Where each was a first, in a sky tag | The Expertise page's record of firsts |

**How it fits the page:** The hero said who it is for and how long; the tickets what each holds; this section why it is worth learning here: the syllabus names the products Masryef has advised on when they were first. It is the page's one drawn picture of proof; the rust "First" and the sky tags tie it to the Expertise page's record without repeating its rows.

**To confirm with Masryef:**

- Which real cases are used in class: the board shows only that the module's subject is a product Masryef advised on when it was first, not that the case is taught.
- Where three of the firsts were first (Paywatch's earned wage access, Choco Up's revenue-based financing, Split's BNPL): the record says "market to confirm", so they carry no tag yet.

**Round 1 was:** the same board with 1.5px lines in the sunrise and dots in the logo's orange; the firsts without where they were first, under "Done first, with Masryef"; and below 1024px all fourteen modules in a list, each linked one with its first in small rust type under it.

**Design critique** (An independent reviewer (Opus, high effort) checked the section at 1440, 1280, 1024, 768, 390 and 360px, by pointer and keyboard, scrolling in, with reduced motion, `?still` and JavaScript off, checked every link against the data, and re-checked section 2 and the hero's bands.)

- Works: the links are exact (equity crowdfunding, crypto-assets and investment schemes are rightly left unlinked); the lines redraw cleanly on resize and end exactly on the dots; reduced motion, `?still` and no JavaScript show the final state; the tab order runs through the seven firsts; text contrast passes.
- Major: three firsts said too much. The Expertise record calls the Islamic digital bank, the IEO platform and the asset-based P2P platform firsts in Malaysia, but here they read as world firsts; "the first of its kind" and "Done first, with Masryef" also said more than the record.
- Major: a screen reader could not tell which module leads to which first.
- Major: the lines were too faint to be the focal point (1.5px, from gold at 1.6:1 to tangerine at 2.7:1), and pointing at a first did not light its line.
- Major: below 1024px the section was a 1,600px list with no focal point.
- Minor: no light blue in the section; seven lines drawn one after another (the rules allow six steps); the lower lines drew off screen; a 2px gap and 24px lines off the type rules; "revenue-based" broke at its hyphen; the line under the board was hand-written and left out the elective's "risk, governance and fintech"; the lede left out "practitioner-led"; small tap targets and no clients on phones; the sunrise on thin strokes.
- Section 2 and the hero: every fix from their reviews works, with and without JavaScript, and the bands now read honestly. The reviewer suggested starting with no learner chosen, since Universities fits all four and the marks then underline the same word on every ticket.
- Strongest suggestion: give every first its limit (the sky tag), make the lines strong enough to read, and light each one when its first or module is pointed at.

**What changed after it**

- Each first carries where it was a first, in the Expertise record's sky tag (World first, First in Malaysia), which also brings the page's light blue into the section; the lede says "when they were first in their market", and the right column is "Firsts Masryef advised on".
- A screen reader hears each linked module with its firsts: "P2P, where Masryef advised on the first regulated Shariah‑compliant P2P crowdfunding platform in the world and the first asset‑based P2P financing platform in Malaysia".
- The lines are 2px flat tangerine, with no gold end and no sunrise on a thin stroke; the dots are tangerine; pointing at a first, or at its module, turns its line rust, underlines both ends and fades the other lines.
- Below 1024px each certificate leads with its linked modules, each joined by a short tangerine line to its firsts, with their tags and clients, and names the rest in one line; links are at least 24px tall.
- The lines draw a certificate at a time as each arrives, in at most four steps (P2P's two lines together).
- 26px lines and a 4px gap; hyphenated words stay together; the line under the board is built from the data and runs the elective from Islamic economics to risk, governance and fintech; "Practitioners lead the classes" opens the lede.
- Kept on purpose: Universities stays chosen on load (see section 1). Section 2's status line says "For universities, all four fit", so the marks confirm it rather than say nothing, and choosing Institutions or Individuals shows the difference at once.

---

## 4 · Trainers

**The visitor asks:** Who will teach us?

**Job:** Introduce the four trainers by the field each teaches from, and the director who runs the Academy, so a buyer sees practitioners rather than presenters.

**Focal point:** Practitioners, each named with the field they teach from.

**Before this round:** "Trainers": four grey monogram circles with a name and a field; then, nine sections later, "Led by": the director, alone.

**What must be true: information**

- The four trainers and their fields (`site.ts`): Khairil Anuar (banking; also one of Masryef's two principals), Izzam Khazar (Shariah, formerly Bank Negara Malaysia), Suhaidin Md Shaukat (Islamic treasury) and Mohamad Khairul Daim (Shariah, legal and governance).
- The Academy's director, Noor Maliana Mansor, who runs it.
- No bios or photos are on file, and consent to show the trainers is still open: no invented bios, one note that photos and bios are being added.

**What must be true: delivery**

- The names are what you see first, and each one's field reads at a glance.
- Not About's split cards with the monogram frame (the orange arc over initials) and not a grid of grey avatars.
- Photos and bios can arrive without a redesign.
- The director stands apart from the trainers, as the one who runs the Academy.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | MasterClass | "Encourage your team to grow with lessons from the best in the business": four portraits, each with the teacher's name set huge over the photo, a short dash, and "Teaches Business Strategy and Leadership". | The name is the headline and what they teach is one line by a short rule, so you know who and what in a second. | The name set as large as the section's heading, the field over it, a short rule under it. | [Open on Mobbin](https://mobbin.com/sites/sections/797fcbf2-a089-4078-9e7c-c0339b4bf482) |
| 2 | Function | "Built with the world's top doctors": eight portraits, each with the name and where they work or worked ("Former CEO of Cleveland Clinic", "Professor at Harvard"). | The authority comes from named places, not adjectives. | Where they come from, only where the data says so: formerly Bank Negara Malaysia; one of Masryef's two principals. | [Open on Mobbin](https://mobbin.com/sites/sections/5ec773ad-b8b9-406d-a649-315bdc05911a) |
| 3 | Skillshare | "Learn from Creative Experts": "classes are taught by industry leaders"; each name over its photo with the field in two or three words ("Illustrator, eCommerce Expert"). | A few words are enough to place someone; no bio is needed to start. | The field each one teaches from, in the data's words. | [Open on Mobbin](https://mobbin.com/sites/sections/935733d7-1755-4eae-b4d7-010320758748) |
| 4 | Headspace | "Our Teachers", on the About page: the teachers as a set of their own, each with a first name and a short line. | The people who teach are shown apart from the people who run the company. | The four trainers as one set; the director apart, in the section's head. | [Open on Mobbin](https://mobbin.com/sites/sections/7ea4c850-b0ba-4c96-bb54-6ebe134014a3) |
| 5 | Fiverr Learn | "Our Instructors": a round photo beside each name, one bold line of credentials, then the bio and "Learn more". | The photo sits beside the name, so the name and the line carry each row. | When photos arrive they take a slot beside the name; nothing waits for them now. | [Open on Mobbin](https://mobbin.com/sites/sections/fbbf009d-4ddb-4dab-933a-3c61e5fac91d) |
| 6 | HoneyBook | "Meet your instructors": a round photo beside each name, and a short paragraph about each one. | The bio is short and comes after the name. | The bios, when Masryef has them, go under the name. | [Open on Mobbin](https://mobbin.com/sites/sections/a816967d-32d7-4749-a0d4-cf82f1d10a37) |

**What makes them good**

- **The name leads.** MasterClass sets it as the headline; Skillshare sets it over the photo.
- **A few words place each person:** the field (Skillshare) and the place they come from (Function).
- **Teachers apart from leaders** (Headspace).
- **Photos beside the words** (Fiverr, HoneyBook), so the words never wait for a photo.

**The design: A bill of names.** "The people at the front of the room." over one line: four of our practitioners teach the programmes, each from the field they work in. At the head's right, apart from the four but set like them: Led by, Noor Maliana Mansor at heading size and light, Director, Masryef Academy at title size in sky ink. Then the four as a bill, two by two on hairlines: each name as large as the section's heading but lighter; under it the field they teach from, at title size in sky ink (Banking; Shariah; Islamic treasury; Shariah, legal and governance); then, where the data says so, where they come from (one of our two principals; formerly Bank Negara Malaysia). "Photos and bios to follow." closes the section, quietly. No empty frames stand in for photos that are not on file; when a photo arrives it takes a slot beside the name. Below 1200px the director sits under the section's line. The moment: as the bill arrives, the four fields light in the Academy's blue, one after another, from a readable grey.

| Part of the design | From |
|---|---|
| The name as the headline, what they teach under it | MasterClass |
| Where they come from, only where the data says so | Function |
| The field in a few words, not a bio | Skillshare |
| The director apart from the four | Headspace |
| A photo beside the name when it arrives | Fiverr Learn, HoneyBook |

**How it fits the page:** After the board of proof, dense and drawn, the page breathes: four names in large type on white, then the orange field. It answers "who will teach us" with people's names rather than with cards. Blue appears only in words and one rule (the fields, the director's byline).

**To confirm with Masryef:**

- Consent to show the four trainers by name, and their photos and bios when ready.
- The fields as `site.ts` has them, and the director's title.

**Before the review:** the first build set each trainer in a tall, portrait-shaped sand frame, the field in a white tag at its top and the name at its foot, ready for a photo. With no photos on file, the four empty frames read as images that had not loaded, so the bill of names replaced them before the review.


**Design critique** (An independent reviewer (Opus, high effort) checked sections 4 and 5 at 1440, 1280, 1024, 768, 390 and 360px, by keyboard, scrolling in, with reduced motion, `?still` and JavaScript off, against the home, About, Expertise and Who we serve pages.)

- Works: the names lead at every width, and long names wrap cleanly; nothing is invented (both notes come from the data); the director stands apart; no grey avatars or empty frames; not About's monogram cards.
- Major: the moment was borrowed and nearly invisible: the same short sunrise line drawing under words as the hero's choice and section 2's marks, with a gold end at 1.6:1 on white.
- Major: the field did not read at a glance: 14px light blue text above a 48px name, a small label above a heading, and screen-reader users jumping from heading to heading skipped it.
- Minor: at 1280px and up the director sat far to the right at 24px and read as a pull-quote; "One of Masryef's two principals" broke the page's "we"; the label over a large name and "Photos and full bios are being added" echoed About's leaders; five 48px lines in one section need to be written down as an exception.
- Strongest suggestion: name first, then the field at 24px in the Academy's blue, and let the moment light the fields instead of drawing a line.

**What changed after it**

- Each trainer is now name, then field: the field at title size in sky ink, next in reading order, then the note.
- The moment lights the fields: they turn from a readable grey to the Academy's blue, one after another; no sunrise line.
- The director sits under the section's line at every width, the name at title size L, on the logo's blue rule.
- "Four of our practitioners", "One of our two principals", and "Photos and bios to follow." at the foot.
- The names at heading size are written into docs/09 as a named exception, not to be copied.

**Re-check** (The reviewer of sections 6 and 7 (Opus, high effort) re-checked sections 4 and 5 at the same widths.)

- Fixed: name first, then the field at title size in sky ink, on screen and for screen readers; the fields' moment is the section's own, readable throughout, and shows its final state with reduced motion and `?still`.
- Remaining: the moment is quiet (grey to blue, two mid tones); the director, at 32px under a blue bar, read as the lesser person and the bar as a pull quote, while about 600px of the head stayed empty at 1440.

**What changed after the re-check**

- The director stands at the head's right, set like the four: the name at heading size and light, the role at title size in sky ink; no blue bar. Below 1200px it sits under the section's line.
- Kept on purpose: the quiet moment. The fields lighting up is meant to be noticed by someone reading, not to perform; nothing on the page waits for it.


---

## 5 · Study week

**The visitor asks:** Can our people come to Malaysia, or can you come to us?

**Job:** Make University & industry engagement concrete: what a study week in Malaysia holds, how long it is and what the group leaves with, and that Masryef's experts can travel to the group instead.

**Focal point:** The week itself, from the first session to the certificates.

**Before this round:** "A sample week in Malaysia." as a list of four lines and a link, beside a grey box for a photo.

**What must be true: information**

- About six days in Malaysia, with knowledge-sharing sessions, visits to Islamic banks, visits to universities, a strategy workshop, and certificates at the end (the deck).
- Or Masryef's experts travel to the group's country (the deck).
- For universities and institutions outside Malaysia.
- No partner names (not confirmed), and the week is a sample: its order is set with each group, so no exact day plan is presented as fixed.

**What must be true: delivery**

- The week reads as time passing, from arrival to certificates, at a glance.
- The page's bold moment: an orange field, not next to another one.
- Not the home page's sun's path, About's timeline or Expertise's path and three hops.
- Both directions are clear: come to Malaysia, or we come to you.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | KOBU (retreat) | "Aegean Awakening": a wide photo, the retreat's name, "Hosted by Scorpios Bodrum", the dates (September 9–14, 2025) at the right, and "Join our next retreat". | The span of days is given once, beside the name, so the stay reads as one thing. | "About six days", named once over the whole week. | [Open on Mobbin](https://mobbin.com/sites/sections/ff0c8150-7f37-4df0-8fc8-9dde48c5bb3d) |
| 2 | KOBU (experience) | "The Experience, Rituals of Renewal": the days told in the order they are lived, from "Each morning…" to "As twilight softens…", beside a photo. | Time passing is told in order, without a clock. | The week told as what a group does there and takes from it, ending in the certificates. | [Open on Mobbin](https://mobbin.com/sites/sections/4becddd2-8939-4127-b2b0-0758b02786a9) |
| 3 | Grail | "It starts as one quest. It rarely stays that way.": three numbered moments, each "A chance / To end up at someone's table" with a small photo and a line, under "No promises. Just what tends to happen when you show up." | Moments framed honestly as a sample of what tends to happen, not a promise. | The honest frame, without numbers: "in an order we set with your group". | [Open on Mobbin](https://mobbin.com/sites/sections/17a1fab5-defb-422a-ab75-d4e8adc00025) |
| 4 | Eventbrite | "Event schedule": the sessions in order, each with its times, its title and who leads it. | A schedule is scanned in order at a glance. | Each moment's name as a title, with one line on what it is. | [Open on Mobbin](https://mobbin.com/sites/sections/940fe929-6490-41f6-9f8b-4e3573b86fbf) |
| 5 | Figma | An event on a bold blue field: When, Where and the Agenda in order (check-in, partner welcome, networking, goodbye), in white type. | A whole programme sits on one field of colour and reads as one block. | The week on the page's one orange field, with ink type. | [Open on Mobbin](https://mobbin.com/sites/sections/880f8522-85a2-4c7d-bf0f-f3b03bcf5594) |
| 6 | Joby Aviation | "Be there in minutes.": a full blue field, a list of routes (JFK to Manhattan, DXB to Palm Jumeirah) and one thin route line drawn across a map. | A bold field carries the offer, with type and a thin line drawn on it. | The bracket over the week as one thin ink line on the field. | [Open on Mobbin](https://mobbin.com/sites/sections/c0ccdeed-d21d-46be-adf1-1a5cf4561265) |

**What makes them good**

- **The span named once** (KOBU's dates beside the retreat's name).
- **Time told in order** (KOBU's day, Eventbrite's schedule, Figma's agenda).
- **Honest about being a sample** (Grail: "No promises").
- **One bold field carries the whole offer** (Figma, Joby).

**The design: One span, its end fixed.** The page's one orange field: a rounded panel in the sunrise from top to bottom (as on About's close), with ink type and an ink focus ring, split in two. On the left, the two directions: "A week in Malaysia." over one line (for universities and institutions outside Malaysia, about six days inside Malaysia's Islamic finance industry, with certificates at the end) and "Plan a study visit", which takes the visitor to the brief with a study visit ticked; then, under a hairline, "Or we come to you." at title size L: our experts travel to your country and teach your group there, with a link to University & industry engagement. On the right, the week read down as one span of time: "About six days in Malaysia, in an order we set with your group"; a thin ink bracket down its left side; the three parts of the deck's sample week, unnumbered on ink hairlines, each with the outcome it serves (knowledge-sharing sessions, meet practitioners and regulators; bank and university visits, see Islamic banks and universities at work; a strategy workshop, leave with a strategy for your institution); and at the bracket's foot, on the one white card, the fixed point: certificates, at the end of the visit (white on the field is what you take home). Below 1024px it reads in one column: come to Malaysia, the week, then or we come to you. The moment: the bracket draws itself down the week to the certificates; nothing waits to be seen.

| Part of the design | From |
|---|---|
| The week's length named once, over all of it | KOBU (retreat) |
| The parts of the week, each a title and what it gives | KOBU (experience), Eventbrite |
| Framed as a sample, without numbers | Grail |
| One bold field for the whole week, a thin line drawn on it | Figma, Joby Aviation |

**How it fits the page:** The page's bold moment and its one orange field; the sections either side are white and quiet. Not the home page's sun's path, About's timeline or Expertise's Fast-Track (days in a row on a field, ending in a white panel): the week reads down beside the two directions, the bracket spans it, and no line runs through the days.

**To confirm with Masryef:**

- Bank and university visits are shown as one part of the week, as the plan words them (docs/10, 4.5); the deck lists them apart.
- Partner banks and universities are named only when confirmed.

**Before the review:** in the first build the line drawings floated at different heights, the numbers were hidden on phones (so the order was lost there), and at 1024px the five broke into three and two. The drawings now sit at the top of each card, the numbers show at every width, the five stay in a row from 1024px, and the bracket was added to name the week's length.


**Design critique** (the same review as section 4)

- Works: one orange field, not next to another; ink type passes on it everywhere (11.1:1 at the gold top, 6.4:1 at the tangerine foot); the lede is honest that the week is a sample and names no partners; the "About six days" bracket; not the home page's sun's path, About's timeline or Expertise's arcs.
- Major: text was hidden while on screen: the cards started at no opacity and waited for the scroll, against "text is never hidden waiting for a scroll".
- Major: the keyboard focus ring, tangerine, disappeared on the field (1.0 to 1.7:1).
- Major: numbering the cards 01 to 05 under "About six days" presented a fixed day plan the lede denies, and read as days one to five.
- Major: "Or we come to you", one of the section's two directions, was a 16px line at the foot.
- Major: five white cards with shadows and stock line drawings looked like a software feature row, looked clickable, and their titles stepped down the cards.
- Minor: two lines invented detail ("How Malaysia teaches it", "Islamic finance as it runs, day to day") while the programme's own outcomes went unused; "run the programme in your own country" stretched the data (bank visits cannot travel); below 1024px the bracket ran across a list that runs down; the bracket's lines were faint (50% ink); "Plan a study visit" did not tell the form what it was for; a span of days on an orange panel with a white card can recall Expertise's Fast-Track field.
- Strongest suggestion: rebuild the inside of the field as one span of time with only its end fixed, the bracket drawing between, the middle unnumbered, and "or we come to you" in the heading.

**What changed after it**

- The heading carries both directions, "A week in Malaysia, or we come to you.", and the second direction has its own row at title size L: "Our experts travel to your country and teach your group there."
- The week is one span: the bracket names its length and says the order is set with each group; the three parts are unnumbered type on the field, each with an outcome from the programme's data; the certificates, the one fixed point, end it on the one white card. No shadows, no line drawings, and the titles line up.
- The moment is the bracket drawing itself across the week; all text shows from the start.
- The focus ring is ink on the field; the bracket's lines are 70% ink and run down the left side below 1024px.
- "Plan a study visit" takes the visitor to the brief with a study visit ticked.

**Re-check** (the same re-check as section 4)

- Fixed: no numbered day plan; no text waits for the scroll; no shadowed icon cards; "Or we come to you" has its own row; the focus ring is ink on the field; every fact traces to the programme's data.
- Remaining: "or we come to you" now appeared three times (the heading, the lede and the row); the field's gradient runs top to bottom with its own stops rather than the sunrise token's angle.

**What changed after the re-check**

- The heading is "A week in Malaysia." again and the lede speaks of the week only; the row carries the other direction.
- Kept on purpose: the field's sunrise runs top to bottom with the sunrise's own colours, as About's orange close does, so the field reads as one block from gold to tangerine.

---

## 6 · In their words

**The visitor asks:** What is it like to learn at Masryef?

**Job:** Let a real learner speak, and show an individual a way in.

**Focal point:** One learner's own words.

**Before this round:** Two grey cards with placeholder quotes ("Intern story from today's About page", "Past participant quote").

**What must be true: information**

- Today's intern story from the About page of masryef.com, word for word, with the intern's name and role, as the plan asks (docs/10, 6.5). Masryef confirms it can move here.
- No invented quotes. Participants' stories are added when Masryef has them.
- Internships appear only as the plan has them: an option on the Academy path of the form, to confirm with Masryef.

**What must be true: delivery**

- The words are the section; nothing competes with them.
- Not a carousel of testimonial cards, and nothing that looks like a review site.
- Honest about being one voice.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Wise | "Internship programs": an intern's quote in a navy block over the intern's photo ("Being an intern at Wise has been an unforgettable experience…", Jasleen, Wise Intern 2021), beside what the internships are and "Read Jasleen's full story". | The intern's own words are the proof for the programme, set right beside it. | The intern's words, with an individual's way in beside them. | [Open on Mobbin](https://mobbin.com/sites/sections/4c293de0-117f-4ff5-b7bf-61e2e5dfd450) |
| 2 | Metalab | One framed portrait with the quote in a black caption block under it ("I learned a huge amount about world-class product process…") and the name small. | One person, one quote, nothing else. | One voice, and nothing that competes with it. | [Open on Mobbin](https://mobbin.com/sites/sections/91130669-7c3f-4682-a522-c2c757bffa11) |
| 3 | Glide | A dark rounded panel: a small round photo, the quote in large type, the name and role small under it. | The quote is large and the name small: the words lead. | The first sentence set large, the name small under the words. | [Open on Mobbin](https://mobbin.com/sites/sections/46bdb417-862a-4d11-a520-cf3b62457326) |
| 4 | Steep | A customer's logo, then the quote in a large serif italic and the name and role in small grey type, on white. | The quote alone on white, at a size meant to be read. | The words on white, with room round them. | [Open on Mobbin](https://mobbin.com/sites/sections/0c2b53c7-4f79-43e1-bea1-7704507fecc6) |
| 5 | Circle | A quote on a bold blue rounded field, a pink quotation mark above it and the customer's name below. | A whole section is given to one quote, marked by one large quotation mark. | One large quotation mark as the section's own mark, without the field (the orange field is the section before). | [Open on Mobbin](https://mobbin.com/sites/sections/8cf23b3d-17b3-43b9-a9b0-0f05d04804f5) |
| 6 | Ramp | A customer's words on a grey panel beside a photo with the customer's logo; the name and role in small type. | The customer's own words carry the point, with nothing added. | Nothing added to the words; the phrase that says what learning here is like is marked. | [Open on Mobbin](https://mobbin.com/sites/sections/69618a14-bae5-43a7-8997-884965f58cc5) |

**What makes them good**

- **One voice, set to be read** (Metalab, Glide, Steep, Circle).
- **The words beside the offer they prove** (Wise).
- **The person named small, under the words** (Glide, Steep, Ramp).

**The design: One voice, its own mark.** Today's intern story from masryef.com, word for word: its first sentence large, "Being an intern at Masryef felt less like work and more like a hands-on crash course in Islamic Finance (with an all-star support system).", the rest at lede size in slate; then the name, Hanaa' Daud, and the role, intern at Masryef. The section's one mark is its own: a large opening quotation mark in tangerine at figure size, hung in the margin from 1200px (above the words below that), used nowhere else on the page, so the sunrise underline keeps its one meaning, the learner you chose. The heading, "In an intern's words", is for screen readers; on screen the mark and the name say whose words these are. Beside the words, quiet, on a hairline: "Starting out yourself?" The Micro‑Credential is made for students and people new to Islamic finance, about three days, with a Masryef Academy certificate of completion; a link opens it. Under both: "One voice so far. Stories from programme participants will be added as they come in." Below 1024px the way in sits under the words. The moment: the mark settles into place once as the words arrive; the words never move.

| Part of the design | From |
|---|---|
| One voice as the whole section, on white | Metalab, Steep |
| One mark for the whole quote, its opening quotation mark | Circle |
| The words large, the name small | Glide |
| An individual's way in beside the intern's words | Wise |
| Nothing added to the words | Ramp (the words carry the point) |

**How it fits the page:** After the orange field, the quietest section: white, one voice, one tangerine mark. It answers what learning here is like in a learner's words, and gives individuals, the one learner the tickets serve with a single programme, their way in.

**To confirm with Masryef:**

- That the intern's story can move here from the About page, as the plan proposes (docs/10, 6.5), and that Hanaa' Daud agrees.
- Participants' stories, when Masryef has them.

**Round 1 was:** a small "In an intern's words" heading over the quote, and "hands-on crash course in Islamic Finance" on a sunrise mark that drew in as the words arrived.

**Design critique** (An independent reviewer (Opus, high effort) checked sections 6 and 7 at 1440, 1280, 1024, 768, 390 and 360px, by keyboard, scrolling in, with reduced motion, `?still` and JavaScript off, sent the brief through end to end, re-checked sections 4 and 5, and read the whole page from top to bottom.)

- Works: the quote matches today's About page word for word, with the name and role as they are there; the "one voice so far" note is true; the first sentence large, the rest at lede size and the name small let the words lead; the quiet way in for individuals; the hung opening mark.
- Major: the mark and its moment were borrowed: the same sunrise underline, drawn in the same way, that the hero and the programmes use to mean "the learner you chose", so here it was decoration, and it weakened that meaning everywhere.
- Minor: the small heading worked like a label over the quote; the hung mark came within 9px of the screen's edge on phones; the marked phrase broke over three lines at 360px; the Micro‑Credential sentence read awkwardly; at 1440 the way in sat low, leaving the top right empty. (The reviewer also suggested an internship link here; the brief keeps internships to the form, so it is not added.)
- Strongest suggestion: replace the borrowed underline with a mark that belongs only to this section.

**What changed after it**

- The section's own mark: a large opening quotation mark in tangerine, hung in the margin from 1200px and set above the words below that; its moment is to settle into place once. The sunrise underline is gone from this section, so it keeps one meaning on the page: the learner you chose.
- The heading is for screen readers only; the mark and the name carry the section on screen.
- "The Micro‑Credential is made for students and people new to Islamic finance: about three days, with a Masryef Academy certificate of completion."; the way in sits level with the words' middle.


---

## 7 · Close

**The visitor asks:** How do we start?

**Job:** Make the first step specific: who it is for and what interests you, then the Academy team plans it with you.

**Focal point:** One next step that already knows who it's for and what they want.

**Before this round:** A grey band, "Plan a programme with us. Tell us who it's for and what you need." and an Enquire button.

**What must be true: information**

- The Academy path of the form (docs/10, section 7): I am a university, an institution or company, or an individual; interested in the Micro-Credential, a masterclass, the elective course, a study visit or expert visit, or an internship.
- Who replies: the Academy team, which its director leads. No reply time is promised yet (open in docs/10, section 9).
- Email as the quieter way: info@masryef.com.
- Fees on request.

**What must be true: delivery**

- The last thing before the footer, and a bookend to the hero.
- Not About's orange tile with three routes, Expertise's centred sentence with product chips, or Who we serve's dome.
- It works without JavaScript.
- One primary action: Let's talk.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Büro | "Brief Adriano on what you need": a numbered brief on hairlines, 01 to 08 (what you need, from Website to Front-End Development; budget; company; name; email; details; delivery date; where you heard of them), then "Send Request". | The enquiry is a brief whose options are the studio's own offer, so filling it in starts the conversation. | The close as a numbered brief on hairlines, its options the Academy's own. | [Open on Mobbin](https://mobbin.com/sites/sections/02b4f59f-4535-4b13-8139-43a63c310be5) |
| 2 | Ploy | "See Ploy in action": the first step of a form in a card, "Which best describes you?" (1 of 4), with five options from Marketing / Growth to Something else. | The form starts with who you are. | The brief starts with who it is for. | [Open on Mobbin](https://mobbin.com/sites/sections/a2d5e64d-e57e-4908-83aa-6eabf7b440a1) |
| 3 | Dovetail | A sales form: "What are you interested in?", "How many seats are you interested in?", "What would you like to discuss?", with help beside the questions. | Each question is one the team needs to plan. | "What interests you?" and, for a group, "How many people?". | [Open on Mobbin](https://mobbin.com/sites/sections/71da4d48-2730-4c29-bb28-a8a79672d74e) |
| 4 | Savor | "Send us a message if you'd like to join our newsletter, sample our delicious butter, partner with us or make an inquiry.", a short form with "I am a…", and the email and address at the side. | The email sits beside the form as the quieter way. | "Prefer to write? info@masryef.com" beside the brief. | [Open on Mobbin](https://mobbin.com/sites/sections/ae1f5fe6-9420-45e4-b097-64ae2aa8c06e) |
| 5 | Serus | "We're here to advise": the team's faces over the title, and "Tell us a bit about your team and we'll get back to you as soon as possible." | You know who will reply before you write. | Who replies: the Academy team, led by its director. | [Open on Mobbin](https://mobbin.com/sites/sections/137fcd2e-439f-4b16-8991-b6a3ce71e4e3) |
| 6 | Calendly | "Let's chat": a form card beside "Tell us about your business and what you need. We'll connect you with a Calendly expert…". | It says what happens after you send. | "Opens our contact form with your answers in it", by Let's talk. | [Open on Mobbin](https://mobbin.com/sites/sections/2d49c710-42b8-43bf-b8e7-ac634913b5c8) |

**What makes them good**

- **The enquiry as a brief** (Büro), **starting with who you are** (Ploy), asking only what the team needs to plan (Dovetail).
- **Who replies, and what happens next** (Serus, Calendly).
- **The quieter way beside it** (Savor's email).

**The design: A brief, already started.** "Start with who's learning." over one line: tell us who it's for and what interests you; the Academy team, led by Noor Maliana Mansor, plans the programme with you and replies by email; fees are on request. Under it, the quieter way: "Prefer to write? info@masryef.com". The intro stays in view while the brief is filled in. On the right, on sand, the form box's tint, the whole form as a brief in numbered questions on hairlines: 01 Who is it for? (A university, An institution or company, An individual); 02 What interests you? (one or more of Micro‑Credential, Masterclass Series, Elective course, Study visit or expert visit, Internship); 03 How many people? (gone when it is for an individual); 04 How do we reach you? (name, email, university or organisation, anything else). When the visitor has chosen in the hero, the first answer is already ticked, and its sunrise line, the hero's own mark, draws as the brief comes into view; nothing is ticked for them otherwise. Let's talk, the page's one action (the hero's Let's talk and "Plan a study visit" lead here), opens the visitor's email app with the brief written out to info@masryef.com, as the home page's form does until a form service is connected; it is a real mailto form, so without JavaScript it still sends every answer. The moment: the carried learner's line draws as the brief arrives.

| Part of the design | From |
|---|---|
| A numbered brief on hairlines, its options the Academy's own | Büro |
| The first question is who it is for | Ploy |
| What interests you, and how many | Dovetail |
| Who replies, and what happens next | Serus, Calendly |
| The email beside the form, the form on the page | Savor |

**How it fits the page:** The hero asked "Who's learning?"; the close starts with the same question, answered already when the visitor chose there, so the page ends where it began. On sand, white around it, the page's one primary action at its foot, and the whole enquiry on the page it is about. Not About's orange tile, Expertise's centred sentence with chips or Who we serve's dome.

**To confirm with Masryef:**

- Internships on the Academy path of the form, as the plan lists them (docs/10, section 7).
- No reply time is promised until Masryef sets one (docs/10, section 9).

**Round 1 was:** the two questions and the group size on sand, with Let's talk sending the answers to the home page's form (its script wrote them into the form's About line); "A university" ticked from the start; the moment, the sun rising once inside Let's talk.

**Design critique** (the same review as section 6)

- Works: the numbered brief on hairlines, Let's talk at its foot and email as the quieter way; the hero's choice carrying over; the About line, with JavaScript, read exactly as meant; a sensible keyboard order with visible focus; no sideways scrolling; text contrast passes.
- Major: one combination of answers made Let's talk do nothing: a group size under 2, then "An individual", left a hidden field invalid and the browser blocked the send without a word.
- Major: without JavaScript the answers were lost: the home page's form did not show them and its mailto form did not send them, while the close promised it would.
- Major: on a phone the answers landed out of sight, 941px down the home page.
- Major: the landing page spoke to advisory clients ("An advisor replies by email."), not to learners.
- Minor: the moment borrowed the button's hover and could read as "already pressed"; "A university" was ticked for visitors who never chose; "Optional" sat 340px from its question; ragged option rows at 1024; 12px corners on phones; an orphaned word; "Internship" looks settled though it is still to confirm.
- Strongest suggestion: make the brief the whole form: one page, one send, works without JavaScript, nothing lost between pages.

**What changed after it**

- The brief is the whole form, on the Academy page: who it is for, what interests you, how many, then name, email, university or organisation and anything else. Let's talk opens the email app with the brief written out to info@masryef.com, as the home page's form does; without JavaScript the mailto form sends every answer as plain text. The home page's script is back as it was.
- Nothing can block the send: the group size has no limits, and a missing answer or address gets a message and focus.
- Nothing is ticked for the visitor: the first answer comes only from a real choice in the hero, and its sunrise line draws as the brief comes into view (the moment); the button's sun is left to hover.
- "Optional" sits by its question; one answer per row; 24px corners at every width; the intro stays in view beside the brief from 1024px.
- The hero's Let's talk and "Plan a study visit" lead to the brief (the second ticks a study visit).
- Still to confirm: internships on the Academy path.

---

## The whole page, reviewed

*An independent reviewer (Opus, high effort) read the whole page at 1440, 1280, 1024, 768, 390 and 360px as a university buyer, an institution's training lead and an individual, against the brief, the house rules and the other menu pages, by keyboard, with reduced motion, `?still` and JavaScript off.*

**What the review found**

- Works: every fact traces to the data and the plan; nothing scrolls sideways; text contrast passes; the page works without JavaScript and by keyboard; the hero's choice carries through the page; the brief builds a correct email; the board of firsts is the clearest proof on the page; every programme and firsts link resolves.
- Major: the hero was not the page's most compelling moment: the quietest hero of the five menu pages, its heading the same size as every section's, its loudest element the 96px "18" of one programme, and at 1280×800 the matched programme below the first screen.
- Major: the study week's field repeated the Expertise page's Fast-Track field: the same panel, gradient and padding, and four columns spanning days that end in a white card.
- Major: the header's Let's talk sent Academy visitors to the home page's advisory form.
- Major: the hero's answer for institutions opened by naming lecturers.
- Major: four white sections in a row before the only bold one made the first half flat.
- Minor: the learner shown in the hero was not carried into the brief; one interest only, and it could not be cleared; the error asked for what was already given; programme names in three forms; the director read as a fifth trainer on phones; "Masryef advised" against the page's "we"; "First" lost its rust in the stacked list; fitting and resting pills were hard to tell apart in the first two bands; "knowledge-sharing" broke at its hyphen in a ticket; focus was lost after "Plan a study visit"; the language links lead to pages not built yet (site-wide).
- Strongest suggestion: make the hero's "Who's learning?" the page's first sunrise field, and take the study week off the Fast-Track template.

**What changed after it**

- The hero's "Who's learning?" is the page's first sunrise field, gold to tangerine as the bands run from short to long: the chosen learner a white tab, the programmes that fit white pills, the lead one ringed in ink, the rest ink outlines; the answer's length at heading size. At 1280×800 and 1440×900 the matched programme is in the first screen.
- The study week is split in two on its field: the two directions on the left, the week read down on the right, its bracket ending at the certificates on the one white card. The page now runs bold (hero), quiet, drawn, quiet, bold (study week), quiet, quiet.
- The header's Let's talk leads to the brief on this page (the site header takes a page's own target).
- Each learner's answer opens with them: for institutions, "For senior management, and for lecturers, PhD students and academic staff."; for individuals, "For people with no Islamic finance background, and for bachelor's and MBA students." (the deck's words, reordered).
- More than one interest can be ticked; the error names only what is missing and is tied to its fields; "Plan a study visit" hands focus to the ticked interest; "Masterclass Series" everywhere; the director is a step smaller on narrow screens; "we advised on"; the rust "First" in the stacked list too; hyphenated facts keep together.
- Kept on purpose: the brief asks rather than assumes, so only a real choice in the hero ticks its first answer; the hero shows Universities first as the deck's first audience, not as the visitor's answer.
- Site-wide, not changed here: the tangerine focus ring is under 3:1 on white and sand (this page uses an ink ring on its fields); the Arabic, Uzbek and Russian versions of the pages are still to be built.

---

## Round 2: the client's review

**What the client asked**

- The hero's "Who's learning?" container felt too heavy because of the blocky yellow: make it white, with a subtle orange at the right side, near the top.

**What changed**

- The panel is white on a hairline edge, the sunrise rising faintly in its top right corner as a straight fade (not a glow). The chosen learner is ink over the sunrise line; the programmes that fit are lit in their band's part of the sunrise, the lead one ringed in ink, the others white outlines.
- With the hero lighter, the study week is the page's one orange field again: quiet hero panel, tickets, drawn board, names, the orange week, one voice, the brief.
