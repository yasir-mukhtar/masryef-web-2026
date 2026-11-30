# 08 · Polish benchmark: every section, 6 Mobbin references plus Stripe and Jeton

Skin B has good structure and content, but its looks, motion and interaction were half finished. Before rebuilding anything, each section was benchmarked again: six references from Mobbin per section (66 in all), and the matching part of the live stripe.com and jeton.com pages (captured on 17 October 2026 at 1440 x 900). For each section the notes say what the best examples do (layout, type size, spacing, where decoration sits, motion) and what Masryef borrows. The rules that came out of it are in [09](09-polish-rules.md).

The Mobbin images are third-party, so they are not committed; every reference keeps its Mobbin link. The data is in [`design/polish/benchmark.json`](../design/polish/benchmark.json); `tools/build_polish_review.py` builds the review page from it.

## 00 · Hero

**The visitor asks:** Who are you, and can you help me?

**Today:** A tagline pill above an 84px headline, an orange haze, four floating shapes, a sun, two orbits and the globe all compete for the eye. The shapes float with nothing holding them in place.

| # | Site | What it shows | We take | Link |
|---|---|---|---|---|
| 1 | Sketch | Headline on the left over four short lines, the intro and two buttons in a right column, on a near-white page. | Anchor the one big shape to an edge and let the edge cut it, so it never floats. | [Open on Mobbin](https://mobbin.com/sites/sections/7af57a90-8baa-46a3-8009-9c4f353abc4b) |
| 2 | Oyster | Copy on the left of a pale rounded panel, with the Earth on the right, cut by the panel's edge. | Keep the globe as the one picture, cut by an edge and well clear of the copy. | [Open on Mobbin](https://mobbin.com/sites/sections/1ffeb8d0-b486-4dab-b51c-00c75ebe0747) |
| 3 | Coinbase | A globe drawn from flat half circles and colour blocks, with one grey arc behind it and a few small marks around it. Text on the right. | Draw the picture from flat, crisp shapes cut from circles, with no haze. | [Open on Mobbin](https://mobbin.com/sites/sections/6a7e0cd7-b860-4cea-91bb-ef16b482fc9d) |
| 4 | Jeton | A full colour field with the headline in the bottom left and one line plus one button in the bottom right, on the same baseline. | Big type with short lines and one clear baseline, and only one idea on the screen. | [Open on Mobbin](https://mobbin.com/sites/sections/21fcb8eb-4325-4c03-8a0d-2e39a62eb33f) |
| 5 | Anchor | Copy on the left of a pale tinted panel; on the right, thin arcs fan out from the panel's right edge with tilted logo tiles sitting on them. | Repeat one arc outwards in lighter steps, like the logo's arc echoing. | [Open on Mobbin](https://mobbin.com/sites/sections/285cedf4-73fb-4545-a8da-85ae312ff9c7) |
| 6 | TinyWins | A huge centred headline, and under it a globe rising from the bottom edge in a darker tint of the same yellow, with dashed flight paths. | Let the globe rise from the hero's bottom line, in our own orange family. | [Open on Mobbin](https://mobbin.com/sites/sections/e657a7b5-18e0-4e8e-8b5e-a00021350adc) |

**Stripe (live):** Headline 48px in a light weight on the left, its second sentence in a quieter colour. A coloured ribbon fills the top right and runs behind the menu, cut by the page edge. The text never moves; the ribbon flows slowly. A row of customer logos closes the first screen.

**Jeton (live):** One short headline, about 105px, bottom left; one line and the app buttons bottom right on the same baseline. The whole screen is one colour that fades into a slow video of a glass disc. The menu floats as a pill at the bottom.

**What the best ones do**

- **Layout.** The best ones put the copy on one side and one picture on the other, and the picture is held by an edge: cut by the page, the panel or the bottom line.
- **Type size.** Headlines run from about 40px to 100px, most between 56px and 72px, on three or four short lines. Intros are 16px to 22px. Stripe sets its headline at 48px light; Jeton at about 105px.
- **Spacing.** About 100px to 150px from the nav to the headline, about 24px from headline to intro, and 32px to 48px from intro to buttons.
- **Where decoration sits.** One picture or one shape group per hero, placed right or at the bottom, cut by an edge. None of them put shapes behind the headline, and none scatter small shapes around.
- **Motion.** The captures are still. On the live sites, Stripe keeps its text still and lets its ribbon move slowly; Jeton fades a colour field into a slow video. Nothing bounces.

**What we’ll borrow**

- One composition only: the globe with the logo's arc on its lit edge, held by the bottom right corner.
- Remove the orange haze and the four floating shapes.
- Headline at 76px on three lines, a little less tight; the tagline moves out of the headline's way.
- One opening moment: the arc lights the globe's edge, then the three offices appear.

## 01 · Credentials

**The visitor asks:** Are you legitimate?

**Today:** A clean row of five columns on hairlines. It works, but the logos are different sizes and the claim on the left is set smaller than it needs to be.

| # | Site | What it shows | We take | Link |
|---|---|---|---|---|
| 1 | Revolut | A centred grey line of text over four proof marks in a row (app store icons, Trustpilot, Fast Company, FStech), each with a one or two line caption centred under it. | Put one short role line under each regulator logo, centred, at about 14px, so each mark says what it proves. | [Open on Mobbin](https://mobbin.com/sites/sections/09ae3406-2495-4c11-94b4-843ac935049b) |
| 2 | Miro | A centred heading and grey subline, then four columns, each with a certificate logo, a name and a grey one-line caption, and one text link under the whole row. | Use the same three-line stack per regulator (logo, name, role line) and make the link text sit in the stack itself, as Miro does with CSA. | [Open on Mobbin](https://mobbin.com/sites/sections/49ef29d7-9efd-4672-9784-cef76f57ebe1) |
| 3 | Stripe | A single row of customer logos sits in a thin band right under the hero, boxed by hairlines above and below that meet the page's vertical frame lines. | Frame the credentials strip with two hairlines tied to the page grid, and let the hero's orange arc stop at a strip line instead of running through the logos. | [Open on Mobbin](https://mobbin.com/sites/sections/033e268c-5938-4b45-97c3-4f355f1a63c8) |
| 4 | Attio | A wide band split in half: heading, two lines of body and two buttons on the left, four certification badges in a row on the right, all inside a grid of thin lines. | If the strip needs a short claim, put it in the left half and the five logos in the right half, held by hairlines instead of cards. | [Open on Mobbin](https://mobbin.com/sites/sections/e084ac8f-73d7-47e5-b1e9-22a7bd938f82) |
| 5 | Windsurf | A centred heading over a three by three grid of cream cards on a plum ground. Each card has a logo on the left and a name, a two-line description and a 'Learn more' link on the right. | Give every regulator the same small card layout: logo on the left, role line and an underlined 'Check the register' link on the right, with tight even gaps. | [Open on Mobbin](https://mobbin.com/sites/sections/061f9977-70ff-4ac3-8fbb-68e932262551) |
| 6 | Superhuman | One small centred line of text over a single row of six logos, each in its own cell of a thin-lined table. | Use equal cells with 1px lines and all logos in one navy ink, so five very different regulator marks read as one set. | [Open on Mobbin](https://mobbin.com/sites/sections/98052bc5-d646-4992-b75d-516a78dfd92b) |

**Stripe (live):** The proof strip is part of the hero: one row of customer logos in one colour along the bottom of the first screen. It drifts slowly sideways.

**Jeton (live):** Licences and badges sit in the footer: a row of small greyed certification marks next to the app buttons, and the legal text in small print.

**What the best ones do**

- **Layout.** The best ones give every mark an equal column or cell in one row of four to six, centred. When an item has text, it stacks under the logo (Revolut, Miro) or sits beside it in a small card (Windsurf).
- **Type size.** The section line or heading runs from about 16px (Superhuman) to about 40px (Miro). Item captions are about 14 to 18px, grey or near black, never bold.
- **Spacing.** Logo-only strips are about 68 to 80px tall (Stripe, Superhuman). With captions they need about 200 to 250px. Logos are about 22 to 36px tall, with about 28 to 40px from logo to caption.
- **Where decoration sits.** Colour stays inside the logos, or one flat fill covers the whole band (Windsurf). Stripe, Attio and Superhuman frame the row with 1px lines. None of them put shapes, glows or gradients between or behind single logos.
- **Motion.** All six captures are still. Stripe's last logo fades out under the hero ribbon, which hints that its row moves.

**What we’ll borrow**

- One row of five equal cells, logos in navy ink, between two hairlines that line up with the page grid.
- Under each logo, a role line at 14px and an underlined 'Check the register' link.
- No shapes or gradients inside the strip. The hero's orange arc may stop at the strip's line.
- Keep it slim: about 200 to 240px tall with captions.

## 02 · Services

**The visitor asks:** What exactly do you do?

**Today:** A flagship card and four cards, each with an artefact on its own peach stage, then a full orange gradient strip. Every card carries its own wash and arcs, so nothing leads.

| # | Site | What it shows | We take | Link |
|---|---|---|---|---|
| 1 | Mercury | A centred heading over two rows of tiles: one full-width tile with text on the left and a white portfolio panel on the right, then two half-width tiles, each with a white artefact panel (a balance bar, a signed SAFE note) above its text. | Show each service's artefact as a small white panel inside a tinted tile, the way the signed SAFE note is drawn, with a pill link under the text. | [Open on Mobbin](https://mobbin.com/sites/sections/f50e8194-be8b-4932-95ec-f9fa18d7be72) |
| 2 | Cursor | One wide tile on top with a short text block on the left and a large product scene (painted backdrop with app windows) on the right, then three equal tiles below, each with a title, one line, an orange link and a window preview. | Make Shariah Endorsement the full-width tile with its certificate on the right, and run the other four as equal tiles below, each with an orange text link. | [Open on Mobbin](https://mobbin.com/sites/sections/8fa0fbbb-f6a2-4a50-9b65-1e76bc2b31d8) |
| 3 | Ramp | A centred two-line heading over a three by two grid of warm grey tiles. Five tiles hold a title, a small icon top right and a short description at the bottom; the top middle tile is filled by the black Ramp card. | Let one tile be the object itself (a Masryef certificate) instead of a card about it, and keep the other tiles on one flat tint so the object stands out. | [Open on Mobbin](https://mobbin.com/sites/sections/c8c9661e-ffe2-4090-95f3-4b3ea4ae089a) |
| 4 | incident.io | A centred serif heading and subline over a three by two grid. Each item is a short warm off-white panel holding a cropped UI snippet, with a bold title and one grey line under the panel. | Crop each artefact (the review checklist, the training plan) into a short tinted panel and put the title and one line under it, outside the panel. | [Open on Mobbin](https://mobbin.com/sites/sections/73b24277-7af8-4268-ad64-e1f994fd24c1) |
| 5 | Retool | A bento of tiles in pairs of unequal width: a narrow purple tile next to a wide white one, then a wide white tile next to a narrow magenta one. Each has a small label, a bold two or three line statement and an illustration. | Use solid orange as the fill of one or two tiles only, swapping sides, and keep the rest white. | [Open on Mobbin](https://mobbin.com/sites/sections/0daad8f7-cdde-4ef2-a454-2a26d2bbe0a5) |
| 6 | Intercom | A wide rounded light blue panel with a three-line question on the left and one blue 'Contact sales' button on the right, set between a testimonial and the next section. | Run 'Not sure where to start?' as one flat pale orange panel under the grid, with the question on the left and a single button on the right. | [Open on Mobbin](https://mobbin.com/sites/sections/f0f01729-5240-4efb-917f-52491f99c437) |

**Stripe (live):** A one-sentence heading at 32px with its second half quieter, then a grid of cards that each show a real piece of product. Colour sits at the card edges as gradient blades, cut by the corners. Card titles 26px, light.

**Jeton (live):** One service per screen: a huge word in its own colour (Add, Send, Exchange) beside a small icon tile. The words arrive one by one as you scroll.

**What the best ones do**

- **Layout.** The best ones use one big tile over a row of equal tiles (Mercury, Cursor), or an even grid broken by one standout tile (Ramp). The artefact sits in its own panel inside the tile, and the text sits beside it or under it, never on top.
- **Type size.** Section headings are about 32 to 44px regular (Mercury, Ramp, incident.io). Tile titles are about 16 to 24px, and descriptions about 13 to 16px in grey, one or two lines.
- **Spacing.** Tiles sit about 10 to 30px apart with about 22 to 33px padding inside. Heading to grid is about 60 to 75px.
- **Where decoration sits.** Colour is either a solid tile fill (Retool), inside the artefact (Mercury, incident.io), or in the links (Cursor's orange). Tiles have no borders; only the objects inside get a shadow (Ramp's card, incident.io's snippets). None of them put a gradient behind text.
- **Motion.** All six captures are still. Only Ramp hints at movement, with a raised shadow on the card tile.

**What we’ll borrow**

- Shariah Endorsement gets the full-width top tile, with its certificate as a white panel on the right.
- The other four sit in equal tiles below, each with its artefact cropped in a tinted panel, then a title and one line.
- Orange goes in one or two solid tiles or in the links, not as a wash on every card.
- 'Not sure where to start?' becomes one flat panel under the grid: question left, one button right.

## 03 · Who we work with

**The visitor asks:** Do you understand my business?

**Today:** Six tall panels from pale gold to deep rust, one open. A strong idea, but six gradients plus a shape in every panel put a lot of orange in one place.

| # | Site | What it shows | We take | Link |
|---|---|---|---|---|
| 1 | Heron AI | A split section with a tall picture on the left half, and on the right an uppercase heading over a list of eight user types where one row is open and the rest show a plus sign. | Put the six client types in a vertical list beside one large panel of flat orange shapes, with one row open at a time. | [Open on Mobbin](https://mobbin.com/sites/sections/7fb39024-7787-4326-9985-98fa69c6b46b) |
| 2 | Ploy | A heading on the left and a stack of three boxes on the right, one per customer type; the top box is open on a light blue fill with bullets and two buttons, and the other two show only the name and one short line. | Make the open client type a filled orange box with big type, and keep the closed ones as short outlined boxes under it. | [Open on Mobbin](https://mobbin.com/sites/sections/2c493008-c3a6-42fc-b5a9-ed736484cb85) |
| 3 | Spade | A small label and heading on the left third, and two square cards on the right, fintechs on light green and banks on dark green, each with a tag, title, short text, a link and a line drawing. | Give each client card one orange arc shape bleeding off its bottom corner, with the text kept to the top half. | [Open on Mobbin](https://mobbin.com/sites/sections/24be4dcb-f6d5-4d86-96fb-eac6eb912911) |
| 4 | Reducto | A centred serif heading and subline, then a row of folder-style tabs (Finance, Healthcare, Insurance, Legal) over one wide panel split into text on the left and a product table on the right. | Use one tab row of the six client types over a single panel, with an orange field on one half and plain text on the other. | [Open on Mobbin](https://mobbin.com/sites/sections/10341123-49d0-4872-826e-2e6d1aac32f8) |
| 5 | Acctual | A small coloured label, a centred two-line heading, and a 3 by 2 grid of six light grey cards, each with a small coloured icon, a name and two or three lines of text. | Show all six client types at once in a 3 by 2 grid of equal cards, with one small orange mark per card. | [Open on Mobbin](https://mobbin.com/sites/sections/854560da-d735-4f7b-929e-b75ecb4193ab) |
| 6 | Cohere | A left-aligned one-line heading with arrow buttons on the right, and a row of square photo cards, one per industry, that runs past the right edge of the page. | Swap the tall accordion for a sideways row of six even cards with arrows and a thin orange progress bar. | [Open on Mobbin](https://mobbin.com/sites/sections/67216acf-375e-430d-b218-a463f7a2613d) |

**Stripe (live):** Each segment (enterprises, startups, platforms) gets a short heading, one button and one large real story: a photo, three facts under it, and a list of more stories with a + to open.

**Jeton (live):** No audience section on the home page. Personal and Business are split in the floating menu instead.

**What the best ones do**

- **Layout.** The strongest ones show one client type open while the others stay short and readable: a list beside a big panel (Heron AI), a stack of boxes (Ploy) or tabs over a panel (Reducto). Acctual and Spade show every type at once on equal cards.
- **Type size.** Headings sit at about 30px to 48px, with Reducto at about 70px. Item names are about 20px to 28px, body about 15px to 19px, and small labels about 10px to 16px; Ploy alone pushes item names to about 70px.
- **Spacing.** Gaps between items stay small, about 6px to 24px, while the space above a section runs about 110px to 140px. Cards are padded about 23px to 30px.
- **Where decoration sits.** Colour sits in one place per section: one panel (Heron AI, Reducto), one open box (Ploy), or one icon or drawing per card (Acctual, Spade). None of them put colour or shapes behind the heading or body text.
- **Motion.** All captures are still; Cohere's arrows and progress bar show a sideways carousel, and the open rows in Heron AI and Ploy imply click to open.

**What we’ll borrow**

- One client type open at a time, the other five as short rows or tabs.
- One panel of flat orange arc shapes beside the list, while the list itself stays white.
- Item names at 24px, body at 16px, and one small label style.
- Small gaps between items and the standard 96px of white above and below the section.

## 04 · How we work

**The visitor asks:** What would working with you look like?

**Today:** The whole section is an orange gradient wash with the steps on a rising line. The wash puts every line of text on colour, and the white tags float.

| # | Site | What it shows | We take | Link |
|---|---|---|---|---|
| 1 | Runway | A heading on the left with a short line of text on the right, then one white card holding a card title, an orange button and three steps in columns on a line, each with a numbered chip, a title, two lines of text and a time estimate. | Put the steps in one white card on a single line, with a chip label and a time estimate under each step. | [Open on Mobbin](https://mobbin.com/sites/sections/bcbe23c6-95ea-467d-abc5-d913d2bc3667) |
| 2 | Zaro | A small label, a two-line heading with the second line in a lighter brown, and a tinted panel with four steps on a dotted line, then a row under a divider that says what the client keeps either way, with two buttons. | Mark the final Shariah endorsement with the one orange dot, and use a row under a divider for review and audit after launch. | [Open on Mobbin](https://mobbin.com/sites/sections/8c5f87b3-8ee0-4662-857f-ab40416365c1) |
| 3 | Ramp | Two columns on a light grey band: a two-line heading and a yellow-green video button on the left, and four numbered steps stacked on the right, each with a small boxed number, a title, one short line and a rule under it. | List all six steps as plain numbered rows on the right, with the heading and one button on the left. | [Open on Mobbin](https://mobbin.com/sites/sections/329c945f-4a02-48ca-ab03-3a668e4e4d47) |
| 4 | Kalstore | A heading, short text and an amber button on the left, and on the right a stack of tall coloured cards, one per step, each with a circled number at the top and a title and text at the bottom. | Give each step a tall card in its own shade of orange, going from light to dark down the stack toward the final endorsement. | [Open on Mobbin](https://mobbin.com/sites/sections/7b55840d-17ad-4087-938e-b2dae6ad48a5) |
| 5 | Fruitful | A rounded grey panel with a centred heading, a line with four time labels (Today, Day 1, Day 7, Life), four cards under it with the first one filled green, then a button and a small note. | Fill only the first or current step card with orange, keep the rest white, and put a short time label over each step. | [Open on Mobbin](https://mobbin.com/sites/sections/b6807166-b6b4-44f5-9040-1bfdf61ceb43) |
| 6 | Craft Agency | A label and intro paragraph at the top, then four full-width rows split by thin rules, each with a green number on the left, a large step name in the middle and a short paragraph on the right. | Set the six step names large in full-width rows, with an orange number on the left and a short paragraph on the right. | [Open on Mobbin](https://mobbin.com/sites/sections/698886b8-377c-40e9-97e1-767a59eb9f28) |

**Stripe (live):** On a navy band, a diagram of boxes joined by lines; the lines draw themselves as the band comes into view. Heading 32px with a quieter second sentence.

**Jeton (live):** A pinned sequence: a small counter (01 Account, 02, 03 …) at the top, and each step fills the screen in turn as you scroll.

**What the best ones do**

- **Layout.** Each one puts every step in the same fixed slot, either columns on a line (Runway, Zaro, Fruitful) or stacked rows and cards next to a short heading block (Ramp, Kalstore, Craft Agency). Every step has the same parts in the same order: number, name, short text.
- **Type size.** Section headings sit at about 35px to 47px, with Runway at about 58px. Step names are about 16px to 20px in the column and list layouts, and about 35px to 48px where each step gets a full card or row (Kalstore, Craft Agency); step text stays at about 14px to 17px.
- **Spacing.** Steps sit about 315px to 400px apart in a row and about 124px to 200px apart when stacked. Panels and cards carry about 30px to 62px of inner padding.
- **Where decoration sits.** Colour marks one thing only: the current step (Runway, Fruitful), the last step (Zaro's orange dot), one button (Ramp), or the numbers (Craft Agency). None put shapes behind the step text, and each keeps to one accent hue.
- **Motion.** All captures are still; Runway's half-dark line implies progress, and Kalstore's cut-off card shows the stack continues on scroll.

**What we’ll borrow**

- One fixed slot for all six steps: number, name, one or two lines of text.
- One orange marker for the final Shariah endorsement, with plain dots or squares for the other five.
- A separate row under a divider for review and audit after launch.
- Step names at 24px in a row layout, or 32px if each step gets its own full-width row.

## 05 · Why Masryef

**The visitor asks:** Why you and not another adviser?

**Today:** A white card and an orange gradient card side by side, then three facts under small arcs. The orange card's ring and corner shape crowd its text.

| # | Site | What it shows | We take | Link |
|---|---|---|---|---|
| 1 | V7 | Two equal panels side by side: 'Before' with a grey headline over a black panel, and 'With V7' with a dark headline over an orange panel, each holding four short points as small cards in a 2 by 2 grid. | An orange panel for the Masryef way next to a dark panel for the usual way, with the points set as small cards inside each. | [Open on Mobbin](https://mobbin.com/sites/sections/17e4b22d-7c8d-45ff-a87c-47b61b089da6) |
| 2 | Zaro | A centred statement in two tones, then 'Before' and 'With Zaro' columns, each with a large headline and a coloured panel holding three stacked cards that line up row by row. | Three paired cards (too late and digital-first, fragmented and holistic, static and dynamic) at the same height on both sides, so each pair reads straight across. | [Open on Mobbin](https://mobbin.com/sites/sections/c0ae2a9c-2077-43e1-8054-390c0a670de7) |
| 3 | Ploy | A pill label on the left, a very large headline and short paragraph on the right, then a two-column table of 'Your website today' against 'Your website on Ploy', six rows each with a bold line and a grey line under it. | A plain two-column table with a small round arrow on the middle line and a faint orange tint on the Masryef column only. | [Open on Mobbin](https://mobbin.com/sites/sections/9138eef2-4217-4b65-bdac-b9f7909c6d40) |
| 4 | Humble | A centred pill label, headline and paragraph, then a comparison table where the Humble column is a solid orange band that rises above the table with the logo, set against three grey columns. | One solid orange column for the Masryef way that rises above the table, so orange marks the answer and nothing else. | [Open on Mobbin](https://mobbin.com/sites/sections/1fec47d5-1742-48f1-a207-e43f3d5c2d37) |
| 5 | incident.io | A centred serif headline and subline, then two equal beige cards, 'The PagerDuty way' and 'The incident.io way', each with a title, one sentence and a small picture. | A simple drawing in each card, with scattered shapes for 'fragmented' and shapes joined on one line for 'holistic', cut from the orange arc. | [Open on Mobbin](https://mobbin.com/sites/sections/b62e6475-4e85-4571-a9ff-e61cada4635d) |
| 6 | Zipline | A wide dark green panel with rounded corners and three facts in a row, each a very large figure with a bold label and two lines of text, split by thin vertical rules. | The three Masryef facts in one row with thin rules between them, figures large and labels short; Zipline also sets words ('1 minute', '10x faster') at figure size. | [Open on Mobbin](https://mobbin.com/sites/sections/6e233999-9583-4e82-b105-04aa479c985d) |

**Stripe (live):** Three equal columns, each with a small line icon, a lead-in in a heavier weight, one sentence and a text link. No cards and no fills.

**Jeton (live):** Short questions answered in one line each (Contactless payments? Sure.), centred, in large orange type on white.

**What the best ones do**

- **Layout.** V7, Zaro, Ploy and incident.io put the two ways side by side at equal width, with the same number of points on each side. Zipline puts its three facts in one row inside one panel.
- **Type size.** Comparison headlines run about 32 to 43px at regular or medium weight, and Ploy goes to about 84px for a single statement. Point text is about 15 to 18px, small labels 13 to 14px, and Zipline's figures about 72px.
- **Spacing.** Panels and cards are 560 to 650px wide each and sit 13 to 23px apart. There is about 65 to 90px between a headline and its panel, and 100 to 150px above the section.
- **Where decoration sits.** Colour sits inside the panel or column for the new way (V7 orange, Zaro lilac, Humble orange), and the old way is grey, khaki or black. None of the six put colour behind the headlines or scatter shapes around the text.
- **Motion.** All six captures are still. None shows a carousel, ticker or hover state.

**What we’ll borrow**

- One orange panel for the Masryef way beside a grey or navy panel for the usual way, at equal width.
- Three paired points at the same height on both sides: too late and digital-first, fragmented and holistic, static and dynamic.
- Usual-way title in grey and Masryef-way title in navy, both at 32px.
- The three facts in one row with thin rules between them, figures at 48px.

## 06 · Impact and reach

**The visitor asks:** Can you prove it?

**Today:** A map tile, four number cards with dot pictures, and an orange gradient band for RM 15bn+. Five different number styles in one section.

| # | Site | What it shows | We take | Link |
|---|---|---|---|---|
| 1 | Zipline | An eyebrow and a wide headline, then a large beige panel with three stacked figures on the left and a world map on the right with red square pins and labels, then a row of four smaller facts under the panel. | Figures stacked on the left and a map on the right inside one panel, with each office as a small orange square on a leader line with its city name. | [Open on Mobbin](https://mobbin.com/sites/sections/36469115-cc4f-4511-bfe2-5ba65b31f0ec) |
| 2 | Cloudflare | A centred headline and one line of text, a globe drawn in orange dots with round orange pins and one boxed 'HQ' callout, then a 3-column grid of office names and addresses. | A map drawn in small orange dots with round orange pins for the three offices, one short callout for Kuala Lumpur, and the office list in a thin-ruled grid under it. | [Open on Mobbin](https://mobbin.com/sites/sections/4a3af847-6d8c-4930-b00d-04ff8d11c2cd) |
| 3 | Sana | A full-width blue field split into a 3 by 2 grid by thin light lines, with a figure at the top of each cell and a short label at the bottom. | Six figures in a 3 by 2 grid with hairline rules, figure at the top and label at the bottom of each cell, on one flat orange field. | [Open on Mobbin](https://mobbin.com/sites/sections/6ab74ca3-c6b1-4b6c-b10b-a7ee6050158c) |
| 4 | Aave | A centred headline, two lines of text and two buttons, then six pale grey tiles in a 3 by 2 grid, each with a small icon, a figure and one line of text. | A tight 3 by 2 block of six tiles with even 24px gaps and one line of plain text under each figure, with a small orange arc mark in place of the icon. | [Open on Mobbin](https://mobbin.com/sites/sections/fd814c66-d371-40ae-939e-4f574df586f2) |
| 5 | Robot.com | A grid of rounded cream tiles: a large tile on the left with the section headline, three figure tiles on the right, and one black tile with a white dot drawing in the fourth slot. | Put the office map in one tile of the figures grid, so the map and the six figures share one block. | [Open on Mobbin](https://mobbin.com/sites/sections/f85060f2-e490-4793-b11f-86d41a6a2cd0) |
| 6 | Altitude | Three columns under a full-width rule: a section name on the left, three large figures in the middle each on its own row with a small label beside it and a rule under it, and body text on the right. | Large navy figures in rows with a thin rule under each and the label set small beside the figure. | [Open on Mobbin](https://mobbin.com/sites/sections/5978c7c4-7d0d-4bab-a275-7314cfd15f5c) |

**Stripe (live):** On a navy band, four figures in a row between thin rules: 48px light figures and 14px labels. The first is white and the rest quieter, so the eye reads one at a time.

**Jeton (live):** One number as a statement: 1 million users, plus you. About 155px, centred, in the brand orange on white.

**What the best ones do**

- **Layout.** Zipline and Cloudflare keep the map and the figures in one block, with figures or an office list beside or under the map. Sana, Aave and Robot.com hold their figures in a fixed grid, so each one gets the same box.
- **Type size.** Large figures run about 37 to 65px, with Zipline's stacked figures at about 43px and Robot.com's at about 55px. Labels stay small at about 13 to 16px, and headlines sit between about 39 and 72px.
- **Spacing.** Tiles sit either close (7 to 24px gaps) or touch with hairline rules between them, and cells are tall: Sana leaves about 270px between figure and label. There is about 95 to 140px between the headline and the figures.
- **Where decoration sits.** Colour sits in one place: on the map pins and labels (Zipline red, Cloudflare orange) or as the whole field (Sana blue). The figures stay black or white in all six, and none scatter shapes around them.
- **Motion.** All six captures are still. None shows figures counting up, a turning globe or hover states.

**What we’ll borrow**

- Map and figures in one block, with the three offices as orange pins and city labels.
- Six figures in a 3 by 2 grid with hairline rules or even 24px gaps: figures at 48px in navy, RM 15bn+ alone at 96px, labels at 14px.
- Orange only on the pins and the map dots, or as one flat field, never on the figures.
- Tall empty space inside each cell in place of extra ornaments.

## 07 · Awards

**The visitor asks:** Who else says you are good?

**Today:** A peach panel with a big 6 in laurels, an award list and a photo that follows the pointer. The big arcs in the corner sit under the copy column.

| # | Site | What it shows | We take | Link |
|---|---|---|---|---|
| 1 | Büro | A white table of awards with a giant count at the top left, two narrow columns of intro text at the top right, then rows of year, contest, distinction and project in four columns. | Masryef takes the table with the year shown once per group, award name and programme in fixed columns on thin rules, and one large figure for the total. | [Open on Mobbin](https://mobbin.com/sites/sections/70c3a42f-4d7d-4142-b657-5d512360f7f5) |
| 2 | Mews | Five award columns in one row on white, each with the badge image on top, the award name in bold under it, and a row of year chips for every year that award was won. | Masryef takes the year chips under one award name, so a back-to-back win shows as one item with two or three years instead of repeated rows. | [Open on Mobbin](https://mobbin.com/sites/sections/f7142163-10b9-4240-965f-838853100c8b) |
| 3 | MindMarket | A two-column list of sector names on a cream background, each row ending in a small arrow, with one row in its hover state: the row turns white and a tilted photo appears over its right end. | Masryef takes the hover state: a plain text row that fills on hover and shows a tilted photo of that award, so photos stay hidden until someone points at a row. | [Open on Mobbin](https://mobbin.com/sites/sections/97ddd86e-d36f-426a-81b3-d1d138dc8bdc) |
| 4 | Hims | A heading on the left with two lines of intro on the right, then three grey cards, each with a small year chip, a two or three line award title, and a pale lilac panel holding the award logo. | Masryef takes the card order of year chip, title, then a framed image panel, with the accent colour kept to the chip and the panel behind the award photo. | [Open on Mobbin](https://mobbin.com/sites/sections/c30e9ea3-98bc-4f93-9620-0171ac97cbc5) |
| 5 | Revolut | A centred heading and short intro over a three by two grid of cards, one per year, where the top of each card is a solid colour block with the year set very large. | Masryef takes the year as a large numeral on a solid colour block, using orange tints for 2024, 2025 and 2026 so the three years read at a glance. | [Open on Mobbin](https://mobbin.com/sites/sections/fe2855ba-d425-4440-aae5-2309ce937cf5) |
| 6 | Ragged Edge | A large two-line heading across the top, then a single list of awards in the right half, each entry with the award name in bold, the projects in a serif line under it, and the year at the far right. | Masryef takes the entry format of award name, programme line under it and year at the right edge, with the list held to the right half and open space on the left. | [Open on Mobbin](https://mobbin.com/sites/sections/145b0e1c-3e0d-4565-b3d8-e82646927497) |

**Stripe (live):** Customer stories as a row of tall image cards, each with a logo, a short line and a link; arrow buttons move the row.

**Jeton (live):** Testimonials as short cards over one large photo, each with a name and a coloured initial. No awards list.

**What the best ones do**

- **Layout.** Each award gets one row or one card, with the year in a fixed spot: its own column (Büro, Ragged Edge) or a chip (Mews, Hims). Photos sit in a frame of their own or appear on hover (MindMarket), never behind the award names.
- **Type size.** Award names run about 16 to 28px, and headings about 48px (Hims) to 72px (Ragged Edge). When the year or count is the main element it goes very large: about 76px in Revolut's colour blocks and figures about 200px tall at Büro.
- **Spacing.** Rows sit about 53 to 75px apart on thin rules. Cards keep 16 to 30px gaps, and every section leaves at least 45px, often 80 to 110px, between its heading and the awards.
- **Where decoration sits.** Colour sits in one place per section: a chip, a year block, a logo panel, a hover fill, or one flat background (Ragged Edge). None of them scatters shapes between rows or puts a gradient behind the award names.
- **Motion.** Only MindMarket shows motion, a hover state where the row turns white and a tilted photo appears; the other five captures are still.

**What we’ll borrow**

- One row per award on thin rules, with the year in a fixed column or chip.
- Back-to-back wins merged into one item with two or three year chips.
- Award photos hidden until hover, then one tilted photo beside the row.
- Orange in one place only, such as the year block or the year chip.

## 08 · FAQ

**The visitor asks:** I still have a question.

**Today:** Topic chips, a chat-style answer, question pills in loose rows, and an orange Ask a Shariah advisor card. The pills read as scattered.

| # | Site | What it shows | We take | Link |
|---|---|---|---|---|
| 1 | Superpower | A centred heading with a row of pill tabs under it, one per topic, then the chosen topic's name and question count on the left and its accordion on the right, with the first question open. | Masryef takes the pill tabs for its five topics, with the topic name and count on the left, the questions on the right, and orange kept to the count and the open icon. | [Open on Mobbin](https://mobbin.com/sites/sections/c0a3a641-da17-4002-8d69-20ffd0f9a374) |
| 2 | Altitude | A two-column FAQ on white: the heading, a two-line 'Still got questions?' note and an outline 'Get in touch' button on the left, and an accordion of five questions on the right with the first one open. | Masryef takes the split: a short heading and one contact line with a button on the left, and only the questions on the right. | [Open on Mobbin](https://mobbin.com/sites/sections/17e2dea2-6d10-44f8-b7fd-f11dc717ffd4) |
| 3 | Fiasco | A light two-line heading on the left and an accordion on the right; the open answer ends with a small round photo, a first name and an email link for the person to contact. | Masryef takes the named contact inside an answer: a small photo, name and email of a Shariah advisor right under the text that raises the question. | [Open on Mobbin](https://mobbin.com/sites/sections/2de9e891-6d2b-4142-a089-d499cfd54521) |
| 4 | Lemon Squeezy | A small coloured eyebrow and a three-line heading on the left, a grey intro paragraph on the right, then a full-width list of numbered questions below. | Masryef takes the tall question rows with small numbers in the accent colour, and a short intro set beside the heading instead of under it. | [Open on Mobbin](https://mobbin.com/sites/sections/754ee4d4-3a41-4292-a2f6-c4d834d20e4b) |
| 5 | Sketch | A three by two grid of grey cards, one per topic, each with a bold topic name, an arrow and three linked questions; the sixth slot is a dark contact card with a 'Contact us' button. | Masryef takes the contact card as one tile inside the topic grid, with a single orange shape cropped by its corner and a full-width button at the bottom. | [Open on Mobbin](https://mobbin.com/sites/sections/bbca5e2f-31ab-4cd5-ad88-977dd43bef77) |
| 6 | Kajabi | The end of a ruled FAQ list, followed by a wide light grey card with three overlapping round photos, the line 'Still have questions?', an email line and a dark 'Get in Touch' button, all centred. | Masryef takes the overlapping advisor photos above a short question and one button, in place of the chat-style box. | [Open on Mobbin](https://mobbin.com/sites/sections/93c2b4c3-51d7-485a-ad79-2909c292f801) |

**Stripe (live):** No FAQ on the home page. Its nearest pattern is the row list: one line per item on thin rules, with a small + button at the right to open it.

**Jeton (live):** Questions go to a chat button that floats in the bottom right corner of every screen.

**What the best ones do**

- **Layout.** Most put the heading or topic name in a left column and the questions on the right (Superpower, Altitude, Fiasco), and split topics into tabs or cards (Superpower, Sketch). The contact offer sits in the left column, in its own card after the list, or as one tile of the grid.
- **Type size.** Headings run about 42 to 54px in a regular or light weight, and Altitude goes down to 28px. Questions are about 15 to 24px, answers about 15 to 18px in grey.
- **Spacing.** Question rows sit about 60 to 105px apart on thin rules. Where the heading sits above the list, about 130 to 200px separates them.
- **Where decoration sits.** Accent colour stays small: a count, a number, an open icon, an eyebrow. The one larger shape is cropped inside the contact card (Sketch), and apart from one even tint across the whole section (Lemon Squeezy), nothing coloured sits behind the questions.
- **Motion.** All six captures are still; the only state shown is an open question with its minus or close icon.

**What we’ll borrow**

- Pill tabs for the five topics, with the topic name and count on the left and its questions on the right.
- Plain rows on thin rules, questions at 20px, and orange only on the open icon and small numbers.
- An 'Ask a Shariah advisor' card with one button in place of the chat styling (advisor photos only if Masryef can supply them).
- One orange shape cut from the logo arc, cropped by that card's corner and used nowhere else in the section.

## 09 · Contact

**The visitor asks:** How do I start?

**Today:** An orange gradient wash with a horizon globe, a white form card, office clocks and chips. The wash sits behind every line of text.

| # | Site | What it shows | We take | Link |
|---|---|---|---|---|
| 1 | Jasper | Two columns: a big navy serif headline with a short bullet list on the left, and the form in a pale peach box on the right. | A flat pale orange box behind the form, with navy type and white fields, and plain white behind the headline. | [Open on Mobbin](https://mobbin.com/sites/sections/dc8de370-bc88-4d86-9db3-93ba09af0b30) |
| 2 | Robot.com | A headline and four short points on the left, centred against a rounded grey form card on the right that asks "What's your primary goal?" with two pill buttons. | Put the "what are you working on?" chips inside the form as outlined pills, just above the send button. | [Open on Mobbin](https://mobbin.com/sites/sections/d72d39a9-65f4-47a1-bd64-faf51e27af8b) |
| 3 | Vercel | A box drawn in thin grey lines and split into two equal halves: headline, proof numbers and a quote in pale grey cells on the left, a labelled form on white on the right. | Use thin navy lines to split the left half into cells, one per office, in place of gradients or loose shapes. | [Open on Mobbin](https://mobbin.com/sites/sections/03eb69bc-6e85-4c07-91d1-38e44fe1e104) |
| 4 | Jeton | A white contact panel sits on the right over the darkened home page, with a title, four tinted fields, and a full-width orange-red Send button at the bottom. | Borderless fields with a very light orange tint, and a full-width orange send button. | [Open on Mobbin](https://mobbin.com/sites/sections/a88761d5-7a05-4341-af7e-a0e428183a20) |
| 5 | Instrument | A full orange-yellow section: a huge centred "Contact Us", a row of three dark pill buttons for the kind of enquiry, a wide photo, then two offices with their local time. | Put the local time next to each city name, at the same size as the city, in a lighter colour. | [Open on Mobbin](https://mobbin.com/sites/sections/ed75584c-e262-4a42-8477-056273e59bb9) |
| 6 | Pentagram | A white page with a small "Contact" heading, two large photo blocks side by side, and under each photo the city, its local time, contact details and a short note about the building. | Give each office the same block: city, local time in grey at the same size, then phone, email and address in small type. | [Open on Mobbin](https://mobbin.com/sites/sections/1046fdf6-61e6-4987-be32-89316b8e2515) |

**Stripe (live):** Ready to get started? as a short block: 32px heading, one line, two buttons, and two small columns (pricing, start building) with icons and links.

**Jeton (live):** The closing call to action fills one colour field: a 72px line, one sentence and one white button.

**What the best ones do**

- **Layout.** The strongest ones use two columns of about equal width: the headline on the left and the form in its own box on the right. Offices sit in a row of their own, one equal block per city, with the city name large and the local time next to it.
- **Type size.** Headlines run from about 32px (Vercel) to about 76px (Jasper), with Instrument's 180px as the loud outlier. Body text, labels and fields sit at 14px to 16px, and city names at about 24px to 32px.
- **Spacing.** The form box is about 630px to 700px wide with about 28px to 54px of padding inside. Fields are about 39px to 45px tall with 10px to 24px between them, and Jasper leaves about 130px between headline and form.
- **Where decoration sits.** Colour sits in one flat field: behind the form (Jasper's peach box, Jeton's tinted fields) or across the whole section (Instrument). None of them put gradients, shapes or tints behind the headline or over the fields.
- **Motion.** All captures are still. Jeton's panel over a darkened page suggests it slides in, and the local times at Instrument and Pentagram suggest a live clock.

**What we’ll borrow**

- One flat sand box behind the form, white fields, and a full-width send button.
- The "what are you working on?" chips as outlined pills inside the form, above the send button.
- Three equal office blocks: city at 24px, local time beside it in a lighter colour, then the phone number in small type.
- Plain white behind the headline, with nothing else around it.

## 10 · Footer

**The visitor asks:** Where are the details?

**Today:** A closing line beside a half sun of rings, then link columns and the offices. The dotted maps at the top corners float.

| # | Site | What it shows | We take | Link |
|---|---|---|---|---|
| 1 | Notion | A short centred closing block ("Let's talk", one line, one button), a thin rule, the logo on the left with five link columns, and a bottom row with a language menu, cookie settings, copyright and social icons. | The closing block kept to one headline, one line and one button, and a language menu with a globe icon at the start of the bottom row. | [Open on Mobbin](https://mobbin.com/sites/sections/8abed1a3-73c3-46af-a057-9e45bf8840bf) |
| 2 | folk | A centred two-line closing line with a black pill button, then two overlapping half circles in pale peach and yellow with a small black dot, then a heavy black rule and a white footer with logo and five link columns. | A small group of half circles cut from the orange arc, centred under the "Let's talk" button, as the only shape in the closing block. | [Open on Mobbin](https://mobbin.com/sites/sections/6cdb722a-cc4b-4bb1-b145-fda8d84b88f1) |
| 3 | Mother Design | The company name set as a huge wordmark across the full width, then a thin black rule, with offices and their local time in columns on the left and an email signup on the right, behind a vertical rule. | Set "Masryef" very large across the full width, with the three offices and their local time in columns right under it. | [Open on Mobbin](https://mobbin.com/sites/sections/23a43fc2-e616-4b49-945c-4a0dd97df268) |
| 4 | United Carriers | A white footer in bands split by thin rules: tagline, link columns and a payments note, a line of industry names, a block with head office, email, hotline, hours and a dotted world map, a legal row, then a dotted wordmark. | Small uppercase labels ("Head office", "Hotline", "Office hours") over each company detail, with a dotted map marking the three offices. | [Open on Mobbin](https://mobbin.com/sites/sections/59327bcc-6028-4dbc-9beb-3ba7cc935191) |
| 5 | Visitors | A short footer, with a grey blurb, status and copyright on the left and three link columns on the right, above two large lavender arcs cut flat by the bottom of the page. | End the page with the logo's orange arc, large and centred, in two tints of orange, cut off by the bottom edge and clear of all text. | [Open on Mobbin](https://mobbin.com/sites/sections/17c6b36b-7e35-4efa-8000-9c5fdf472dc3) |
| 6 | TravelPerk | The whole footer is one bright lime field: eight link columns in two rows, a huge black wordmark with the logo mark, and one row of legal links. | One flat orange field for the whole footer, with only navy type and the wordmark on it. | [Open on Mobbin](https://mobbin.com/sites/sections/338aab87-bc64-496c-9ab5-a716e5da4f2f) |

**Stripe (live):** Many link columns at 14px on a very pale grey, with small column headings. Quiet and dense.

**Jeton (live):** The wordmark set huge across the full width, with the link columns and legal text above it, all in the brand orange.

**What the best ones do**

- **Layout.** The best ones stack three bands: a short closing block, a brand moment (wordmark, arcs or half circles), and the links and company details, split by thin rules. Offices, when shown, sit in equal columns (Mother Design) or in a labelled details block (United Carriers).
- **Type size.** Closing headlines are about 38px to 44px. Links and details sit at 13px to 16px, with small labels at about 10px. Wordmarks run very large, with letters about 170px to 220px tall across the full width.
- **Spacing.** About 50px to 120px of white around the closing button, about 50px to 72px from each rule to the columns, and links about 23px to 30px apart. Side margins range from about 19px (Mother Design) to about 100px (TravelPerk).
- **Where decoration sits.** Decoration gets its own band: under the call to action (folk), at the very bottom (Visitors, United Carriers), or as the wordmark (Mother Design, TravelPerk). It never sits behind links, addresses or legal text.
- **Motion.** All captures are still. Only United Carriers suggests motion, with a line of industry names cut off at both edges like a ticker.

**What we’ll borrow**

- A short closing block: "Your journey in Islamic finance begins here.", one line and one "Let's talk" button.
- One shape from the orange arc as the brand moment, in its own band and clear of text.
- Three offices in equal columns with small labels, and the language switch at the start of the bottom row.
- Thin hairlines between bands in place of tinted washes.
