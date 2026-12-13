export const categories = [
  {
    slug: 'life-admin',
    name: 'Life Admin',
    short:
      'Cleaning, meal planning, decluttering, budgeting, emergency info and hosting. The stuff that keeps a household running.',
    groups: ['Home & Cleaning', 'Meal Planning', 'Money', 'Planning & Peace of Mind', 'Hosting & Holidays'],
  },
  {
    slug: 'kids',
    name: 'Kids',
    short: 'Routine charts, chore charts, screen-free activities, and party games that run themselves.',
    groups: ['Routines & Parenting', 'Screen-Free Activities', 'Party Games & Seasonal Fun'],
  },
  {
    slug: 'new-parents',
    name: 'New Parents',
    short: 'Postpartum meal plans, freezer-meal prep and home-prep checklists for the weeks around a new baby.',
    groups: ['Postpartum & New Baby'],
  },
] as const;
