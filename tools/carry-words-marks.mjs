// Keep the owner's built mark green when only a sentence of the card's note changed and nothing has to be typed.
// The caller vouches for that; the tool shows the words that differ and refuses a card whose mark was not up to date before, or whose tables or stop lists differ.
// Run BEFORE pnpm sync with the newly built page, then build the page again: its change list reads the marks.
//
//   node tools/carry-words-marks.mjs [--dry] [--names="old name=new name;..."] <new page.html> <slug> <line id> [<line id> ...]
// --names: a stop only got its right spelling; the old card is read with the new name before the tables and stop lists are compared.
import fs from 'node:fs';
import path from 'node:path';
import { extractLines } from './lines.mjs';

const ROOT = path.dirname(path.dirname(new URL(import.meta.url).pathname));
const DRY = process.argv.includes('--dry');
const NAMES = (process.argv.find((a) => a.startsWith('--names=')) ?? '--names=').slice(8).split(';').filter(Boolean).map((x) => x.split('='));
const [page, slug, ...ids] = process.argv.slice(2).filter((a) => !a.startsWith('--'));
const file = path.join(ROOT, 'data/built.json');
const raw = fs.readFileSync(file, 'utf8'), built = JSON.parse(raw);
const now = fs.readFileSync(page, 'utf8'), old = fs.readFileSync(path.join(ROOT, 'public/sheets', `${slug}.html`), 'utf8');
const hash = (h, id) => extractLines(h).find((l) => l.id === id)?.hash;
const card = (h, id) => h.match(new RegExp(`<article[^>]*id="${id}"[\\s\\S]*?</article>`))?.[0] ?? '';
const typed = (c) => (c.match(/<(table|ol)\b[\s\S]*?<\/\1>/g) ?? []).join('\n').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
const words = (c) => c.replace(/<(script|style)\b[\s\S]*?<\/\1>/g, ' ').replace(/<[^>]+>/g, ' ').split(/(?<=[.:;])\s+/).map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean);
let n = 0;
for (const id of ids) {
  const m = built.sheets[slug]?.lines?.[id];
  const a = NAMES.reduce((h, [x, y]) => h.replaceAll(y, x).replaceAll(x, y), card(old, id)), b = card(now, id);
  if (!m || !a || !b) { console.log(`${id}: not built or no such card`); continue; }
  if (m.hash !== hash(old, id)) { console.log(`${id}: changed since it was built already, left as it is`); continue; }
  if (typed(a) !== typed(b)) { console.log(`${id}: a table or a stop list differs, left as it is`); continue; }
  const wa = new Set(words(a)), wb = new Set(words(b));
  for (const w of wa) if (!wb.has(w)) console.log(`  - ${w}`);
  for (const w of wb) if (!wa.has(w)) console.log(`  + ${w}`);
  m.hash = hash(now, id); n++; console.log(`${id}: mark carried`);
}
if (!DRY && n) fs.writeFileSync(file, JSON.stringify(built, null, 1) + (raw.endsWith('\n') ? '\n' : ''));
console.log(n, DRY ? 'would be carried' : 'carried');
