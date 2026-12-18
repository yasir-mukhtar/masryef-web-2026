# 20. Sweep for review marks and placeholders (18 December 2026)

A pass over masryef.luncur.in was asked for, to find dummy content and review marks ("to be reviewed" and the like), take every mark off, and list the gaps that stay empty until Masryef provides them. Text the client does not object to counts as approved.

Method: the built site (`main` after PR #23) as plain text, page by page, searched for review words (draft, review, to confirm, to follow, so far, sample, wireframe, placeholder, lorem, TBC), then read through. Pages taken out of the build (`src/pages/**/_*.astro`) and hidden parts (`SHOW_NOTE`, `SHOW_PRACTICE`, the hidden Fast-Track news) were left as they are.

## Taken off

| Where | What was shown | Now |
|---|---|---|
| The five news pages, `/insights/news/<slug>/` | "Draft for Masryef to review" box, with "To confirm: …" | Gone; the story stands as written |
| The four Academy programme pages | "Wireframe: structure and content only" banner, "(wireframe)" in the tab title, each section's review question, "Which trainers teach this programme — to confirm", "Fees: on request — show fees or not", "Certificate of attendance (to confirm)", "Module 2: … (to confirm)" | `WireLayout clean`: no banner, plain section labels, "Fees: on request.", no marks; the trainers section is "Academy faculty", with "the trainers for your group are set with you"; the undecided Micro-Credential module reads "One of: dual banking and regulation, or legal issues and documentation". Still the plain wireframe parts until the Academy design round (B1) |
| Academy | "A certificate of attendance (to confirm)", "Photos and bios to follow.", "One voice so far. Stories from programme participants will be added as they come in." | Marks and notes gone |
| `/polish/` | An old internal review copy of the home hero ("10+ countries", Perth as an office) | Out of the build; redirects to `/` (C7) |

## Left as they are (not placeholders)

- Home Services pictures: the "Draft" and "Reviewed" pills are part of the fund-structure illustration.
- Insights library empty states ("Nothing written for Islamic banks alone yet.") and the in-person "Next public date: To be announced", "On request" (A10).
- The 404 page ("Coming soon").

## Gaps still empty until Masryef provides them

See `OPEN-ITEMS.md`: A3 (gallery captions), A6 (Fast-Track), A10 (board briefing), A11, A12, A13 (Academy: certificate, Micro-Credential module, trainers per programme, trainers' photos and bios, participant stories), B9, B10, C3 (forms), C4 (translations), C8 (analytics).
