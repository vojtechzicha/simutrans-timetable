// The line index of a sheet: one entry per line card, found in the sheet's own HTML.
//
// City, bus and regional sheets put every card in an <article id="…">; rail design pages give each train line an
// <h3 id="…"> section. The id is the anchor the sheet already links to, so it is the key a built-in-game mark is stored
// under (data/built.json). `hash` covers the card's visible text only, so a restyle doesn't count as a change but any
// typed value, vehicle or note does: a mark whose hash no longer matches is a built line whose card changed since.
import { createHash } from 'node:crypto';

const ENTITIES = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', rarr: '→', larr: '←', ndash: '–', mdash: '—', middot: '·', times: '×', harr: '↔' };

const decode = (s) =>
  s.replace(/&(#x[0-9a-f]+|#\d+|[a-z]+);/gi, (m, e) =>
    e[0] === '#' ? String.fromCodePoint(e[1] === 'x' || e[1] === 'X' ? parseInt(e.slice(2), 16) : Number(e.slice(1))) : ENTITIES[e.toLowerCase()] ?? m);

/** Visible text of an HTML fragment, whitespace collapsed. */
export function textOf(html) {
  return decode(
    html
      .replace(/<!--[\s\S]*?-->/g, ' ')
      .replace(/<(script|style|template)\b[\s\S]*?<\/\1>/gi, ' ')
      .replace(/<[^>]+>/g, ' '),
  )
    .replace(/\s+/g, ' ')
    .trim();
}

const hashText = (t) => createHash('sha256').update(t).digest('hex').slice(0, 16);

/** End offset of the element whose opening tag starts at `start` (same-name depth count; articles are always closed). */
function elementEnd(html, start, tag) {
  const re = new RegExp(`<(/?)${tag}\\b[^>]*>`, 'gi');
  re.lastIndex = start;
  let depth = 0;
  for (let m; (m = re.exec(html)); ) {
    depth += m[1] ? -1 : 1;
    if (depth === 0) return m.index + m[0].length;
  }
  return html.length;
}

function strip(html) {
  // Blank out scripts, styles and comments (same length, so offsets stay valid) before looking for cards.
  return html.replace(/<!--[\s\S]*?-->|<(script|style|template)\b[\s\S]*?<\/\1>/gi, (m) => ' '.repeat(m.length));
}

const firstText = (html, re) => {
  const m = re.exec(html);
  return m ? textOf(m[1]) : null;
};

function cardLabel(card, id) {
  // City sheets: <a class="lb">109</a> / <span class="badge">41V</span>; otherwise the id without its l-/line- prefix.
  return (
    firstText(card, /<(?:a|span|b)\b[^>]*class="(?:[^"]*\s)?(?:lb|badge)(?:\s[^"]*)?"[^>]*>([\s\S]*?)<\/(?:a|span|b)>/i) ||
    id.replace(/^(?:line-|l-?)/, '')
  );
}

function cardTitle(card) {
  return (
    firstText(card, /<h3\b[^>]*>([\s\S]*?)<\/h3>/i) ||
    firstText(card, /<ul class="routes">\s*<li>[\s\S]*?<b>([\s\S]*?)<\/b>/i) ||
    null
  );
}

/**
 * @returns {{ id: string, label: string, title: string | null, aliases: string[], hash: string, chg?: true }[]}
 */
export const extractLines = (rawHtml) => {
  const { html, lines } = scan(rawHtml);
  // A change-list entry outside the cards (id="chg-<card id>", Prague bus 13 Dec): the site links an amber line there.
  const chg = new Set([...html.matchAll(/\bid="chg-([^"]+)"/gi)].map((m) => m[1]));
  for (const l of lines) if (chg.has(l.id)) l.chg = true;
  return lines;
};

function scan(rawHtml) {
  const html = strip(rawHtml);
  const lines = [];
  const ranges = []; // every card's [start, end), line or not, for outsideTextHash

  // 1. <article id="…"> cards (every city, bus, ODIS and PID sheet)
  const art = /<article\b[^>]*\bid="([^"]+)"[^>]*>/gi;
  for (let m; (m = art.exec(html)); ) {
    const end = elementEnd(html, m.index, 'article');
    const card = html.slice(m.index, end);
    art.lastIndex = end;
    ranges.push([m.index, end]);
    // Not line cards: depot summaries (d-…, depot-…), Pardubice battery notes, and Ostrava bus "mirror" copies of lines
    // that are counted on another sheet (the Opavsko HSAD lines at sad Boženy Němcové).
    const cls = /\bclass="([^"]*)"/i.exec(m[0])?.[1] ?? '';
    if (/^(?:d|depot)-/.test(m[1]) || /\b(?:mirror|batcard)\b/.test(cls)) continue;
    const inner = card.slice(m[0].length);
    // Companion lines folded into the card keep their own anchor: <span id="l329"></span> inside 111's card.
    const aliases = [...inner.matchAll(/<span\b[^>]*\bid="([^"]+)"[^>]*>\s*<\/span>/gi)].map((a) => a[1]);
    lines.push({
      id: m[1],
      label: cardLabel(card, m[1]),
      title: cardTitle(card),
      aliases: aliases.map((a) => a.replace(/^(?:line-|l-?)/, '')),
      hash: hashText(textOf(card)),
    });
  }
  if (lines.length) return { html, lines, ranges };

  // 2. Rail design pages: <h3 id="…">S4 Ústí · Praha-Bubny – Ústí nad Labem hl. n. · 5 vehicles</h3>, up to the next h2/h3.
  const heads = [...html.matchAll(/<h3\b[^>]*\bid="([^"]+)"[^>]*>([\s\S]*?)<\/h3>/gi)];
  for (const [i, m] of heads.entries()) {
    const next = /<h[23]\b/gi;
    next.lastIndex = m.index + m[0].length;
    const nm = next.exec(html);
    const end = Math.min(nm ? nm.index : html.length, heads[i + 1]?.index ?? html.length);
    const head = textOf(m[2]);
    const [label, ...rest] = head.split(' · ');
    ranges.push([m.index, end]);
    lines.push({ id: m[1], label: label.trim(), title: rest.join(' · ') || null, aliases: [], hash: hashText(textOf(html.slice(m.index, end))) });
  }
  return { html, lines, ranges };
}

/**
 * Hash of the sheet's text outside its cards: station stand tables, rail vehicle sections, depot notes. The owner types some of
 * that into the game too (Pelhřimov v8 changed only the stands), so a mark also keeps this hash.
 */
export function outsideTextHash(rawHtml) {
  const { html, ranges } = scan(rawHtml);
  let out = '';
  let at = 0;
  for (const [a, b] of ranges.sort((x, y) => x[0] - y[0])) {
    if (a < at) continue;
    out += html.slice(at, a) + ' ';
    at = b;
  }
  return hashText(textOf(out + html.slice(at)));
}

/** Hash of a whole sheet's visible text, for sheets with no line cards (marked as one unit). */
export const sheetTextHash = (html) => hashText(textOf(html));
