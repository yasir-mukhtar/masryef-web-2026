# 04 · Design decisions

What the first hi-fi design (v1) is built on, and why. The visual version is the **Design system snapshot** board on the Figma page **05 Hi-fi design**.

> **Superseded visually by v2.** The concept, content and copy below still apply. The colour, type, shape and spacing rules were replaced after the visual style benchmark: see [05 · Visual style benchmark and hi-fi v2](05-visual-style-benchmark.md).

## Concept: Horizon

Masryef’s logo is a wordmark under an orange arc. The redesign lets that arc rise as a sunrise:

- The page **opens at night**: the hero is deep navy, with the first light rising over the horizon as a thin arc of light (the logo’s arc, at the scale of the whole screen).
- It **ends in full sun**: the contact section is a sky-blue-to-orange sunrise panel.
- In between, **“How we work” runs from Masryef blue to Masryef orange**: pre-dawn to sunrise, step by step. Each step number takes its color from its place on the line.

This also gives the client’s own headline, “Your journey in Islamic finance begins here.”, a picture to stand on.

**Reading of the brief:** a B2B home page for banks, fintech founders and fund managers looking for Shariah advice, in a confident, warm, editorial language, with one cinematic moment (the hero arc).

## Color

Every color comes from the logo: the orange arc, the blue wordmark, and the gradient between them. Night navy and warm paper carry the page so the two brand colors can work as large, deliberate fields (the client’s references use color the same way). The tokens are Figma variables in the collection **Masryef tokens**.

| Token | Hex | Use |
|---|---|---|
| night/950 | `#060A1C` | Footer |
| night/900 | `#0A1230` | Hero, process, impact; main text color on light |
| night/850 | `#0E1738` | Credentials band, horizon |
| night/800 | `#141E48` | Cards and panels on dark |
| night/map-dot | `#2A3772` | Dotted map |
| paper/100 | `#F6F2EA` | Light sections |
| paper/200 | `#ECE4D5` | Light cards |
| paper/card | `#FFFDF8` | Raised cards, form |
| paper/line | `#DCD2C1` | Hairlines on light |
| paper/input | `#D6CDBE` | Form field borders |
| ink/700 | `#3A4166` | Body text on light |
| ink/500 | `#666D90` | Secondary text on light |
| mist/300 | `#C3CAE4` | Body text on dark |
| mist/500 | `#8E97C1` | Secondary text on dark |
| light/text | `#F7F4EE` | Text on dark |
| brand/orange | `#F49830` | Masryef orange: primary button, awards field |
| brand/amber | `#FFC46B` | Sunrise highlight |
| brand/blue | `#709CD0` | Masryef blue (logo wordmark) |
| brand/sky | `#7AA3D8` | Who-we-serve field |

Gradients, used only where they carry the concept: the hero arc (orange → pale gold → orange, fading at both ends), the journey line (`#5C82C8` → `#8FB2E3` → `#F6B97A` → `#F49830`) and the contact sunrise (`#9FBFE9` → `#BACDE8` → `#F1D3B4` → `#F8B979` → `#F49830`).

All text passes WCAG AA contrast: for example navy on Masryef orange is about 8:1, navy on the blue field about 7:1 and mist on navy well above 7:1.

## Type

One family: **Rethink Sans**, Masryef’s current brand font, kept for continuity. Character comes from scale and tight tracking, not from a second typeface. These are Figma text styles.

| Style | Spec | Example |
|---|---|---|
| Display/XL · Hero | SemiBold 124 / 115, −4.8% | Your journey in Islamic finance begins here. |
| Display/L · Statement | SemiBold 96 / 94, −4.5% | Islamic finance should be dynamic, smart… |
| Heading/H2 | SemiBold 68 / 68, −3.5% | From idea to endorsement. |
| Heading/H3 · Segment | SemiBold 36 / 39, −3% | Fintech startups |
| Heading/H3 · Card | SemiBold 31 / 34, −2% | Shariah Review & Audit |
| Heading/H3 · Pillar | SemiBold 30 / 33, −2% | Digital-first |
| Title/Question | SemiBold 21 / 28 | Can Masryef help fintech startups? |
| Title/Award | SemiBold 18 / 23 | Best Islamic Finance Consultancy |
| Number/Step | Medium 68 / 68, −4% | 01 |
| Number/Stat | Medium 54 / 54, −4% | RM 15bn+ |
| Body/Lede | Regular 20 / 31 | Section intros |
| Body/Default | Regular 16 / 26 | Card text |
| Body/Caption | Regular 14 / 20 | Award bodies, small print |
| Label/Section | Medium 15 / 20 | How we work |

Arabic text uses Noto Sans Arabic and Russian uses Inter, because Rethink Sans covers neither script.

## Components on the design-system board

- **Button** (variants: Sun, Ink, Ghost on dark, Ghost on light) with a Label property
- **Chip** for the fintech verticals
- **Section label** with the small arc mark

## Rules we followed

Taken from a checklist of common “generated design” habits, so the page reads as art-directed:

- No centered hero over a gradient blob; the hero is left-aligned with one signature visual.
- No accent word in the headlines (no italic, colored or gradient word).
- Section labels are used only where the heading alone doesn’t name the topic, in sentence case, never all caps.
- **Numbers only on a real sequence**: the six steps of “How we work”. Services, pillars, segments and FAQ are not numbered.
- No arrows appended to every button, no monospace “tech” labels, no glass effects, no neon.
- **Only real proof:** the regulators, awards and numbers all come from the current site. No invented logos, testimonials or figures.
- **No stock photography.** The current photos are generic stock; the page uses the logo, regulator logos, award images and a dotted map drawn from real geography instead. Real team or office photography is recommended when available.

The client’s own copy is kept even where it uses words we’d normally avoid (“journey”, “empower”, “seamless”, “Whether you’re…”), because the brief was to reorganise existing content. A copy polish pass is a good follow-up.

## Proposed copy (new, for Masryef to review)

- Hero sub-line: “Tailored Shariah solutions for fintechs, banks and businesses, backed by a proven track record and industry recognition.” (built from the hero and About copy)
- One-liners on the service cards (built from FAQ Q2, Q10, Q14)
- “Who we serve” intro and the “Not sure where you fit? Talk to an advisor” prompt
- “From idea to endorsement.” and the short lines under the six steps
- “Proven across 10+ countries.”
- “Award-winning, year after year.” (completes “Our Award-Winning”)
- FAQ helper line: “Can’t find your question? Our advisors are happy to help.”

## Interaction notes (for the build)

- The nav sits on the hero, then shrinks into a floating capsule after the hero.
- The hero arc and glow can rise slightly on load; respect “reduce motion” settings and show the final state.
- The journey line can fill from left to right as it scrolls into view.
- Numbers render as text (no count-up from 0), so search engines and visitors without JavaScript see the real figures.
- The FAQ and the “Who we serve” list are accordions; one item open at a time.

## Notes for the Figma import

The hi-fi page was written as HTML (`design/hifi/page.src.html`) and imported with Figma’s `html_to_figma` tool. Two things it needs:

1. **Every inline SVG must have a `viewBox` equal to its width and height.** The importer does not apply viewBox scaling to vector paths, so the build script pre-scales the logo and arc paths (`scale_path` in `tools/build_hifi.py`).
2. **SVG gradients must use the default bounding-box units.** Gradients set with `gradientUnits="userSpaceOnUse"` come in wrongly positioned.

The logo was traced from the PNG on the current site (`tools/trace_logo.py`); use the official vector from Masryef’s brand book for production.
