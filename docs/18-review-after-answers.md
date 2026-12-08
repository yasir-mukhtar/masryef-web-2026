# 18 · Whole-site review after Masryef's answers, and its fixes

On 8 December every built page was read again against `Feedback & Review.pdf` (docs/17) and Masryef's answers to our questions (docs/17, section 9). Almost all of it was done. This round fixes what was left, as agreed with the designer the same day.

## 1. Perth is a representative, not an office

Masryef: "we only have 2 office". The inner pages' footer still showed Perth as a third address beside Kuala Lumpur and Dubai, with a street address and phone. About's "One team in six countries" gave it an address and "Get directions".

- `src/components/polish/SiteFooter.astro`: two offices (Kuala Lumpur, Dubai), then one "Representatives" column: "Australia (Perth), Uzbekistan, Singapore and Indonesia, through info@masryef.com" (Masryef's order). The places grid goes from 4 to 3 columns.
- `src/components/about/Presence.astro`: Perth keeps its name and director but loses the address and phone, so it reads like the other three representatives (reached by email).

## 2. Fund management, everywhere it was missing (plan and fixes)

"Need to highlight more on Fund management." Places that still left funds out:

| Place | Before | After |
|---|---|---|
| FAQ "What services does Masryef offer?" (`Faq.astro`, `faqs.json`) | The old list, no funds | The seven services by name, asset management explained, then Fast-Track and Masryef Academy |
| FAQ "What industries does Masryef specialise in?" | No funds | Opens with Islamic banking, Islamic fund and asset management, Islamic fintech, digital assets |
| FAQ "What is Masryef?" | "…for financial institutions and fintech companies" | "…product and fund development and governance for banks, funds and fintechs" |
| Home Strategy tile | "Digital finance and fintech strategy…" | "Business and operating strategy for banks, funds and fintechs…" (Masryef's note "mention the fund / asset management → description") |
| Home contact, "What are you working on?" | No fund choice | "A fund or portfolio", second, in the banks → funds → fintech order |
| Insights, Funds tab | "Nothing written for funds alone yet." | Two news items for funds: the two fund services, and the 2025 IFN Investor Best Consultancy (Islamic Funds Industry), already among the home page's awards |

## 3. Asset Management copy

Masryef named the card but did not approve its words, and "screening" alone read narrower than a service called Asset Management. It is now advisory to asset managers, with screening as part of it (`site.ts`, home tile): "Shariah advisory for asset managers, with screening and ongoing review of their funds and portfolios." What you get adds "Shariah adviser for funds and mandates".

## 4. One name and one order

- Funds sector: "Fund & asset management" (was "Funds & capital markets") in `site.ts` and both footers; the home panel keeps "Fund & asset management companies".
- Home panel 5: "System & technology providers" (was "Digital platforms & technology providers"), as on Who we serve.
- About hero: "banks, funds and fintechs" (was "banks, fintechs and funds").
- Representatives in Masryef's order (Australia, Uzbekistan, Singapore, Indonesia) in the footer and the Insights news headline.
- Dubai's phone is "+971 4 235 9909" everywhere (the home page had "(04) 235 9909").
- Who we serve: the fintech and digital-asset answers now mention review and audit after launch, as Masryef's two ticks said.

## 5. No placeholders and no wireframes in reach

- About: "The dates between 2018 and today are being added.", "Photos and full bios are being added.", "Full name being added." and "Meet all our people" are gone. The two directors given only as "Abdulla" (Dubai and Uzbekistan) are shown as given; their full names are for Masryef to send.
- Insights: "Date to confirm" and "Format to confirm" are no longer shown (each item keeps its `confirm` note in `insights.ts` for us).
- The wireframe pages (Contact, FAQ, Our people, Careers, the eight service pages, Fast-Track, Insights events, news and sample article) are out of the build: renamed with a leading `_` in `src/pages/`, so they are kept for later rounds. Every link to them now goes to the built section (`/#contact`, `/#faq`, `/about/#leaders`, `/expertise/#<service>`, `/expertise/#fast-track`), and their old addresses redirect there (`public/_redirects`). On Expertise each service carries its own anchor; the service names are no longer links.
- Kept, and still for Masryef: Privacy policy and Terms of use (since December 2026 general text on `src/layouts/LegalLayout.astro`, marked “Draft for legal review” until Masryef's legal adviser approves it); the four Academy programme pages (Academy is on hold until mid-December; the footer now points at `/academy/#programmes` instead); Fast-Track's "The day plan and the pack are being confirmed." (Masryef: keep Fast-Track as it is until the regulator's update).

## 6. Blue and orange mixed, not side by side

The designer asked for the colours to mix instead of a blue field beside an orange one. A new token, `--grad-dawn` (`tokens.css`), is a dawn sky: the logo's light blue at the top left warming to the sun's orange at the bottom right. It replaces the all-blue field on About's close, Who we serve's "What our clients run and build" panel and the Insights cover. The orange fields on the same pages start from the same light blue: About's "Beyond the expected role" (`--sunrise-dawn` in `polish.css`) and Who we serve's "Sound familiar?".

Blue share (`tools/colour_share.cjs`, blue ÷ blue + orange, 1440px):

| Page | Before (docs/17, section 10) | After |
|---|---|---|
| Home | 20.0% | 20.0% (unchanged) |
| About | 21.4% | 12.9% |
| Expertise | 31.8% | 33.9% |
| Who we serve | 15.8% | 8.7% |
| Insights | 44.2% | 20.1% |

The pixel share falls on About and Who we serve because a mixed field counts mostly as orange, but every field on those pages now carries the blue. If the designer wants more, the dawn's blue stops (`#c9dcf2` at 0–38%) can be moved further in.

## Checks

`npm run build` (14 pages), `tools/check_links.mjs` (only the internal `/polish/` page's two known anchors), no console errors on Home, About, Expertise, Who we serve and Insights, screenshots at 1440 and 390 px of every changed section.
