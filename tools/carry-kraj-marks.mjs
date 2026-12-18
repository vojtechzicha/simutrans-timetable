// Carry the owner's built-in-game marks from retired sheets to the per-kraj pages that replaced them (18 Dec 2026: the Praha and
// Středočeský pages took over the PID regional, Prague bus, tram and trolleybus sheets, which left the site).
//
// A page built with `register` (pipeline/kraj/build.py own_register) keeps its own marks: each moved card has
// data-src="<page>#<card>", data-hash = its own text hash, and data-from="<old sheet>#<old card>" data-fromhash="<the old card's hash
// when the page was built>". For each such card the old mark moves over with its date:
//   - the owner built exactly that card (old mark hash = data-fromhash): the mark takes the new card's hash (shows built);
//   - the card changed since the owner built it: the mark keeps the old hash (shows "changed" until the owner presses Entered);
//   - --rebase <page>:<card>,… : a change that is wording only, nothing to type: takes the new hash although it changed.
// Marks of a retired sheet whose card has no new card (merged away) go to the page that holds the old card's line by
// data/kraje.json, under their old id: the site lists them as marks to re-tick. A retired sheet's register entry is then removed.
// Marks the owner already set on a page are never overwritten. Run after `pnpm sync` (data/sheets.json has the pages' cards).
//
//   node tools/carry-kraj-marks.mjs [--dry] [--rebase "praha-zapad:l-553,mladoboleslavsko:l-403"] [--recorded mlada-boleslav] [--today 2026-12-18]
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const ROOT = path.dirname(path.dirname(new URL(import.meta.url).pathname));
const arg = (n) => { const i = process.argv.indexOf(n); return i < 0 ? null : process.argv[i + 1]; };
const DRY = process.argv.includes('--dry');
const TODAY = arg('--today') ?? new Date().toISOString().slice(0, 10);
const REBASE = new Set((arg('--rebase') ?? '').split(',').map((x) => x.trim()).filter(Boolean));
const read = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const built = read('data/built.json');
const sheets = read('data/sheets.json').sheets;
const catalog = read('data/catalog.json').sheets;
const kraje = read('data/kraje.json').kraje;
// the index as last committed (before the sync that took the old sheets off): a wording-only rebase is allowed only where the owner's
// mark matched the old card as published, so a change still to type there is never dropped
const oldIndex = new Map(JSON.parse(execFileSync('git', ['-C', ROOT, 'show', 'HEAD:data/sheets.json']).toString()).sheets
  .map((x) => [x.slug, new Map((x.lines ?? []).map((l) => [l.id, l.hash]))]));
const slugOf = (c) => c.slug ?? c.file.replace(/\.html$/i, '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const retired = new Set(catalog.filter((c) => c.status === 'retired').map(slugOf));
const pageOfPlan = new Map(catalog.filter((c) => c.planId && c.status !== 'retired').map((c) => [c.planId, slugOf(c)]));
const planOfCard = new Map();
for (const k of kraje) for (const s of k.sheets) for (const [slug, id] of s.cards) planOfCard.set(`${slug}#${id}`, s.id);

const attr = (tag, n) => { const m = new RegExp(`\\s${n}="([^"]*)"`).exec(tag); return m ? m[1].replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#x27;/g, "'") : null; };
let carried = 0, pending = 0, rebased = 0, orphaned = 0, kept = 0;
const used = new Set();
const touched = new Set();
for (const s of sheets) {
  const file = path.join(ROOT, 'public/sheets', `${s.slug}.html`);
  if (!fs.existsSync(file)) continue;
  const html = fs.readFileSync(file, 'utf8');
  const tags = [...html.matchAll(/<article\b[^>]*\bdata-from="[^"]*"[^>]*>/g)].map((m) => m[0]);
  if (!tags.length) continue;
  const cards = new Map((s.lines ?? []).map((l) => [l.id, l]));
  const entry = (built.sheets[s.slug] ??= {});
  entry.lines ??= {};
  touched.add(s.slug);
  const checked = [];
  for (const tag of tags) {
    const id = attr(tag, 'id'), from = attr(tag, 'data-from'), fromHash = attr(tag, 'data-fromhash');
    const [oslug, oid] = from.split('#');
    used.add(from);
    const oe = built.sheets[oslug];
    if (oe?.checked) checked.push(oe.checked);
    const m = oe?.lines?.[oid];
    const card = cards.get(id);
    if (!card) throw new Error(`${s.slug}: card ${id} is not in data/sheets.json: run pnpm sync first`);
    if (!m) continue;
    if (entry.lines[id]) { kept++; continue; }
    const same = m.hash === fromHash;
    const upToDate = oldIndex.get(oslug)?.get(oid) === m.hash;
    if (!same && REBASE.has(`${s.slug}:${id}`) && !upToDate) console.log(`   ${s.slug}:${id}: not rebased, the old mark was already behind its card`);
    const rb = !same && REBASE.has(`${s.slug}:${id}`) && upToDate;
    entry.lines[id] = { label: card.label, at: m.at, hash: same || rb ? card.hash : m.hash };
    carried++; if (rb) rebased++; else if (!same) pending++;
    console.log(`${s.slug.padEnd(24)} ${id.padEnd(12)} ← ${from}${same ? '' : rb ? '  (wording only: rebased)' : '  (changed since: to type)'}`);
  }
  entry.checked = [entry.checked, ...checked].filter(Boolean).sort().at(-1) ?? TODAY;
  entry.note ??= 'Marks carried from the sheets this page replaced (18 Dec 2026). Lines not marked were not built there.';
}
// marks with no new card: to the page that holds the old card's line, under the old id (listed as marks to re-tick)
for (const o of retired) {
  const oe = built.sheets[o];
  for (const [oid, m] of Object.entries(oe?.lines ?? {})) {
    if (used.has(`${o}#${oid}`)) continue;
    const page = pageOfPlan.get(planOfCard.get(`${o}#${oid}`));
    if (!page) { console.log(`?? ${o}#${oid}: no page holds it (kraje.json); mark dropped`); continue; }
    const entry = (built.sheets[page] ??= { checked: oe.checked ?? TODAY, lines: {} });
    const key = entry.lines[oid] ? `${o}:${oid}` : oid;
    entry.lines[key] = { label: m.label ?? oid, at: m.at, hash: m.hash };
    orphaned++; touched.add(page);
    console.log(`${page.padEnd(24)} ${key.padEnd(12)} ← ${o}#${oid}  (no card of that id: re-tick)`);
  }
}
// --recorded <page>,… : new pages with nothing moved onto them (all their lines new): recorded, nothing built
for (const p of (arg('--recorded') ?? '').split(',').map((x) => x.trim()).filter(Boolean)) {
  if (built.sheets[p]) continue;
  built.sheets[p] = { checked: TODAY, lines: {}, note: 'New page (18 Dec 2026): none of its lines was on a sheet before, so none is built.' };
  console.log(`${p}: recorded, nothing built (new page)`);
}
for (const o of retired) if (built.sheets[o]) { delete built.sheets[o]; console.log(`register entry ${o} removed (retired)`); }
console.log(`${carried} marks carried (${pending} with something to type, ${rebased} rebased as wording only), ${orphaned} to re-tick, ${kept} owner marks kept; pages: ${[...touched].join(', ')}`);
if (!DRY) fs.writeFileSync(path.join(ROOT, 'data/built.json'), JSON.stringify(built, null, 1) + '\n');
