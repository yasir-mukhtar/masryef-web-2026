---
version: 1
slug: "src-pages-insights-index-astro"
primary_target: "src/pages/insights/index.astro"
related_targets: ["src/components/insights","src/styles/insights.css","src/scripts/polish/insights.js","src/data/insights.ts","src/data/glyphs.ts","public/_redirects"]
---

Scope: the Insights page (src/pages/insights/index.astro, served at /insights/), its sections in src/components/insights/, their shared styles (src/styles/insights.css), script (src/scripts/polish/insights.js) and content (src/data/insights.ts). Visitor mode: Reassure, then route.

Audience, job, action: see the brief in docs/16-insights-revamp.md. Job: a buyer sees within seconds that the page is about the changes their product depends on, written by the advisers behind 11 first-of-their-kind products; finds the pieces written for their own kind of business; can bring Masryef into their own room; and keeps up by email, or talks now. Primary action: Let's talk. The page's own actions: read a piece; choose a kind of business; sign up for the email. Content and order come from docs/10-site-ia-v2.md section 6.6, revised in docs/16: the news lives in the library, once; events and in-person sessions have their own section. Built on the polish rules (docs/09, src/styles/polish.css).

## Direction contract

THESIS: Know what's changing before it reaches your product. The page is a front page that sorts itself by its reader: every piece says who it is for ("If you lend to consumers in Malaysia"), the library puts the reader's own pieces first, and the close sends what is new for their kind of business. Refuses the category blog: a grid of stock-photo cards, a featured image, a generic newsletter band.

OWN-WORLD: Skin B on the polish rules: pure white ground, ink Inter Tight at 500, slate ledes, warm hairlines, pills; the sunrise gradient in two fields only, the hero's cover and the close's field, never next to each other. Orange is the focal point colour: the cover, the reader's own shelf's tangerine rules, the chosen tab's underline, the next public date's band. Light blue keeps meaning the Shariah side and is not used to code anything else here. No logo arc on this page: its shape is the full circle (the cover's three circles), and the six drawings of the kinds of client are Who we serve's, drawn bare.

STORY: The visitor reads the promise and sees the lead story's cover (the guide's three forces overlapping on 2026) with the three other articles beside it, each led by its reader; chooses their own kind of business and sees what is written for it, then what is for everyone, the news included; meets the next public date and the three ways to have Masryef in the room; and sees the email they would get before giving an address.

FIRST VIEWPORT: White; the 48px headline left, who writes it and the two actions right; under it, from 1440px, the cover (8 of 12 columns) and "Earlier in 2026" (4 columns) side by side, so all four articles and who each is for are in the first screen at 1440 by 900. Below 1440px the cover takes the page's width and the three sit under it.

FORM: Code-led extension of the established skin B world on the polish rules; structure from the approved IA (docs/10 section 6.6) as revised by the brief (docs/16). Each section was benchmarked on Mobbin (six references each), designed, built, and reviewed by an independent reviewer before the next. Seed key: none (extension, designer-directed).

SIGNATURE MOTION: Things meet and rise, once. The cover's three circles close in on the year as the page opens; the reader's shelf rises in with its rules drawing on a new choice; the calendar pages' bands fill in, left to right; the sample email rises out of the close's field. Moments that wait for a scroll play only for a reader who scrolls to them; reduced motion, ?still and no JavaScript show the final state, and no text waits for a scroll.

FINISH: unreviewed and undocumented is unfinished; each section ends with its review and the changes it caused (docs/16), the page ends with a whole-page review, and the boards go to Figma pages 13.00 to 13.04.
