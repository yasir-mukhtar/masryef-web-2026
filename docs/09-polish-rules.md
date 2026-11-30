# 09 · Polish rules: one page, fixed before any section is built

Skin B had good structure and content, but each section had picked its own sizes, its own washes and its own floating shapes, so the page looked unfinished. These rules fix the numbers first. Every section is rebuilt on them, one at a time, starting with the hero. They come from the benchmark in [08](08-polish-benchmark.md): 66 Mobbin references plus the live stripe.com and jeton.com pages.

In code: [`src/styles/polish.css`](../src/styles/polish.css). Sections built on these rules are shown at `/polish/` (kept out of search) until the client approves them; the live home page does not change until then. Once approved, these numbers replace the ones in [DESIGN.md](../DESIGN.md).

## Type

One family, Inter Tight. Two weights: 400 for reading, 500 for everything else. Nine sizes and nothing in between. The bigger the type, the tighter the tracking.

| Name | Desktop | Phone | Line height | Tracking | Used for |
|---|---|---|---|---|---|
| Figure | 96px | 56px | 1.0 | -0.025em | One big number per section at most (RM 15bn+), or one stacked block of up to three figure rows on hairlines (About, Our story) |
| Display | 76px | 44px | 1.0 | -0.02em | The hero headline only |
| Heading | 48px | 34px | 1.08 | -0.015em | One per section |
| Title L | 32px | 26px | 1.15 | -0.01em | Panel titles, statements, closing lines |
| Title | 24px | 20px | 1.25 | -0.01em | Card titles, step names, award names |
| Lede | 20px | 18px | 1.5 | -0.005em | The line under a heading, in slate |
| Body | 16px | 16px | 26px | 0 | All running text, at most 65 characters a line |
| Small | 14px | 14px | 20px | 0 | Buttons (medium), chips, labels, captions, menu |
| Micro | 12px | 12px | 16px | +0.01em | Pin tags and small tags only |

- Headings were 60px; they are now 48px, which is where Stripe and most of the references sit (32px to 48px).
- No small label above a heading. The heading carries the section.
- Numbers (01, 02) only where the order matters: the six steps of How we work.
- One named exception to "one Heading per section": the Academy's trainers (docs/15, section 4), whose four names are set at Heading size but lighter (weight 400), because the names are that section's focal point. Not to be copied elsewhere.

## Spacing

The 8px scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. No other values.

| Distance | Desktop | Phone |
|---|---|---|
| Above and below every section | 96px | 64px |
| Heading to lede | 24px | 16px |
| Section head to its content | 64px | 40px |
| Lede to buttons | 40px | 32px |
| Between cards | 24px | 16px |
| Inside a card | 32px | 24px |
| Closest a shape may come to text, a button or a form | 48px | 32px |

The content column is 1200px with 120px side margins at 1440 and 20px on phones. Space above a heading is always at least twice the space below it.

## Colour

The page is white, always. Orange is for shapes, small markers and focus, never for running text.

| Name | Value | Role |
|---|---|---|
| White | #FFFFFF | The page |
| Ink | #0B1838 | Headings, body, the primary button |
| Slate | #3C4560 | Ledes and descriptions (9.9:1 on white) |
| Mist | #5F6880 | Captions, and the quieter second line of a two-tone heading (About: Registered) (5.6:1 on white) |
| Hairline | #ECE5DE | Card edges and rules at rest |
| Hairline strong | #D9CEC3 | Input edges, hover edges |
| Sand | #FFF6EE | The one tint: behind artefacts, the form box, hover washes |
| Peach | #FFE3C8 | Soft shapes, the outer arc |
| Gold | #FFC46B | The light end of the sunrise |
| Logo orange | #F49830 | The logo's arc, the main shape |
| Tangerine | #F47B20 | Focus rings, pins, the deep end of the sunrise |
| Rust | #B3410E | The only orange for words (5.7:1 on white) |
| Sky | #709CD0 | Light blue, the logo wordmark's blue: shapes and markers on the Shariah side (designer's decision, 1 November), and the logo's own name (designer's decision, 5 November) |
| Sky ink | #3D6AA3 | Blue for words (5.5:1 on white) |
| Sky word | #6A96CB | The logo's blue for one large word, 24px and up, a touch deeper than Sky so it passes 3:1 on white (3.07:1); never lighter. On the Expertise page it is the headline's "certificate.", and on the About page the leaders' monogram initials under the orange arc (designer's decision, 5 November: the pages carry the logo's blue as an accent) |
| Sky tint | #EEF4FB | Behind Shariah artefacts, the way Sand sits behind the rest |

- One gradient, the sunrise (gold, logo orange, tangerine), and only inside a crisp shape or a field. No radial glows, no blurred blobs, no gradient text.
- Type on an orange field is ink.
- Orange is the focal point colour and blue the softer accent (designer's decision, 5 November): what a section is about takes orange (the hero's arc, the firsts' "First", the path's endorsement, the Fast-Track field) and blue supports it (the headline's "certificate.", the recognition tags, the steps that lead up, the ticks). Where a section pairs the brand line's two halves, orange takes "Business savvy" and blue "Shariah ready", the way the logo pairs an orange arc with a blue name. A page carries both. Light blue never fills a field, and the sunrise stays the only gradient.
- The logo itself shows its own two colours on every page: the orange arc over the name in light blue (`public/icons/masryef-logo.svg`; designer's decision, 5 November, replacing the navy name).
- At most two full orange fields on the whole page, never in neighbouring sections.
- Only things that float cast a shadow, and it is warm: `0 12px 32px rgba(120, 60, 10, 0.12)`. Cards at rest are flat with a hairline.

## Corners

Three sizes: 12px (inputs, small images, menus), 24px (cards, fields, large images), and full pills (buttons, chips, tags, pins).

## Shapes: where they may go

**The one shape is the logo's arc**: a lens between two circles, thick in the middle and pointed at both ends. It opens downwards like the logo, or it lies on the edge of the circle it belongs to (the globe). Its family: the arc repeated outwards in lighter steps, the full circle it comes from (the globe, the sun), and the globe's dots.

Retired: loose rings, arcs with round ends, quarter discs, pills and striped discs used as ornaments, and loose dot clusters.

1. **Anchored.** Every shape touches an edge and is cut by it (the section's edge, a card's or field's edge), or it lies on the picture it belongs to. Nothing floats in open space.
2. **Clear.** No shape within 48px (32px on phones) of text, a button or a form. Never behind text.
3. **One group per section.** One arc group (an arc and its lighter echoes, with its circle), plus small markers of 16px or less used as bullets or pins.
4. **Big or small, nothing in between.** A shape is either large (at least 40% of the section's height) or a small marker.
5. **Flat.** One colour or the sunrise gradient, crisp edges, no blur and no glow.

**One exception, the logo lockup** (Expertise hero, docs/13): the logo's arc over a line of type, in the logo's own proportions (about five times as wide as it is tall, spanning the words). It belongs to the type it stands over, the way the logo's arc belongs to the name, so it may float above that type and sit between the size steps. On the Expertise hero it is engraved: the crescent drawn as fine arcs of circles that all pass through its two tips (one strong outer route, hairlines inside, each a step lighter, in the sunrise) over a faint flat tint of the crescent, 12% of its width thick in the middle so the engraving has room. A hero only, and once per page.

## Motion

- **One moment per section,** written for that section. Not the same fade on every section.
- **Readable first.** Text is never hidden waiting for a scroll. Only the hero's opening holds the headline back, for under a second, and only when the script runs.
- **Two curves.** Arrive: `cubic-bezier(0.16, 1, 0.3, 1)`. Draw: `cubic-bezier(0.65, 0, 0.35, 1)`. Nothing overshoots or bounces.
- **Durations.** Press 120ms, hover 200ms, open and close 300ms, entrances 700ms, an arc drawing 1200ms. Slow loops take 20 seconds or more and stop off screen.
- **Stagger** 60ms to 120ms per item, at most six items.
- **Headings do not animate,** except the hero headline (line by line).
- **Scroll.** Shapes may drift up to 24px with the scroll. Text never moves with the scroll.
- **Hover.** Links: the logo's arc rises under them. Buttons: the sunrise rises inside the primary button; the outline button fills white. Cards: the edge darkens; no lift.
- **Reduced motion:** everything in its final state, nothing loops.

## One page, one action

Every section answers one visitor question, in the order a buyer asks them. One primary button per screen, and it always says Let’s talk.
