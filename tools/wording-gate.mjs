// Check that a wording-only rebuild of a sheet changed nothing the owner types into the game (kb/rules/sheet-wording.md).
//
//   node tools/wording-gate.mjs <before.html> <after.html> [--rail] [--drop-heading=<text>]…
//
// Fails (exit 1) when a line card appears, disappears or changes (article sheets), when any table's text or any heading
// differs, or when the frozen Prague bus cards 100–108 are not byte-identical. Always lists the number tokens (times, counts,
// line and fleet numbers) that disappeared from the sheet's text, for a human to review. --rail: the sheet's lines are <h3>
// sections whose hash covers their prose, so card hashes may differ; tables and headings must still match.
import fs from 'node:fs';
import { extractLines, textOf } from './lines.mjs';

const [a, b] = process.argv.slice(2).filter((x) => !x.startsWith('--'));
const rail = process.argv.includes('--rail');
// Headings removed on purpose (a whole section of working notes, e.g. "How this was built").
const dropped = process.argv.filter((x) => x.startsWith('--drop-heading=')).map((x) => x.slice(15));
if (!a || !b) { console.error('usage: node tools/wording-gate.mjs <before.html> <after.html> [--rail]'); process.exit(2); }
// Carriage returns don't count: sheets written on Windows are CRLF, the same render on a Mac is LF.
const before = fs.readFileSync(a, 'utf8').replace(/\r/g, '');
const after = fs.readFileSync(b, 'utf8').replace(/\r/g, '');
const fail = [];

const clean = (h) => h.replace(/<!--[\s\S]*?-->|<(script|style|template)\b[\s\S]*?<\/\1>/gi, '');
const all = (h, re) => [...clean(h).matchAll(re)].map((m) => textOf(m[1] ?? m[0]));

// 1. Line cards
const L0 = extractLines(before), L1 = extractLines(after);
const ids0 = L0.map((l) => l.id).join(' '), ids1 = L1.map((l) => l.id).join(' ');
if (ids0 !== ids1) fail.push(`line cards differ:\n  before ${ids0}\n  after  ${ids1}`);
else if (!rail) {
  const changed = L1.filter((l, i) => l.hash !== L0[i].hash).map((l) => l.label);
  if (changed.length) fail.push(`card text changed: ${changed.join(', ')}`);
}

// 2. Tables and headings
const t0 = all(before, /<table\b[\s\S]*?<\/table>/gi), t1 = all(after, /<table\b[\s\S]*?<\/table>/gi);
if (t0.length !== t1.length) fail.push(`table count ${t0.length} → ${t1.length}`);
else t0.forEach((t, i) => { if (t !== t1[i]) fail.push(`table ${i + 1} differs: ${t.slice(0, 80)}…`); });
const h0 = all(before, /<h[1-4]\b[^>]*>([\s\S]*?)<\/h[1-4]>/gi).filter((h) => !dropped.includes(h)), h1 = all(after, /<h[1-4]\b[^>]*>([\s\S]*?)<\/h[1-4]>/gi);
if (h0.join('\n') !== h1.join('\n')) {
  const gone = h0.filter((h) => !h1.includes(h)), added = h1.filter((h) => !h0.includes(h));
  fail.push(`headings differ: gone [${gone.join(' | ')}] added [${added.join(' | ')}]`);
}

// 3. Frozen Prague bus cards (owner, 30 Oct 2026: "Never change lines 100-108")
// Only the Prague bus sheet: other sheets have their own l101… ids (Ostrava trolleybuses).
const praguebus = /prague[ -]bus/i.test(a + ' ' + b);
for (let n = 100; praguebus && n <= 108; n++) {
  const re = new RegExp(`<article\\b[^>]*\\bid="l${n}"[\\s\\S]*?</article>`);
  const x = re.exec(before)?.[0], y = re.exec(after)?.[0];
  if (x !== undefined && x !== y) fail.push(`frozen card ${n} is not byte-identical`);
}

// 4. Numbers that left the sheet's text
const nums = (h) => new Set(textOf(clean(h)).match(/[0-9][0-9:.,/–-]*[0-9]|[0-9]+/g) ?? []);
const n1 = nums(after);
const lost = [...nums(before)].filter((x) => !n1.has(x));

console.log(`${b}: ${L1.length} line cards, ${t1.length} tables, ${h1.length} headings`);
if (lost.length) console.log(`numbers no longer on the sheet (review): ${lost.join(' ')}`);
if (fail.length) { console.log('FAIL\n- ' + fail.join('\n- ')); process.exit(1); }
console.log('OK: cards, tables and headings unchanged');
