# 16 · Insights revamp: the brief, 5 to 6 references per section, and a new design

The Insights page at [b-masryef.luncur.in/insights/](https://b-masryef.luncur.in/insights/) is the hub of Masryef's articles, news and events (site plan, [10](10-site-ia-v2.md), section 6.6). Before this round it was a low-fidelity wireframe: a heading ("Insights from the people building Islamic finance."), a grey featured card, six grey sample cards with "Sample article title", an empty "Upcoming events" note and a grey newsletter band. This round keeps the plan's content and gives the page a job, a story and a design of its own, section by section, the same way the About page ([12](12-about-revamp.md)), the Expertise page ([13](13-expertise-revamp.md)) and the Who we serve page ([14](14-who-we-serve-revamp.md)) were done.

**In Figma** (the Masryef file): page **13.00** holds this brief; pages **13.01** to **13.04** hold one section each: the brief, the references, what makes them good, the design and the critique on the left, and the section from the code (desktop and phone) on the right.

The Mobbin images are third-party, so they are not committed; every reference keeps its Mobbin link.

## The page

**Its job.** The home page says what Masryef does, the About page proves who Masryef is, the Expertise page shows what Masryef can do for a product, and the Who we serve page answers "is Masryef for someone like me?". The Insights page answers the question a buyer asks before trusting an adviser with a product: **do they know what is changing in my world, right now?** It has to show in the first screen that the page is about the rules, structures and markets a buyer's product depends on, and that it is current; let every buyer find the pieces that touch their own business and market; show that Masryef is active and recognised; and turn a reader with a question into a conversation, or at least a subscriber.

**Who reads it.**

- Buyers with a question, arriving from a search or a shared link: founders and product leads ("when do I need a Shariah adviser?"), compliance and governance heads facing a new rule (Malaysia's Consumer Credit Commission), investors and fund managers reading the market (the 2026 guide). They came for an answer, not a pitch, and decide within seconds whether the page is worth their time.
- Buyers checking Masryef out, from the menu or from another page: they skim titles, dates and topics to judge whether Masryef is current and knows their sector and market.
- Clients and partners keeping up with changes that touch a live product.
- Journalists, event organisers and partners looking for news, or for a speaker.
- Students and professionals, the Academy's audience, learning the field.

**What they should remember.** Masryef sees the changes coming and explains them in plain words. They have done the work, so they are the ones to ask when a change reaches my product.

**Four messages, in the order a reader asks.**

1. **Relevance and currency.** What is changing in Islamic finance, and what it means for products like yours, written by the advisers behind 11 first-of-their-kind products.
2. **Find yours.** Every piece says who it is for, and every piece is filed by the reader's own business and market, using the same six kinds of client as the rest of the site.
3. **Active and recognised.** What is new at Masryef (the countries, the offers, the awards), filed with the articles, and where to hear the team in person.
4. **Keep up, or act.** One email when something changes, or a conversation with the team behind the piece.

**What must be true for the whole page: information.**

- Every fact comes from Masryef's brief, today's masryef.com (its four articles, read on 6 November 2026), the approved site plan (docs/10) or the shared data files (`src/data/site.ts`). Nothing is invented: no articles, authors, events, quotes or numbers Masryef has not published.
- The four articles keep their published titles and dates: *The Definitive Guide to Global Islamic Finance & Fintech in 2026* (6 July 2026), *Why Governance Matters in the Era of the Consumer Credit Commission (CCC)* (11 June 2026), *Shariah Advisory for Fintech Malaysia: What Every Founder Should Know* (4 June 2026) and *4 Powerful Strategies for Agile Shariah Advisory for Fintech in Malaysia* (14 May 2026). Reading times are worked out from their length. Quotes are the articles' own sentences, word for word.
- The news is what the plan asks for (docs/10, 4.6): the awards on today's site and the new country directors, plus the two new offers in the brief (Fast-Track and Masryef Academy). Where a date is not known, the page says the year and marks it for Masryef to confirm.
- Events are shown only when Masryef gives real ones. Until then the page offers what Masryef can already do in person (a board briefing, a masterclass from the Academy, a talk), drawn from the services and the Academy's programmes.
- Each piece is filed by the six kinds of client in the same words and order as Who we serve (Islamic banks, fintechs, funds, digital assets, Ar‑Rahnu & co‑ops, corporates), by topic (the plan's: regulation, Shariah contracts, governance, digital assets, plus markets) and by country. Masryef can add a piece, a news item or an event without a redesign.
- Words that are new to this page (who each piece is for, what it means for a reader, the news headlines) are drawn from the articles and the brief, and are marked for Masryef to review.

**What must be true for the whole page: delivery.**

- **Relevance in the first screen.** Before reading a sentence, a buyer sees that this page is about changes that touch products like theirs, and that it is current (dates, this year's topics). The hero is the most compelling moment on the page.
- The hero's headline is the heading size the other pages' heroes use (48px), so it never competes with the home page's.
- **Skim test.** Reading only each section's focal point tells the whole story: here is what changed and who it touches → here is everything we wrote and announced, for your business → hear it from us in person → keep up, or talk to us.
- Every section has its own layout and its own focal point. None repeats another section's composition, or a home, About, Expertise or Who we serve section's layout. In particular, not Expertise's record of firsts (filter chips with counts over a list of rows), not About's awards by year or its timeline of pills, not the home page's roll of awards, and not Who we serve's problem-and-answer rows on an orange field.
- It belongs to skin B on the polish rules ([09](09-polish-rules.md)): a white page, ink type in Inter Tight, the orange family, hairlines and pills, the polish type sizes, spacing and corners. The logo's arc appears at most once; elsewhere the page speaks with type, colour and plain marks. No stock photos: the articles carry no pictures of their own here, so the design must not need them.
- The colour code holds: orange for the business side, light blue for the Shariah side. Orange is the focal point colour.
- Rhythm: quiet and bold sections take turns. At most two orange fields on the page, never next to each other.
- One primary action on every screen: Let's talk. Reading is the page's main action, so every piece is a link, and the way into each is obvious.
- Works on a phone at 390px, with each focal point still the first thing you see.
- Motion: one meaningful moment per section. Nothing waits for a scroll to become readable, and reduced motion shows the final state.
- Accessible: text contrast of at least 4.5:1, visible focus, filters that work with a keyboard and tell a screen reader what changed.

| # | Section | The visitor asks | Focal point |
|---|---|---|---|
| 1 | Hero | Is this about my world, and is it current? | The lead story on its cover: what is changing, and who it is for. |
| 2 | Read by your world | What is there for my business and my market? | The reader's own kind of business, chosen in one tap, and the pieces written for it. |
| 3 | Hear it in person | Where can I hear them, or bring them in? | The next date, or the three ways to have Masryef in the room. |
| 4 | Close | How do I keep up, or act on what I read? | One email when something changes, beside Let's talk. |

**Why news sits in the library, not in its own section.** Today Masryef has four articles and eight news items. With the plan's order (a featured post, a feed, then news and events), the same pieces would show two or three times in one scroll. So the hero shows the four articles, the library holds every article and news item once (filed by who it is for), and the third section is about meeting the team, which nothing else on the page does. When Masryef publishes more, the library grows; nothing has to move.

---
## 1 · Hero

**The visitor asks:** Is this about my world, and is it current?

**Job:** Show a buyer within seconds that this page is about the changes their product depends on, that it is current, and that it is written by people who have done the work; put the most important piece in front of them, and say who it is for.

**Focal point:** The lead story on its cover: what is changing, and who it is for.

**Before this round:** "Insights from the people building Islamic finance." over "Articles, news and events.", then a grey card with "Featured article title". It speaks about Masryef, not to the reader; nothing says what is in it for a buyer or how current it is.

**What must be true: information**

- One sentence that tells the buyer what the page gives them: what is changing in Islamic finance, and what it means for them.
- Who writes it, with one proof: the advisers behind 11 first-of-their-kind products.
- The lead story with its real title, date and reading time, what it is about in its own words (a sentence from the article, word for word), and who it is for.
- The newest pieces beside it, each with its date and who it is for, so the reader sees the page is alive.
- Two ways on: read the lead story, and Let's talk.

**What must be true: delivery**

- The lead story is the strongest thing on the page: the most colour, the biggest type after the headline.
- Relevance is in the reader's words: each piece says who it is for ("For you if you lend to consumers in Malaysia"), the way the Who we serve doors say "For you if…".
- Dates are visible before titles are read; the page feels current.
- No photo and no stock image: the cover is made of type and colour.
- It is not the home hero (no globe), not the About hero (no Arabic letters), not the Expertise hero (no engraved arc) and not the Who we serve hero (no lit name in a sentence).
- On a phone the headline, then the lead story, come first.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Kit | "State of the Creator Economy 2024" set large on a full coral field, the year in a lighter tint of the same colour, and nothing else but two small buttons. | A report gets a cover the way a magazine does: one colour, big type, no photo, so it reads as the one thing to open. | The lead story gets a cover of colour and type, the width of the page. | [Open on Mobbin](https://mobbin.com/sites/sections/f5608133-a2e1-4798-830b-8a7434f9b46e) |
| 2 | Mural | "Featured post" over a lime card whose picture is just the words "Meet our new CEO" in a large serif, and a "New" column of three titles under small category labels, split by a hairline. | The featured card needs no photography to stand out, and the newest pieces sit right beside it, so the page looks alive at a glance. | A cover made of type; the next pieces beside the lead. | [Open on Mobbin](https://mobbin.com/sites/sections/412935b2-603d-435a-84d0-3c390ec95021) |
| 3 | GitBook | The featured card's title is a finding and a question to the reader: "AI docs readership increased over 500% in 2025. What does it mean for you?" | It turns news into relevance: the reader is told why it matters to them before they open it. | Every piece answers "what does it mean for me?" before its title. | [Open on Mobbin](https://mobbin.com/sites/sections/37fb52cf-9d27-4842-94ad-b49f6ea836c2) |
| 4 | User Interviews | A report's hero with a box, "How to use this report", that lists each kind of reader ("UX Researchers", "Research Ops Specialists", "Other curious readers") and what each will get from it. | It sorts readers before they read: each finds their own line and knows the piece is for them. | Each piece says who it is for, in the reader's terms. | [Open on Mobbin](https://mobbin.com/sites/sections/d62aeba3-3776-4435-9a3c-acad5bd37faa) |
| 5 | Cohere | "Newsroom": the lead story in a card with its date and "Read article", then a list of headlines, each with its date in its own column on the left. | Dates come first, so the page reads as a running record and its freshness is clear before any title is read. | The date and reading time on every piece, seen before the title. | [Open on Mobbin](https://mobbin.com/sites/sections/f69a1b3c-6ba4-4179-b582-56d2e975aa3f) |
| 6 | Maze | A featured report on a deep blue card beside "Editor's picks", four smaller pieces each under a coloured label (User research, Inside Maze, Customer stories). | One large piece and a few small ones make a front page: the eye lands on the large one first and moves on to the rest. | One lead, three behind it: a clear first and second look. | [Open on Mobbin](https://mobbin.com/sites/sections/015a862b-ebaf-45c6-baa7-981a9af8c0de) |

**What makes them good**

- **A cover, not a card.** Kit and Mural give the most important piece its own field of colour and big type, so it is the first thing seen, without a photo.
- **Relevance before the title.** GitBook asks "what does it mean for you?"; User Interviews names each kind of reader and what they get.
- **Freshness you can see.** Cohere puts the date first, so a reader knows how current the page is at a glance.
- **A first look and a second.** Maze and Mural pair one large piece with a few small ones: the page has an order.

**The design: The front page.** The headline says what the page gives a buyer, at the 48px every other page's hero uses: "Know what's changing before it reaches your product." Beside it, who writes it ("Notes from the advisers behind 11 first-of-their-kind products, on the rules and markets your product depends on"; the 11 is counted from the record of firsts) and two ways on: Let's talk, and Get them by email. Under it the page opens like a front page. The lead story has a cover on the sunrise, made of type and colour only: "Article", its date and reading time; then who it is for, in the guide's own words ("For issuers, fintechs, and financial institutions operating in or entering the Islamic finance space."); then its real title and a way in. Its picture is the guide's own idea: three white circles, Capital, Technology and Governance, the forces it says "used to move independently", overlapping on "2026", set as the cover's one big figure, with the guide's own warning under them: "Businesses that only track one of these forces are already behind." The whole cover opens the article. Beside the cover, "Earlier in 2026": the other three articles, each led by its date, then by the reader it is for ("If you lend to consumers in Malaysia"), then its title. From 1440px the cover and the three sit side by side, so all four pieces and who each is for are in the first screen; below 1440px the cover takes the page's width (its words keep their measure) and the three sit under it in a row; on phones everything stacks and the cover's picture comes last. The moment: as the page opens, the three circles close in on the year, once.

| Part of the design | From |
|---|---|
| The lead story on a cover of colour and type, no photo | Kit, Mural |
| The year as the picture, inside the guide's three forces | Kit (the year as the picture), the article itself |
| Who it is for before the title: the guide's own words on the cover, "If you…" on the others | User Interviews, GitBook |
| Date and reading time first on every piece | Cohere |
| One lead and three beside it, all in the first screen | Maze, Mural |

**How it fits the page:** The hero is the page's one orange cover; the rest of the page is white and quiet until the close. "Who it is for" is the page's thread: the library lets a reader choose their own kind of business, and the close sends what is new to them by email. The hero shares nothing with the home page's globe, the About page's letters, the Expertise page's arc or the Who we serve page's lit names; its circles are the full circle of the brand's shape family, not the arc.

**To confirm with Masryef:**

- The words "For you if…" and "If you…" for each article, and the cover's three circles, are drawn from the articles and are ours to review.
- Which piece leads: today the newest article; Masryef can choose another by giving it a cover.

**Round 1 was:** the cover the width of the page, a quote ("What makes 2026 different is the convergence of three forces that used to move independently."), "For you if you build, fund or run an Islamic finance business, in any market." at its foot, pale circles around a 24px "2026", and "Also new" in three columns under the cover.

**Design critique** (An independent reviewer (Opus, high effort) checked the hero at 1440, 1366, 1280, 1024, 768, 390 and 360px, by pointer and keyboard, with reduced motion and `?still`, frame by frame through the opening, and checked the four articles against masryef.com.)

- Works: the orange cover is clearly the strongest thing on the page at every width, and the 48px headline doesn't compete with the home page; nothing repeats another hero; the titles, dates and the three forces match the articles; ink on the deepest orange is about 6.4:1; tab order and focus are clear; reduced motion and `?still` show the final state; nothing scrolls sideways.
- Major: the strongest spot carried the weakest relevance line: "For you if you build, fund or run… in any market" means everyone, and it sat at 16px at the cover's foot while the smaller pieces led with 24px "If you…" lines.
- Major: the circles were too pale and too small to be the page's peak (24% white, thin edges, "2026" at 24px), and read like a generic consulting chart.
- Major: the "If you…" pieces were below the first screen on every laptop.
- Major: "Also new" claimed pieces four to six months old as new.
- Major: on phones the cover was about 770px tall; its way in landed on the third screen.
- Minor: the quote stopped before the sentence did; the headline broke to three lines at 1280 to 1300px; "first-of-their-kind" broke at a hyphen; "Technology" touched its circle at small widths; "All 12 pieces" counted news as pieces; pointing at an item only underlined its first line; the 11 was typed in; the opening motion was too small to read.

**What changed after it**

- Who the guide is for now comes first, under its date, in the guide's own words, which name its readers: issuers, fintechs and financial institutions in or entering Islamic finance.
- The cover's quote is now the guide's own warning to the reader, under the picture: "Businesses that only track one of these forces are already behind."
- The year is the picture: "2026" at the figure size (96px; 56px on phones) across the three circles, which are stronger (42% white, 2px white edges, so the overlaps step lighter towards the year). The circles start 56 to 64px apart and close in.
- From 1440px the cover and the three other pieces sit side by side, so all four, and who each is for, are in the first screen at 1440 by 900. Below 1440px the cover takes the page's width rather than squeezing its words beside the picture.
- "Also new" is "Earlier in 2026", and each piece's date comes first.
- On phones the cover reads date, who it is for, title, the way in, then the picture; the two buttons sit side by side at their own width.
- The 11 is counted from the record of firsts; "first‑of‑their‑kind" and "11 first" no longer break; the link under the pieces says "Everything we've published, by your business"; pointing at a piece darkens its rule too.
- Kept on purpose: the head (headline left, lede and buttons right) is the site's usual section head, a small shared pattern.

---

## 2 · Read by your world

**The visitor asks:** What is there for my business and my market?

**Job:** Let a buyer narrow everything Masryef has published and announced to their own kind of business in one tap, and see at a glance who each piece is for, how long it takes and how recent it is. It is also where the news lives: the new countries, the new offers and the awards, each with what it means for a buyer.

**Focal point:** The reader's own kind of business, chosen in one tap, and the pieces written for it.

**Before this round:** "All · Articles · News · Events" pills, a line listing "More filters: sector (6), theme (…), country", and six grey cards titled "Sample article title".

**What must be true: information**

- Everything published: the four articles and the news (the country directors, Fast-Track, Masryef Academy and the awards on today's site), and events when there are any, newest first.
- For each news item, one line on what it means for a buyer, and a link to the page that tells the full story.
- For each piece: its type, date, reading time (articles), who it is for, its topic and its country.
- Ways to narrow: by kind of client (the six, in Who we serve's words and order), by type (articles, news, events), and by topic and country where they help.
- A piece for every kind of client is not promised: where a choice has nothing yet, the page says so plainly and points to the nearest piece or to Let's talk.

**What must be true: delivery**

- The reader finds their own kind of business without reading a sentence, and the result changes at once.
- Each piece is read in this order: who it is for, the title, then date and length.
- It is not Expertise's record of firsts (filter chips with counts over rows) and not Who we serve's doors (six equal cards with a drawing each).
- It looks full with ten pieces and still works with a hundred.
- The filter works without the script (everything shows), with a keyboard, and tells a screen reader how many pieces are shown.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Ditto | "Want to see how Ditto can make a difference for you?" in small type, and four roles set large on coloured blocks around it ("Content Designers →", "Developers →", "Product Designers →"…). | The visitor's role is the biggest thing and the way in: they find themselves before they read a sentence. | The reader's own kind of business is the way in, large. | [Open on Mobbin](https://mobbin.com/sites/sections/d7d6419e-1e6f-490f-a59b-56dfc94a6d0c) |
| 2 | PayPal | A business resource centre with one rounded toggle over the articles: "Small Business · Enterprise · All". | One control for the audience, right above the content, and "All" is always one tap away. | One control for who the reader is, above the pieces, with "Everyone" first. | [Open on Mobbin](https://mobbin.com/sites/sections/c3bb87e5-a5c5-4089-85b3-c46b80ddcd60) |
| 3 | Webflow | A resource library filtered by content type and by audience (Designers, Engineers, Marketers), each card topped by its type ("EBOOK", "WEBINAR"), its title and its reading time, over a picture made of simple shapes. | Audience is a filter, not a guess, and each card says what it is and how long it takes before you open it; no photography needed. | Filter by audience; type and reading time on every card. | [Open on Mobbin](https://mobbin.com/sites/sections/c9d374ce-4f55-4e1f-b220-613fc9d34d66) |
| 4 | Stripe | "Resources from Stripe and our partners": "Depending on your business model and industry…", a "Jump to" row of businesses (Ecommerce, Retail, SaaS…), and for each a panel that opens with a sentence about that business's situation, then its links. | The content is filed by the reader's business, and each business gets a sentence about its own situation before the list. | A line for the chosen kind of client, and its own page. | [Open on Mobbin](https://mobbin.com/sites/sections/23cc5c4f-58ce-43a6-9ad8-fb2eab6d0768) |
| 5 | Airtable | A library with "Filter by type" (Reports 12, eBooks 17, Webinars 36…), "Filter by topic", and cards marked "NEW", an event card giving its date and city on a coloured rule. | Counts beside each choice tell the reader what they will get before they click; events carry their date and place on the card. | A count on every choice; dated cards. | [Open on Mobbin](https://mobbin.com/sites/sections/1043b7e2-3280-4af6-bd02-f4af14aef4b9) |
| 6 | Replit | A blog grid where each card's picture is its own title set in type on a dark tile ("Better with Python", "Zero to MVP"), the date above the title. | A card made of type looks deliberate without photography, and the date leads. | Cards made of type; the date before the title. | [Open on Mobbin](https://mobbin.com/sites/sections/7ae0a300-5744-4984-8f65-d3144e7906fe) |

**What makes them good**

- **The reader first.** Ditto, PayPal and Webflow make the audience the way in, not the topic.
- **A sentence for each business.** Stripe opens each business's resources with a line about its own situation.
- **Know before you click.** Airtable's counts and Webflow's type and reading time say what each choice and each card holds.
- **No photo needed.** Replit and Webflow make the card itself the picture, with type and simple shapes.

**The design: Read by your world, two shelves.** "Find the pieces written for your business." Under it, seven tabs on one hairline: Everyone, then the six kinds of client in Who we serve's words, order and drawings (a bank, a phone, a chart, a token, gold bars, an office), drawn bare beside their names at 20px; the chosen one is ink, underlined in tangerine. One large line says what the choice means, in words: "Everything we have published and announced, newest first. 4 articles and 4 news items."; "3 articles written for fintechs. Then 4 for everyone. More on the Fintechs page."; or, for a kind with nothing of its own yet, "Nothing written for Islamic banks alone yet. These 4 are for everyone. Tell us what you would like us to cover." Then the reader's own shelf, which only a chosen kind of client has: its own pieces, larger, each under a tangerine rule, with its type, date and reading time, its title, who it is for ("If you lend to consumers in Malaysia.") and its topics and market. Under it, one index of everything else ("For everyone"; for Everyone, all of it, "Newest first"): a dated list in which every piece shows its date, its type, its title and one line, who it is for, and opens its page. The six awards are one entry, "Six awards since 2024, the latest in 2026", since About lists them one by one. The filter is plain CSS on a group of radio buttons, so it works without the script and nothing moves when the page loads; the choice is kept in the address (`?for=fintech`), so the sector pages can link straight to their pieces. The moment: on a new choice, the reader's shelf rises in, each tangerine rule drawing from the left.

| Part of the design | From |
|---|---|
| The reader's kind of business as the way in, with its drawing | Ditto; Who we serve's six drawings, so a kind of client looks the same everywhere |
| One row of choices, "Everyone" first | PayPal |
| A line for the chosen kind, in words, with its own page | Stripe |
| The reader's own shelf first, then "For everyone" | The critique's two shelves; Airtable's "know before you click" |
| A dated index, type and reading time on every piece | Webflow, Replit; Cohere's dated list |

**How it fits the page:** The hero shows four pieces chosen for everyone; the library lets each reader find their own, and the news lives here, once. It is the quiet, white section after the orange cover: tabs, a line, rules and a list, and no boxes. It shares the six drawings with Who we serve on purpose, but not its doors; and it is not Expertise's record of firsts (chips with counts over rows).

**To confirm with Masryef:**

- The days of the news items (today only their years are known), and the order they take on the page.
- Who each article is for, and its topics.

**Round 1 was:** seven tiles (each kind's drawing on a sand square, its name and a count), an All · Articles · News toggle with counts, and twelve cards in three columns, each with a row of the six drawings lit where it applied, nine at a time.

**Design critique** (An independent reviewer (Opus, high effort) checked the section at 1440, 1280, 1024, 768, 390 and 360px; every tile, the toggle and "Show more"; `?for=` and `?type=` in the address, including a wrong value; by keyboard and as a screen reader hears it; with reduced motion, `?still` and JavaScript off; every card against the data.)

- Works: one tap filters at once; the choice is kept in the address and a wrong value falls back to Everyone; a kind with nothing of its own says so and asks what to cover; the tiles work with the arrow keys; "Show more" moves focus to the first new card; text passes contrast everywhere; nothing is invented.
- Major: with JavaScript off, the tiles and the toggle still showed and did nothing (the page's own layout overrode `hidden`).
- Major: the focal point stopped at the tile: a kind's own pieces and the pieces for everyone looked the same, told apart only by a 1.5px ring on a 16px drawing, and the names were 16px.
- Major: the counts misled: every tile added the six pieces for everyone, so Islamic banks and Corporates both said "6 pieces" with nothing written for either.
- Major: the Articles/News toggle told a screen reader nothing, and the line under the tiles did not follow it.
- Major: it repeated other pages: the tiles were Who we serve's doors (drawings on sand squares, 24px corners), the cards were its door cards ("For you if…", a hairline foot, an arrow), the ink tile and the counted pill were Expertise's chips; and five of the eight news cards were the awards already on the home page and About, all opening the same place.
- Major: relevance: three Masryef announcements led the page above the July guide only because of placeholder dates, and two awards counted as "written for" funds and fintechs.
- Minor: "Show 1 more"; "newest first" broke inside a kind; orphans at 768 to 1199px; "Ar‑Rahnu" broke at its hyphen in one card; link names of 30 to 50 words; the six drawings carried no words and the unlit ones were too faint; 6px gaps off the scale; an ink focus ring; on load the tiles appeared above the cards and pushed them down; on phones the tiles took four rows.
- One bold idea: two shelves: the reader's own, large, under a big line; then everything for everyone as a compact dated list, the awards folded into one entry.

**What changed after it**

- The section is the two shelves: tabs, one large line in words, the reader's own shelf, and one dated index. No boxes, no sand squares, no counted chips; the drawings are bare.
- The counts are words, and true: "3 articles written for fintechs. Then 4 for everyone."; a kind with nothing of its own says so. The toggle is gone: articles and news sit in one index, each labelled.
- The awards are one entry that opens About; awards are no longer "written for" a kind of client.
- Articles lead the index; news whose day is not known yet sorts after the dated pieces of its year.
- The filter is CSS on the radio buttons, rendered with the page: it works without the script, and nothing moves on load. The script keeps the choice in the address, reads the line out, scrolls the chosen tab into view on a phone, and plays the moment.
- Each link is named by its title and who it is for, with its date as the description; "Ar‑Rahnu" no longer breaks; gaps are on the 8px scale; focus rings are tangerine.
- On phones the tabs are one row that scrolls sideways and fades at its edge.
- After the whole-page review (end of this document): a label over the tabs ("Show me what’s written for") and darker names at rest; "For everyone" over the index only once a kind is chosen; "Date to confirm" beside each date still to come; the awards say "About Masryef"; the guide's reader in its own words.

---

## 3 · Hear it in person

**The visitor asks:** Where can I hear them, or bring them in?

**Job:** Give a reader who wants more than an article a way to hear Masryef in person: at an event when there is one, and otherwise in their own room, as a board briefing, a masterclass for their team or a talk at their event.

**Focal point:** The next date, or the three ways to have Masryef in the room.

**Before this round:** "Upcoming events: Shown when there are any." and a link to all events.

**What must be true: information**

- Events only when Masryef gives real ones: the date, the city, what Masryef does there (speaking or hosting) and a link.
- Until then, what Masryef already does in person, from its own services and programmes: board-level advice (Business & Operational Strategy), the Academy's masterclasses for teams (2.5 to 3 hours, on site), and talks. Each says who it is for and how to ask.
- One way to ask: the inquiry form, opened on the right path.

**What must be true: delivery**

- Never looks empty: with no dates, the ways to have Masryef in the room are the content, and the page says plainly that public dates will appear here.
- It is not About's close (an orange tile with three routes), not the Academy's programme cards and not a pricing table.
- A quiet section after the library and before the close; one small moment.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Sana | A list of events on white rows: a black pill with the city ("Copenhagen") and the date and time under it in a left column, the title large, the address under it. | Where and when come first, in their own column, so the list reads as an agenda before any title is read. | Where and when lead every row, in their own column. | [Open on Mobbin](https://mobbin.com/sites/sections/199ca363-50b6-46bd-bca0-129c0ed49114) |
| 2 | Notion | "Upcoming events" for teams, each card giving how long it takes ("45 Minutes") and how often ("Every week · times vary") instead of a date. | A session that has no fixed date is still shown as an event, by its length and its rhythm. | Sessions on request shown by how long they take. | [Open on Mobbin](https://mobbin.com/sites/sections/f06159ee-fe79-47b5-b378-8fef1c022fcc) |
| 3 | Humble | "Time at a glance": for each role, the time it takes as the big number ("2–4hrs", "10–15min / shift"), and "No subject matter expert on staff? Borrow one." | The commitment is the headline number, so a reader knows what they are agreeing to; the expert is offered, not sold. | The length as the big number; the expert offered to your team. | [Open on Mobbin](https://mobbin.com/sites/sections/524933d1-a865-48f5-9871-6ff2e7fb5da4) |
| 4 | Mailchimp | "Register for an upcoming session": three sessions, each with a line and three ways to register, one per region. | One session, several ways in; the reader picks the one that fits where they are. | One clear way to ask for each session. | [Open on Mobbin](https://mobbin.com/sites/sections/f683fd38-993d-4f12-9df3-2ce123ffbf7b) |
| 5 | Airtable | "Upcoming events": cards tagged "In person", the date and time and the city under a short coloured rule. | A coloured mark separates the when and where from the title, and says what kind of event it is. | A coloured band on each calendar page, in its side's colour. | [Open on Mobbin](https://mobbin.com/sites/sections/be52f1cf-3d85-4bc0-9d3d-f0bd75b48ba0) |
| 6 | Figma | "Upcoming events": one event between two rules, its description, then the date and a "Register" link on one line. | A quiet list between rules, one link per row: nothing competes with the content. | A quiet agenda on hairlines, one way to ask per row. | [Open on Mobbin](https://mobbin.com/sites/sections/a4a4a949-f61e-4e45-8819-d437eca6367b) |

**What makes them good**

- **Where and when first.** Sana and Airtable lead with the place and the time, so an agenda reads at a glance.
- **A session without a date is still an event.** Notion and Humble show sessions on request by how long they take.
- **One way in per row.** Mailchimp and Figma keep each row to one clear action.

**The design: Calendar pages.** "Hear it from us in person." The lede says plainly that there are no public dates right now, and that they will appear here first. Calendar pages are the layout. One big page leads, the section's focal point: its sunrise band says "Next public date", and today its page says "To be announced"; when Masryef has an event, the page shows its city on the band, the day at the figure size and the month under it. Under it, "Talks and events", and an invitation for the event organisers and journalists who read Insights: "Running an event of your own? Ask us to speak", which opens the form on its own path. Beside it, three smaller pages, the ways to have Masryef in your own room, each in the words of something Masryef already offers and shown by where it happens and how long it takes: a briefing for your board ("Your board", on request; board-level advice on governance and compliance from the strategy team; its format is marked "to confirm" on the page), a masterclass ("On site", 2.5 to 3 hours; Masryef Academy's masterclasses, for lecturers, PhD students, academic staff and senior management) and a study visit to Malaysia (about 6 days, for universities and institutions outside Malaysia). Each gives what it covers, who it is for, and one way to ask: the inquiry form, opened on the right path. The big page wears the sunrise; the three wear sand. The moment: as the pages arrive, their bands fill in one after another, left to right, like time on a calendar; only for a reader who scrolls to them.

| Part of the design | From |
|---|---|
| The next date first, on one big page; its city on the band | Sana, Airtable |
| Sessions on request shown by where and how long | Notion, Humble |
| One way to ask per session, the form on the right path | Mailchimp, Figma |
| The sunrise on the focal page; sand on the rest | The page's colour code: orange for focus, blue only for the Shariah side |

**How it fits the page:** After the library's tabs and lists, objects: the only calendar pages on the site, and the only place on the page where Masryef offers to be in the reader's room. It stays white and quiet before the close's colour.

**To confirm with Masryef:**

- Upcoming talks and events, with their dates, cities and links.
- The format and length of a board briefing, and whether Masryef takes speaking invitations through the form.

**Round 1 was:** an agenda of three rows on hairlines, each led by a 120px calendar page (a sunrise band for the board briefing, light blue for the Academy's two), with the title, what it covers, who it is for and a link in a right-hand column, and "Running an event of your own? Ask us to speak." under the list.

**Design critique** (An independent reviewer (Opus, high effort) checked the section at 1440 to 360px, by keyboard and as a screen reader hears it, frame by frame through the moment, and every session against site.ts.)

- Works: the lede is honest and the empty state reads as a choice, not a gap; the calendar page is a good idea and appears nowhere else on the site; contrast passes on both bands; focus and hover are clear; the moment is gentle and stays still with reduced motion and `?still`.
- Major: it repeated the library right above it: rows on hairlines with a title, a grey line and a small "For…" column, so the two sections read as one long list.
- Major: no focal point: three equal rows, their 32px titles outweighing the small pages.
- Major: invented details were not marked ("Boardroom", "1 meeting"), and some wording drifted from site.ts (the masterclass's audience; "Shariah committees weighing a new rule").
- Major: talks, which event organisers and journalists come for, were a footnote linking to the plain form.
- Major: the moment played for a reader who landed on the section from a link (the script measured before the browser jumped).
- Major: light blue meant the Academy here but the Shariah side everywhere else, and two of three bands were blue.
- Minor: "6 / days, about" read backwards; the screen-reader line sat out of place; "what the change means" named no change; the asks were mixed ("Ask for…" beside "See…"); on phones the "For…" line and the link left the text column.
- One bold idea: a desk calendar: the front page the next public date, blank today, the three ways behind it.

**What changed after it**

- Calendar pages are the layout: one big page for the next public date (sunrise band, "To be announced" today, the day at the figure size when there is one) as the focal point, and three smaller pages beside it for the ways in. No rows, so it no longer reads as the library's list.
- Talks lead: "Talks and events" sits under the big page with "Ask us to speak", which opens the form on a new speaking path.
- Every session uses site.ts's own words; the board briefing says "on request" and "Format to confirm" on its page; the masterclass names its real audience.
- The three smaller pages wear sand, so light blue keeps meaning the Shariah side.
- Each session asks through the form on the right path ("Ask for a masterclass", "Ask for a study visit", "Ask for a briefing"); "about 6 days" reads the right way; the screen-reader line follows the title.
- The moment no longer plays for a reader who arrives by a link to the section or below it.
- After the whole-page review (end of this document): with no date yet, the big page's main line is "Running an event of your own?" at the 32px title size, with "Ask us to speak" under it, and "To be announced" goes small; under the page, who the talks are for.

---

## 4 · Close

**The visitor asks:** How do I keep up, or act on what I read?

**Job:** Give the reader two ways to stay close: one email when something changes that touches their business, or a conversation with the team behind what they just read.

**Focal point:** One email when something changes, beside Let's talk.

**Before this round:** A grey band: "Get new insights by email." with a work email field and a Sign up button.

**What must be true: information**

- What the email is: new pieces as they are published, filed by the reader's kind of business, and nothing else (Masryef to confirm how often).
- The sign-up asks for as little as possible: a work email, and optionally the reader's kind of business.
- Let's talk, for a reader who wants help now; the email address beside it.
- Until a mailing service is connected, the form says plainly what happens (it opens the visitor's email app, like the contact form).

**What must be true: delivery**

- The last thing before the footer, and a bookend to the hero.
- One primary action, Let's talk; the sign-up is the section's own form, not a second primary button.
- Not the About page's close (an orange tile with three routes), not the Expertise page's (a centred sentence with chips) and not Who we serve's (the dome between two names).
- The form works with a keyboard, says what went wrong, and confirms what happened.

**The references**

| # | Site | What it shows | What makes it good | We take | Link |
|---|---|---|---|---|---|
| 1 | Faire | "Subscribe to our newsletter to get the latest from Faire!" on a deep band, then "What type of business do you have?" with three choices (Brand, Retail store, Both) before the email field. | The sign-up asks the one question that makes the email relevant, before the address. | Ask the reader's kind of business in the sign-up. | [Open on Mobbin](https://mobbin.com/sites/sections/9d6696d7-256e-47b5-890c-839f8eab417b) |
| 2 | 1Password | "1Password news for developers, delivered to your inbox. Be first to hear about product updates, developer resources, and workshops.", one field, and a promise to respect the inbox and let readers leave any time. | It says exactly what comes and for whom, and that leaving is easy, so giving an address feels safe. | Say what comes, for whom, and that the reader can leave any time. | [Open on Mobbin](https://mobbin.com/sites/sections/160b1458-7f45-4e6f-9c46-9d6f507285c6) |
| 3 | GitBook | "Subscribe to the GitBook newsletter" on the left, and on the right a white card with the email field, floating on the brand's orange swirl. | The form is a clean white object on the brand's colour: the colour says "last stop", the card says "this is the one thing to do". | A white object floating on the brand's sunrise. | [Open on Mobbin](https://mobbin.com/sites/sections/835b95cf-00d3-4e20-b8ec-fe9cb43a9b70) |
| 4 | Shopify | "Industry news straight to your inbox" beside a drawing of an envelope with a letter in it, and the sign-up form on the right. | The picture is the thing you get, a letter, so the offer is understood before it is read. | The picture is the email itself. | [Open on Mobbin](https://mobbin.com/sites/sections/612323f8-6fff-4972-b018-da55fb8c9c3c) |
| 5 | Linear | After a post: "Subscribe to our newsletter. Receive weekly updates on new posts and features", one field and "Join". | Short, and it names the rhythm (weekly), so the reader knows how much to expect. | Name how often. | [Open on Mobbin](https://mobbin.com/sites/sections/2a1d8ba0-1152-45be-aecc-bd26889a38c7) |
| 6 | Teak | "More retention wisdom delivered to your inbox": the benefit is the heading, not the word "subscribe". | The heading sells what arrives, in the reader's terms. | The heading says what the reader gets. | [Open on Mobbin](https://mobbin.com/sites/sections/d618d805-45b5-4b0e-a662-927ed48ad554) |

**What makes them good**

- **Show what arrives.** Shopify draws the letter; 1Password and Linear say what comes and how often.
- **Ask the one question that matters.** Faire asks the kind of business before the email.
- **One clean object on the brand's colour.** GitBook floats a white card on its orange.
- **The benefit as the heading.** Teak and 1Password lead with what the reader gets.

**The design: Keep up, the email as the picture.** "Get what's new for your business, by email." on white, with what the email is beside it ("New pieces for the kind of business you choose, sent to your inbox. Or, if a change has already reached your product, talk to us now."). Under it a sample of the email rises out of the page's second sunrise field, the bookend to the hero's cover. The reader's choice lives in the email itself: its header reads "Insights for [fintechs ▾]", a "Sample email" tag in rust beside it, and choosing another kind of business redraws the sample. The sample shows articles only, the newest for that kind first, each led in rust by who it is for, then its title, date and reading time; a kind with nothing of its own says so ("Nothing written for funds alone yet; these are for everyone."). The kind follows the library's choice until the reader picks one here. On the field below, only the work email, "Sign me up" as an ink-line button, a line on the privacy policy, and, under a rule, "Need help now?", Let's talk (the one filled button) and info@masryef.com. Until a mailing service is connected, a valid sign-up opens the visitor's email app addressed to info@masryef.com, as the contact form does, and says so. The moment: as the field arrives, the letter rises into place.

| Part of the design | From |
|---|---|
| The sample email as the picture, rising out of the field | Shopify (the letter as the picture); the brand's rising sun |
| The kind of business chosen in the email's own header | Faire (the kind of business first); the critique's bold idea |
| Say what comes and for whom; promise nothing unconfirmed | 1Password, Linear |
| One white object on the sunrise | GitBook |
| The benefit as the heading | Teak |

**How it fits the page:** The hero opens on a sunrise cover; the page closes on a sunrise field. Between them the page is white. The close picks up the library's choice, so a reader who chose fintechs sees fintech pieces in the sample. It is not the About close (an orange tile with a heading and three routes), not the Expertise close (a centred sentence with chips), not Who we serve's (the dome), and not the home page's contact section (a full-width field with chips and a message form beside office clocks).

**To confirm with Masryef:**

- How often the email goes out, which mailing service will send it, and the privacy wording beside the field.

**Round 1 was:** the heading and the sign-up inside the sunrise field, side by side under the sample: "Send me what's new for [kind]" as a select, the email and "Sign me up" on one row, and the sample showing the three newest pieces of any kind, news included; its copy promised "one email … and nothing else" and "Leave any time".

**Design critique** (An independent reviewer (Opus, high effort) checked the close at 1440 to 360px, the link from the library, the form (empty, invalid and valid, catching the email link it opens), by keyboard and as a screen reader hears it, contrast on the gradient, and the motion, including arriving at `#keep-up`.)

- Works: the sample email is a strong focal point and doesn't copy the home page's contact section; the library's choice carries over until the reader picks one here; Let's talk is the only filled button; contrast passes everywhere (ink on the sunrise about 6.4 to 11:1); no sideways scroll; the motion behaves.
- Major: the copy promised what Masryef hasn't confirmed: a schedule ("one email when…, and nothing else"), an unsubscribe ("Leave any time") and a manual process ("we will add you").
- Major: the sample was generic for Islamic banks, funds and corporates (the guide and two announcements), so "Insights for funds" showed nothing written for funds.
- Major: at 1024px "Sign me up" ran past its column.
- Major: on phones the form started below the first screen.
- Minor: the "Sample email" tag was easy to miss; the rust lines changed voice between articles and news; the newest piece was four months old; one error message for empty and invalid, not tied to the field, and "a@b" accepted; the thank-you line made the tile taller; the lower half looked like the About close; the sample was hidden from screen readers.
- One bold idea: put the kind of business in the email's own header, so choosing and seeing what arrives are one action, and leave only the email and Let's talk on the field.

**What changed after it**

- The kind of business is chosen in the email's header ("Insights for [fintechs]"); the field below holds only the email, "Sign me up", the privacy line and Let's talk. The heading sits on white above, like every other section's, so the field no longer reads like the About close.
- The copy says only what is certain ("New pieces for the kind of business you choose, sent to your inbox."); the schedule, "Leave any time" and "we will add you" are gone; the privacy line links to the privacy policy.
- The sample shows articles only, in one voice, and says when a kind has nothing of its own yet; the tag is rust; a line tells screen readers what each email holds.
- The form is one column at every width and never overflows; on phones the sample shows one piece, so the form comes sooner.
- Errors are tied to the field, worded for an empty field and an incomplete address (which now needs a dot after the @), marked with their own sign, and cleared as the reader types; one line is kept for the answer.
- After the whole-page review (end of this document): before a choice the sample shows one piece and asks for the kind, so the close does not list the hero's articles again; a single shared piece reads "this one is for everyone"; the guide's reader in its own words.

---

## The whole page, reviewed

*An independent reviewer (Opus, high effort) read the whole page at 1440, 1280, 1024, 768 and on an iPhone 13, with and without reduced motion: console, failed requests, sideways scrolling, layout shift, all 88 links, keyboard focus, and the library at `?for=fintech` and `?for=banks`.*

**What the review found**

- Nothing is broken: no console errors or failed requests, no layout shift, no sideways scrolling (on narrow screens the tabs scroll inside their own strip); every internal link opens a real page, including `#presence`, `#registered` and `?path=speaking`; the four articles point to their published addresses. (The footer's /ar/, /uz/ and /ru/ links are missing on every page of the site, not only this one.)
- Keyboard order follows the reading order; focus is tangerine on white and ink on orange; the library's tabs take one Tab stop.
- The hero is the strongest thing on the page at every width (the orange cover, 2026 at 96px); on a phone the headline and then the lead story come first; nothing copies another page's hero.
- The rhythm holds: orange cover, white library, white calendar pages, orange close, so two orange fields that never touch; one filled Let's talk per section; the six kinds keep Who we serve's order and names; titles, dates and counts trace back to the data.
- Major: before a choice, the close's sample listed the hero's three "Earlier in 2026" articles again, in the same layout, with the library's index in between.
- Major: dates known only by their year were not marked, and two lines claimed more than the sources ("certified in days, not weeks"; "someone from Masryef now works in your market").
- Major: section 3's largest object only said "To be announced", and the line under it repeated the lede.
- Minor: before a choice the library read as a plain table, its tab names quiet; "newest first" twice on the Everyone tab; the awards labelled "For everyone"; the close said "these are for everyone" over one piece; the lead article's reader in two wordings; "country directors" in the news beside "Representative" in the footer; the header's Let's talk opens the plain form while the page's buttons open the advisory path.

**What changed after it**

- The close's sample shows one piece until the reader chooses a kind of business, with "Choose your kind of business above to see what would arrive."; a chosen kind still shows up to three, its own first; one shared piece reads "this one is for everyone".
- Every date still to come from Masryef says "Date to confirm" beside it, in the small words section 3 uses for its format. Fast-Track now says "A standard Islamic financing or Ar‑Rahnu product can be certified in 3 days."; the country directors, "Masryef now has someone on the ground in these five markets, with Kuala Lumpur and Dubai behind them." The awards keep "2024–2026": those years are known (About lists them); only their days are to confirm.
- Section 3's big page keeps "Next public date" on its band and "To be announced", small; its main line is "Running an event of your own?" at the 32px title size, with "Ask us to speak" under it; under the page, who it is for: "For conference and event organisers looking for a speaker on Islamic finance." The repeated sentence is gone.
- The library's tabs have a visible label ("Show me what’s written for") and darker names at rest; the index's label shows only once a kind is chosen ("For everyone"), so "newest first" is said once; the awards' "For" column says "About Masryef".
- The lead article speaks in its own words everywhere: "For issuers, fintechs, and financial institutions operating in or entering the Islamic finance space", on the cover, in the library and in the close.
- Left for Masryef, since they are site-wide: the title of the people in the five markets (the site's data calls the people country directors and their offices representatives), and which form the header's Let's talk opens.

---

## Rebuilding the boards

```bash
python3 -I tools/build_insights_boards.py <work_dir> out/insights-boards   # the Figma boards, from this document
```

`<work_dir>` holds the Mobbin images, the wireframe's sections, round 1's sections and the screenshots of the page now (see the script's header). The boards are imported into Figma with `html_to_figma`, one page each (13.00 to 13.04).
