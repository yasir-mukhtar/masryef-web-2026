# 01 · Current information architecture: masryef.com home page

Snapshot of https://masryef.com/ captured on 15 October 2026 at desktop width (1440px). The same content is laid out visually on the Figma page **01 Current IA**.

- **Platform:** WordPress with the Elementor page builder
- **Languages:** English, العربية, O‘zbek, Русский (`/ar/home-arabic/`, `/uz/home-uzbek/`, `/ru/home-russian/`)
- **Typeface:** Rethink Sans (400, 600, 700)
- **Colors:** orange `#F49830` (logo arc, buttons), blue `#709CD0` (logo wordmark), text `#222222`, section background `#EEF7FF`, yellow `#FDB525`
- **Page height:** 7,934px on desktop, 11,289px on mobile
- **Size:** 9 sections, 17 FAQ items, 6 awards

Full-page screenshot: [`design/previews/current-home-desktop.jpg`](../design/previews/current-home-desktop.jpg)

## Key findings

1. **Same question, two sections.** “What Makes Us Different?” and “Why Masryef?” answer the same question back to back.
2. **The best proof is buried.** RM 15bn+ structured, 90%+ client retention, 40+ Malaysian financial institutions and 50+ years of combined experience only appear inside closed FAQ answers.
3. **Four different calls to action.** “Lets Talk!”, “Join 100+ Clients”, “Read More” and “Send Message” each lead somewhere different. Nothing names the one next step.
4. **Awards and FAQ fill half the page.** Awards (2,184px) and FAQ (1,638px) take 48% of the height; the services section gets 470px.
5. **No signature brand moment.** Orange on white and pale blue for every element, stock photos, no distinctive visual. Far from the bold, colorful feel of the reference sites.

## Site map (header navigation)

| Item | Goes to |
|---|---|
| Logo | `/` |
| Home | `/` |
| About Us | `/about-us/` |
| Our Services | `/our-services/` |
| Insights | `/insights/` |
| Contact Us | `/contact-us/` |
| Lets Talk! (button) | `/?page_id=135` |
| Languages | `/ar/home-arabic/` · `/uz/home-uzbek/` · `/ru/home-russian/` |

## Sections, in page order (copy verbatim)

### 00 · Header / navigation (y 0–92)
- Logo: Masryef wordmark with orange arc → `/`
- Links: Home, About Us, Our Services, Insights, Contact Us
- Language switcher with flags: English · العربية · O‘zbek · Русский
- Button: **Lets Talk!** → `/?page_id=135`

**Issues:** “Lets Talk!” is missing its apostrophe. The button points to `/?page_id=135` instead of `/contact-us/`. The “Home” link repeats the logo. Languages are shown with country flags (a US flag for English).

### 01 · Hero (y 92–992)
- Eyebrow: Your Trusted Partner in Shariah Solutions
- H1: **Your journey in Islamic finance begins here.**
- Body: With a proven track record of success and industry recognition, we help craft all-rounded Shariah solutions that works for you.
- Stats (animated counters): 100+ Clients · 10+ Countries · 200+ Products
- Body: Turn your vision into a Shariah-compliant success story. Let’s make it happen!
- Button: **Join 100+ Clients** → `/our-services/`
- Image: stock photo of two women reviewing a tablet
- Label: Registered Shariah Advisor with:
- Auto-scrolling logos: Securities Commission Malaysia · Labuan FSA · Suruhanjaya Koperasi Malaysia

**Issues:** “solutions that works” should be “work”. The button label doesn’t match its destination. Counters start at 0, so without JavaScript (and for search engines) they read “0+”. Only 3 logos loop in a carousel, so they repeat and get cut off. The headline doesn’t say who Masryef serves or what it does.

### 02 · What Makes Us Different? (y 992–1682)
- H3: What Makes Us Different?
- Accordion **Digital-First**: Leader in Shariah-compliant digital finance. From embedded fintech models to seamless integrations. We help your business stay relevant and ready for tomorrow.
- Accordion **Holistic Approach**: We go beyond shariah compliance. From product ideation to post-launch audits, we provide 360° advisory, strategy, and Shariah endorsement. All in one place.
- Accordion **Dynamic Solutions**: Markets evolve. So should Islamic finance. We create agile, market-aligned, Shariah-compliant products that meet user demands and trend.
- Image: stock photo of a team meeting
- Body: At Masryef, we believe that Islamic finance should be dynamic, smart, and built for the future. With over 6+ years of experience and 100+ successful projects, we provide tailored Shariah solutions for fintechs, banks, and businesses.
- Body: Our mission is to empower you with the right strategies and insights to scale, innovate, and stay ahead, without any headaches.

**Issues:** Asks the same question as the next section. The accordion hides 2 of the 3 differentiators. Every section title on the page is an H3 (no H2s). “over 6+ years” says the same thing twice; “trend” should be “trends”. About and mission copy is mixed into the differentiators.

### 03 · Why Masryef? (y 1682–2368)
- Image: stock photo of two women at a desk
- Quote: Every solution is tailored to meet your specific needs and challenges.
- H3: Why Masryef?
- Boutique Islamic finance advisory firm based in Kuala Lumpur
- Leader in Islamic fintech and digital finance
- Trusted by banks, fintechs, startups and corporates
- Diverse, inclusive collaboration with Shariah scholars from various backgrounds

**Issues:** Repeats the purpose of section 02. The claims have no proof next to them. The quote has no speaker.

### 04 · Services (y 2368–2838)
- H3: Let’s Build the Right Solution for You
- Body: We’re here to guide you with customized approach tailored to your goals. Whether you’re launching a fintech startup or enhancing your banking products. we’re with you every step of the way.
- Button: **Read More** → `/?page_id=1295`
- Eyebrow: Our Core Services · H3: Masryef Advisory
- Body: We offer comprehensive Shariah advisory, covering:
- Shariah Endorsement · Islamic Finance Business & Operational Strategy · Product & System Development · Shariah Review & Audit

**Issues:** Services are a plain list with no description. The FAQ lists 7 services; this section lists 4. “Read More” is vague. “with customized approach” needs “a”; “we’re” is lowercase after a full stop.

### 05 · Awards (y 2838–5022)
- H3: Our Award-Winning
- Body: At Masryef, we don’t just follow the rules, we set new standards. But hey, we won’t lie, the countless hours, endless meetings, and way too many cups of coffee went into making it happen.
- Body: We blessed to see our grit, creativity, and commitment to Shariah-compliant innovation have earned us industry recognition and awards, proving that hard work and smart solutions go hand in hand.
- Body: And of course, we’re here to help you win too.
- Awards (image + title + body):
  - Best Islamic Boutique Finance Consultancy, Islamic Finance Consulting Award (Triple A Awards) 2026
  - Best Islamic Finance Consultancy, Islamic Finance News Awards (IFN Awards) 2025
  - IFN Investor Best Consultancy, Islamic Funds Industry (IFN Awards) 2025
  - Best Islamic Financial Product Innovation, Global Islamic Fintech Awards
  - Best Islamic Finance Consultancy, Islamic Finance News Awards (IFN Awards) 2024
  - Best Musharakah Deal of the Year, Islamic Finance News Awards (IFN Awards) 2024

**Issues:** The heading is unfinished. “We blessed to see” should be “We are blessed to see”. Three paragraphs come before the first award. Cards are stacked 1 + 2 + 3, making this the tallest section. The Global Islamic Fintech Awards card has no year.

### 06 · FAQ (y 5022–6660)
H3: Frequently Asked Questions (FAQ)

1. **What is Masryef?** Masryef Advisory is an Islamic finance advisory firm based in Kuala Lumpur, led by industry practitioners in banking and finance, and recognised as a leader in the Islamic fintech and digital space, specializing in Shariah advisory, product development, and governance for financial institutions and fintech companies.
2. **What services does Masryef offer?** Masryef provides end-to-end Shariah solutions, including: Shariah advisory and endorsement · Shariah Certification & Compliance Screening · Islamic finance product structuring · Shariah review and audit · Governance framework development · Digital finance and fintech strategy · Training, Capacity Building and System integration
3. **Who does Masryef work with?** Masryef works with: Banks and Islamic financial institutions · Fintech startups (P2P, ECF, robo-advisors, micro-financing, insurtech, digital banks, e-wallets, digital asset platforms, BNPL providers, and payment gateways, etc) · Fund and asset management companies · Digital exchanges and regulated digital asset platforms · Corporates entering Islamic finance · Digital platforms and technology providers
4. **What industries does Masryef specialize in?** Masryef specializes in: Islamic finance · Islamic banking · Islamic fintech · Takaful · Digital financial services · Governance and compliance systems · Shariah product structuring and documentation · Regulatory advisory and policy development · Training and capacity building in Islamic finance
5. **Where is Masryef based?** Masryef is headquartered in Kuala Lumpur, Malaysia, with a growing global presence including Dubai.
6. **How does Masryef support product development?** Masryef supports the full lifecycle: Idea validation & Strategy · Shariah structuring (contract design) · Operational model design · Documentation · System integration · Final Shariah endorsement
7. **What makes Masryef different from other Shariah advisors?** Masryef is led by principals with over 50 years of combined senior experience across Islamic banking and investment in Malaysia, the GCC, and wider Asia, giving us a uniquely practical, agile, business-driven perspective. Masryef has advised more than 100 clients, including many of leading P2P, ECF, digital tokenization, digital asset, fund and asset management, and BNPL platforms.
8. **Does Masryef only provide advisory, or also implementation?** Masryef supports both advisory and implementation, including system development, process design, regulatory framework and Shariah governance framework setup, as well as post-launch review and audit.
9. **Can Masryef help fintech startups?** Yes. Masryef is actively involved in: P2P financing · Equity crowdfunding · Robo-advisory · Digital banking · Digital asset exchange · Fund · Embedded finance
10. **Does Masryef provide Shariah audit services?** Yes. Masryef conducts independent Shariah review and audit to ensure ongoing compliance and risk mitigation.
11. **Is Masryef registered with any regulators or industry bodies?** Yes, Masryef is a registered Shariah advisory company with the Securities Commission Malaysia and serves as a Shariah advisor panel for Malaysia Digital Economy Corporation (MDEC); it is also an associate member of the Fintech Association of Malaysia.
12. **How do you ensure regulatory compliance in Malaysia?** Masryef operates under the comprehensive oversight framework established by Bank Negara Malaysia’s Shariah Governance Framework (SGF). We maintain full compliance with BNM/RH Policy Documents and Islamic Financial Services Act 2013 requirements. Our governance structure includes independent Shariah audit functions, documented fatwa reference procedures, and quarterly compliance reporting to client institutions. We’ve successfully navigated multiple BNM examinations without material findings, demonstrating our robust compliance infrastructure. Our advisory opinions reference authoritative Shariah standards from national and international bodies, ensuring defensibility during regulatory reviews.
13. **Has Masryef received any awards?** Yes. Masryef has received multiple Islamic finance and consultancy awards, including recognition from IFN Awards.
14. **Can Masryef support digital transformation in Islamic finance?** Yes. Masryef specializes in digital-first Islamic finance, including embedded finance, fintech integration, and scalable product design.
15. **Does Masryef work on global Islamic finance projects?** Yes. Masryef collaborates with international clients and Shariah scholars across multiple jurisdictions.
16. **What is your track record with Malaysian financial institutions?** Masryef has advised over 40 Malaysian financial institutions since establishment, including commercial banks, takaful operators, and investment management firms. We’ve supported the structuring and approval of more than RM 15 billion in Shariah-compliant transactions across sukuk issuances, Islamic fund launches, and retail banking products. Our client retention rate exceeds 90%, with several institutions maintaining advisory relationships spanning multiple years. Notable engagements include serving as transaction advisors for landmark sukuk issuances and providing ongoing Shariah committee secretariat services for licensed Islamic banks.
17. **Why is Shariah advisory important for fintech?** Shariah advisory ensures: Compliance with Islamic principles · Trust from Muslim users · Regulatory acceptance · Sustainable product structure

**Issues:** 17 questions take about 1,640px (21% of the page). The strongest proof on the site is hidden here. Who Masryef serves (Q3, Q9) and how a project runs (Q6, Q8) are only answered here. Several answers repeat other sections. The registrations in Q11 (MDEC panel, FinTech Association of Malaysia) are missing from the hero logos.

### 07 · Contact (y 6660–7238), part of the global footer template
- H3: Get in Touch and Let’s Talk!
- Body: We’d love to hear from you. Drop us a message, and let’s explore how we can work together.
- Form: Your Name * (placeholder “Name”) · Your Email * (“Email”) · Company (“Your Company Name”) · Message * (“Message”) · button **Send Message** · reCAPTCHA

**Issues:** Only a form, with no email or phone beside it. Labels and placeholders repeat each other. Nothing says what happens after sending.

### 08 · Footer (y 7238–7934)
- Masryef logo · Masryef Advisory Sdn Bhd · 201901030636 (1339966-H)
- Phone Number: 🇲🇾 +603 2697 2692 · 🇦🇪 (04) 235 9909 · 🇦🇺 +61 414 009 804
- Email: info@masryef.com
- Location: 17-7, Plaza 138, Jalan Ampang, 50450 Kuala Lumpur, Wilayah Persekutuan, Kuala Lumpur. · Garhoud Community, Office 302, Dubai, United Arab Emirates · 202/37, Barrack St Perth WA 6000
- Find Us: LinkedIn → Masryef Group
- © Masryef 2025.

**Issues:** The copyright year is out of date. There are no page links, language switcher or privacy/terms links. Phone numbers rely on flag emoji only, and addresses aren’t labelled by city.

## A note on the capture

The first automated capture showed a grey block over the “Why Masryef?” photo and blank award images. A slower capture showed both were loading artifacts, not real problems, so they are not listed as issues.
