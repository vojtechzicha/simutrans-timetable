// Keep the owner's built marks green when a card only gained the line number at stop 1 of a stop list (owner, 28 Dec 2026).
//
// "(numbered X from here)" on the first stop is nothing to type on a built line: the save has the number there already. A mark takes the card's new hash only when
//   - the owner built exactly the card that is published now (mark hash = published hash), and
//   - the new card without the first stop's number is that card.
// Run BEFORE pnpm sync with the folder of the newly built pages (<slug>.html), then build the pages again: their change lists read the marks.
//
//   node tools/carry-firststop-marks.mjs [--dry] <folder of new pages>
import fs from 'node:fs';
import path from 'node:path';
import { extractLines } from './lines.mjs';

const ROOT = path.dirname(path.dirname(new URL(import.meta.url).pathname));
const DRY = process.argv.includes('--dry');
const dir = process.argv.slice(2).find((a) => !a.startsWith('--'));
const file = path.join(ROOT, 'data/built.json');
const built = JSON.parse(fs.readFileSync(file, 'utf8'));
const FIRST = /(<ol[^>]*>\s*<li>(?:(?!<\/li>)[\s\S])*?)(?: ?<small>\(numbered [^)]*\)<\/small>|; numbered [^);]*? from here)/g;
const byId = (h) => new Map(extractLines(h).map((l) => [l.id, l.hash]));
let n = 0;
for (const [slug, entry] of Object.entries(built.sheets)) {
  const np = path.join(dir, `${slug}.html`), op = path.join(ROOT, 'public/sheets', `${slug}.html`);
  if (!entry.lines || !fs.existsSync(np) || !fs.existsSync(op)) continue;
  const html = fs.readFileSync(np, 'utf8'), old = byId(fs.readFileSync(op, 'utf8'));
  const now = byId(html), without = byId(html.replace(FIRST, '$1'));
  const oldBare = byId(fs.readFileSync(op, 'utf8').replace(FIRST, '$1'));
  for (const [id, m] of Object.entries(entry.lines)) {
    if (m.hash !== old.get(id) || now.get(id) === m.hash || !now.has(id)) continue;
    if (without.get(id) !== oldBare.get(id)) { console.log(`${slug} ${id}: another change, left as it is`); continue; }
    m.hash = now.get(id); n++; console.log(`${slug} ${id}: mark carried`);
  }
}
if (!DRY && n) fs.writeFileSync(file, JSON.stringify(built, null, 1) + (fs.readFileSync(file, 'utf8').endsWith('\n') ? '\n' : ''));
console.log(n, DRY ? 'marks would be carried' : 'marks carried');
