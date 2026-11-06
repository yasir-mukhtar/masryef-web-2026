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
- **Rhythm.** Quiet and bold sections take turns. At most two orange fields, never next to each other.
- One primary action on every screen: Let's talk, which opens the form on the Academy path. Every programme links to its own page.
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

**The design: Three learners, four bands of time.** The headline carries the Academy's name in the logo's blue over its line from the deck: "Masryef Academy / Developing future‑ready Islamic finance talent.", at the heading size the other menu pages use. Under it, one line says what the Academy is and the span of what it offers (four programmes, from a few hours to 18 weeks, taught by the practitioners who do our advisory work; face to face, hybrid or online, in Malaysia or in your own country), with Let's talk and See the programmes at the right. Then the hero's picture, across the full width under a hairline: "Who's learning?" and the three kinds of learner the deck names, set large (Universities, Institutions, Individuals), each with who that means under it. The chosen one is ink over a sunrise line. On the left, the answer: the programme that fits that learner best, its length as the page's one figure ("18 weeks"), its name, who it is for and a link to its page. On the right, all four programmes in four plain bands of time, named above them (a few hours, a few days, about a week, a semester): each programme is a pill in its band, so the four step down from the shortest to the longest without being drawn to any scale. The pills that fit the chosen learner are lit in their band's part of the sunrise (warmer the longer they run), the lead one ringed in ink; the others rest in peach. The choice carries down to the programmes section. It works without JavaScript (radio buttons and :has()). The moment: the pills step in down the bands once as the page opens; a new choice relights them.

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

**The design: The syllabus, joined to the record.** "Taught from the work we do." over one line: we teach in lectures, discussion and real cases, and in the Micro‑Credential's two fintech certificates six modules are products where Masryef advised on the first of its kind. Then a board in three columns. On the left, "On the syllabus": the two certificates, Islamic Finance Innovation, Investments & Fintech and Digital Solutions & Fintech, each with its seven modules on hairlines; the six that name a product Masryef advised on first are in ink and end in a dot in the logo's orange, the others rest in slate. On the right, "Done first, with Masryef": the seven firsts those modules lead to, each starting with the rust "First" the firsts carry on the Expertise page, the client under it where the brief names one, each a link to its case study. Between them, a fine line in the sunrise from each module to its first (P2P leads to two). Under the board, one line names the rest of the syllabus: Applied Islamic Finance, the four masterclasses and the elective's subjects. Below 1024px, and without the script, each linked module shows its first under it instead of a line. The moment: as the board arrives, the lines draw themselves from the syllabus to the record, one after another.

| Part of the design | From |
|---|---|
| The modules in the deck's groups and words, on hairlines | Intercom Academy, Discord |
| A dot at the end of the modules that lead somewhere | Sketch |
| The firsts beside the syllabus as its proof | Braintrust Academy |
| A drawn line from each module to its first | Fibery, Clay |

**How it fits the page:** The hero said who it is for and how long; the tickets what each holds; this section why it is worth learning here: the syllabus names the products Masryef has done first. It is the page's one drawn picture of proof; the rust "First" ties it to the Expertise page's record without repeating its rows.

**To confirm with Masryef:**

- Which real cases are used in class: the board shows only that the module's subject is a product Masryef advised on first, not that the case is taught.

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
- The director stands apart from the trainers: she runs the Academy.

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
