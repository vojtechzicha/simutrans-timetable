// Train cards on the regional pages: the box "Changed since you built it. To type:" disappears when the save has every value. That alone must not turn the owner's mark amber.
// A mark takes the new hash when it was up to date with the page of <old commit>, the card has no such box any more, and the card is the same without the box.
// Run AFTER pnpm sync (it compares public/sheets with the page in <old commit>), then commit data/built.json with the pages.
//
//   node tools/carry-typed-marks.mjs [--dry] <old commit> <slug> [<slug> ...]
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { extractLines } from './lines.mjs';

const ROOT = path.dirname(path.dirname(new URL(import.meta.url).pathname));
const DRY = process.argv.includes('--dry');
const [commit, ...slugs] = process.argv.slice(2).filter((a) => !a.startsWith('--'));
const file = path.join(ROOT, 'data/built.json');
const raw = fs.readFileSync(file, 'utf8'), built = JSON.parse(raw);
const BOX = /<!--chg-->[\s\S]*?<!--\/chg-->/g;
const H = (h) => new Map(extractLines(h).map((l) => [l.id, l.hash]));
const card = (h, id) => h.match(new RegExp(`<article[^>]*id="${id}"[\\s\\S]*?</article>`))?.[0] ?? '';
const words = (c) => c.replace(BOX, ' ').replace(/<div class="lno">[\s\S]*?<!--\/lineno-->/g, (m) => m.replace(/<p class="lnt">[\s\S]*?<\/ul>/g, ' ')).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
let n = 0;
for (const slug of slugs) {
  const rel = `public/sheets/${slug}.html`;
  const old = execFileSync('git', ['show', `${commit}:${rel}`], { cwd: ROOT, maxBuffer: 1 << 28 }).toString(), now = fs.readFileSync(path.join(ROOT, rel), 'utf8');
  const a = H(old), b = H(now);
  for (const [id, m] of Object.entries(built.sheets[slug]?.lines ?? {})) {
    if (!b.has(id) || m.hash === b.get(id) || m.hash !== a.get(id)) continue;
    const x = card(old, id), y = card(now, id);
    if (y.includes('<!--chg-->')) { console.log(`${slug} ${id}: still something to type, left as it is`); continue; }
    if (words(x) !== words(y)) { console.log(`${slug} ${id}: another change, left as it is`); continue; }
    m.hash = b.get(id); n++; console.log(`${slug} ${id}: every value is in the save, built`);
  }
}
if (!DRY && n) fs.writeFileSync(file, JSON.stringify(built, null, 1) + (raw.endsWith('\n') ? '\n' : ''));
console.log(n, DRY ? 'marks would change' : 'marks changed');
