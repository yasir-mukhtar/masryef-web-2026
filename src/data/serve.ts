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
  /** the part of the inline name the arc sits over when the name breaks onto two lines on a phone
      (the whole name if it never breaks) */
  lead?: string;
  /** how Masryef answers each of the sector's challenges (site.ts, in the same order): one line,
      and the service (a slug in site.ts, 'fast-track', or 'firsts' for the record of firsts) that does it. Proposed copy, drawn from
      the services' own descriptions and the registrations; for Masryef to review. */
  answers: { text: string; by: string }[];
};

const extra: Record<string, ServeExtra> = {
  banks: { short: 'Islamic banks', inline: 'Islamic banks',
    answers: [
      { text: 'We review the new product on its own terms, its contracts and its model, and issue the endorsement it needs to launch.', by: 'shariah-endorsement' },
      { text: 'We align your governance with Bank Negara Malaysia’s Shariah Governance Framework, with advice up to board level.', by: 'strategy' },
      { text: 'Our review and audit sit outside your team, and check that a live product still runs the way it was approved.', by: 'shariah-review-audit' },
    ],
  },
  fintech: { short: 'Fintechs', inline: 'fintechs',
    answers: [
      { text: 'We design the Shariah structure and help build it into the product. We did it first for commission-based and revenue-based financing.', by: 'product-system-development' },
      { text: 'A roadmap from idea to launch with the business model, governance and the regulatory route in it from the start.', by: 'strategy' },
      { text: 'The Shariah endorsement regulators, partners and users ask for, and support after certification.', by: 'shariah-endorsement' },
    ],
  },
  funds: { short: 'Funds', inline: 'funds',
    answers: [
      { text: 'We shape the fund’s model and governance with you, so its Shariah rules are set before the first investment.', by: 'strategy' },
      { text: 'Review of the fund’s contracts and documents, ending in the endorsement investors ask for.', by: 'shariah-endorsement' },
      { text: 'Independent Shariah review and audit while the fund runs.', by: 'shariah-review-audit' },
    ],
  },
  'digital-assets': { short: 'Digital assets', inline: 'digital assets',
    answers: [
      { text: 'We structure each token or offering under Shariah before it lists, and help build the rules into the platform.', by: 'product-system-development' },
      { text: 'We have done it where nobody had: a tokenised share on art and antique assets, and an IEO platform.', by: 'firsts' },
      { text: 'A Shariah endorsement and a review of the documents, so what investors are told matches how the product works.', by: 'shariah-endorsement' },
    ],
  },
  'financing-ar-rahnu': { short: 'Ar‑Rahnu & co‑ops', inline: 'Ar‑Rahnu & co‑ops', lead: 'Ar‑Rahnu',
    answers: [
      { text: 'Fast-Track: a Shariah certificate in 3\xa0days for standard Islamic financing and Ar‑Rahnu products.', by: 'fast-track' },
      { text: 'Our review service also helps your team apply the guidelines day to day, without a large Shariah function of its own.', by: 'shariah-review-audit' },
      { text: 'We are a registered Shariah adviser with Suruhanjaya Koperasi Malaysia, the cooperatives’ regulator.', by: 'shariah-endorsement' },
    ],
  },
  corporates: { short: 'Corporates', inline: 'corporates',
    answers: [
      { text: 'Regulatory and market entry, with a business model roadmap for your first Islamic product.', by: 'strategy' },
      { text: 'Workflow, system development and integration, so the Shariah rules live inside your software.', by: 'product-system-development' },
      { text: 'Governance and board-level advice you can show your buyers, from an adviser on MDEC’s Shariah adviser panel.', by: 'strategy' },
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

/* the firsts, named short enough for a table cell (site.ts holds the full titles) */
export const firstShort: Record<string, string> = {
  'crevistone-private-credit': 'Private credit fund',
  'choco-up-rbf': 'Revenue-based financing',
  'lyte-commission': 'Commission-based financing',
  'paywatch-ewa': 'Earned wage access',
  'split-bnpl': 'BNPL',
  'azimuth-pe-secondary': 'PE secondary market',
  'tokenised-art': 'Tokenised art',
  'p2p-crowdfunding': 'P2P crowdfunding',
  'ieo-platform': 'IEO platform',
  'asset-based-p2p': 'Asset-based P2P',
  'islamic-digital-bank': 'Islamic digital bank',
};
