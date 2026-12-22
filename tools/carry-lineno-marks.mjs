// Keep the owner's built marks green when a train card only gained its "Line number" block (22 Dec 2026).
//
// The block (pipeline/local-rail/boards.py) stands between <!--lineno--> and <!--/lineno-->. A mark takes the card's new hash only when
//   - the card without the block has exactly the hash the owner built (nothing else changed), and
//   - the block has nothing to type (no class="lnt": the game's Board texts agree with it).
// A card with something to type stays "changed since" until the owner presses Entered. The same for the text outside the cards.
// Run after `pnpm sync`, on the pages you publish.
//
//   node tools/carry-lineno-marks.mjs [--dry] [page slug …]        without a slug: every sheet with marks
import fs from 'node:fs';
import path from 'node:path';
import { extractLines, outsideTextHash } from './lines.mjs';

const ROOT = path.dirname(path.dirname(new URL(import.meta.url).pathname));
const DRY = process.argv.includes('--dry');
const only = process.argv.slice(2).filter((a) => !a.startsWith('--'));
const file = path.join(ROOT, 'data/built.json');
const built = JSON.parse(fs.readFileSync(file, 'utf8'));
const BLOCK = /<!--lineno-->[\s\S]*?<!--\/lineno-->/g;
const byId = (h) => new Map(extractLines(h).map((l) => [l.id, l.hash]));

let green = 0, toType = 0, other = 0, outside = 0;
for (const [slug, entry] of Object.entries(built.sheets)) {
  const p = path.join(ROOT, 'public/sheets', `${slug}.html`);
  if ((only.length && !only.includes(slug)) || !fs.existsSync(p)) continue;
  const html = fs.readFileSync(p, 'utf8');
  if (!html.includes('<!--lineno-->')) continue;
  const now = byId(html);
  const without = byId(html.replace(BLOCK, ''));
  const noTyping = byId(html.replace(/<p class="lnt">[\s\S]*?<\/p>|<ul class="lnt">[\s\S]*?<\/ul>/g, ''));
  for (const [id, mark] of Object.entries(entry.lines ?? {})) {
    if (!now.has(id) || mark.hash === now.get(id) || now.get(id) === without.get(id)) continue;
    if (mark.hash !== without.get(id)) { other++; continue; }              // changed before the block came: stays as it was
    if (now.get(id) !== noTyping.get(id)) { toType++; console.log(`${slug}  ${id.padEnd(12)} Board tab to type: stays "changed since"`); continue; }
    mark.hash = now.get(id);
    green++;
  }
  if (entry.outside && entry.outside.hash === outsideTextHash(html.replace(BLOCK, '')) && entry.outside.hash !== outsideTextHash(html)) {
    entry.outside.hash = outsideTextHash(html);
    outside++;
  }
}
console.log(`${green} marks kept as built, ${toType} with line numbers to type, ${other} were already changed`);
if (!DRY && (green || outside)) fs.writeFileSync(file, JSON.stringify(built, null, 1) + '\n');
