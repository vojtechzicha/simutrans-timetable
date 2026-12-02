// Carry the owner's built-in-game marks from the 2026 rail sheets to the merged JR2027 rail sheets (Trains PID, Trains ODIS,
// Trains long distance). The owner chose the merge on 2 Dec 2026 and asked for the change mechanism to track the built lines.
//
// Input: mirror/pipeline/local-rail/jr27_changes/<pid|odis|long>.json (written by build_trains.py): per new card the old
// card(s) it continues ("<old file>#<old id>") and `pending` = the owner has something to type (the card's values changed,
// or the save of 2 Dec 2026 differs from them). Run after `pnpm sync`, so data/sheets.json has the new sheets' cards.
//
// Each carried mark keeps the old mark's date. Its hash is the new card's hash when nothing is pending (wording only: the
// card shows "built"), and the old card's hash when something is pending (the card shows "changed since" until the owner
// presses Entered). Marks the owner already set on a new sheet are never overwritten.
//
//   node tools/carry-rail-marks.mjs [--dry]
import fs from 'node:fs';
import path from 'node:path';

const ROOT = path.dirname(path.dirname(new URL(import.meta.url).pathname));
const DRY = process.argv.includes('--dry');
const built = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/built.json'), 'utf8'));
const sheets = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/sheets.json'), 'utf8')).sheets;
const byFile = Object.fromEntries(sheets.map((s) => [s.file, s]));
const dir = path.join(ROOT, 'mirror/pipeline/local-rail/jr27_changes');

let carried = 0, pending = 0, kept = 0;
for (const fn of fs.readdirSync(dir).filter((f) => f.endsWith('.json')).sort()) {
  const ch = JSON.parse(fs.readFileSync(path.join(dir, fn), 'utf8'));
  const sheet = byFile[ch.sheet];
  if (!sheet) throw new Error(`${ch.sheet} is not in data/sheets.json: run pnpm sync first`);
  const cards = Object.fromEntries(sheet.lines.map((l) => [l.id, l]));
  const entry = (built.sheets[sheet.slug] ??= {});
  entry.lines ??= {};
  for (const [id, c] of Object.entries(ch.cards)) {
    const card = cards[id];
    if (!card) throw new Error(`${ch.sheet}: card ${id} not found`);
    if (entry.lines[id]) { kept++; continue; }
    const [file, oldId] = c.from[0].split('#');
    const old = byFile[file];
    const mark = old && built.sheets[old.slug]?.lines?.[oldId];
    if (!mark) throw new Error(`${ch.sheet}: ${id} comes from ${c.from[0]}, which has no built mark`);
    entry.lines[id] = { label: card.label, at: mark.at, hash: c.pending ? mark.hash : card.hash };
    carried++;
    if (c.pending) pending++;
    console.log(`${sheet.slug}  ${id.padEnd(14)} ← ${c.from.join(', ')}${c.pending ? '  (changed since: to type)' : ''}`);
  }
  if (Object.keys(entry.lines).length) {
    entry.checked ??= Object.values(entry.lines).map((m) => m.at).sort().at(-1);
    entry.note ??= 'Marks carried from the 2026 rail sheets when they were merged into this JR2027 sheet (2 Dec 2026). A line without a mark was on no 2026 sheet.';
  } else {
    delete built.sheets[sheet.slug];
  }
}
console.log(`${carried} marks carried (${pending} with something to type), ${kept} owner marks kept`);
if (!DRY) fs.writeFileSync(path.join(ROOT, 'data/built.json'), JSON.stringify(built, null, 1) + '\n');
