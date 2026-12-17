# 19. Masryef's answers of 8 December

*Worked 17 December 2026.* Source: Masryef's replies in "Masryef – Konfirmasi 8 Dec 2026" (our follow-up questions after docs/17 and docs/18). The file came to us by hand and is not in the repo. This round applies only the answers that are clear. Two are still open with Masryef and were left as they are (section 4).

## 1. What Masryef answered, and what changed

| # | Masryef's answer | What changed | Where |
|---|---|---|---|
| 1 | Privacy policy and Terms: "no legal yet", keep the generic text | The "Draft for legal review" mark is off both pages (our choice, flagged in the PR); the text is unchanged | `src/pages/privacy-policy.astro`, `terms-of-use.astro` |
| 2 | The two Abdullas: **Abdulla Butaev** (Uzbekistan: 40 Sharof Rashidov Street, Tashkent; +998 93 591 2531 "hide it or make it a WhatsApp button"; abdulla@masryef.com) and **Abdulla Mohamed Aljaberi** (Dubai: Garhoud Community Office 302; +971 50 642 4236; aljaberi@masryef.com) | Full names on About, in `site.ts` and in the country-directors news. Tashkent gets its address and a "Message on WhatsApp" button (the number is not printed). Dubai shows the director's number and keeps the office line, marked "Office" | `about/Presence.astro`, `data/site.ts`, `data/insights.ts` |
| 3 | Leaders' bios, photos in a OneDrive folder ("9. Director photo") | The folder opened without a sign-in. The three cut-out portraits (`public/images/leaders/*.webp`, cropped, 720px wide) replace the monograms, and each card carries the bio as written (light edits: "Southeast Asia", "the Middle East") | `about/Leaders.astro` |
| 4 | Timeline: Founded 2018, Registered 2020, A first deal 2020, A first award 2024, Dubai 2026, Six countries 2026 | Six dated steps (was five, four undated). "A first of its kind" became "A first deal"; "A first award" is new; "Today" became 2026 | `about/Story.astro` |
| 5 | News dates: fund services 25 Jan 2026; IFN Investor Best Consultancy 2 Feb 2026; country directors 14 May 2026; Academy 6 Jun 2026; six awards October 2026; Fast-Track "hide for now" | Dates set; the six awards show "October 2026". The Fast-Track item has `hidden: true`: it is off the library and has no page, and its old address goes to `/insights/` (`public/_redirects`). The news pages keep their "Draft for Masryef to review" note, since the words themselves were not approved | `data/insights.ts`, `public/_redirects` |
| 6 | Event photos: a OneDrive folder ("Highlight event") | 15 photos, no names, dates or lines. Built the gallery "Where we've been" (proposed in docs/17, section 6) after the calendar, with the two events the photos themselves name (section 2) | `insights/Gallery.astro`, `pastEvents` in `data/insights.ts`, `public/images/events/` |
| 7 | Fast-Track: hide "The day plan and the pack are being confirmed." until the regulator's update | Hidden behind `SHOW_NOTE = false` | `expertise/FastTrack.astro` |
| 8 | Home hero: option 2 | "Your next move in Islamic finance" with its lede; the page title and description follow | `HeroGlobe.astro`, `pages/index.astro` |
| 9 | Asset Management: OK, but make clear sukuk and equity are part of the screening | On the home tile's screening sheet the Sukuk and Equities rows are indented under "Shariah screening", with a light blue rule, so they no longer read level with the purification line | `home/Services.astro` |
| 10 | Fund Development OK. System Development: four new points | Expertise's "What you get" is now: system architecture for core banking or other financial services; system assessment; Shariah compliance of the system; AAOIFI certification of the system. The one-line description (Expertise, home tile) and the System providers answer on Who we serve say the same | `data/site.ts`, `home/Services.astro`, `data/serve.ts` |
| 11, 12 | Strategy tile and the three fund FAQs: OK | Nothing to change | |
| 13 | System providers: "If you built core banking, payment, financing, deposit, or other software…" | Who we serve: "For you if you build core-banking, payment, financing, deposit or other software that Islamic financial institutions run on." Home "Who we work with" panel opens the same way | `data/site.ts`, `home/Audience.astro` |
| 15 | Perth: address can go; give the representatives their own emails: meirama@, edham@ | Every place on About has its own email: Perth edham@, Indonesia meirama@, Uzbekistan abdulla@, Dubai aljaberi@; Singapore and Kuala Lumpur stay on info@. The footer's representatives line now points to About instead of info@ | `about/Presence.astro`, `polish/SiteFooter.astro` |
| 16 | Training tile can stay, add "Provided by Masryef Academy" | Added as a link to `/academy/` under the tile's text | `home/Services.astro` |
| — | Footer: "Masryef Advisory Sdn Bhd 201901030636 (1339966-H)" | **Already there** on every page, on masryef.luncur.in and on b-masryef: in the home footer under the logo, and in the © line of every other page. Nothing changed; ask Masryef where they expected to see it | |

## 1b. Ar-Rahnu on Home (decided 17 December)

Answer 17 suggested calling the sector "Islamic financing & Ar-Rahnu", with co-ops replaced by Islamic financing. Masryef then confirmed (through Yasir, 17 December) that it joins Home's "Who we work with". So:

- Home "Who we work with" has **six panels**, as the rest of the site does: "Islamic financing & Ar-Rahnu" is no. 5, before System & technology providers, on a new step of the orange ramp (a dotted shape). Its line names credit companies, money lenders, Ar-Rahnu operators and cooperatives, with Fast-Track, endorsement and review. The columns are re-measured for six (`--closed`, `--open`).
- The sector is renamed **"Islamic financing & Ar-Rahnu"** everywhere it is named: `site.ts` (was "Financing, Ar-Rahnu & cooperatives"), Who we serve (`serve.ts`, was "Ar-Rahnu & co-ops") and the footer. Cooperatives stay in its chips, its "for you" line and its SKM answer, since they are still among its clients. The slug `financing-ar-rahnu` and its links are unchanged.
- Who we serve's hero names all six in one sentence; the longer name did not fit a phone's width, so the names may wrap below 600px (`serve/Hero.astro`).

## 2. The gallery: what the photos show

The folder had photos only. Each event is named from its own photos, and is for Masryef to confirm (listed in OPEN-ITEMS A3):

- **Masryef Connect Uzbekistan, an Islamic finance C-suite gathering**, Tashkent, 26 August 2026 (the slide's title; the date from the camera). Shown as "Hosted by Masryef".
- **Global Family Office New Era Summit**, Hong Kong, November 2026 (the backdrop; the month the photos were sent), with the HKFA Global Family Office Association's 11th anniversary gala. The slide on stage reads "Hong Kong's First Shariah-Compliant Open-ended Fund Company (OFC)" next to Khairil Anuar. Shown as "Masryef speaking".
- **Not used yet:** photos marked Al Rajhi, BSAS, EXIM and CGC (meetings or visits at institutions, not named), a portrait in Dubai, and one HEIC file. They wait for a name, a date and a line.

## 3. Not done here

- **The globe's flick** was fixed separately, in PR #22.

- **"Two fund news items" (answer 14):** Masryef asked whether they are separate from the articles. They are: two news items, not articles. Nothing to change; the answer goes back in plain words.

## 4. Checks

- `npm run build`: 19 pages (the Fast-Track news page is gone on purpose).
- `node tools/check_links.mjs`: the same 2 broken anchors on `/polish/` as on `main`, nothing new.
- Screenshots at 1440px and 390px of About (leaders, timeline, Dubai and Uzbekistan cards), the home hero and services, the Insights gallery and library, Expertise (Fast-Track, System Development) and the privacy policy. No page errors in the console.
