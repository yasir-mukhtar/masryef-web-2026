/* The six kinds of client, each as a small line drawing in the site's icon style (24px grid, round
   ends; src/components/Icon.astro): a bank, a chart, a phone, a token, gold bars, a server stack. Drawn
   for the Who we serve doors (docs/14) and used again by the Insights library (docs/16), so a kind
   of client looks the same wherever it appears. Keyed by the sector slugs in site.ts. */
export const sectorGlyphs: Record<string, string> = {
  banks: '<path d="M3.5 9.5L12 4.5l8.5 5"/><path d="M5.5 10v7M10 10v7M14 10v7M18.5 10v7M3.5 19.5h17"/>',
  fintech: '<rect x="7" y="3" width="10" height="18" rx="2.5"/><path d="M10.5 18h3"/><path d="M12 7.5v5M10 9.5h4"/>',
  funds: '<path d="M11 4.5a7.5 7.5 0 1 0 8.5 8.5H11z"/><path d="M14 3a7 7 0 0 1 7 7h-7z"/>',
  'digital-assets': '<path d="M12 3l7.5 4.3v8.6L12 20.2l-7.5-4.3V7.3z"/><path d="M12 8.2l3.4 2v3.9L12 16l-3.4-1.9v-3.9z"/>',
  'financing-ar-rahnu':
    '<path d="M3.5 19.5h17"/><path d="M5 19.5l1.6-5h5.2l1.6 5"/><path d="M11 19.5l1.6-5h5.2l1.6 5"/><path d="M8 14.5l1.6-5h5.2l1.6 5"/>',
  'system-providers':
    '<rect x="4" y="4" width="16" height="6" rx="1.5"/><rect x="4" y="14" width="16" height="6" rx="1.5"/><path d="M7.5 7h1M7.5 17h1M12 10v4"/>',
};

/* "everyone": the six together, as six points in two rows */
export const everyoneGlyph =
  '<circle cx="6" cy="9" r="1.75"/><circle cx="12" cy="9" r="1.75"/><circle cx="18" cy="9" r="1.75"/><circle cx="6" cy="15" r="1.75"/><circle cx="12" cy="15" r="1.75"/><circle cx="18" cy="15" r="1.75"/>';
