/* Masryef Academy (src/pages/academy/index.astro, docs/15): what the Academy page adds to the
   shared programme data in site.ts. Keyed by the programme's slug, so a new programme in site.ts only
   needs a line here. Everything comes from the Academy deck as summarised in the site plan (docs/10,
   4.5 and 6.5); words new to this page are marked for Masryef to review in docs/15. The hyphen in
   Micro‑Credential does not break (U+2011). */
import { programmes, trainers, people, type Programme } from './site';

/* the three kinds of learner the deck names, in its order, and the programmes that fit each
   (from each programme's "for" line in site.ts) */
export type Audience = {
  id: 'universities' | 'institutions' | 'individuals';
  label: string;
  /** who that means, in the deck's words */
  who: string;
  /** the programmes that fit, in the order this audience would weigh them */
  fits: string[];
  /** the hero's answer line for the lead programme when the deck's "for" line names another reader
      first: the deck's own words, reordered so this audience reads itself first */
  answerFor?: string;
};

export const audiences: Audience[] = [
  {
    id: 'universities',
    label: 'Universities',
    who: 'Students, lecturers and PhD candidates',
    fits: ['elective-course', 'micro-credential', 'masterclass', 'engagement'],
  },
  {
    id: 'institutions',
    label: 'Institutions',
    who: 'Banks, regulators and their senior management',
    fits: ['masterclass', 'engagement'],
    answerFor: 'For senior management, and for lecturers, PhD students and academic staff.',
  },
  {
    id: 'individuals',
    label: 'Individuals',
    who: 'Anyone starting out in Islamic finance',
    fits: ['micro-credential'],
    answerFor: 'For people with no Islamic finance background, and for bachelor’s and MBA students.',
  },
];

type AcademyExtra = {
  /** the name as it reads in a tight space */
  short: string;
  /** how long, set large: the number and its unit, and "about" where the deck says so */
  length: { pre?: string; n: string; unit: string };
  /** the length in full, as the deck gives it */
  lengthFull: string;
  /** the programmes section's facts, from the deck (site.ts format and certificate lines) */
  where: string;
  inside: string;
  assessed?: string;
  leaveWith: string;
};

const extra: Record<string, AcademyExtra> = {
  'micro-credential': {
    short: 'Micro‑Credential',
    length: { pre: 'About', n: '3', unit: 'days' },
    lengthFull: 'About 3 days, or as agreed',
    where: 'Face to face, hybrid or online',
    inside: 'Three certificates of seven modules each',
    assessed: '60% class activity, 40% final exam',
    leaveWith: 'A Masryef Academy certificate of completion',
  },
  masterclass: {
    short: 'Masterclass Series',
    length: { n: '2.5–3', unit: 'hours a session' },
    lengthFull: '2.5 to 3 hours a session',
    where: 'On site, with optional extended sessions',
    inside: 'Four masterclasses: dual banking, treasury, Islamic banking, takaful',
    leaveWith: 'A certificate of attendance (to confirm)',
  },
  'elective-course': {
    short: 'Elective course',
    length: { n: '18', unit: 'weeks' },
    lengthFull: '18 weeks, over 3 to 4 months',
    where: 'Online or hybrid, run with a partner university',
    inside: '“Islamic Finance 101”: eight subject areas, from Islamic economics to fintech',
    leaveWith: 'University credit, through the partner university',
  },
  engagement: {
    short: 'Study week in Malaysia',
    length: { pre: 'About', n: '6', unit: 'days' },
    lengthFull: 'About 6 days in Malaysia',
    where: 'In Malaysia, or our experts in your country',
    inside: 'A sample week: knowledge-sharing sessions, visits to Islamic banks and universities, a strategy workshop',
    leaveWith: 'Certificates at the end of the visit',
  },
};

export type AcademyProgramme = Programme & AcademyExtra;
export const academyProgrammes: AcademyProgramme[] = programmes.map((p) => ({
  ...p,
  name: p.name.replace('Micro-Credential', 'Micro\u2011Credential'),
  ...extra[p.slug],
}));
export const academyProgrammeBy = (slug: string) => academyProgrammes.find((p) => p.slug === slug)!;

/* Taught from practice (docs/15, section 3): the Micro-Credential's two fintech certificates, and
   the modules that are products Masryef advised on when they were the first of their kind. Exact
   matches only: a module is linked to a first when the module names that product. */
export const practiceGroups = programmes
  .find((p) => p.slug === 'micro-credential')!
  .modules.filter((m) => /fintech/i.test(m.title));

export const moduleFirsts: Record<string, string[]> = {
  P2P: ['p2p-crowdfunding', 'asset-based-p2p'],
  'EWA and merchant financing': ['paywatch-ewa'],
  'Revenue-based financing': ['choco-up-rbf'],
  BNPL: ['split-bnpl'],
  'IEO and STO cases': ['ieo-platform'],
  'Digital banking': ['islamic-digital-bank'],
};

/* the rest of the syllabus, named in one line under the picture */
export const foundations = {
  applied: programmes.find((p) => p.slug === 'micro-credential')!.modules.find((m) => /applied/i.test(m.title))!,
  masterclasses: programmes.find((p) => p.slug === 'masterclass')!.modules.map((m) => m.title),
  elective: programmes.find((p) => p.slug === 'elective-course')!.modules.map((m) => m.title),
};

/* the hero's four bands of time, one per programme in the page's order (shortest first) */
export const bands = ['A few hours', 'A few days', 'About a week', 'A semester'];

/* who a programme is for, as one sentence, from the deck's "for" line in site.ts */
export const forLine = (p: Programme) => `For ${p.forWho.charAt(0).toLowerCase()}${p.forWho.slice(1)}.`;

/* Trainers (docs/15, section 4): the deck's four facilitators from site.ts, each with the field
   they teach from and, where the data says so, where they come from (a former employer named in
   their role; a principal of Masryef). Photos and bios are not on file. */
export const faculty = trainers.map((t) => {
  const [field, ...was] = t.role.split(', formerly ');
  const notes: string[] = [];
  if (was.length) notes.push(`Formerly ${was.join(', ')}`);
  if (people.leaders.some((l) => l.name === t.name && l.role === 'Principal')) notes.push('One of our two principals');
  return { name: t.name, field, note: notes.join(' · ') };
});
export const director = people.leaders.find((l) => /Academy/.test(l.role))!;

/* In their words (docs/15, section 6): today's intern story from the About page of masryef.com,
   word for word, in two parts so its first sentence can lead.
   Moving it here is the plan's (docs/10, 6.5); Masryef confirms it can. */
export const internStory = {
  lead: 'Being an intern at Masryef felt less like work and more like a hands-on crash course in Islamic Finance (with an all-star support system).',
  rest: 'My colleagues were always there to guide me, making sure I learned the ropes without feeling lost. On top of that, I got a solid grasp of corporate life, from meetings to professional communication. Safe to say, I’m leaving with sharper skills, great experiences, and a newfound appreciation for fintech’s role in Islamic Finance!',
  name: 'Hanaa’ Daud',
  role: 'Intern',
};

/* The close (docs/15, section 7): the Academy path of the form (docs/10, section 7), in its words.
   Each "who" carries the hero's learner it answers to, so a choice made in the hero is ticked in the
   brief; each interest has an id that a link elsewhere on the page can name (data-pick). */
export const enquiry = {
  who: [
    { label: 'A university', learner: 'universities' },
    { label: 'An institution or company', learner: 'institutions' },
    { label: 'An individual', learner: 'individuals' },
  ],
  interest: [
    { id: 'micro-credential', label: 'Micro‑Credential' },
    { id: 'masterclass', label: 'Masterclass Series' },
    { id: 'elective-course', label: 'Elective course' },
    { id: 'visit', label: 'Study visit or expert visit' },
    { id: 'internship', label: 'Internship' },
  ],
};
