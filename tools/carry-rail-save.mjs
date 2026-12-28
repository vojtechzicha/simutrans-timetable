// Built marks of the train sheets after their cards were compared with a newer save (28 Dec 2026).
//
// build_trains.py writes jr27_changes/<pid|long>.json: `pending` = the save still differs from the card. A mark the owner has set
//   - gets the card's new hash when nothing is pending: the save has every value, the card shows "built";
//   - keeps its state when something is pending: green stays green only if no table and no stop list of the card changed.
// Run BEFORE pnpm sync (it compares with public/sheets), with the working folder's local-rail/jr27_changes and the new pages.
//
//   node tools/carry-rail-save.mjs [--dry] <working folder>
import fs from 'node:fs';
import path from 'node:path';
import { extractLines } from './lines.mjs';

const ROOT = path.dirname(path.dirname(new URL(import.meta.url).pathname));
const DRY = process.argv.includes('--dry');
const work = process.argv.slice(2).find((a) => !a.startsWith('--'));
const file = path.join(ROOT, 'data/built.json');
const raw = fs.readFileSync(file, 'utf8'), built = JSON.parse(raw);
const section = (h, id) => { const i = h.indexOf(`<h3 id="${id}"`); if (i < 0) return ''; const r = h.slice(i + 4).search(/<h[23]\b/); return h.slice(i, r < 0 ? undefined : i + 4 + r); };
const typed = (c) => ((c.match(/<table\b[\s\S]*?<\/table>/g) ?? []).join('\n') + (c.match(/<p class="stations">[\s\S]*?<\/p>/) ?? [''])[0]).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
const razeni = (c) => (c.match(/<!--razeni-->[\s\S]*?<!--\/razeni-->/) ?? [''])[0].replace(/<[^>]+>/g, ' ');      // new řazení changes: the card is no longer built
let n = 0;
for (const [key, slug] of [['pid', 'trains-pid'], ['long', 'trains-long-distance']]) {
  const ch = JSON.parse(fs.readFileSync(path.join(work, 'pipeline/local-rail/jr27_changes', `${key}.json`), 'utf8'));
  const now = fs.readFileSync(path.join(work, ch.sheet), 'utf8'), old = fs.readFileSync(path.join(ROOT, 'public/sheets', `${slug}.html`), 'utf8');
  const H = (h) => new Map(extractLines(h).map((l) => [l.id, l.hash])), a = H(old), b = H(now);
  for (const [id, m] of Object.entries(built.sheets[slug]?.lines ?? {})) {
    if (!b.has(id) || m.hash === b.get(id)) continue;
    const pending = ch.cards[id]?.pending ?? true, green = m.hash === a.get(id);
    if (!pending) console.log(`${slug} ${id}: the save has every value, built`);
    else if (green && razeni(section(old, id)) === razeni(section(now, id)) && typed(section(old, id)) === typed(section(now, id))) console.log(`${slug} ${id}: only words changed, stays built`);
    else continue;
    m.hash = b.get(id); n++;
  }
}
if (!DRY && n) fs.writeFileSync(file, JSON.stringify(built, null, 1) + (raw.endsWith('\n') ? '\n' : ''));
console.log(n, DRY ? 'marks would change' : 'marks changed');
