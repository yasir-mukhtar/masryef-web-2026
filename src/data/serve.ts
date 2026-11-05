/* Who we serve (src/pages/who-we-serve/index.astro, docs/14): what the hub adds to the shared
   sector data in site.ts. Keyed by the sector's slug, so a new sector in site.ts only needs a line
   here. Words new to this page are drawn from the services' own descriptions and are for Masryef
   to review (docs/14). The hyphens in Ar‑Rahnu and co‑ops do not break (U+2011). */
import { sectors, firsts, type Sector } from './site';

type ServeExtra = {
  /** the sector as the visitor would call their own business, short enough for the hero */
  short: string;
  /** the same, as it reads in the middle of the hero's sentence */
  inline: string;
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
  'financing-ar-rahnu': { short: 'Ar‑Rahnu & co‑ops', inline: 'Ar‑Rahnu & co‑ops',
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

/* the firsts as they read inside a sentence */
const firstInline: Record<string, string> = {
  'crevistone-private-credit': 'a private credit fund',
  'choco-up-rbf': 'revenue-based financing',
  'lyte-commission': 'commission-based financing',
  'paywatch-ewa': 'earned wage access',
  'split-bnpl': 'BNPL',
  'azimuth-pe-secondary': 'a PE secondary market',
  'tokenised-art': 'tokenised art',
  'p2p-crowdfunding': 'P2P crowdfunding',
  'ieo-platform': 'an IEO platform',
  'asset-based-p2p': 'asset-based P2P',
  'islamic-digital-bank': 'an Islamic digital bank',
};

/* the firsts filed under a sector in the record of firsts (site.ts), so a new first counts on its own */
export const firstsOf = (slug: string) => firsts.filter((f) => f.sector === slug);

/* what a sector covers, as the words a buyer uses for their own business: the plan's "includes" */
export const productsOf = (s: Sector) =>
  s.includes.split(/,\s*/).map((t) => {
    const x = t.replace(/\s*\(SKM\)/, '').replace('Ar-Rahnu', 'Ar\u2011Rahnu');
    return x.charAt(0).toUpperCase() + x.slice(1);
  });

/* every product, spread evenly so each sector's words are scattered through the hero's panel rather
   than bunched together: each word's place is its position within its own sector, as a fraction */
export const productWall = serveSectors
  .flatMap((s, si) => productsOf(s).map((label, j, all) => ({ slug: s.slug, label, key: (j + 0.5) / all.length + si * 0.013 })))
  .sort((a, b) => a.key - b.key)
  .map(({ slug, label }) => ({ slug, label }));

/* one fact for each door, the one that proves this sector is real work (Square's one fact per door):
   its firsts where it has them, Fast-Track for financing and Ar-Rahnu, otherwise its registration.
   side: the colour code of the marker (proof is ink, the Shariah side light blue) */
export const proofOf = (s: ServeSector): { text: string; side: 'proof' | 'shariah' } => {
  const f = firstsOf(s.slug);
  const named = [...s.firsts, ...f.map((x) => x.slug).filter((x) => !s.firsts.includes(x))];
  if (f.length === 1) return { text: f[0].title, side: 'proof' };
  if (f.length === 2) return { text: `2 firsts: ${firstInline[named[0]]} and ${firstInline[named[1]]}`, side: 'proof' };
  if (f.length > 2) return { text: `${f.length} firsts, among them ${firstInline[named[0]]} and ${firstInline[named[1]]}`, side: 'proof' };
  if (s.slug === 'financing-ar-rahnu') return { text: 'Fast-Track: a Shariah certificate in 3\u00a0days', side: 'shariah' };
  return { text: `On ${s.regulators[0].replace(/^MDEC /, 'MDEC’s ').replace('advisor', 'adviser')}`, side: 'shariah' };
};
