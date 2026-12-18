# Open items

The one list of what is still open on the site, kept across sessions. **Tick an item in the same pull request that closes it**, and add the PR or the date. New gaps go at the end of their group with the next number. Last full scan: **8 December 2026**, on `main` after PR #17 (docs/18). Updated **17 December 2026** with PRs #18 to #20, a check of both live addresses, and Masryef's answers of 8 December (docs/19). Updated **18 December 2026** with the sweep for review marks and placeholders (docs/20).

Who: **M** = Masryef (content or a decision), **D** = designer, **K** = us (build).

## A. Waiting on Masryef

| | ID | Item | Who | Where it shows / how to check |
|---|---|---|---|---|
| [x] | A1 | Full name(s) of "Abdulla", given as country director for **both** Dubai and Uzbekistan. Same person or two? **Done: Abdulla Mohamed Aljaberi (Dubai) and Abdulla Butaev (Uzbekistan), this PR (docs/19), 17 Dec 2026.** | M | About, "One team in six countries"; `src/components/about/Presence.astro`, `src/data/site.ts` (`directors`, `places`) |
| [x] | A2 | Legal review of the Privacy policy and Terms of use. General draft text is live since PR #18, marked "Draft for legal review"; Masryef's legal adviser should check retention periods, cookies or analytics, governing law, the Dubai entity, the Data Protection Officer's name, and whether a Bahasa Malaysia version is needed. When approved, remove `draft` from both pages **Done: Masryef has no legal adviser and keeps the generic text; the draft mark is off, this PR (docs/19), 17 Dec 2026. A review is still worth doing later.** | M | `/privacy-policy/`, `/terms-of-use/` |
| [ ] | A3 | Event photos for the Insights gallery: 3–6 photos per event, event name, date, one line on Masryef's part (they said yes, 24 Nov answers #12) **8 Dec:** photos came (OneDrive "Highlight event"), without names, dates or lines. The gallery is built with two events named from the photos (docs/19, section 2): confirm "Masryef Connect Uzbekistan", Tashkent, 26 Aug 2026, and "Global Family Office New Era Summit", Hong Kong, Nov 2026 (the day too), and each line on Masryef's part. Name the unused photos (Al Rajhi, BSAS, EXIM, CGC, Dubai portrait) to add them. | M | Then build B3 |
| [x] | A4 | Days for the news items: fund services, IFN 2025 award, country directors, Fast-Track launch, Academy launch, the six awards. Since PR #19 each news item also has its own page, drafted from what the site already says and marked "Draft for Masryef to review": approve that text too **Done: dates set, Fast-Track item hidden, this PR (docs/19), 17 Dec 2026. The news pages' words are still marked "Draft for Masryef to review".** **18 Dec: the mark is off (docs/20); words Masryef has not objected to stand as approved.** | M | `confirm:` fields in `src/data/insights.ts`; `/insights/news/<slug>/` |
| [x] | A5 | Approve the new copy: Asset Management, Fund Development, System Development, the System providers sector, the three fund FAQs, the two fund news items, the Strategy tile line **Done: all OK, with fixes applied (sukuk/equity indent, System Development's four points, System providers wording), this PR (docs/19), 17 Dec 2026.** | M | Home Services, Expertise, Who we serve, FAQ, Insights |
| [ ] | A6 | Fast-Track day plan and pack ("The day plan and the pack are being confirmed." is visible). Kept as is until the regulator's update **8 Dec:** the "being confirmed" line is hidden (`SHOW_NOTE` in `FastTrack.astro`) and the Fast-Track news item is hidden (`hidden` in `insights.ts`, plus a redirect in `public/_redirects`); show both again after the regulator's update. | M | Expertise, Fast-Track |
| [x] | A7 | Photos and bios of the leaders (the "being added" note was removed, the content is still missing) **Done: photos and bios, this PR (docs/19), 17 Dec 2026.** | M | About, "Led by practitioners" |
| [x] | A8 | Timeline dates for Registered, A first of its kind and Dubai, and which product "A first of its kind" is (the "being added" note was removed) **Done: Founded 2018, Registered 2020, A first deal 2020, A first award 2024, Dubai 2026, Six countries 2026, this PR (docs/19), 17 Dec 2026.** | M | About, "Since 2018…" |
| [x] | A9 | Perth's phone was removed with its address (reached by email now, like the other representatives). Confirm, or give it back **Done: no address or phone for Perth; edham@masryef.com instead, this PR (docs/19), 17 Dec 2026.** | M | Footer, About |
| [ ] | A10 | Board briefing: its format (shown as "On request") | M | Insights, "Hear it from us in person" |
| [ ] | A11 | Credentials claim reads "A registered Shariah adviser, **recognised by** regulators." The client only struck "three Malaysian"; "recognised by" is ours. Confirm | M | Home, credentials band |
| [ ] | A12 | "Digital-first" was struck on the Why card; the FAQ "Can Masryef support digital transformation…" still says "digital-first Islamic finance". Keep or remove? | M | Home FAQ, `Faq.astro` + `faqs.json` |
| [ ] | A13 | Academy review (on hold until mid-December, so due now): certificate of attendance, Micro-Credential module 2, programme pages, the hidden "Taught from the work we do" (`SHOW_PRACTICE`). **18 Dec (docs/20):** the "to confirm" marks, "Photos and bios to follow" and "One voice so far" are off the page; still open: is the Masterclass certificate of attendance right, which of the two topics is the Micro-Credential's module (shown as "One of: dual banking and regulation, or legal issues and documentation", so the certificate keeps its seven modules), which trainers teach which programme (each programme page now shows the whole faculty, "the trainers for your group are set with you"), the trainers' photos and bios, more participant stories | M | `/academy/` and its four programme pages |

## B. Design and build

| | ID | Item | Who | Where / how to check |
|---|---|---|---|---|
| [ ] | B1 | Academy round after A13 | D, K | docs/15 |
| [ ] | B2 | The four Academy programme pages are still built on the wireframe parts, now shown `clean` (no banner, no review notes, docs/20); design them in B1. The pages taken out of the build in docs/18, kept as `src/pages/**/_*.astro`: Contact, FAQ, Our people, Careers, the eight service pages, Fast-Track, Insights events, news, sample article. Design them, then remove their lines from `public/_redirects` | D, K | `find src/pages -name '_*'` |
| [x] | B3 | Insights gallery "Where we've been" (docs/17, section 6), once A3 arrives **Done: built from the 8 Dec photos, this PR (docs/19), 17 Dec 2026. Captions to confirm under A3.** | D, K | Insights, after the calendar |
| [ ] | B4 | Blue share under the 25% Masryef named: About 12.9%, Who we serve 8.7% (Home 20.0%, Expertise 33.9%, Insights 20.1%). Blue is now mixed into the fields; decide whether to push the dawn's blue further in | D | `node tools/colour_share.cjs` |
| [ ] | B5 | Who we serve: the fintech and digital-asset answers promise review and audit after launch, but their chip names only Shariah Endorsement & Certification | K | `src/data/serve.ts` lines ~35, ~51 |
| [x] | B6 | Home still has a "Training & Capacity Building" tile and a footer "Training" link, while Expertise says training is now part of Masryef Academy. Align **Done: the tile stays, with "Provided by Masryef Academy" linking to the Academy, this PR (docs/19), 17 Dec 2026.** | D, K | Home Services, home footer |
| [ ] | B7 | FAQ "What industries does Masryef specialise in?" lists things that are not industries (governance systems, documentation, training) | K | `Faq.astro` + `faqs.json` |
| [x] | B8 | Home "Who we work with" has five panels (no Ar-Rahnu & co-ops); the rest of the site has six sectors **Done: six panels, with "Islamic financing & Ar-Rahnu" (the sector renamed site-wide), this PR (docs/19), 17 Dec 2026.** | D | Home Audience |

| [ ] | B9 | Footer: Masryef asked to add "Masryef Advisory Sdn Bhd 201901030636 (1339966-H)", but it is already on every page (home footer under the logo, © line elsewhere). Ask where they expected it | M | Footers |
| [ ] | B10 | Dubai card shows two numbers: the director's +971 50 642 4236 (from the 8 Dec answers) and the office line +971 4 235 9909 (from the brief, also in the footers). Confirm the office line is still right | M | About, footers |

## C. Before the site moves to masryef.com

| | ID | Item | Who | Where / how to check |
|---|---|---|---|---|
| [ ] | C1 | **noindex** is on About, Expertise, Who we serve, Insights, Academy (every page with `rules="polish"`). Take it off the real pages; keep it on `/polish/` | K | `grep -l 'content="noindex"' $(find dist -name index.html)` |
| [ ] | C2 | No `robots.txt`, `sitemap.xml`, canonical links or `og:image` (the favicon is done, PR #20) | K | `ls public`, `src/layouts/BaseLayout.astro` |
| [ ] | C3 | Every form opens the visitor's email app (`mailto:`): home contact, Ask a Shariah Advisor, Expertise close, Academy brief, Insights sign-up. Connect a form service and a newsletter list | K, M | `grep -rn mailto src/components src/scripts` |
| [ ] | C4 | Arabic, O'zbek and Russian links open the English page (`public/_redirects`) | M, K | Language menu |
| [ ] | C5 | The four articles redirect to masryef.com; they must move here before the domain switch, or the redirects will loop | K | `public/_redirects`, `src/data/insights.ts` |
| [ ] | C6 | Map every current masryef.com address to its new page (only `/about-us/`, `/our-services/`, `/contact-us/` and the articles are mapped) | K | Crawl masryef.com, compare with `public/_redirects` |
| [x] | C7 | Remove `/polish/` (internal review page, two broken anchors) **Done: out of the build, `/polish/` redirects to the home page, docs/20, 18 Dec 2026.** | K | `node tools/check_links.mjs` |
| [ ] | C8 | Analytics: none installed. Decide whether and which | M, K | `BaseLayout.astro` |
| [ ] | C9 | b-masryef.luncur.in is out of date: on 17 December it still showed the site from before the feedback of 24 November (MDEC, no "13+", no fund services), while masryef.luncur.in is current. Its Cloudflare build is still on, so its Production branch is probably still `claude/amazing-brahmagupta-lulbvb`: set it to `main` (Worker, Settings, Build, Branch control), or finish PR #13 (forward b-masryef to masryef.luncur.in). Then sunset b-masryef.luncur.in: delete the `masryef-web-2026-b` Worker in Cloudflare, the `env.b` block in `wrangler.jsonc`, `--env b` in `package.json` scripts, and the README lines that call it the client's address **Yasir wants a step-by-step walkthrough** of turning off the b-masryef domain and its Worker when the time comes (17 Dec). b-masryef is not given to the client. | K | `wrangler.jsonc`, `package.json`, README "Branches and publishing" |

## Done

- Sweep for review marks and placeholders (C7, part of A4 and A13): docs/20, 18 December 2026.

- Masryef's answers of 8 December (A1, A2, A4, A5, A7, A8, A9, B3, B6, B8): docs/19, 17 December 2026.

- Favicon from the Masryef logo (part of C2): PR #20, 8 December 2026.

Closed in earlier rounds: docs/17 (feedback of 24 November and the answers to our questions), docs/18 (review after the answers, PR #17).
