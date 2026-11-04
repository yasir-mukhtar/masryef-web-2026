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
| 1 | Hero | What can you do for my product? | The span from concept to certificate, in one line. |
| 2 | Our firsts | Have you done something like mine before? | The firsts themselves: eleven products nobody had made Shariah-compliant before, read as one record. |
| 3 | Services | What exactly do you do, and what would I get? | Four services in the order a product needs them, each with what you get. |
| 4 | How we work | What would working with you look like, and where do I start? | One path from idea to endorsement and on past launch, with the three places you can join it. |
| 5 | Fast-Track | I need a certificate, fast. Can you? | '3 days', the promise, as the biggest thing in the section. |
| 6 | Close | How do I start? | The brief's own line, 'Let's talk about what you're building', with the blank filled in by the visitor. |

---

## 1 · Hero

**The visitor asks:** What can you do for my product?

**Job:** Say in one line what Masryef's expertise covers, and let the firsts start inside the first screen.

**Focal point:** The span from concept to certificate, in one line.

**Before this round:** A headline, a paragraph and two buttons on white. The words are right, but nothing shows the span from idea to certificate, and the page could belong to any adviser.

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

---

## 5 · Fast-Track

**The visitor asks:** I need a certificate, fast. Can you?

**Job:** Present Fast-Track as its own offer: a Shariah certificate in 3 days for standard Islamic financing and Ar-Rahnu products, who it is for and not for, and how to start.

**Focal point:** '3 days', the promise, as the biggest thing in the section.

**Before this round:** One card in the services grid with a '3 days' tag. The newest offer looks like the smallest.

**What must be true: information**

- From the brief: Fast-Track, for Islamic financing and Ar-Rahnu, from product to certificate in 3 days.
- Proposed, and marked so: it is fast because it starts from structures Masryef has already approved; on day 0 you send a complete pack, day 1 is review, day 2 questions and fixes, day 3 the certificate.
- Who it is for: Islamic financing providers (money lenders, credit companies, cooperatives) and Ar-Rahnu operators. Who it is not for: new or complex products, which go to a standard engagement.
- Two ways on: Let's talk on the Fast-Track path, and the Fast-Track page.

**What must be true: delivery**

- '3 days' is the first thing seen, larger than the heading.
- The days read as a short countdown, not as another process.
- Clearly a separate way in from the advisory services, with its own action.
- What is still proposed is marked once, plainly, without making the offer look unsure.
- One of the page's two strong colour moments.
- On a phone, the number and the action fit one screen.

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

---

## Rebuilding the boards

```bash
python3 -I tools/build_expertise_boards.py <work_dir> out/expertise-boards   # boards for Figma, and this document
```

`<work_dir>` holds the reference images, the before crops and the screenshots of the new sections (see the script's header).
