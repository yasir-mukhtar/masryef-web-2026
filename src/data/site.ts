/* Content for the wireframe pages, from the whole-site plan (docs/10). One source, so every page
   that lists services, sectors, firsts or programmes says the same thing. Anything still to come
   from Masryef is marked `todo` and shows on the page as "to confirm". */
import faqData from './faqs.json';

export type Link = { label: string; href: string };

export const definition =
  'Masryef is a global, agile Shariah advisory firm, native to both business and Shariah. Founded in Kuala Lumpur in 2018, with a hub in Dubai and representatives in Australia, Uzbekistan, Singapore and Indonesia, we help banks, funds and fintechs in 13+ countries design, certify and run Shariah-compliant products, many of them the first of their kind.';

/* ---------- Expertise ---------- */
export type Service = {
  slug: string;
  name: string;
  short: string;
  /** when in a product's life you need it (Expertise page, docs/13), and which half of
      "Business savvy, Shariah ready" it belongs to */
  stage: string;
  side: 'business' | 'shariah';
  intro: string;
  forWho: string;
  gets: string[];
  steps: string[];
  sectors: string[];
  faq: string[];
};

export const services: Service[] = [
  {
    slug: 'shariah-endorsement',
    name: 'Shariah Endorsement & Certification',
    short: 'Review that ends in the Shariah certificate your product needs to launch.',
    stage: 'Before you launch',
    side: 'shariah',
    intro: 'We review your product, its contracts and your business model, and issue the Shariah endorsement regulators, partners and customers ask for.',
    forWho: 'Fintechs, banks, funds and platforms with a product ready for review.',
    gets: [
      'Product, contract and business-model review leading to the certificate',
      'Documentation review',
      'Ongoing support after certification',
    ],
    steps: ['Send your product and documents', 'Shariah review', 'Questions and fixes', 'Endorsement and certificate', 'Support after launch'],
    sectors: ['fintech', 'banks', 'financing-ar-rahnu'],
    faq: ['Is Masryef registered with any regulators or industry bodies?', 'How do you ensure regulatory compliance in Malaysia?'],
  },
  {
    slug: 'strategy',
    name: 'Business & Operational Strategy',
    short: 'From idea to a Shariah-ready business model, governance and market entry.',
    stage: 'When it is an idea',
    side: 'business',
    intro: 'We shape the business before the product: the model, the governance and the route into a regulated market.',
    forWho: 'Founders and institutions planning a new Islamic finance business or entering a new market.',
    gets: ['Business model roadmap', 'Governance and compliance alignment', 'Board-level advice', 'Regulatory and market entry'],
    steps: ['Workshop on the idea', 'Business model and roadmap', 'Governance set-up', 'Regulatory route', 'Hand-over to product build'],
<<<<<<< HEAD
=======
    firsts: ['islamic-digital-bank', 'crevistone-private-credit'],
>>>>>>> bcf8251ddd19a647c9f07c2bd48d2c58f2cac4cf
    sectors: ['banks', 'funds', 'system-providers'],
    faq: ['What makes Masryef different from other Shariah advisors?', 'Does Masryef work on global Islamic finance projects?'],
  },
  {
    slug: 'product-development',
    name: 'Product Development',
    short: 'Islamic finance products structured for scale, from the contract to the documents.',
    stage: 'While you build it',
    side: 'business',
    intro: 'We design the product with you: its Shariah structure, the contracts behind it and the documents your regulator and customers will read.',
    forWho: 'Teams building a new Islamic finance product or adapting a conventional one.',
<<<<<<< HEAD
    gets: ['Shariah product structuring', 'Contract design', 'Term sheets and transaction guides', 'Product documentation'],
    steps: ['Product brief', 'Shariah structure', 'Contracts', 'Documents', 'Endorsement'],
    sectors: ['fintech', 'digital-assets', 'banks'],
    faq: ['How does Masryef support product development?', 'Does Masryef only provide advisory, or also implementation?'],
  },
  {
    slug: 'system-development',
    name: 'System Development',
    short: 'Shariah rules built into your systems, workflows and integrations.',
    stage: 'While you build it',
    side: 'business',
    intro: 'We help build the system that runs the product, so Shariah compliance is part of how it works, not a document on the side.',
    forWho: 'Institutions, fintechs and system providers whose software has to run Islamic finance products.',
    gets: ['Workflow design', 'System development', 'System integration', 'Shariah rules and checks inside the system'],
    steps: ['Process review', 'Workflow design', 'Rules in the system', 'Testing with the product', 'Go-live check'],
    sectors: ['system-providers', 'fintech', 'digital-assets'],
    faq: ['Does Masryef only provide advisory, or also implementation?', 'Can Masryef support digital transformation in Islamic finance?'],
  },
  {
    slug: 'fund-development',
    name: 'Fund Development',
    short: 'Shariah structuring for new Islamic funds, from the fund’s model to its endorsement.',
    stage: 'When you set up a fund',
    side: 'business',
    intro: 'We shape a new fund with you: its model, its Shariah rules and the documents investors read, so it is ready for endorsement before the first investment.',
    forWho: 'Fund and asset managers launching an Islamic fund, private credit or private equity vehicle.',
    gets: ['Fund model and Shariah structure', 'Fund documents and prospectus review', 'Shariah adviser appointment', 'Endorsement for launch'],
    steps: ['Fund brief', 'Shariah structure', 'Documents', 'Endorsement', 'Launch'],
    sectors: ['funds'],
    faq: ['Does Masryef advise Islamic funds and asset managers?', 'Can Masryef act as the Shariah adviser for a fund in Malaysia or Labuan?'],
  },
  {
    slug: 'asset-management',
    name: 'Asset Management',
    short: 'Shariah screening and ongoing review for Islamic funds and portfolios.',
    stage: 'While the fund invests',
    side: 'shariah',
    intro: 'We screen what a fund or portfolio holds against Shariah criteria, keep screening it while it is held, and guide the purification of any income outside the rules.',
    forWho: 'Fund and asset managers running Islamic funds, mandates or portfolios.',
    gets: ['Shariah compliance screening', 'Ongoing portfolio review', 'Purification guidance', 'Reports for investors'],
    steps: ['Screening criteria', 'Initial screening', 'Ongoing review', 'Purification', 'Report'],
    sectors: ['funds'],
    faq: ['Do you provide Shariah screening for funds and portfolios?', 'Does Masryef advise Islamic funds and asset managers?'],
=======
    gets: ['Shariah product structuring', 'Workflow and system development', 'System integration', 'Contracts, term sheets and transaction guides'],
    steps: ['Product brief', 'Shariah structure', 'Workflow and system design', 'Contracts and documents', 'Endorsement'],
    firsts: ['choco-up-rbf', 'lyte-commission', 'ieo-platform'],
    sectors: ['fintech', 'digital-assets', 'system-providers'],
    faq: ['Does Masryef only provide advisory, or also implementation?', 'How does Masryef support product development?'],
>>>>>>> bcf8251ddd19a647c9f07c2bd48d2c58f2cac4cf
  },
  {
    slug: 'shariah-review-audit',
    name: 'Shariah Review & Audit',
    short: 'Independent review and audit, so a live product stays compliant.',
    stage: 'Once you are live',
    side: 'shariah',
    intro: 'Once you are live, we check that the product still runs the way it was approved, and help your team apply the guidelines day to day.',
    forWho: 'Live products and institutions that need independent Shariah review or audit.',
    gets: ['Independent Shariah review', 'Shariah audit', 'Help applying the guidelines in daily operations'],
    steps: ['Scope and sample', 'Review or audit', 'Findings', 'Fixes and follow-up', 'Report'],
<<<<<<< HEAD
=======
    firsts: ['asset-based-p2p'],
>>>>>>> bcf8251ddd19a647c9f07c2bd48d2c58f2cac4cf
    sectors: ['banks', 'funds', 'fintech', 'digital-assets'],
    faq: ['Does Masryef provide Shariah audit services?'],
  },
];

export const fastTrack = {
  name: 'Fast-Track Certification',
  short: 'Your Shariah certificate in 3 days, for Islamic financing and Ar-Rahnu products.',
};

/* ---------- Sectors ---------- */
export type Sector = {
  slug: string;
  name: string;
  forYou: string;
  includes: string;
  challenges: string[];
  services: string[];
  firsts: string[];
  regulators: string[];
};

export const sectors: Sector[] = [
  {
    slug: 'banks',
    name: 'Banks & Islamic financial institutions',
    forYou: 'For you if you run an Islamic bank, an Islamic window, a digital bank or a takaful business.',
    includes: 'Islamic banks and windows, digital banks, takaful',
    challenges: ['New digital products on old approvals', 'Governance that satisfies the central bank', 'Independent Shariah review'],
    services: ['strategy', 'shariah-review-audit', 'shariah-endorsement'],
    firsts: ['islamic-digital-bank'],
    regulators: ['Securities Commission Malaysia', 'Bank Negara Malaysia (framework we work under)'],
  },
  {
    slug: 'funds',
    name: 'Funds & capital markets',
    forYou: 'For you if you manage funds, private credit or private equity.',
    includes: 'Fund and asset managers, private credit, private equity',
    challenges: ['Screening and structuring investments', 'Fund documents that pass review', 'Ongoing compliance for investors'],
    services: ['fund-development', 'asset-management', 'shariah-endorsement', 'shariah-review-audit'],
    firsts: ['crevistone-private-credit', 'azimuth-pe-secondary'],
    regulators: ['Securities Commission Malaysia', 'Labuan FSA'],
  },
  {
    slug: 'fintech',
    name: 'Fintech & digital finance',
    forYou: 'For you if you build P2P, crowdfunding, BNPL, EWA, e-wallets, payments or embedded finance.',
    includes: 'P2P, crowdfunding, BNPL, EWA, e-wallets, payments, embedded finance, robo-advisers',
    challenges: ['Structures nobody has approved before', 'Launching fast without cutting corners', 'Regulators and users who need proof'],
<<<<<<< HEAD
    services: ['product-development', 'system-development', 'shariah-endorsement', 'shariah-review-audit'],
=======
    services: ['product-system-development', 'shariah-endorsement', 'strategy', 'shariah-review-audit'],
>>>>>>> bcf8251ddd19a647c9f07c2bd48d2c58f2cac4cf
    firsts: ['paywatch-ewa', 'split-bnpl', 'lyte-commission', 'choco-up-rbf', 'p2p-crowdfunding'],
    regulators: ['Securities Commission Malaysia'],
  },
  {
    slug: 'digital-assets',
    name: 'Digital assets & tokenisation',
    forYou: 'For you if you run an exchange, an IEO platform or tokenise real-world assets.',
    includes: 'Exchanges, IEO platforms, tokenised real-world assets',
    challenges: ['Deciding which tokens are permissible', 'New asset classes with no precedent', 'Disclosure for Muslim investors'],
<<<<<<< HEAD
    services: ['product-development', 'system-development', 'shariah-endorsement', 'shariah-review-audit'],
=======
    services: ['product-system-development', 'shariah-endorsement', 'shariah-review-audit'],
>>>>>>> bcf8251ddd19a647c9f07c2bd48d2c58f2cac4cf
    firsts: ['tokenised-art', 'ieo-platform'],
    regulators: ['Securities Commission Malaysia'],
  },
  {
    slug: 'financing-ar-rahnu',
    name: 'Financing, Ar-Rahnu & cooperatives',
    forYou: 'For you if you are a credit company, money lender, Ar-Rahnu operator or cooperative.',
    includes: 'Credit companies, money lenders, Ar-Rahnu operators, cooperatives (SKM)',
    challenges: ['A certificate without a long engagement', 'Standard products, small teams', 'Cooperative rules (SKM)'],
    services: ['shariah-endorsement', 'shariah-review-audit'],
    firsts: [],
    regulators: ['Suruhanjaya Koperasi Malaysia (SKM)'],
  },
  {
    slug: 'system-providers',
    name: 'System & technology providers',
    forYou: 'For you if you build core-banking, payment or other software that Islamic financial institutions run on.',
    includes: 'Core-banking vendors, payment and software providers, system integrators',
    challenges: ['Making software Shariah-ready for clients', 'Shariah rules that live inside the system', 'Explaining compliance to buyers'],
<<<<<<< HEAD
    services: ['system-development', 'strategy'],
=======
    services: ['product-system-development', 'strategy'],
>>>>>>> bcf8251ddd19a647c9f07c2bd48d2c58f2cac4cf
    firsts: [],
    regulators: [],
  },
];

/* ---------- Firsts (docs/10, 4.3): clients, years and permissions all to confirm ---------- */
export type First = { slug: string; title: string; client: string; market: string; sector: string; services: string[] };

export const firsts: First[] = [
  { slug: 'crevistone-private-credit', title: 'First Shariah-compliant private credit fund', client: 'Crevistone International', market: 'Market to confirm', sector: 'funds', services: ['strategy', 'shariah-endorsement'] },
  { slug: 'choco-up-rbf', title: 'First Shariah-compliant revenue-based financing', client: 'Choco Up', market: 'Market to confirm', sector: 'fintech', services: ['product-development', 'shariah-endorsement'] },
  { slug: 'lyte-commission', title: 'First Shariah-compliant commission-based financing', client: 'Lyte', market: 'Market to confirm', sector: 'fintech', services: ['product-development', 'shariah-endorsement'] },
  { slug: 'paywatch-ewa', title: 'First Islamic earned wage access (EWA) platform', client: 'Paywatch', market: 'Market to confirm', sector: 'fintech', services: ['shariah-endorsement'] },
  { slug: 'split-bnpl', title: 'First Shariah-compliant BNPL operator', client: 'Split', market: 'Market to confirm', sector: 'fintech', services: ['shariah-endorsement'] },
  { slug: 'azimuth-pe-secondary', title: 'First Shariah-compliant private equity secondary market', client: 'Azimuth Global Partners', market: 'Market to confirm', sector: 'funds', services: ['strategy', 'shariah-endorsement'] },
  { slug: 'tokenised-art', title: 'First Shariah-compliant tokenised share on art and antique assets', client: 'Client to confirm', market: 'World', sector: 'digital-assets', services: ['product-development'] },
  { slug: 'p2p-crowdfunding', title: 'First regulated Shariah-compliant P2P crowdfunding platform', client: 'Client to confirm', market: 'World', sector: 'fintech', services: ['shariah-endorsement'] },
  { slug: 'ieo-platform', title: 'First Shariah-compliant Initial Exchange Offering (IEO) platform', client: 'Client to confirm', market: 'Malaysia', sector: 'digital-assets', services: ['product-development'] },
  { slug: 'asset-based-p2p', title: 'First asset-based P2P financing platform', client: 'Client to confirm', market: 'Malaysia', sector: 'fintech', services: ['shariah-review-audit'] },
  { slug: 'islamic-digital-bank', title: 'First Islamic digital bank', client: 'Client to confirm', market: 'Malaysia', sector: 'banks', services: ['strategy'] },
];

/* ---------- Academy (docs/10, 4.5) ---------- */
export type Programme = {
  slug: string;
  name: string;
  forWho: string;
  format: string;
  overview: string;
  outcomes: string[];
  modules: { title: string; items?: string[] }[];
  certificate: string;
};

export const programmes: Programme[] = [
  {
    slug: 'micro-credential',
    name: 'Islamic Finance Micro-Credential',
    forWho: 'Bachelor’s and MBA students, and people with no Islamic finance background',
    format: 'Short intensive, about 3 days or as agreed · face to face, hybrid or online · 60% class activity, 40% final exam',
    overview: 'Three practical certificates of seven modules each, taught by the people who do the advisory work.',
    outcomes: ['Explain how Islamic finance products work', 'Read a Shariah structure in a real case', 'Talk to fintech and banking teams in their language'],
    modules: [
      { title: 'Applied Islamic Finance', items: ['Banking products', 'Module 2: dual banking and regulation, or legal issues and documentation (to confirm)', 'Financial system', 'Capital market', 'Funds and treasury', 'Fintech', 'Alternatives to banking'] },
      { title: 'Islamic Finance Innovation, Investments & Fintech', items: ['P2P', 'Equity crowdfunding', 'EWA and merchant financing', 'Revenue-based financing', 'BNPL', 'Takatech', 'Investment schemes'] },
      { title: 'Digital Solutions & Fintech', items: ['Fintech overview', 'Disruptive innovation', 'AI and machine learning', 'Crypto-assets and blockchain', 'IEO and STO cases', 'Digital banking', 'Governance for fintech'] },
    ],
    certificate: 'Masryef Academy certificate of completion',
  },
  {
    slug: 'masterclass',
    name: 'Islamic Finance Masterclass Series',
    forWho: 'Lecturers, PhD students, academic staff and senior management',
    format: 'Expert-led sessions of 2.5 to 3 hours, with optional extended sessions, on site',
    overview: 'Four focused masterclasses for people who teach, research or lead in Islamic finance.',
    outcomes: ['Go deep on one subject in one session', 'Learn from practitioners’ cases', 'Take away material to teach or apply'],
    modules: [{ title: 'Dual Banking & Regulatory Framework' }, { title: 'Islamic Treasury', items: ['Money markets', 'Liquidity', 'FX'] }, { title: 'Islamic Banking', items: ['Business model', 'Structuring', 'Deposits and consumer financing'] }, { title: 'Takaful', items: ['Governance', 'Regulation', 'Operations'] }],
    certificate: 'Certificate of attendance (to confirm)',
  },
  {
    slug: 'elective-course',
    name: 'Elective Islamic Finance Course',
    forWho: 'Undergraduates in finance, accounting, economics, business or law',
    format: '18 weeks (3 to 4 months) · online or hybrid · run with a partner university',
    overview: '“Islamic Finance 101”: a full elective a university can add to its programme.',
    outcomes: ['Understand Islamic economics and Shariah contracts', 'Know the main markets and products', 'Be ready for a first job in the industry'],
    modules: [{ title: 'Islamic economics' }, { title: 'Shariah contracts' }, { title: 'Banking' }, { title: 'Money and capital markets' }, { title: 'Sukuk' }, { title: 'Takaful' }, { title: 'Zakat and waqf' }, { title: 'Risk, governance and fintech' }],
    certificate: 'University credit, with the partner university',
  },
  {
    slug: 'engagement',
    name: 'University & industry engagement',
    forWho: 'Universities and institutions outside Malaysia',
    format: 'Study visits to Malaysia (about 6 days), or Masryef experts visiting your country',
    overview: 'Bring your team to Malaysia’s Islamic finance industry, or bring our experts to yours.',
    outcomes: ['See Islamic banks and universities at work', 'Meet practitioners and regulators', 'Leave with a strategy for your institution'],
    modules: [{ title: 'Sample week', items: ['Knowledge-sharing sessions', 'Bank visits', 'University visits', 'Strategy workshop', 'Certificates'] }],
    certificate: 'Certificate at the end of the visit',
  },
];

export const trainers = [
  { name: 'Khairil Anuar', role: 'Banking' },
  { name: 'Izzam Khazar', role: 'Shariah, formerly Bank Negara Malaysia' },
  { name: 'Suhaidin Md Shaukat', role: 'Islamic treasury' },
  { name: 'Mohamad Khairul Daim', role: 'Shariah, legal and governance' },
];

/* ---------- People (docs/10, 4.2): placeholders, names as given ---------- */
export const people = {
  leaders: [
    { name: 'Khairil Anuar', role: 'Principal', country: 'Malaysia' },
    { name: 'Hilmi Hithir', role: 'Principal', country: 'Malaysia' },
    { name: 'Noor Maliana Mansor', role: 'Director, Masryef Academy', country: '' },
  ],
  officers: [
    { name: 'Muttmaein Zairul', role: 'Shariah Officer', country: '' },
    { name: 'Nurul Awfa', role: 'Shariah Officer', country: '' },
    { name: 'Munira Abu Bakar', role: 'Shariah Officer', country: '' },
  ],
  directors: [
    { name: 'Abdulla (full name to confirm)', role: 'Country director', country: 'United Arab Emirates' },
    { name: 'Edham Reza Shah Abdul Rahman', role: 'Country director', country: 'Australia' },
    { name: 'Hamrey Mohamad', role: 'Country director', country: 'Singapore' },
    { name: 'Nurul Meirama Irsyan', role: 'Country director', country: 'Indonesia' },
    { name: 'Abdulla (full name to confirm)', role: 'Country director', country: 'Uzbekistan' },
  ],
};

export const places = [
  { country: 'Malaysia', city: 'Kuala Lumpur', role: 'Headquarters', lead: 'The principals', address: '17-7, Plaza 138, Jalan Ampang, 50450 Kuala Lumpur', tel: '+603 2697 2692' },
  { country: 'United Arab Emirates', city: 'Dubai', role: 'Hub', lead: 'Abdulla (full name to confirm)', address: 'Garhoud Community, Office 302, Dubai', tel: '+971 4 235 9909' },
  { country: 'Australia', city: 'Perth', role: 'Representative', lead: 'Edham Reza Shah Abdul Rahman', address: '202/37 Barrack St, Perth WA 6000', tel: '+61 414 009 804' },
  { country: 'Singapore', city: '', role: 'Representative', lead: 'Hamrey Mohamad', address: '', tel: '' },
  { country: 'Indonesia', city: '', role: 'Representative', lead: 'Nurul Meirama Irsyan', address: '', tel: '' },
  { country: 'Uzbekistan', city: '', role: 'Representative', lead: 'Abdulla (full name to confirm)', address: '', tel: '' },
];

/* ---------- FAQ: today's 17 answers, grouped as the plan asks (docs/10, 6.8) ---------- */
export const faqGroups = [
  { id: 'about', name: 'About Masryef' },
  { id: 'regulation', name: 'Regulation' },
  { id: 'funds', name: 'Funds' },
  { id: 'services', name: 'Services' },
  { id: 'fintech', name: 'Fintech' },
  { id: 'fast-track', name: 'Fast-Track' },
  { id: 'academy', name: 'Masryef Academy' },
];
export const faqs: { group: string; q: string; a: string; todo?: boolean }[] = [
  ...faqData,
  { group: 'fast-track', q: 'Which products can go through Fast-Track?', a: 'Answer to come from Masryef.', todo: true },
  { group: 'fast-track', q: 'When do the 3 days start?', a: 'Answer to come from Masryef.', todo: true },
  { group: 'academy', q: 'Can a programme run in our country?', a: 'Answer to come from Masryef.', todo: true },
  { group: 'academy', q: 'Do you show fees?', a: 'Answer to come from Masryef.', todo: true },
];

export const faqFor = (questions: string[]) => faqs.filter((f) => questions.includes(f.q));

/* ---------- Insights: sample cards until the real posts move over ---------- */
export const posts = [
  { type: 'Article', title: 'Sample article title', date: 'Date', sector: 'Fintech', slug: 'sample-article' },
  { type: 'News', title: 'Sample news item: an award or a new country director', date: 'Date', sector: 'Masryef', slug: 'sample-article' },
  { type: 'Event', title: 'Sample event: a talk Masryef gives', date: 'Date', sector: 'Banks', slug: 'sample-article' },
  { type: 'Article', title: 'Sample article title', date: 'Date', sector: 'Digital assets', slug: 'sample-article' },
  { type: 'Article', title: 'Sample article title', date: 'Date', sector: 'Funds', slug: 'sample-article' },
  { type: 'News', title: 'Sample news item', date: 'Date', sector: 'Masryef', slug: 'sample-article' },
];

/* ---------- lookups ---------- */
export const serviceBy = (slug: string) => services.find((s) => s.slug === slug)!;
export const sectorBy = (slug: string) => sectors.find((s) => s.slug === slug)!;
export const firstBy = (slug: string) => firsts.find((f) => f.slug === slug)!;
export const allServiceLinks: Link[] = [
  ...services.map((s) => ({ label: s.name, href: `/expertise/${s.slug}/` })),
  { label: fastTrack.name, href: '/expertise/fast-track/' },
];
