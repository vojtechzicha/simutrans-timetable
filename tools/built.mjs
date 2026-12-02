// Which lines the owner has built in their save game, read from data/built.json (ticked on the site, committed by
// app/api/built) against the line index in data/sheets.json.
//
//   pnpm built                    # every sheet: recorded or not, built / changed since / not built
//   pnpm built ostrava-bus        # one sheet (slug or part of its name), line by line
//   pnpm built --changed          # only built lines whose card changed since the owner built them
//   pnpm built 329                # also finds a line folded into another card (329 is on 111's card)
//
// How to read it before changing a sheet (kb/rules/in-game.md):
//   built            in the save: fewest moves, keep its vehicles, give the owner the in-game change list
//   changed          built, and the card changed since: the owner still has to enter that change
//   not built        on a recorded sheet: not in the save, free to redesign
//   not recorded     the owner hasn't gone through this sheet: treat every line as built
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

/** Every built mark checked against the current line index. `sheets` is data/sheets.json's sheets list. */
export function builtReport(built, sheets) {
  const out = { changed: [], orphans: [], outside: [] };
  for (const s of sheets) {
    const e = built.sheets?.[s.slug];
    if (!e) continue;
    const byId = new Map((s.lines ?? []).map((l) => [l.id, l]));
    const changed = [];
    const orphans = [];
    for (const [id, m] of Object.entries(e.lines ?? {})) {
      const l = byId.get(id);
      if (!l) orphans.push(m.label ?? id);
      else if (l.hash !== m.hash) changed.push(l.label);
    }
    if (e.whole && e.whole.hash !== s.textHash) changed.push('(whole sheet)');
    if (e.outside && e.outside.hash !== s.outsideHash) out.outside.push(s.slug);
    if (changed.length) out.changed.push({ sheet: s.slug, lines: changed });
    if (orphans.length) out.orphans.push({ sheet: s.slug, lines: orphans });
  }
  return out;
}

function sheetStatus(s, e) {
  if (!e) return { kind: 'unrecorded' };
  if (e.reference) return { kind: 'reference' };
  const lines = s.lines ?? [];
  if (!lines.length) return { kind: 'whole', built: !!e.whole, changed: !!e.whole && e.whole.hash !== s.textHash };
  const marks = e.lines ?? {};
  const rows = lines.map((l) => ({ l, state: !marks[l.id] ? 'not built' : marks[l.id].hash === l.hash ? 'built' : 'changed', at: marks[l.id]?.at }));
  const ids = new Set(lines.map((l) => l.id));
  const orphans = Object.entries(marks).filter(([id]) => !ids.has(id)).map(([id, m]) => m.label ?? id);
  const outside = !!e.outside && e.outside.hash !== s.outsideHash;
  return { kind: 'lines', rows, orphans, outside, outsideAt: e.outside?.at };
}

function main() {
  const repo = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
  const read = (f) => JSON.parse(fs.readFileSync(path.join(repo, 'data', f), 'utf8'));
  const built = read('built.json');
  const { sheets } = read('sheets.json');
  const args = process.argv.slice(2);
  const onlyChanged = args.includes('--changed');
  const q = args.find((a) => !a.startsWith('--'))?.toLowerCase();
  const hasLine = (s) => (s.lines ?? []).some((l) => l.label.toLowerCase() === q || l.aliases?.some((a) => a.toLowerCase() === q));
  const bySheet = q ? sheets.filter((s) => s.slug.includes(q) || (s.name ?? '').toLowerCase().includes(q)) : sheets;
  const viaLine = !bySheet.length;
  const pick = viaLine ? sheets.filter(hasLine) : bySheet;
  if (!pick.length) { console.error(`No sheet matches "${q}".`); process.exit(1); }

  for (const s of pick) {
    const e = built.sheets?.[s.slug];
    const st = sheetStatus(s, e);
    const name = `${s.name ?? s.slug} (${s.slug})`;
    if (st.kind === 'unrecorded') { if (!onlyChanged) console.log(`${name}: not recorded — treat every line as built`); continue; }
    if (st.kind === 'reference') { if (!onlyChanged) console.log(`${name}: not used in the game${e.note ? ` — ${e.note}` : ''}`); continue; }
    if (st.kind === 'whole') {
      if (!onlyChanged || st.changed) console.log(`${name}: ${st.changed ? 'built, CHANGED since ' + e.whole.at : st.built ? `built (${e.whole.at})` : 'not built'} — whole sheet`);
      continue;
    }
    const n = (k) => st.rows.filter((r) => r.state === k);
    if (onlyChanged && !n('changed').length && !st.orphans.length && !st.outside) continue;
    const head = `${name}: ${n('built').length + n('changed').length} of ${st.rows.length} built` +
      (n('changed').length ? `, ${n('changed').length} changed since` : '') + (st.orphans.length ? `, ${st.orphans.length} marks on cards that are gone` : '') +
      (st.outside ? `, text outside the cards changed since ${st.outsideAt}` : '');
    console.log(head);
    if (q || onlyChanged) {
      for (const r of st.rows) {
        if (onlyChanged && r.state !== 'changed') continue;
        if (viaLine && !(r.l.label.toLowerCase() === q || r.l.aliases?.some((a) => a.toLowerCase() === q))) continue;
        const also = r.l.aliases?.length ? `(with ${r.l.aliases.join(', ')})` : '';
        console.log(`  ${r.state.padEnd(9)} ${r.l.label.padEnd(14)} ${(r.at ?? '').padEnd(10)} ${also}`.trimEnd());
      }
      for (const o of st.orphans) console.log(`  gone      ${o}`);
    } else if (n('changed').length) {
      console.log(`  changed: ${n('changed').map((r) => r.l.label).join(', ')}`);
    }
  }
}

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) main();
