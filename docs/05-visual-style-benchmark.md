# 05 · Visual style benchmark and hi-fi v2

The feedback on the first hi-fi design was: the direction is right, but the taste is sloppy. Play it safe, start fresh, and don't use broken white. This page records what we measured, what we learned and the rules the second version (v2) is built on. The visual version is on the Figma pages **06 Visual style benchmark** and **07 Hi-fi v2**.

## What we did

1. **Picked sites with the vibe we want.** These are the client's three references (Stripe, Jeton, Craft), five finance brands with a related feel (Brex, Payoneer, Monzo, Mercury, Ramp) and one Islamic finance brand (Wahed). Plaid, Airwallex and Modern Treasury were measured too.
2. **Measured them instead of eyeballing them.** A script opened each home page at desktop size (1440px) and recorded every text size, weight and colour, the button and card shapes, the spacing between sections, and how much of the page is white, dark or accent colour.
3. **Added six Mobbin references** for single sections (map, numbers, hero, call to action).
4. **Measured our own v1 the same way**, so the comparison is fair.

## The references

| Site | Why it's here | Type | Main colours | Corners | Accent share |
|---|---|---|---|---|---|
| [Stripe](https://stripe.com) | Client reference | Söhne, Light (300) · H1 48 · H2 32–56 | Navy ink `#061B31`, slate body `#50617A`, accent `#533AFD` | 4–6px | 9.6% |
| [Jeton](https://www.jeton.com) | Client reference | Sequel Sans 450–500 · display 72–155 | Red-orange `#F73B20` on white | 16–24px | 23.5% |
| [Craft](https://itscraft.com) | Client reference | ABC Arizona Flare 300–400 (semi-serif) | Deep green `#1D3023`, warm paper `#EAE6DF` | 4–8px | 5% |
| [Brex](https://www.brex.com) | Closest palette: white, near-black, orange | Inter 500 · H1 72 · H2 48 | Ink `#15191E`, orange `#FF3D00` | 8–12px | 3.1% |
| [Payoneer](https://www.payoneer.com) | Finance, dark/white rhythm | Avenir Next 400–500 · H1 56 · H2 48 | Ink `#15151B`, purple `#46319B` | pill / 12–16px | 5.5% |
| [Monzo](https://monzo.com) | Navy + warm accent | Monzo Sans 700–800 · H2 39–49 | Navy `#091723`, coral `#FF4F40` | pill / 32–64px | 8.3% |
| [Mercury](https://mercury.com) | Night mood done quietly | Arcadia 360–480 · H1 49–65 | Dark `#171721`, text `#EDEDF3` | pill / 12px | 0.1% |
| [Ramp](https://ramp.com) | Discipline | Lausanne, one weight (400) · H1 64 · H2 40–48 | Ink `#0C0A08`, lime `#EFF02A` | 6–16px | 0.4% |
| [Wahed](https://wahed.com) | Islamic finance, modern | URW Geometric 600 · H1 72 · H2 48–60 | Ink `#242424`, white | pill / 16–24px | 0.5% |

Craft's warm paper background is exactly the "broken white" we were asked to avoid, so we took its typography lessons and not its background.

## By the numbers

| | White area | Accent area | Dark area | Text sizes | Headline weight | Corners (button / card) |
|---|---|---|---|---|---|---|
| Stripe | 56% | 9.6% | 18% | 9 | 300 | 4 / 6 |
| Brex | 45% | 3.1% | 22% | 8 | 500 | 8–10 / 12 |
| Payoneer | 31% | 5.5% | 28% | 11 | 400–500 | pill / 12–16 |
| Monzo | 47% | 8.3% | 19% | 9 | 700–800 | pill / 32–64 |
| Mercury | 2% | 0.1% | 73% | 10 | 480 | pill / 12 |
| Ramp | 64% | 0.4% | 12% | 10 | 400 | 6–8 / 12–16 |
| Wahed | 73% | 0.5% | 8% | 9 | 600 | pill / 16–24 |
| **Masryef v1** | **3%** (plus 28% cream) | **21%** | **38%** | **16** | **600** | **pill / 14–44** |
| **Masryef v2** | **64%** | **0.6%** | **32%** | **7** | **400** | **8 / 12** |

"White area" is the share of the full-page screenshot that is pure or near-pure white; "accent area" is strongly coloured pixels. Mercury is a dark-mode site, which is why its white share is low.

In short, v1 had almost no white, four to seven times the usual amount of accent colour, nearly twice as many text sizes, and corners much rounder than any finance reference.

## What makes them good

1. **Pure white does the heavy lifting.** Most references are 45–73% white. Sections are separated by space and thin lines, not by tinted backgrounds.
2. **One accent, used rarely.** The accent marks what to do next: the main button and a few key numbers. Brex's orange covers 3% of the page. Used as wallpaper, an accent stops meaning anything.
3. **Ink is a colour.** Headings are navy or a tinted near-black, and body text is a softer slate. Never pure black, and never one grey for everything.
4. **Big type, normal weight.** Headlines of 48–72px are set in light to medium weights with only slightly tightened letter spacing. Hierarchy comes from size and space, not heaviness.
5. **Few sizes, repeated.** 8–11 text sizes across a whole page, with every section heading the same size.
6. **A strict grid and rhythm.** One content width, and the same space above and below every section.
7. **Small, consistent corners.** 4–12px on buttons and cards. Large radii read as playful, not as a financial institution.
8. **One expressive moment.** Each site allows itself one big gesture (a gradient, a landscape, a glow) and keeps everything else quiet. v1 had five.

## Mobbin references

| Reference | Why |
|---|---|
| [Stripe · Global payments](https://mobbin.com/sites/sections/4e30933c-7533-4812-ba94-eb510facc2f8) | A dotted globe with thin arcs: map art that stays quiet. Model for the office map |
| [Ramp · Stats](https://mobbin.com/sites/sections/b3c99307-fd22-4b51-8d0b-11bc1d750391) | Big numbers in regular weight, with no boxes and no icons. Model for the impact numbers |
| [Origin · Wealth hero](https://mobbin.com/sites/sections/b447e3fe-cbd4-419e-964d-2e207d4be48e) | A dark, calm hero for wealth management: night mood without effects |
| [Titan · Wealth call to action](https://mobbin.com/sites/sections/2c78880c-8844-4588-93a6-d13ff6b36b96) | A 1px border, generous space and one button: a quiet card style |
| [Tempo · Payments hero](https://mobbin.com/sites/sections/a40eeb88-f168-4ab0-8054-8100ebea2dbb) | A big regular-weight headline, small body text, two compact buttons |
| [Mistral AI · Colour band](https://mobbin.com/sites/sections/94256eb9-bbfe-420e-9246-6acb5efef9bf) | One full-colour band can work, but only once. We keep orange for buttons instead |

## What changed from v1 to v2

The content, the order of sections and the concept (night sky, with the logo's arc rising as a sunrise) stay the same. The execution changes:

| | v1 | v2 |
|---|---|---|
| Light background | Cream `#F6F2EA` and beige cards | Pure white `#FFFFFF` everywhere |
| Dark sections | Six, including a full-width orange awards section and a blue "who we serve" section | Four navy bands: hero, how we work, awards, footer |
| Orange | Large fields, a gradient card, a sunrise contact panel | Only the main buttons, small markers, the hero sunrise and the map pins |
| Typeface | Rethink Sans SemiBold, tracked very tight (−4.8%) | Mona Sans Regular for big type and Medium for small titles, at most −2% |
| Text sizes | 16 | 7: 72 · 48 · 22 · 20 · 18 · 16 · 14 |
| Corners | 14–44px plus pill buttons | 8px buttons and fields, 12px cards, 16px large panels; pills only for chips |
| Spacing | 120–160px between sections | 128px everywhere, all spacing on an 8-point scale |
| Effects | Blurred glows, arcs inside cards | None; the hero sunrise is the only expressive moment |
| Cards | Four different styles side by side | One style (white, 1px line, 12px corners) plus one navy call-to-action card |
| Footer | Giant logo | Normal-size logo |

## The v2 visual style

### Colour

| Token | Hex | Use |
|---|---|---|
| base/white | `#FFFFFF` | Page, cards, form (about 55–65% of the page) |
| navy/900 | `#0B1838` | Dark sections, headings on white (about 30%) |
| navy/950 | `#07112A` | Footer |
| navy/800 | `#142450` | Panels and tags on navy |
| navy/line | `#283450` | 1px lines on navy |
| ink/700 | `#3F4B66` | Body text on white (8.7:1) |
| ink/500 | `#5F6B85` | Secondary text on white (5.4:1) |
| line/200 | `#E4E8F0` | Hairlines and card borders |
| line/300 | `#CBD3E1` | Secondary button and chip borders |
| line/400 | `#848FA9` | Form field borders (3.2:1, enough for form controls) |
| mist/300 | `#B6C1D9` | Body text on navy (9.7:1) |
| mist/500 | `#8C98B5` | Secondary text on navy (6:1) |
| brand/orange | `#F49830` | Main button, markers, hero arc, map pins: 3% of the page or less (navy on orange is 7.8:1) |
| brand/amber | `#FFC46B` | Highlight in the hero arc only |
| brand/blue | `#709CD0` | Masryef blue: accents on navy, list bullets |
| brand/blue-ink | `#2F5E9E` | Text links on white (6.5:1) |
| map/dot | `#C9D5EA` | Dotted map on white |

No cream, ivory or other off-white is used anywhere.

### Type

One typeface, **Mona Sans** (open source, in Figma's font list), in two weights. Before choosing, we set the hero and a section of the page in twelve typefaces in the new lighter style. Mona Sans, Instrument Sans and Host Grotesk looked the most polished, and Mona Sans was the most even at both large and small sizes. Rethink Sans, Masryef's current font, also holds up at Regular weight and remains a fallback if brand continuity matters more. Arabic uses Noto Sans Arabic, and Russian uses Inter, because Mona Sans has neither script.

| Style | Size / line height | Weight | Letter spacing | Use |
|---|---|---|---|---|
| Display | 72 / 76 | Regular | −2% | Hero headline only |
| Heading | 48 / 56 | Regular | −1.5% | Every section heading, key numbers |
| Title L | 22 / 30 | Medium | −0.5% | Card, segment, pillar and fact titles |
| Lede | 20 / 30 | Regular | 0 | Section introductions |
| Title S | 18 / 26 | Medium | 0 | Questions, steps, awards |
| Body | 16 / 26 | Regular (Medium for emphasis) | 0 | Paragraphs, lists, nav links |
| Small | 14 / 20 | Medium (Regular for captions) | 0 | Labels, chips, footer, legal |

### Space, layout and shape

- Spacing scale: 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128.
- Frame 1440px, content 1200px, 12 columns with 24px gutters, 128px above and below every section, 64px between a section heading and its content.
- Corners: 8px for buttons and fields, 12px for cards and images, 16px for large panels, pill only for chips.
- Thin 1px lines separate content on white. Cards have no shadows; one soft shadow is kept for the small map labels.

### Components

| Component | Variants |
|---|---|
| Button | Primary (orange), Secondary (white, on white), Ghost (outline, on navy) × L 48px / M 40px |
| Chip | Plain, or with the orange dot (used once, for "Flagship") |
| Section label | Light (on white) and Dark (on navy) |
| Field | Single line (48px) and Multiline (128px) |

## In Figma

- **06 Visual style benchmark:** the nine references with their measurements, the numbers table, the eight principles, two detail studies, the Mobbin references and the v2 style rules.
- **07 Hi-fi v2:** the full desktop page (1440 × 8700) and, on its right, the v2 components with short usage notes.
- **Variables:** a new collection, **Masryef v2**: 17 colours, 10 spacing steps and 4 corner sizes, each with its CSS name. v1's collection is untouched.
- **Text styles:** 11 styles grouped under **v2/**.
- The page uses 30 component instances (all buttons, chips, section labels and form fields). Its colours and text are linked to the v2 variables and text styles, so a change to a token updates the page.
- The **Cover** was redrawn in the v2 style and now lists pages 06 and 07.

## New copy in v2 (for Masryef to review)

- Services call-to-action card: "Not sure where to start? Tell us what you're building and we'll point you to the right service."
- Label above the fintech verticals: "Fintech verticals we advise".

Everything else is the same as v1. See [design decisions](04-design-decisions.md#proposed-copy-new-for-masryef-to-review) for the copy proposed there.

## Rebuilding

```bash
python3 tools/build_hifi_v2.py design/hifi-v2     # page.src.html + tokens.json -> index.html
python3 tools/build_cover_v2.py design/hifi-v2    # writes cover.html
node tools/render.js design/hifi-v2/index.html out/

# re-measure reference sites (or a local page with a file:// URL)
node tools/measure_refs.js out/refs https://stripe.com https://www.brex.com
python3 tools/summarize_refs.py out/refs/*.json
```

The benchmark board's data is in `design/style-benchmark/`. Its reference screenshots are third-party pages, so they are not committed: `measure_refs.js` recreates them and `tools/build_style_board.py` rebuilds the board.
