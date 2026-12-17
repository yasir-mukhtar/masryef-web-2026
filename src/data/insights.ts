/* Insights (src/pages/insights/index.astro, docs/16): every piece Masryef has published, its news and
   its events, in one list, so the hero, the library and the news read the same thing.

   Where it comes from:
   - The four articles are today's masryef.com/insights (read on 6 November 2026): their published
     titles and dates, a reading time worked out from their length (about 230 words a minute), and
     one sentence from each, word for word (`quote`). Their addresses stay as they are (docs/10,
     section 11); until the articles move to this site, public/_redirects sends each address to the
     article on masryef.com.
   - The news is what the plan asks for (docs/10, 4.6): the new country directors, the brief's two
     new offers (Fast-Track and Masryef Academy), and the six awards on today's site as one entry
     (they have their own list on the About page). Masryef gave the dates on 8 December (docs/19);
     the six awards are dated to the month only, and the Fast-Track item is hidden until the
     regulator's update.
   - Events: none yet. They show here as soon as Masryef gives real ones.
   - Words new to this page (who each piece is for, what a news item means for a buyer, the
     headlines of the news) are drawn from the articles and the brief; for Masryef to review.
   - Each news item has its own page, /insights/news/<slug>/, with a short story (`body`) drafted
     only from what this site already says (the services in site.ts, Fast-Track and the awards on
     the Expertise and home pages, the country directors on About, the Academy's programmes). Every
     news page says it is a draft for Masryef to review.

   Who a piece is for uses the six kinds of client in site.ts (their slugs), so the library's
   choice reads the same as Who we serve; 'all' means every kind of client. */

export type Kind = 'article' | 'news' | 'event';
export type Topic = 'markets' | 'regulation' | 'shariah-contracts' | 'governance' | 'digital-assets';

export const topics: Record<Topic, string> = {
  markets: 'Market trends',
  regulation: 'Regulation',
  'shariah-contracts': 'Shariah contracts',
  governance: 'Governance',
  'digital-assets': 'Digital assets',
};

export type Insight = {
  slug: string;
  kind: Kind;
  title: string;
  /** ISO date. A news item whose day is not known yet shows only `year`; its date here is a
      placeholder at the start of that year, so it sorts after the pieces of that year whose day is
      known, and orders the year-only items among themselves */
  date: string;
  /** shown instead of the full date when only the year (or the month) is known */
  year?: string;
  /** kept out of the site for now (Fast-Track's news, until the regulator's update: Masryef, 8 December) */
  hidden?: boolean;
  /** shown beside the date when the date itself is still to come from Masryef */
  dateNote?: string;
  /** reading time in minutes (articles) */
  minutes?: number;
  /** the kinds of client it is written for (site.ts sector slugs), or 'all' */
  for: string[] | 'all';
  /** articles: who it is for, finishing the sentence "If you…" */
  reader?: string;
  /** the piece's own words for who it is for, word for word, when it names its readers */
  audience?: string;
  /** news: what it means for a buyer, in one sentence */
  means?: string;
  /** one sentence from the piece, word for word */
  quote?: string;
  /** what it covers, in one line */
  summary: string;
  topics: Topic[];
  markets: string[];
  /** news: who gave the award */
  source?: string;
  /** news: the section of the site that covers the subject, as its link reads ("Fast-Track
      certification"), and its address (`goHref`); the news page ends with it */
  go?: string;
  goHref?: string;
  /** news: the story itself, a few short paragraphs. Drafted from what this site already says,
      nothing new; shown on its own page (src/pages/insights/news/[slug].astro), marked there for
      Masryef to review */
  body?: string[];
  /** news written for no one in particular: what the "For…" column says instead ("About Masryef") */
  forLabel?: string;
  href: string;
  /** the lead story's cover: up to three words the piece turns on, in its own terms, and the
      words on its way in ("Read the guide") */
  cover?: { points: string[]; caption: string; read: string };
  /** what Masryef should confirm before launch */
  confirm?: string;
};

export type Event = {
  slug: string;
  title: string;
  /** ISO date of the first day */
  date: string;
  city: string;
  country: string;
  /** what Masryef does there */
  role: 'Speaking' | 'Hosting' | 'Attending';
  for: string[] | 'all';
  href: string;
};

export const insights: Insight[] = [
  {
    slug: 'definitive-guide-to-global-islamic-finance-fintech',
    kind: 'article',
    title: 'The Definitive Guide to Global Islamic Finance & Fintech in 2026',
    date: '2026-07-06',
    minutes: 10,
    for: 'all',
    reader: 'are an issuer, a fintech or a financial institution in Islamic finance, or entering it',
    audience: 'For issuers, fintechs, and financial institutions operating in or entering the Islamic finance space',
    quote: 'Businesses that only track one of these forces are already behind.',
    summary:
      'How big Islamic finance is in 2026, who leads it, five trends, the risks worth watching and the rules taking shape for the rest of the year.',
    topics: ['markets', 'regulation', 'digital-assets'],
    markets: ['Saudi Arabia', 'UAE', 'Malaysia', 'Indonesia', 'Pakistan', 'UK', 'Uzbekistan', 'Bahrain'],
    href: '/definitive-guide-to-global-islamic-finance-fintech/',
    /* the guide's own words: "What makes 2026 different is the convergence of three forces that used
       to move independently: capital, technology, and governance." */
    cover: {
      points: ['Capital', 'Technology', 'Governance'],
      caption: 'The three forces that used to move independently, converging in 2026',
      read: 'Read the guide',
    },
  },
  {
    slug: 'governance-under-the-consumer-credit-commission',
    kind: 'article',
    title: 'Why Governance Matters in the Era of the Consumer Credit Commission (CCC)',
    date: '2026-06-11',
    minutes: 9,
    for: ['financing-ar-rahnu', 'fintech'],
    reader: 'lend to consumers in Malaysia',
    quote: 'The Malaysian consumer credit landscape is entering a new chapter.',
    summary:
      'What the Consumer Credit Act 2025 and its new commission ask of credit companies, BNPL operators, leasing and factoring providers, and where governance usually falls short.',
    topics: ['regulation', 'governance'],
    markets: ['Malaysia'],
    href: '/governance-under-the-consumer-credit-commission/',
  },
  {
    slug: 'shariah-advisory-for-fintech-malaysia',
    kind: 'article',
    title: 'Shariah Advisory for Fintech Malaysia: What Every Founder Should Know',
    date: '2026-06-04',
    minutes: 7,
    for: ['fintech'],
    reader: 'are founding a fintech in Malaysia',
    quote: 'For founders in Muslim-majority markets like Malaysia, just innovating isn’t enough anymore.',
    summary:
      'What Shariah advice covers, why to bring it in early, the mistakes founders make most often, and why Malaysia leads Islamic fintech.',
    topics: ['shariah-contracts', 'governance'],
    markets: ['Malaysia'],
    href: '/shariah-advisory-for-fintech-malaysia/',
  },
  {
    slug: 'agile-shariah-advisory-for-fintech-in-malaysia',
    kind: 'article',
    title: '4 Powerful Strategies for Agile Shariah Advisory for Fintech in Malaysia',
    date: '2026-05-14',
    minutes: 3,
    for: ['fintech', 'digital-assets'],
    reader: 'ship fast and need Shariah review to keep up',
    summary:
      'Why the adviser belongs in the product team, and how it works under Malaysia’s framework, in Dubai and the UAE, and for crypto and Web3.',
    topics: ['shariah-contracts', 'regulation', 'digital-assets'],
    markets: ['Malaysia', 'UAE'],
    href: '/agile-shariah-advisory-for-fintech-in-malaysia/',
  },

  /* ---------- news: from the brief and today's site; dates from Masryef's answers of 8 December (docs/19) ---------- */
  {
    slug: 'fund-services',
    kind: 'news',
    title: 'Fund Development and Asset Management: our two services for funds',
    date: '2026-01-25',
    for: ['funds'],
    means: 'From a fund’s structure to its endorsement, then as its Shariah adviser while it invests.',
    summary: 'Fund structuring before launch, and screening, ongoing review and purification guidance once the fund invests.',
    topics: ['shariah-contracts'],
    markets: ['Malaysia', 'Labuan'],
    go: 'Fund Development and Asset Management',
    goHref: '/expertise/#fund-development',
    href: '/insights/news/fund-services/',
    body: [
      'Masryef now offers two services for Islamic funds, one for each stage of a fund’s life: Fund Development, for when you set up a fund, and Asset Management, for while it invests.',
      'With Fund Development, we shape a new fund with you: its model, its Shariah rules and the documents investors read, so it is ready for endorsement before the first investment. It is for fund and asset managers launching an Islamic fund, a private credit or a private equity vehicle.',
      'With Asset Management, we act as the Shariah adviser to asset managers running Islamic funds, mandates and portfolios. We set the screening criteria, screen what they hold, keep reviewing it while it is held, and guide the purification of any income outside the rules.',
      'Masryef is a registered Shariah adviser with the Securities Commission Malaysia and the Labuan Financial Services Authority, so it can be appointed as the Shariah adviser for funds under either.',
    ],
  },
  {
    slug: 'ifn-investor-best-consultancy',
    kind: 'news',
    title: 'IFN Investor Best Consultancy for the Islamic funds industry',
    date: '2026-02-02',
    for: ['funds'],
    means: 'Recognised at the IFN Awards for our consultancy to the Islamic funds industry.',
    summary: 'IFN Investor Best Consultancy, Islamic Funds Industry, at the IFN Awards 2025.',
    topics: [],
    markets: [],
    source: 'IFN Awards',
    go: 'Our awards',
    goHref: '/#awards',
    href: '/insights/news/ifn-investor-best-consultancy/',
    body: [
      'Masryef received IFN Investor Best Consultancy for the Islamic funds industry at the IFN Awards 2025.',
      'It was one of two awards from Islamic Finance News that year: Masryef was also named Best Islamic Finance Consultancy, for the second year running.',
      'Masryef advises funds from their structure to their endorsement, through its Fund Development service, and acts as their Shariah adviser while they invest, through Asset Management.',
    ],
  },
  {
    slug: 'country-directors',
    kind: 'news',
    title: 'Country directors in the UAE, Australia, Uzbekistan, Singapore and Indonesia',
    date: '2026-05-14',
    for: 'all',
    means: 'Masryef now has someone on the ground in these five markets, with Kuala Lumpur and Dubai behind them.',
    summary: 'Masryef now works in six countries: the Kuala Lumpur headquarters, a hub in Dubai and five country directors.',
    topics: ['markets'],
    markets: ['UAE', 'Australia', 'Uzbekistan', 'Singapore', 'Indonesia'],
    go: 'Our six countries',
    goHref: '/about/#presence',
    href: '/insights/news/country-directors/',
    body: [
      'Masryef now has a country director in each of five markets: the UAE, Australia, Uzbekistan, Singapore and Indonesia.',
      'They work with our headquarters in Kuala Lumpur and our hub in Dubai, so Masryef is now one team in six countries.',
      'Abdulla Mohamed Aljaberi looks after the UAE from Dubai, Edham Abdul Rahman looks after Australia from Perth, Abdulla Butaev looks after Uzbekistan from Tashkent, Hamrey Mohamad looks after Singapore, and Nurul Meirama Irsyan looks after Indonesia.',
      'For clients in these markets, it means someone from Masryef on the ground, with the full team in Kuala Lumpur and Dubai behind them.',
    ],
  },
  {
    slug: 'fast-track',
    kind: 'news',
    title: 'Fast-Track: a Shariah certificate in 3 days',
    date: '2026-01-03',
    year: '2026',
    hidden: true,
    for: ['financing-ar-rahnu'],
    means: 'A standard Islamic financing or Ar\u2011Rahnu product can be certified in 3 days.',
    summary: 'A new offer for Islamic financing and Ar\u2011Rahnu products that follow common structures.',
    topics: ['shariah-contracts'],
    markets: ['Malaysia'],
    go: 'Fast-Track certification',
    goHref: '/expertise/#fast-track',
    href: '/insights/news/fast-track/',
    body: [
      'Fast-Track is a new way to get a Shariah certificate in 3 days, for standard Islamic financing and Ar\u2011Rahnu products.',
      'These products follow common structures, such as murabahah or tawarruq, so the review is quick. Fast-Track is for money lenders, credit companies and cooperatives that offer Islamic financing, and for Ar\u2011Rahnu operators.',
      'You send a complete pack. On the first day we review it, on the second we go through questions and fixes, and on the third you have your Shariah certificate.',
      'A product that is new or complex does not go through Fast-Track: it goes to a standard engagement instead.',
    ],
    confirm: 'The launch date, and the day plan (being confirmed on the Expertise page).',
  },
  {
    slug: 'masryef-academy',
    kind: 'news',
    title: 'Masryef Academy: training taught by the people who do the advisory work',
    date: '2026-06-06',
    for: 'all',
    means: 'Your team, or your university, can now learn Islamic finance from practitioners.',
    summary: 'Micro-credentials, masterclasses, an elective course and study visits, starting with a programme for Uzbekistan.',
    topics: ['markets'],
    markets: ['Uzbekistan', 'Malaysia'],
    go: 'Masryef Academy',
    goHref: '/academy/',
    href: '/insights/news/masryef-academy/',
    body: [
      'Masryef Academy teaches Islamic finance through the people who do the advisory work, for teams in the industry and for universities.',
      'It starts with four programmes. The Islamic Finance Micro-Credential: three practical certificates of seven modules each. The Islamic Finance Masterclass Series: four focused masterclasses for people who teach, research or lead in Islamic finance.',
      'The Elective Islamic Finance Course, “Islamic Finance 101”: an 18-week elective a university can add to its programme. And University & industry engagement: study visits to Malaysia, or Masryef experts visiting your country.',
    ],
  },
  {
    slug: 'six-awards',
    kind: 'news',
    title: 'Six awards since 2024, the latest in 2026',
    date: '2026-10-01',
    year: 'October 2026',
    for: 'all',
    means:
      'Best Islamic Boutique Finance Consultancy (Triple A Awards, 2026), Best Islamic Finance Consultancy in 2024 and 2025 (IFN), and three more.',
    summary: 'Triple A Awards, Islamic Finance News Awards and the Global Islamic Fintech Awards.',
    topics: [],
    markets: [],
    source: 'Triple A, IFN, Global Islamic Fintech Awards',
    forLabel: 'About Masryef',
    go: 'Our awards',
    goHref: '/#awards',
    href: '/insights/news/six-awards/',
    body: [
      'Masryef has received six awards since 2024, from the Triple A Awards, the Islamic Finance News Awards (IFN) and the Global Islamic Fintech Awards.',
      'In 2026, Best Islamic Boutique Finance Consultancy, the Islamic Finance Consulting Award at the Triple A Awards.',
      'In 2025, Best Islamic Finance Consultancy at the IFN Awards, for the second year running, and IFN Investor Best Consultancy for the Islamic funds industry.',
      'In 2024, Best Islamic Finance Consultancy and Best Musharakah Deal of the Year at the IFN Awards, and Best Islamic Financial Product Innovation at the Global Islamic Fintech Awards.',
    ],
  },
];

/* Events: none confirmed yet (docs/10, 4.6: "Upcoming events, shown when there are any"). */
export const events: Event[] = [];

/* Where we've been (docs/17, section 6; built in docs/19): past events, from the photos Masryef
   shared on 8 December ("Highlight event" folder). The folder held photos only, no names, dates or
   lines, so each event is named from what its own photos show (the slides and the backdrops), dated
   from the camera (Tashkent) or the month the photos were sent (Hong Kong), and marked for Masryef
   to confirm. Photos of visits that could not be named (Al Rajhi, BSAS, EXIM, CGC and a Dubai
   portrait) wait for their names. */
export type PastEvent = {
  slug: string;
  title: string;
  /** shown as written: a full date when known, otherwise the month */
  when: string;
  /** ISO date, for sorting and <time> */
  date: string;
  city: string;
  /** left empty where the city says it all (Hong Kong) */
  country: string;
  role: 'Hosted by Masryef' | 'Masryef speaking';
  line: string;
  photos: { src: string; w: number; h: number; alt: string }[];
  confirm?: string;
};
export const pastEvents: PastEvent[] = [
  {
    slug: 'hong-kong-family-office-2026',
    title: 'Global Family Office New Era Summit',
    when: 'November 2026',
    date: '2026-11-11',
    city: 'Hong Kong',
    country: '',
    role: 'Masryef speaking',
    line: 'On stage at the summit, marking Hong Kong’s first Shariah-compliant open-ended fund company, and at the HKFA Global Family Office Association’s 11th anniversary gala.',
    photos: [
      { src: '/images/events/hong-kong-2026-1.jpg', w: 1080, h: 810, alt: 'Khairil Anuar on stage in Hong Kong, his slide titled Hong Kong’s first Shariah-compliant open-ended fund company' },
      { src: '/images/events/hong-kong-2026-2.jpg', w: 1600, h: 1067, alt: 'Masryef at the Family Office New Era Summit' },
      { src: '/images/events/hong-kong-2026-3.jpg', w: 1600, h: 1066, alt: 'Khairil Anuar on stage at the HKFA 11th anniversary gala dinner' },
    ],
    confirm: 'The event’s name and day, and the line on Masryef’s part.',
  },
  {
    slug: 'masryef-connect-tashkent-2026',
    title: 'Masryef Connect Uzbekistan: an Islamic finance C-suite gathering',
    when: '26 August 2026',
    date: '2026-08-26',
    city: 'Tashkent',
    country: 'Uzbekistan',
    role: 'Hosted by Masryef',
    line: 'Masryef brought Islamic finance leaders together in Tashkent for an afternoon of talks and conversation.',
    photos: [
      { src: '/images/events/tashkent-2026-1.jpg', w: 1600, h: 1029, alt: 'Two speakers open Masryef Connect Uzbekistan in front of the event’s slide' },
      { src: '/images/events/tashkent-2026-2.jpg', w: 1600, h: 1067, alt: 'A Masryef speaker in conversation on stage in Tashkent' },
      { src: '/images/events/tashkent-2026-3.jpg', w: 1600, h: 1067, alt: 'Guests in conversation around a table at the Tashkent gathering' },
    ],
    confirm: 'The event’s name and the line on Masryef’s part.',
  },
];

/* newest first */
export const byDate = (a: { date: string }, b: { date: string }) => b.date.localeCompare(a.date);
const shown = insights.filter((p) => !p.hidden);
export const articles = shown.filter((p) => p.kind === 'article').sort(byDate);
export const news = shown.filter((p) => p.kind === 'news').sort(byDate);
export const everything = [...shown].sort(byDate);

/* the lead story: the newest article (a piece can be chosen instead by giving it a cover) */
export const lead = articles.find((a) => a.cover) ?? articles[0];

const fmt = new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
const fmtShort = new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' });
/** "6 July 2026", or the year alone when the day is not known */
export const dateOf = (p: { date: string; year?: string }) => p.year ?? fmt.format(new Date(p.date));
export const shortDateOf = (p: { date: string; year?: string }) => p.year ?? fmtShort.format(new Date(p.date));

/** is the piece written for this kind of client? ('all' pieces are for everyone) */
export const isFor = (p: { for: string[] | 'all' }, sector: string) => p.for === 'all' || p.for.includes(sector);

/** who an article is for, the same words wherever it appears: its own words when it names its
    readers ("For issuers, fintechs…"), otherwise ours ("If you lend to consumers in Malaysia") */
export const readerOf = (p: { audience?: string; reader?: string }) => p.audience ?? (p.reader ? `If you ${p.reader}` : '');

/* Hear it in person (docs/16, section 3): until Masryef has public dates, the ways to have it in the
   room, each in the words of a service or programme it already offers (site.ts): board-level advice
   from Business & Operational Strategy, and Masryef Academy's masterclasses and study visits. The
   board briefing's format is not known yet, so the page says "on request" and marks it to confirm. */
export type Session = {
  slug: string;
  title: string;
  /** the calendar page: whose room or where, then how long, when known */
  where: string;
  about?: string;
  big: string;
  unit?: string;
  /** read out in place of the page */
  said: string;
  for: string;
  what: string;
  href: string;
  ask: string;
  /** shown on the page, small, when part of it is still to come from Masryef */
  confirm?: string;
};

export const sessions: Session[] = [
  {
    slug: 'board-briefing',
    title: 'A briefing for your board',
    where: 'Your board',
    big: 'On request',
    said: 'On request.',
    for: 'For founders and institutions planning a new Islamic finance business or entering a new market.',
    what: 'Board-level advice on governance and compliance, from our strategy team.',
    href: '/?path=advisory#contact',
    ask: 'Ask for a briefing',
  },
  {
    slug: 'masterclass',
    title: 'A masterclass',
    where: 'On site',
    big: '2.5–3',
    unit: 'hours',
    said: 'On site, 2.5 to 3 hours.',
    for: 'For lecturers, PhD students, academic staff and senior management.',
    what: 'Dual banking and regulation, Islamic treasury, Islamic banking or takaful, from Masryef Academy.',
    href: '/?path=academy#contact',
    ask: 'Ask for a masterclass',
  },
  {
    slug: 'study-visit',
    title: 'A study visit to Malaysia',
    where: 'Malaysia',
    about: 'about',
    big: '6',
    unit: 'days',
    said: 'In Malaysia, about 6 days.',
    for: 'For universities and institutions outside Malaysia.',
    what: 'Knowledge-sharing sessions, bank and university visits and a strategy workshop; or our experts visit your country.',
    href: '/?path=academy#contact',
    ask: 'Ask for a study visit',
  },
];
