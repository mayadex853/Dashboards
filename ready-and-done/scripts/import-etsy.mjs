// Usage: npm run import-etsy -- path/to/EtsyListingsDownload.csv
// Reads an Etsy "Currently for sale listings" CSV export and (re)builds src/data/products.json
// plus resized thumbnails in src/assets/products/. Manual edits to existing products
// (url, blurb, category, group, featured) are preserved on re-import.
import fs from 'node:fs';
import path from 'node:path';
import { parse } from 'csv-parse/sync';
import sharp from 'sharp';

const csvPath = process.argv[2];
if (!csvPath) { console.error('Usage: npm run import-etsy -- path/to/export.csv'); process.exit(1); }

const root = path.resolve(import.meta.dirname, '..');
const outJson = path.join(root, 'src/data/products.json');
const imgDir = path.join(root, 'src/assets/products');
fs.mkdirSync(imgDir, { recursive: true });

const existing = fs.existsSync(outJson) ? JSON.parse(fs.readFileSync(outJson, 'utf8')) : [];
const byTitle = new Map(existing.map((p) => [p.fullTitle, p]));

const rows = parse(fs.readFileSync(csvPath, 'utf8'), { columns: true, bom: true, relax_quotes: true, skip_empty_lines: true });

const FEATURED = ['Home Management Binder', '15 Minute Cleaning', '30 Day Declutter', 'Family Emergency Binder',
  '30 Day Family Dinner', 'Paycheck Budget', 'Kids Morning Routine', 'Home Reset Bundle'];

function shortTitle(t) {
  let s = t.split(' | ')[0].trim();
  if (s.length > 62) s = s.split(', ')[0].trim();
  if (s.length > 62) s = s.slice(0, 60).replace(/\s+\S*$/, '');
  return s.replace(/[:|,\s]+$/, '');
}
const slugify = (s) => s.toLowerCase().replace(/&/g, 'and').replace(/['’]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

function classify(t) {
  const x = t.toLowerCase();
  const has = (...w) => w.some((k) => x.includes(k));
  if (has('postpartum', 'freezer', 'before baby', 'ask for help guide', 'new parents', 'newborn'))
    return ['new-parents', 'Postpartum & New Baby'];
  if (has('home management', 'home reset', 'cleaning routine', 'declutter')) return ['life-admin', 'Home & Cleaning'];
  if (has('brunch', 'bbq', 'appetizers', 'christmas dinner', 'christmas party games for adults')) return ['life-admin', 'Hosting & Holidays'];
  if (has('birthday', 'party', 'scavenger', 'treasure', 'escape room', 'elf', 'adventure game')) return ['kids', 'Party Games & Seasonal Fun'];
  if (has('budget', 'paycheck')) return ['life-admin', 'Money'];
  if (has('emergency binder', 'end of life', 'mind reset')) return ['life-admin', 'Planning & Peace of Mind'];
  if (has('meal plan', 'dinner', 'lunch')) return ['life-admin', 'Meal Planning'];
  if (has('screen-free')) return ['kids', 'Screen-Free Activities'];
  if (has('chart', 'routine', 'babysitter', 'friendship')) return ['kids', 'Routines & Parenting'];
  return ['kids', 'Party Games & Seasonal Fun'];
}

function blurbFrom(desc) {
  const lines = desc.replace(/\r/g, '').split('\n').map((l) => l.replace(/^[\s•✓\-*]+/, '').trim()).filter(Boolean);
  let text = '';
  for (const l of lines) {
    if (l.length < 25) continue;
    text += (text ? ' ' : '') + l;
    if (text.length >= 90) break;
  }
  if (text.length > 175) {
    const cut = text.slice(0, 175);
    const dot = Math.max(cut.lastIndexOf('. '), cut.lastIndexOf('? '), cut.lastIndexOf('! '));
    text = dot > 80 ? cut.slice(0, dot + 1) : cut.replace(/\s+\S*$/, '') + '…';
  }
  return text;
}

const products = [];
const used = new Set();
for (const r of rows) {
  const fullTitle = r.TITLE.trim();
  const prev = byTitle.get(fullTitle);
  let slug = prev?.slug ?? slugify(shortTitle(fullTitle));
  while (!prev && used.has(slug)) slug += '-2';
  used.add(slug);
  const [category, group] = classify(fullTitle);
  const imgFile = path.join(imgDir, `${slug}.jpg`);
  if (!fs.existsSync(imgFile) && r.IMAGE1) {
    try {
      const res = await fetch(r.IMAGE1);
      if (!res.ok) throw new Error(res.status);
      await sharp(Buffer.from(await res.arrayBuffer())).resize({ width: 900, withoutEnlargement: true }).jpeg({ quality: 80, mozjpeg: true }).toFile(imgFile);
    } catch (e) { console.warn('image failed', slug, e.message); }
  }
  products.push({
    slug,
    title: prev?.title ?? shortTitle(fullTitle),
    fullTitle,
    price: Number(r.PRICE),
    blurb: prev?.blurb ?? blurbFrom(r.DESCRIPTION),
    category: prev?.category ?? category,
    group: prev?.group ?? group,
    featured: prev?.featured ?? FEATURED.some((f) => fullTitle.startsWith(f)),
    image: fs.existsSync(imgFile) ? `${slug}.jpg` : null,
    tags: (r.TAGS || '').split(',').map((t) => t.replace(/_/g, ' ').trim()).filter(Boolean),
    // Direct Etsy listing URL, e.g. https://www.etsy.com/listing/1234567890/slug . Leave empty to fall back
    // to a search link inside the ReadyAndDone shop.
    url: prev?.url ?? '',
  });
}
fs.writeFileSync(outJson, JSON.stringify(products, null, 2) + '\n');
console.log(`Wrote ${products.length} products. Missing direct URLs: ${products.filter((p) => !p.url).length}`);
