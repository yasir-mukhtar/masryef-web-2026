# Masryef website: handover

*Prepared 17 December 2026, for moving the Masryef work to another account.*

---

## 1. The project in one paragraph

We are redesigning **masryef.com**, the website of Masryef, a Shariah advisory firm based in Kuala Lumpur with an office in Dubai. The design started in Figma and is now a working website (built with Astro, hosted on Cloudflare). The client picked the light design called **Skin B, "Orbit"**: a white page, orange and light-blue soft colour fields, shapes cut from the logo's arc, and a turning globe in the hero. Five pages are fully designed and built: **Home, About, Expertise, Who we serve and Insights**. **Academy** is built, but the client put it on hold until mid-December, so it is due for review now. The other pages (Contact, FAQ, Our people, Careers, service pages, Fast-Track) exist only as rough grey drafts and are hidden from the live site for now.

---

## 2. Where everything lives

| What | Where |
|---|---|
| Code and all written notes | GitHub: `yasir-mukhtar/masryef-web-2026`, branch **`main`** (the only branch that matters) |
| Live site, **up to date** | **https://masryef.luncur.in** |
| Old review address, **out of date** (see section 4) | https://b-masryef.luncur.in |
| Designs | Figma: https://www.figma.com/design/2kL8SAhMsU5vAjs8qwzu49/Masryef |
| Hosting | Cloudflare, two Workers: `masryef-web-2026` (masryef.luncur.in) and `masryef-web-2026-b` (b-masryef.luncur.in) |
| Client's feedback file | `Feedback & Review.pdf` (24 November). **Not in the repo**: it was sent by the client, so pass it to the new account by hand |
| Client's answers to our questions | Google Doc "Masryef – Pertanyaan konfirmasi feedback 24 Nov". **Not in the repo**: share it with the new account |

**Key documents in the repo** (all in `docs/`):

- `README.md`: the whole story, newest first, plus how to run and publish the site.
- `docs/10-site-ia-v2.md`: the plan for every page of the site.
- `docs/09-polish-rules.md`: the design rules every page is built on.
- `docs/17-feedback-24-nov.md`: the client's feedback of 24 November, our decisions, our questions to them, and their answers.
- `docs/18-review-after-answers.md`: the latest full review (8 December) and its fixes.
- `PRODUCT.md` and `DESIGN.md`: who the site is for, and the design system.

---

## 3. What happened recently (newest first)

All of this is merged into `main` and live on masryef.luncur.in.

| Date | What was done | Pull request |
|---|---|---|
| 8 Dec | **Favicon** made from the Masryef logo (the "M" with the orange arc). | [#20](https://github.com/yasir-mukhtar/masryef-web-2026/pull/20) |
| 8 Dec | **Insights news:** each news item now has its own page, marked "Draft for Masryef to review". The text only repeats what the site already says. | [#19](https://github.com/yasir-mukhtar/masryef-web-2026/pull/19) |
| 8 Dec | **Privacy policy and Terms of use:** general draft text, marked "Draft for legal review". Masryef's lawyer needs to check it. | [#18](https://github.com/yasir-mukhtar/masryef-web-2026/pull/18) |
| 8 Dec | **Full review after the client's answers** (docs/18): Perth shown as a representative, not an office. Fund management added wherever it was missing. Names and orders made the same everywhere. "Being added" notes removed. Rough draft pages hidden. Blue and orange now blend into one "dawn" colour field. | [#17](https://github.com/yasir-mukhtar/masryef-web-2026/pull/17) |
| 1 Dec | **Light blue** added to About, Who we serve and Insights. Academy's "firsts" section hidden. *(This is the session you linked, "Feedback implementation planning".)* | [#16](https://github.com/yasir-mukhtar/masryef-web-2026/pull/16) |
| 30 Nov | **Client's answers** to our questions applied: seven services instead of five; the list of "firsts" and the six sector pages taken down; the "40+", "50 years" and Shariah audit claims removed. | [#15](https://github.com/yasir-mukhtar/masryef-web-2026/pull/15) |
| 30 Nov | **Client's feedback of 24 November** worked through page by page: MDEC removed, Perth no longer an office, fund management pushed forward, a 13-country map, and more. | [#14](https://github.com/yasir-mukhtar/masryef-web-2026/pull/14) |
| 30 Nov | **Clean-up:** `main` became the one branch, and both sites build from it. | [#2](https://github.com/yasir-mukhtar/masryef-web-2026/pull/2), [#12](https://github.com/yasir-mukhtar/masryef-web-2026/pull/12) |

Before that (October to early November): the hero globe, the whole-site plan, then the About, Expertise, Who we serve, Insights and Academy pages, each designed section by section.

---

## 4. ⚠️ Things to fix first

### 4.1 b-masryef.luncur.in is stuck on an old version

I checked both sites today:

| | masryef.luncur.in | b-masryef.luncur.in |
|---|---|---|
| Still mentions MDEC (the client asked to remove it) | No ✅ | **Yes** ❌ |
| Says "13+ countries" | Yes ✅ | **No** ❌ |
| Has the fund services, favicon, legal drafts | Yes ✅ | **No** ❌ |

**In plain words:** b-masryef stopped updating at the end of November, before the client's feedback was applied. **If the client still opens b-masryef, they are looking at the old site and will think none of their feedback was done.**

**Likely cause:** b-masryef's automatic build is still switched on (it built this handover's pull request on 17 December), but it probably still builds from the old branch `claude/amazing-brahmagupta-lulbvb` instead of `main`. On 30 November the step to change this was given, but only the GitHub step was confirmed as done. To check or fix it: in Cloudflare, open **Workers & Pages**, then `masryef-web-2026-b`, then **Settings**, then **Build**, then **Branch control**, and set **Production branch** to `main`. b-masryef will then update to the current site at the next merge.

**What was planned instead** (30 November, session "Status dan cleanup branch repo"): make **masryef.luncur.in the one address**, and have b-masryef simply forward visitors to it. The code change is ready in [PR #13](https://github.com/yasir-mukhtar/masryef-web-2026/pull/13) (still a draft, not merged). It is waiting on two steps in Cloudflare:

- **A. Forward b-masryef to masryef.** In Cloudflare, open the domain **luncur.in**, then **Rules**, then **Redirect Rules**, then **Create rule**:
  - If: **Hostname** equals `b-masryef.luncur.in`
  - Then: type **Dynamic**, expression `concat("https://masryef.luncur.in", http.request.uri.path)`
  - Status code **301**, tick **Preserve query string**, then **Deploy**.
  - Test: b-masryef.luncur.in/about/ should land on masryef.luncur.in/about/.
- **B. Stop b-masryef's automatic build.** Open **Workers & Pages**, then `masryef-web-2026-b`, then **Settings**, then **Build**, then **Disconnect**. **Do not delete the Worker.** It keeps the b-masryef address alive so the forward in step A works.
- Then merge PR #13.

**Quick fix if there's no time:** send the client the masryef.luncur.in link from now on.

### 4.2 The open-items checklist is now on this pull request

On 8 December a session wrote `docs/OPEN-ITEMS.md`, one checklist of everything still open, and a `CLAUDE.md` telling future sessions to read it. It was left on the branch `claude/open-items-179671773910963` and never reached `main`. This pull request brings it in, updated to 17 December. Once this is merged, that branch can be deleted. **Keep `docs/OPEN-ITEMS.md` as the one live list:** tick an item in the same pull request that closes it. Section 5 below is a copy of it as of today.

### 4.3 Old branches to delete

GitHub still has 16 branches besides `main`. All of their work is already in `main`, apart from the open-items branch (4.2) and PR #13's branch (`claude/ecstatic-carson-7xcmqc`). Claude sessions are not allowed to delete branches, so this has to be done by hand at https://github.com/yasir-mukhtar/masryef-web-2026/branches. Also worth turning on: repo **Settings**, then **General**, then **"Automatically delete head branches"** (it is currently off).

---

## 5. What's still open

**Who:** **M** = Masryef (content or a decision) · **D** = designer · **K** = build (us).

### A. Waiting on Masryef

| ID | Item | Who | Where it shows |
|---|---|---|---|
| A1 | Full name of **"Abdulla"**, listed as country director for both Dubai and Uzbekistan. Same person or two? | M | About, "One team in six countries" |
| A2 | **Legal review** of the Privacy policy and Terms of use. A general draft is now live (PR #18); their lawyer should check retention periods, cookies and analytics, governing law, the Dubai entity, the Data Protection Officer's name, and whether a Bahasa Malaysia version is needed. Then remove the "draft" mark. | M | `/privacy-policy/`, `/terms-of-use/` |
| A3 | **Event photos** for the Insights gallery: 3–6 photos per event, plus the name, date and one line. They said yes. | M | Then build B3 |
| A4 | **Dates** of each news item, and approval of the news pages' text (PR #19). | M | Insights news pages |
| A5 | **Approve the new copy:** Asset Management, Fund Development, System Development, the System providers sector, the three fund FAQs, the fund news items, the Strategy tile. | M | Home, Expertise, Who we serve, FAQ, Insights |
| A6 | **Fast-Track** day plan and pack. Kept as it is until the regulator's update. | M | Expertise, Fast-Track |
| A7 | **Leaders' photos and bios.** | M | About, "Led by practitioners" |
| A8 | **Timeline dates** (Registered, "A first of its kind", Dubai), and which product "A first of its kind" refers to. | M | About, "Since 2018…" |
| A9 | Perth's phone number was removed with its address. Confirm, or give it back. | M | Footer, About |
| A10 | The format of the **board briefing** (currently shown as "On request"). | M | Insights |
| A11 | The credentials line reads "A registered Shariah adviser, **recognised by** regulators." "Recognised by" is our wording. Confirm. | M | Home, credentials band |
| A12 | "Digital-first" was struck from the Why card, but one FAQ still says "digital-first Islamic finance". Keep or remove? | M | Home FAQ |
| A13 | **Academy review**, which was on hold until mid-December, **so it is due now.** Covers the certificate of attendance, Micro-Credential module 2, the programme pages, and the hidden "Taught from the work we do" section. | M | `/academy/` |

### B. Design and build

| ID | Item | Who |
|---|---|---|
| B1 | Academy design round, after A13. | D, K |
| B2 | Design the hidden draft pages (Contact, FAQ, Our people, Careers, the service pages, Fast-Track, Insights events). They are kept as `src/pages/**/_*.astro`. | D, K |
| B3 | Insights gallery "Where we've been", once the photos (A3) arrive. | D, K |
| B4 | Light blue is under the client's 25% on About (12.9%) and Who we serve (8.7%). Decide whether to push the blue further. | D |
| B5 | Who we serve: the fintech and digital-asset answers promise review and audit, but their tag only names Endorsement. | K |
| B6 | Home still has a "Training" tile and footer link, while Expertise says training now sits under the Academy. Align them. | D, K |
| B7 | The FAQ "What industries…" lists things that aren't industries. | K |
| B8 | Home "Who we work with" has 5 groups; the rest of the site has 6. | D |

### C. Before the site moves to masryef.com

| ID | Item | Who |
|---|---|---|
| C1 | Inner pages are currently hidden from Google ("noindex"). Remove that at launch, but keep it on `/polish/`. | K |
| C2 | Add `robots.txt`, a sitemap, canonical links and a share image. *(The favicon is now done, PR #20.)* | K |
| C3 | Every form only opens the visitor's email app. Connect a real form service and a newsletter list. | K, M |
| C4 | The Arabic, Uzbek and Russian links open the English page. | M, K |
| C5 | The four articles still point to masryef.com. Move them onto the new site before the domain switch, or the links will loop. | K |
| C6 | Map every current masryef.com address to its new page. | K |
| C7 | Remove `/polish/`, an internal review page. | K |
| C8 | Analytics: none installed yet. Decide whether to add any, and which. | M, K |
| C9 | Retire b-masryef completely (section 4.1). | K |

---

## 6. How the work is done (keep this way of working)

- **One branch.** Start every new round from `main`, open a pull request back into `main`, then merge. Every merge updates masryef.luncur.in automatically. Each pull request also gets its own preview link from Cloudflare.
- **One document per round.** Each round of feedback gets its own note in `docs/` (the next one is `docs/19-…`). It records what the client asked, how we read it, what changed, and the checks we ran. Add a "Latest" paragraph at the top of `README.md`.
- **Page design method.** First a short brief for the page and each section. Then six reference examples per section from Mobbin. Then the design, then an independent review before moving to the next section. Rules: `docs/09-polish-rules.md`.
- **Checks before merging.** The site builds (`npm run build`). No broken links (`node tools/check_links.mjs`). Screenshots at desktop (1440 px) and phone (390 px) widths. No errors on the pages. The blue share is measured with `node tools/colour_share.cjs`.
- **Client-facing language.** The client's feedback and our questions back to them are kept short and plain. Questions for Masryef go into a Google Doc.
- **Running it locally:**

```bash
npm install
```

```bash
npm run dev
```

---

## 7. Moving access to the new account

Give the new account access to each of these, or transfer ownership:

1. **GitHub repo** `yasir-mukhtar/masryef-web-2026`: add the new account as a collaborator, or transfer the repo. If you transfer it, Cloudflare's connection to GitHub has to be reconnected, or the site will stop updating.
2. **Cloudflare**: the two Workers and the `luncur.in` domain (members of the Cloudflare account).
3. **Figma file** (link in section 2): share it with edit rights.
4. **Client files**: `Feedback & Review.pdf` and the Google Doc of questions and answers.
5. **Claude Code**: in the new account, start a session on this repo. Its first message should point it to `README.md`, this file, and `docs/OPEN-ITEMS.md` (once merged).

---

## 8. A note on sources

This summary comes from the repository on `main`, the pull requests, the unmerged open-items branch, a check of both live sites today, and the final part of two Claude sessions: "Feedback implementation planning" (the one you linked) and "Status dan cleanup branch repo". I read only the last part of each session's conversation, not the whole thing. The earlier details come from the project's own notes in `docs/17` and `docs/18`, which those sessions wrote.
