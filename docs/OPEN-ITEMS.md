# Open items

The one list of what is still open on the site, kept across sessions. **Tick an item in the same pull request that closes it**, and add the PR or the date. New gaps go at the end of their group with the next number. Last full scan: **8 December 2026**, on `main` after PR #17 (docs/18). Updated **17 December 2026** with PRs #18 to #20 and a check of both live addresses.

Who: **M** = Masryef (content or a decision), **D** = designer, **K** = us (build).

## A. Waiting on Masryef

| | ID | Item | Who | Where it shows / how to check |
|---|---|---|---|---|
| [ ] | A1 | Full name(s) of "Abdulla", given as country director for **both** Dubai and Uzbekistan. Same person or two? | M | About, "One team in six countries"; `src/components/about/Presence.astro`, `src/data/site.ts` (`directors`, `places`) |
| [ ] | A2 | Legal review of the Privacy policy and Terms of use. General draft text is live since PR #18, marked "Draft for legal review"; Masryef's legal adviser should check retention periods, cookies or analytics, governing law, the Dubai entity, the Data Protection Officer's name, and whether a Bahasa Malaysia version is needed. When approved, remove `draft` from both pages | M | `/privacy-policy/`, `/terms-of-use/` |
| [ ] | A3 | Event photos for the Insights gallery: 3–6 photos per event, event name, date, one line on Masryef's part (they said yes, 24 Nov answers #12) | M | Then build B3 |
| [ ] | A4 | Days for the news items: fund services, IFN 2025 award, country directors, Fast-Track launch, Academy launch, the six awards. Since PR #19 each news item also has its own page, drafted from what the site already says and marked "Draft for Masryef to review": approve that text too | M | `confirm:` fields in `src/data/insights.ts`; `/insights/news/<slug>/` |
| [ ] | A5 | Approve the new copy: Asset Management, Fund Development, System Development, the System providers sector, the three fund FAQs, the two fund news items, the Strategy tile line | M | Home Services, Expertise, Who we serve, FAQ, Insights |
| [ ] | A6 | Fast-Track day plan and pack ("The day plan and the pack are being confirmed." is visible). Kept as is until the regulator's update | M | Expertise, Fast-Track |
| [ ] | A7 | Photos and bios of the leaders (the "being added" note was removed, the content is still missing) | M | About, "Led by practitioners" |
| [ ] | A8 | Timeline dates for Registered, A first of its kind and Dubai, and which product "A first of its kind" is (the "being added" note was removed) | M | About, "Since 2018…" |
| [ ] | A9 | Perth's phone was removed with its address (reached by email now, like the other representatives). Confirm, or give it back | M | Footer, About |
| [ ] | A10 | Board briefing: its format (shown as "On request") | M | Insights, "Hear it from us in person" |
| [ ] | A11 | Credentials claim reads "A registered Shariah adviser, **recognised by** regulators." The client only struck "three Malaysian"; "recognised by" is ours. Confirm | M | Home, credentials band |
| [ ] | A12 | "Digital-first" was struck on the Why card; the FAQ "Can Masryef support digital transformation…" still says "digital-first Islamic finance". Keep or remove? | M | Home FAQ, `Faq.astro` + `faqs.json` |
| [ ] | A13 | Academy review (on hold until mid-December, so due now): certificate of attendance, Micro-Credential module 2, programme pages, the hidden "Taught from the work we do" (`SHOW_PRACTICE`) | M | `/academy/` and its four programme pages |

## B. Design and build

| | ID | Item | Who | Where / how to check |
|---|---|---|---|---|
| [ ] | B1 | Academy round after A13 | D, K | docs/15 |
| [ ] | B2 | The pages taken out of the build in docs/18, kept as `src/pages/**/_*.astro`: Contact, FAQ, Our people, Careers, the eight service pages, Fast-Track, Insights events, news, sample article. Design them, then remove their lines from `public/_redirects` | D, K | `find src/pages -name '_*'` |
| [ ] | B3 | Insights gallery "Where we've been" (docs/17, section 6), once A3 arrives | D, K | Insights, after the calendar |
| [ ] | B4 | Blue share under the 25% Masryef named: About 12.9%, Who we serve 8.7% (Home 20.0%, Expertise 33.9%, Insights 20.1%). Blue is now mixed into the fields; decide whether to push the dawn's blue further in | D | `node tools/colour_share.cjs` |
| [ ] | B5 | Who we serve: the fintech and digital-asset answers promise review and audit after launch, but their chip names only Shariah Endorsement & Certification | K | `src/data/serve.ts` lines ~35, ~51 |
| [ ] | B6 | Home still has a "Training & Capacity Building" tile and a footer "Training" link, while Expertise says training is now part of Masryef Academy. Align | D, K | Home Services, home footer |
| [ ] | B7 | FAQ "What industries does Masryef specialise in?" lists things that are not industries (governance systems, documentation, training) | K | `Faq.astro` + `faqs.json` |
| [ ] | B8 | Home "Who we work with" has five panels (no Ar-Rahnu & co-ops); the rest of the site has six sectors | D | Home Audience |

## C. Before the site moves to masryef.com

| | ID | Item | Who | Where / how to check |
|---|---|---|---|---|
| [ ] | C1 | **noindex** is on About, Expertise, Who we serve, Insights, Academy (every page with `rules="polish"`). Take it off the real pages; keep it on `/polish/` | K | `grep -l 'content="noindex"' $(find dist -name index.html)` |
| [ ] | C2 | No `robots.txt`, `sitemap.xml`, canonical links or `og:image` (the favicon is done, PR #20) | K | `ls public`, `src/layouts/BaseLayout.astro` |
| [ ] | C3 | Every form opens the visitor's email app (`mailto:`): home contact, Ask a Shariah Advisor, Expertise close, Academy brief, Insights sign-up. Connect a form service and a newsletter list | K, M | `grep -rn mailto src/components src/scripts` |
| [ ] | C4 | Arabic, O'zbek and Russian links open the English page (`public/_redirects`) | M, K | Language menu |
| [ ] | C5 | The four articles redirect to masryef.com; they must move here before the domain switch, or the redirects will loop | K | `public/_redirects`, `src/data/insights.ts` |
| [ ] | C6 | Map every current masryef.com address to its new page (only `/about-us/`, `/our-services/`, `/contact-us/` and the articles are mapped) | K | Crawl masryef.com, compare with `public/_redirects` |
| [ ] | C7 | Remove `/polish/` (internal review page, two broken anchors) | K | `node tools/check_links.mjs` |
| [ ] | C8 | Analytics: none installed. Decide whether and which | M, K | `BaseLayout.astro` |
| [ ] | C9 | b-masryef.luncur.in is out of date: on 17 December it still showed the site from before the feedback of 24 November (MDEC, no "13+", no fund services), while masryef.luncur.in is current. Its Cloudflare build is still on, so its Production branch is probably still `claude/amazing-brahmagupta-lulbvb`: set it to `main` (Worker, Settings, Build, Branch control), or finish PR #13 (forward b-masryef to masryef.luncur.in). Then sunset b-masryef.luncur.in: delete the `masryef-web-2026-b` Worker in Cloudflare, the `env.b` block in `wrangler.jsonc`, `--env b` in `package.json` scripts, and the README lines that call it the client's address | K | `wrangler.jsonc`, `package.json`, README "Branches and publishing" |

## Done

- Favicon from the Masryef logo (part of C2): PR #20, 8 December 2026.

Closed in earlier rounds: docs/17 (feedback of 24 November and the answers to our questions), docs/18 (review after the answers, PR #17).
