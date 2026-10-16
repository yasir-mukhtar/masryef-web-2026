# 06 · Sunrise hero: a moving sky, a turning Earth

The brief for this round: keep the sunrise idea from v2, but bring it to life. The curve at the bottom is the Earth, the light behind it is the sun about to rise, and above is space. The Earth turns slowly, the sun rises from behind it and the sky brightens, then the day carries on: predawn, sunrise, daytime, dusk, sunset, night. The sun's path should curve a little to the right. Visitors should be able to touch the Earth and turn it. Headings stay in Mona Sans; the body text needs a typeface that looks like Stripe's Söhne. Several alternatives, as new artboards on Figma page 07.

**What's delivered:** four working hero prototypes (HTML, open them in a browser), 32 Figma frames on page 07 (eight moments of the day for each alternative, with a playable prototype), new Funnel Sans body text styles, and short videos of the motion.

## 1. What we learned first

### Stripe's "backbone of global commerce" section follows your clock

We loaded the section with the browser set to different time zones. It does not loop on its own. It shows the part of the day where the visitor is: a purple glow before dawn and at sunrise, orange, pink and yellow in the morning, clear blue at noon, blue with a golden centre in the afternoon and at sunset, and a dark navy panel with a lavender glow at night. A small icon in the corner names the moment.

That gave us two ways to use time: a **time-lapse** that plays a whole day in a minute (alternatives A, B and C) and a **live sky** that shows the real time in Kuala Lumpur (alternative D).

Colours sampled from Stripe's phases, from the horizon up:

| Moment | Horizon → top of the glow |
|---|---|
| Night / predawn | `#5875FB` `#8E7BFA` `#B47FFF` `#D8ACFF` `#EDE4FE` |
| Sunrise | `#DA85E9` `#FA8EB9` `#FEA2A4` `#FFCC88` `#FFF3E0` |
| Midday | `#1C83CB` `#579FDD` `#8CC1F3` `#BEE1FF` `#EAF4FE` |
| Golden hour | `#F7BA64` `#E9BD7C` `#C5CBCB` `#BAD7F4` `#E2F0FF` |
| Sunset | `#FCA479` `#F89695` `#E695D7` `#E0AAFA` `#EDD9FF` |

Stripe's section sits on a light page, so its glows fade into white. Ours sits in space, so we kept the hues but put them in the order you see in photos of a sunrise taken from orbit: **orange at the Earth's edge, then yellow, white, light blue, and navy above**. This is the order the brief asked for.

### References for the Earth and the sky (Mobbin)

| Reference | What we took from it |
|---|---|
| [Tempo, global coverage](https://mobbin.com/sites/sections/3578b307-c7c0-45ff-94e5-9607a7604abf) | A dotted globe reads as "global" without a photo |
| [Webflow, Earth](https://mobbin.com/sites/sections/6b7a5ac3-c43e-400f-86b0-901395e79ae9) | A planet seen from space, with a lit edge |
| [Linear, planet horizon](https://mobbin.com/sites/sections/3694f08d-fb8e-4a07-a140-2525716b8d42) | A curved horizon with a thin band of light, very little else |
| [Linear, stars](https://mobbin.com/sites/sections/6a037aed-75e5-462b-9220-9c6666eb8a36) | Stars kept faint and sparse |
| [BitcoinOS, sun](https://mobbin.com/sites/sections/0b1b8080-36b2-43dd-a4ab-ee790c67bf91) | A sun rising behind a dark planet as the main image |
| [Air, sky with sun and moon](https://mobbin.com/sites/sections/580c705d-867a-4fa3-a1d4-a0aa3a92a762) | A sky that changes with the time of day, with a small control for it |
| [Cartesia](https://mobbin.com/sites/sections/9845df3f-c0b3-4bd0-b5ad-9e6f89d9631c) · [Dub](https://mobbin.com/sites/sections/c9831c1e-e14f-4ba8-9f87-c9bafeaddf2b) · [Cloudflare Workers](https://mobbin.com/sites/sections/812789fa-37f5-4e8c-9bb7-4fbba96331b7) · [Antimetal](https://mobbin.com/sites/sections/2e58a2d3-8310-4e89-9654-d63be89cba15) | Globes and glows used with restraint next to a headline |

### Body text: Funnel Sans

Söhne is a paid typeface. We rendered the same letters in Söhne (as Stripe serves it) and in 13 free typefaces, then measured how closely each letter's shape overlaps Söhne's (1.0 would be identical). We also set a body-text line in each to compare how wide it runs: in Söhne it is 408 px; in Funnel Sans, 411 px.

| Typeface | Shape match | Note |
|---|---|---|
| **Funnel Sans** | **0.734** | Chosen. The closest overall, with the same calm, slightly squared feel. In Figma with every weight we need |
| Public Sans | 0.728 | A close second, a little plainer and more "government" in tone |
| Inter | 0.725 | Left out: it is on almost every tech site, which works against a distinctive brand |
| Golos Text | 0.705 | |
| Schibsted Grotesk | 0.701 | |
| Hanken Grotesk | 0.696 | |

Mona Sans stays for headings only. The type scale is unchanged; only the body typeface changes. In Figma these are the new **v2.1/** text styles (section 5).

## 2. How the hero works

**The scene.** A dark sky with faint stars, the Earth's curve below, and a thin band of atmosphere along its edge. When the sun is near the horizon, that band shows the sunrise layers (orange, yellow, white, light blue). By day it turns into a wide white-blue haze, at sunset coral, pink and lavender, and at night a faint blue line.

**The day.** One full day plays in 60 seconds, slowing down around sunrise and sunset so the best moments last longest. The page opens just before dawn, so the first thing a visitor sees is the sun coming up.

| Moment | Time shown | What changes |
|---|---|---|
| Predawn | 5:21 am | Violet glow where the sun will rise, stars fading |
| Sunrise | 6:09 am | The orange-yellow-white band appears; the sun breaks the edge |
| Morning | 7:36 am | Sun clear of the Earth, sky turning blue |
| Midday | 12:00 pm | Deep blue sky above, white haze along the horizon, sun at its highest |
| Golden hour | 4:30 pm | Warm gold band, sun low on the right |
| Sunset | 5:45 pm | Coral, pink and lavender band; the sun sets on the right |
| Dusk | 6:33 pm | Violet afterglow |
| Night | 10:00 pm | Dark navy, stars, a faint blue line on the Earth's edge |

**The sun's path.** A narrow arch that leans right: it rises behind the Earth at centre right, climbs up and to the right, and comes back down a little further right. It never passes behind the headline.

**The Earth.** Land is drawn as small dots, the same language as the map further down the page. At load, the islands of Southeast Asia are in view (Peninsular Malaysia, Sumatra, Borneo, Java, the Philippines). The Earth turns slowly on its own. Visitors can drag it; it keeps spinning for a moment after release, then settles back to its slow turn. Near the sun, the dots catch the light.

**Text stays readable at every hour.** The sky is kept deeper on the side where the copy sits (it is darker away from the sun anyway), and the text over the sky uses two new light colours. We checked every text element against the sky behind it every 15 minutes across a full day:

| Alternative | Lowest contrast found | Where | Minimum needed |
|---|---|---|---|
| A · Horizon | 4.9 : 1 | "Trusted by…" line, 9:30 am | 4.5 : 1 |
| B · Globe | 4.5 : 1 (4.48) | "Kuala Lumpur" pin label, 2:45 pm: just under the line, fixed in B2 | 4.5 : 1 |
| B2 · Globe, iteration 2 | 4.7 : 1 | "EN" in the menu, 9:30 am | 4.5 : 1 |
| C · Window | Text is on white (v2 colours) | | 4.5 : 1 |
| D · Live sky | 7.2 : 1 | "EN" in the menu, 1:00 pm | 4.5 : 1 |

**Care for every visitor.**
- Anything that moves for more than five seconds can be paused: the small pill in the corner shows the moment ("Sunrise") and has a pause button.
- Visitors who ask their system for less motion get a still sunrise; they can still press play or drag the Earth.
- The animation stops when the hero scrolls out of view or the tab is hidden.
- It runs at 60 frames a second on a high-resolution screen even in a browser without graphics acceleration, because the soft sky is painted small and scaled up while only the crisp details are drawn at full size.
- No requests to other servers: each prototype is one file of about 190 KB, fonts and map included.

## 3. Four alternatives

| | A · Horizon | B · Globe | C · Window | D · Live sky |
|---|---|---|---|---|
| **Idea** | The v2 layout brought to life: a wide curve of Earth along the bottom, headline on the sky | The whole planet rises from the bottom right, lit from behind | Calm white page; the day plays in a framed window under the headline, like Stripe's panel | The sky over Kuala Lumpur right now; the copy sits on the Earth's dark surface |
| **Motion** | 60-second day loop | 60-second day loop | 60-second day loop | Real time, after a short sweep up to "now" |
| **Touch** | Drag the Earth to spin it | Drag the globe any way; it eases back to its tilt | Drag the Earth in the window | Drag the day dial (or use the arrow keys); "Back to live" returns to now |
| **Extras** | | Pins for Kuala Lumpur (HQ), Dubai and Perth | Midday can turn fully bright, since no text sits on the sky | The dial's bar shows the colour of the horizon through the day |
| **Strength** | Closest to the brief and to v2; one strong image | Says "global" at a glance | Safest, lightest page | Most distinctive and honest: it is really dawn in KL when it looks like dawn |
| **Watch out** | Text over a moving sky needs the care above | Busier; the globe competes with the headline | Loses the immersive dark hero | Most visitors will arrive in daylight hours, so they rarely see the sunrise |

**Recommendation: A · Horizon.** It is the brief exactly, it keeps the page's first impression on the sunrise, and it builds straight on v2. D is the bold option if Masryef wants the hero to feel live; its day dial could also be added to A later.

## 4. Files

| File | What it is |
|---|---|
| [`design/hero-sunrise/alt-a-horizon.html`](../design/hero-sunrise/alt-a-horizon.html) … `alt-d-live.html` | The four prototypes. Open in a browser; add `?h=6.2` to the address to hold a moment (hours, 0–24) |
| [`design/hero-sunrise/alt-b2-globe.html`](../design/hero-sunrise/alt-b2-globe.html) | B2, the iteration on B (section 7) |
| [`design/hero-sunrise/index.html`](../design/hero-sunrise/index.html) | Overview page linking the four |
| [`design/hero-sunrise/src/sunrise.js`](../design/hero-sunrise/src/sunrise.js) | The engine: sky colours for each moment, the sun's path, the Earth and the drag |
| `design/hero-sunrise/data/land-mask.png` | The world's land as a small black-and-white map (from Natural Earth), sampled into dots |
| `design/hero-sunrise/fonts/funnel-latin.woff2` | Funnel Sans (SIL Open Font License) |
| [`design/previews/`](../design/previews) | `hero-a-horizon-day.jpg` … the eight moments for each alternative; `hero-b-vs-b2-midday.jpg` compares noon before and after; `hero-b2-glow-before-after.jpg` shows the glow's shape before and after the second round |
| `tools/build_hero_sunrise.py` | Builds the four prototypes from the engine, fonts and map |
| `tools/landmask.py` | Makes the land map |
| `tools/render_hero.js` | Screenshots, the contrast check over 24 hours, and the still frames for Figma |
| `tools/record_hero.js` | Records the motion videos |

```bash
python3 tools/landmask.py <land-50m.json> design/hero-sunrise/data/land-mask.png
python3 tools/build_hero_sunrise.py .
node tools/render_hero.js shots design/hero-sunrise out/          # eight moments per alternative
node tools/render_hero.js contrast design/hero-sunrise out/c.json # readability over a full day
node tools/render_hero.js figma design/hero-sunrise out/ all      # still frames for Figma
node tools/record_hero.js design/hero-sunrise out/                # videos (needs ffmpeg)
```

## 5. In Figma (page 07, to the right of the design system)

- **Hero v3 · title** and one labelled row per alternative. Each row has eight frames, named `A · Horizon / 01 Sunrise` to `/ 08 Predawn`. The first frame is the key frame.
- **Prototype:** four flows (`Hero A · Horizon — day loop` and so on). Press Present on a row's first frame and the day plays: each moment holds for 1.4 seconds, then dissolves into the next and loops back to sunrise.
- **Components · hero v3** (above the rows): `Button v2.1` (Primary, Ghost, Secondary; L and M; labels in Funnel Sans), `Hero / Nav` (on sky, on white) and `Hero / Phase chip` (one variant per moment, with the pause button). Every frame uses these as instances.
- **Text styles:** new `v2.1/` styles in Funnel Sans: Lede 20/30, Body 16/26, Body Medium, Small 14/20, Small Regular, Caption 12/16, Button L, Button M. Headings keep `v2/Display` and `v2/Heading` in Mona Sans.
- **Variables:** `color/on-sky/1` (#E6ECF7) and `color/on-sky/2` (#D3DCEC) for text over the sky, added to the Masryef v2 collection.
- The sky in each frame is a picture of the rendered scene; everything else (text, buttons, menu, pill, pins, dial) is editable. The real motion lives in the prototypes and videos.
- The v2 page itself (`Masryef home · hi-fi v2`) is unchanged.

## 6. Still open

- **Headings typeface.** The design checker flags Mona Sans as widely used. It is kept here as asked; Rethink Sans or another less common face is still an option.
- **Mobile.** Not designed yet. The engine scales, but the composition (where the sun rises, how much Earth shows) should be set for a phone screen.
- **Rolling out Funnel Sans.** Only the hero frames use the v2.1 styles. If approved, the rest of the v2 page can switch its body text in one pass.
- **D's time zone.** D assumes Kuala Lumpur (UTC+8) for everyone. It could follow the visitor's own clock, as Stripe does.

## 7. Iteration: B2 · Globe

Feedback on B: the sun doesn't need to be shown as a small bright object; it is too sharp. Let the sky change colour without showing the sun moving, and make noon a brighter blue.

![B at noon (left) and B2 at noon (right)](../design/previews/hero-b-vs-b2-midday.jpg)

| | B | B2 |
|---|---|---|
| **The sun** | A small bright disc that rises, arcs and sets | No disc. The light sits still behind the globe's upper right edge; only its colour and strength change through the day |
| **Noon** | Deep, high-altitude blue (`#0B275F` at the top) | Bright, clear blue: `#1A63D6` at the top, `#3B86E8` in the middle, `#8CC4F6` near the globe, with a white haze where the light sits |
| **Morning and golden hour** | Deep blues | Lifted to sit between night and the new noon |
| **The glow** | A sky that brightens towards the globe all round | Rings of light that hug the globe and fade away from where the light sits, so the haze keeps the planet's round shape |
| **Text over the sky** | Light grey-blue body text | All white. The far side of the sky, where the copy and menu sit, stays deep because the glow fades out before it gets there, so every line reads at every hour |
| **Logo** | Orange arc, blue lettering | Orange arc, white lettering: the blue lettering disappeared into the brighter sky. Masryef should confirm this reversed version |
| **Pin labels** | White text with a soft shadow | White text on a small dark pill, readable over the dotted land |

Everything else is unchanged: the same 60-second day, the same globe, pins, drag and pause control.

**Second round of feedback:** the glow looked square-ish. The first B2 kept the text readable with two straight-edged shadings (one across the top of the sky, one down the copy's side), and together they cut the haze into a rectangle. They are gone. The glow is now drawn as rings centred on the globe, strongest on the side of the light and fading around the planet, so it follows the Earth's curve at every moment of the day. The light sits a little further round to the right (34° from the top) to keep the haze away from the copy.

![The glow before (left, cut into a rectangle) and after (right, rings around the globe), at morning and sunset](../design/previews/hero-b2-glow-before-after.jpg)

- **Prototype:** [`design/hero-sunrise/alt-b2-globe.html`](../design/hero-sunrise/alt-b2-globe.html)
- **Figma:** a new section on page 07, below the four rows: **Hero v3.1 · B2 · Globe · iteration 2**, with eight frames (`B2 · Globe / 01 Sunrise` to `/ 08 Predawn`) and its own flow, `Hero B2 · Globe, iteration 2 — day loop`.
- **Engine:** new scene settings make this possible without touching the other alternatives: `sunDisc: false` hides the disc, `light` pins the light to a spot behind the globe, `skyMode: 'halo'` draws the glow as rings around the globe, and `tweak` retunes named moments of the day (here morning, midday and golden hour).
