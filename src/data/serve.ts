/* Who we serve (src/pages/who-we-serve/index.astro, docs/14): what the hub adds to the shared
   sector data in site.ts. Keyed by the sector's slug, so a new sector in site.ts only needs a line
   here. Words new to this page are drawn from the services' own descriptions and are for Masryef
   to review (docs/14). The hyphens in Ar‑Rahnu and co‑ops do not break (U+2011). */
import { sectors, type Sector } from './site';

type ServeExtra = {
  /** the sector as the visitor would call their own business, short enough for the hero */
  short: string;
  /** the same, as it reads in the middle of the hero's sentence */
  inline: string;
  /** what the sector's clients run and build, for the hero's panel: the plan's "includes" words,
      without the ones that only restate the sector's name */
  chips: string[];
  /** how Masryef answers each of the sector's challenges (site.ts, in the same order): one line,
      and the service (a slug in site.ts, or 'fast-track') that does it. Proposed copy, drawn from
      the services' own descriptions and the registrations; for Masryef to review. */
  answers: { text: string; by: string }[];
};

const extra: Record<string, ServeExtra> = {
  banks: { short: 'Islamic banks', inline: 'Islamic banks',
    chips: ['Islamic windows', 'Digital banks', 'Takaful'],
    answers: [
      { text: 'We review the new product on its own terms, its contracts and its model, and issue the endorsement it needs to launch.', by: 'shariah-endorsement' },
      { text: 'We align your governance with Bank Negara Malaysia’s Shariah Governance Framework, with advice up to board level.', by: 'strategy' },
      { text: 'Our review and audit sit outside your team, and check that a live product still runs the way it was approved.', by: 'shariah-review-audit' },
    ],
  },
  fintech: { short: 'Fintechs', inline: 'fintechs',
    chips: ['P2P', 'Crowdfunding', 'BNPL', 'EWA', 'E\u2011wallets', 'Payments', 'Embedded finance', 'Robo\u2011advisers'],
    answers: [
      { text: 'We design the Shariah structure and help build it into the product. We did it first for commission-based and revenue-based financing.', by: 'product-development' },
      { text: 'A roadmap from idea to launch with the business model, governance and the regulatory route in it from the start.', by: 'strategy' },
      { text: 'The Shariah endorsement regulators, partners and users ask for, and support after certification.', by: 'shariah-endorsement' },
    ],
  },
  funds: { short: 'Funds', inline: 'funds',
    chips: ['Asset managers', 'Private credit', 'Private equity'],
    answers: [
      { text: 'We shape the fund’s model and governance with you, so its Shariah rules are set before the first investment.', by: 'fund-development' },
      { text: 'Review of the fund’s contracts and documents, ending in the endorsement investors ask for.', by: 'shariah-endorsement' },
      { text: 'Shariah screening of what the fund holds, kept up while it runs, with independent review and audit.', by: 'asset-management' },
    ],
  },
  'digital-assets': { short: 'Digital assets', inline: 'digital assets',
    chips: ['Exchanges', 'IEO platforms', 'Tokenised real\u2011world assets'],
    answers: [
<<<<<<< HEAD
      { text: 'We structure each token or offering under Shariah before it lists, and help build the rules into the platform.', by: 'product-development' },
      { text: 'Where no precedent exists yet, such as tokenised real\u2011world assets and IEO platforms, we work out the Shariah structure from first principles.', by: 'product-development' },
=======
      { text: 'We structure each token or offering under Shariah before it lists, and help build the rules into the platform.', by: 'product-system-development' },
      { text: 'Where no precedent exists yet, such as tokenised real\u2011world assets and IEO platforms, we work out the Shariah structure from first principles.', by: 'product-system-development' },
>>>>>>> bcf8251ddd19a647c9f07c2bd48d2c58f2cac4cf
      { text: 'A Shariah endorsement and a review of the documents, so what investors are told matches how the product works.', by: 'shariah-endorsement' },
    ],
  },
  'financing-ar-rahnu': { short: 'Ar‑Rahnu & co‑ops', inline: 'Ar‑Rahnu & co‑ops',
    chips: ['Credit companies', 'Money lenders', 'Ar\u2011Rahnu operators', 'Cooperatives'],
    answers: [
      { text: 'Fast-Track: a Shariah certificate in 3\xa0days for standard Islamic financing and Ar‑Rahnu products.', by: 'fast-track' },
      { text: 'Our review service also helps your team apply the guidelines day to day, without a large Shariah function of its own.', by: 'shariah-review-audit' },
      { text: 'We are a registered Shariah adviser with Suruhanjaya Koperasi Malaysia, the cooperatives’ regulator.', by: 'shariah-endorsement' },
    ],
  },
  'system-providers': { short: 'System providers', inline: 'system providers',
    chips: ['Core\u2011banking vendors', 'Payment providers', 'Software vendors', 'System integrators'],
    answers: [
<<<<<<< HEAD
      { text: 'Workflow, system development and integration, so your software is Shariah-ready before your clients ask.', by: 'system-development' },
      { text: 'We turn the Shariah rules into rules your system runs: profit fixed at signing, late charges to charity, checks before release.', by: 'system-development' },
=======
      { text: 'Workflow, system development and integration, so your software is Shariah-ready before your clients ask.', by: 'product-system-development' },
      { text: 'We turn the Shariah rules into rules your system runs: profit fixed at signing, late charges to charity, checks before release.', by: 'product-system-development' },
>>>>>>> bcf8251ddd19a647c9f07c2bd48d2c58f2cac4cf
      { text: 'Governance and board-level advice you can show your buyers, so compliance is part of what you sell.', by: 'strategy' },
    ],
  },
};

export type ServeSector = Sector & ServeExtra;
/* on this page "Ar-Rahnu" never breaks at its hyphen, in the full name either */
export const serveSectors: ServeSector[] = sectors.map((s) => ({
  ...s,
  name: s.name.replace('Ar-Rahnu', 'Ar\u2011Rahnu'),
  ...extra[s.slug],
}));
