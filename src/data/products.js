/* The product types the "Let's talk" form asks about on the advisory path (docs/10, section 7;
   the list comes from Masryef's brief). One small plain file, so the Expertise page's close
   (src/components/expertise/Close.astro) and the home page's form (src/scripts/home.js) read the
   same list without pulling the rest of the site's data into the page.
   label: the choice as the visitor sees it; phrase: how it reads in "Let's talk about your …"
   (a no-break space keeps each "or" with the word after it, so no line ends on "or"). */
export const productTypes = [
  { id: 'financing', label: 'Financing', phrase: 'financing product' },
  { id: 'factoring', label: 'Factoring', phrase: 'factoring product' },
  { id: 'ar-rahnu', label: 'Ar-Rahnu', phrase: 'Ar-Rahnu business' },
  { id: 'fund', label: 'Investment or fund', phrase: 'investment or\u00a0fund' },
  { id: 'digital-asset', label: 'Digital asset', phrase: 'digital asset platform' },
  { id: 'p2p', label: 'P2P or crowdfunding', phrase: 'crowdfunding or\u00a0P2P platform' },
  { id: 'bnpl-ewa', label: 'BNPL or EWA', phrase: 'BNPL or\u00a0EWA product' },
  { id: 'banking-takaful', label: 'Banking or takaful', phrase: 'banking or\u00a0takaful product' },
  { id: 'other', label: 'Something else', phrase: '' },
];
