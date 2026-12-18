// Pull the sheets and pipeline code from the working folder into this repo, then rebuild data/sheets.json.
//
//   pnpm sync                      # source = $SIMUTRANS_SOURCE or ~/Documents/personal/transport fun/Simutrans-Timetable
//   pnpm sync -- --dry             # report only, change nothing
//   pnpm sync -- --only "A.html,B.html" [--drop "C.html,D.html"]
//                                  # publish only these working-folder sheets; every other sheet keeps its published copy and
//                                  # its index entry (the working folder may hold unfinished work on them); --drop takes sheets off
//                                  # the site (their built marks stay in data/built.json until carried, tools/carry-kraj-marks.mjs)
//
// One-way: the working folder (with its 1.1 GB of raw downloads) is where pipelines run; this repo holds
// copies of the published HTML (public/sheets/), the pipeline code and docs (mirror/pipeline/, no data),
// and the catalogue the web app shows. Never copies data/raw or data/derived.
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import { extractLines, outsideTextHash, sheetTextHash } from './lines.mjs';
import { builtReport } from './built.mjs';

const REPO = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
// Written into data/sheets.json instead of SOURCE: never a local home path, the repo is public.
const SOURCE_LABEL = 'OneDrive/Documents/Personal/Transport Fun/Simutrans-Timetable';
// The Mac is the only machine (owner, 2 Dec 2026: the Windows PC is gone). OneDrive syncs the folder to ~/Documents/personal.
const SOURCE = process.env.SIMUTRANS_SOURCE || path.join(os.homedir(), 'Documents', 'personal', 'transport fun', 'Simutrans-Timetable');
const DRY = process.argv.includes('--dry');
const listArg = (name) => {
  const i = process.argv.findIndex((a) => a === name || a.startsWith(name + '='));
  if (i < 0) return null;
  const v = process.argv[i].includes('=') ? process.argv[i].slice(name.length + 1) : process.argv[i + 1] ?? '';
  return v.split(',').map((x) => x.trim()).filter(Boolean);
};
const ONLY = listArg('--only');
const DROP = new Set(listArg('--drop') ?? []);
const SHEETS_DIR = path.join(REPO, 'public', 'sheets');
const MIRROR = path.join(REPO, 'mirror', 'pipeline');

// Pipeline files worth versioning: code, configs, docs, templates. Everything under data/ stays behind.
const KEEP_EXT = new Set(['.py', '.md', '.json', '.html', '.css', '.txt', '.tsv']);
const SKIP_DIRS = new Set(['registers', 'data', '_snapshots', '__pycache__', 'legacy', 'node_modules', '.git']);   // _snapshots: pre-change copies of sheets and derived data
const SKIP_FILES = new Set(['vagonweb_cookies.txt']);

export function slugify(name) {
  return name
    .replace(/\.html$/i, '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '');
}

const sha = (buf) => createHash('sha256').update(buf).digest('hex').slice(0, 16);
const readJson = (p, fallback) => (fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, 'utf8')) : fallback);

function listSheets() {
  const out = [];
  for (const [dir, location] of [['', 'root'], ['archive', 'archive']]) {
    const abs = path.join(SOURCE, dir);
    if (!fs.existsSync(abs)) continue;
    const names = fs.readdirSync(abs);
    for (const f of names) {
      if (!f.toLowerCase().endsWith('.html')) continue;
      // OneDrive conflict copies ("<sheet>-<device name>.html", e.g. from the owner's MacBook) are not sheets
      if (names.some((g) => g !== f && f.startsWith(g.slice(0, -5) + '-') && g.toLowerCase().endsWith('.html'))) continue;
      const full = path.join(abs, f);
      const buf = fs.readFileSync(full);
      const title = /<title>([^<]*)<\/title>/i.exec(buf.toString('utf8'))?.[1]?.trim() ?? null;
      out.push({ file: f, location, full, buf, title, bytes: buf.length, mtime: fs.statSync(full).mtime.toISOString() });
    }
  }
  return out;
}

function copyPipeline(src, dst, stats) {
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, entry.name);
    const d = path.join(dst, entry.name);
    if (entry.isDirectory()) {
      if (!SKIP_DIRS.has(entry.name)) copyPipeline(s, d, stats);
    } else if (KEEP_EXT.has(path.extname(entry.name).toLowerCase()) && !SKIP_FILES.has(entry.name)) {
      const size = fs.statSync(s).size;
      if (size > 2_000_000) { stats.skipped.push(`${path.relative(MIRROR, d)} (${(size / 1e6).toFixed(1)} MB)`); continue; }
      if (!DRY) { fs.mkdirSync(path.dirname(d), { recursive: true }); fs.copyFileSync(s, d); }
      stats.files++;
    }
  }
}

function main() {
  if (!fs.existsSync(SOURCE)) {
    console.error(`Source folder not found: ${SOURCE}\nSet SIMUTRANS_SOURCE to the Simutrans-Timetable working folder.`);
    process.exit(1);
  }
  const catalog = readJson(path.join(REPO, 'data', 'catalog.json'), { sheets: [] });
  const provenance = readJson(path.join(REPO, 'data', 'provenance.json'), { sheets: {} }).sheets;
  const previous = readJson(path.join(REPO, 'data', 'sheets.json'), { sheets: [] });
  const prevByFile = new Map(previous.sheets.map((s) => [s.file, s]));
  const byFile = new Map(catalog.sheets.map((c) => [c.file, c]));
  const syncedAt = new Date().toISOString();

  // 1. Sheets
  // A sheet the catalogue marks "retired" is off the site for good (its cards moved to a per-kraj page), even when its file
  // is still in the working folder as a pipeline input.
  let found = listSheets().filter((s) => byFile.get(s.file)?.status !== 'retired');
  if (ONLY) {
    const want = new Set(ONLY);
    const unknown = ONLY.filter((f) => !found.some((s) => s.file === f));
    if (unknown.length) { console.error(`--only: not in the source folder: ${unknown.join(', ')}`); process.exit(1); }
    found = found.filter((s) => want.has(s.file));
  }
  const dropUnknown = [...DROP].filter((f) => !prevByFile.has(f));
  if (dropUnknown.length) { console.error(`--drop: not a published sheet: ${dropUnknown.join(', ')}`); process.exit(1); }
  // --only: the other published sheets stay as they are (file and index entry; the catalogue entry is re-read)
  const gone = (f) => DROP.has(f) || byFile.get(f)?.status === 'retired';
  const kept = ONLY ? previous.sheets.filter((s) => !found.some((f) => f.file === s.file) && !gone(s.file)) : [];
  if (!DRY) {
    if (ONLY) {
      for (const s of previous.sheets) if (gone(s.file) || found.some((f) => f.file === s.file)) fs.rmSync(path.join(SHEETS_DIR, `${s.slug}.html`), { force: true });
    } else {
      fs.rmSync(SHEETS_DIR, { recursive: true, force: true });
    }
    fs.mkdirSync(SHEETS_DIR, { recursive: true });
  }
  const report = { added: [], changed: [], unchanged: 0, removed: [], uncatalogued: [] };
  const sheets = [];
  for (const s of found) {
    const cat = byFile.get(s.file);
    const slug = cat?.slug ?? slugify(s.file);
    const hash = sha(s.buf);
    const prev = prevByFile.get(s.file);
    if (!prev) report.added.push(s.file);
    else if (prev.sha256 !== hash) report.changed.push(s.file);
    else report.unchanged++;
    if (!cat) report.uncatalogued.push(s.file);
    // Provenance is keyed by file name; a renamed sheet also inherits its earlier names' history.
    const provs = [s.file, ...(cat?.previousFiles ?? [])].map((f) => provenance[f]).filter(Boolean);
    // Publishes from this repo's own sessions are not mined (tools/mine_transcripts.py skips them); the catalogue logs them.
    const own = cat?.publishes ?? [];
    if (own.length) {
      const at = own.map((p) => p.at).sort();
      provs.push({ firstSeen: at[0], firstPublished: at[0], lastPublished: at.at(-1), publishCount: own.length,
        latestVersion: Math.max(...own.map((p) => p.version ?? 0)), artifactUrls: cat.artifactUrl ? [cat.artifactUrl] : [], sessions: [] });
    }
    // Line index: one entry per line card, with a hash of its text, so built-in-game marks (data/built.json) can tell
    // when a line the owner already built has changed on the sheet.
    const html0 = s.buf.toString('utf8');
    const lines = extractLines(html0);
    const min = (k) => provs.map((p) => p[k]).filter(Boolean).sort()[0] ?? null;
    const max = (k) => provs.map((p) => p[k]).filter(Boolean).sort().at(-1) ?? null;
    sheets.push({
      slug,
      file: s.file,
      location: s.location,
      title: s.title,
      bytes: s.bytes,
      sha256: hash,
      sourceModified: s.mtime,
      contentChangedAt: prev && prev.sha256 === hash ? prev.contentChangedAt ?? syncedAt : syncedAt,
      syncedAt,
      textHash: sheetTextHash(html0),
      outsideHash: outsideTextHash(html0),
      lines,
      history: provs.length
        ? {
            firstSeen: min('firstSeen'),
            firstPublished: min('firstPublished'),
            lastPublished: max('lastPublished'),
            publishCount: provs.reduce((n, p) => n + p.publishCount, 0),
            latestVersion: Math.max(0, ...provs.map((p) => p.latestVersion ?? 0)) || null,
            artifactUrls: [...new Set(provs.flatMap((p) => p.artifactUrls))],
            sessions: [...new Set(provs.flatMap((p) => p.sessions))],
          }
        : null,
      ...(cat ?? {}),
    });
  }
  // Sheets used to cross-link each other through claude.ai artifact URLs. The site links to no artifact (owner, 23 Nov 2026):
  // every such link in the copy becomes the sheet's page here, opened in the whole window, not inside the frame.
  const artifactToSlug = new Map();
  for (const pass of ['catalog', 'history']) for (const x of [...sheets, ...kept]) {
    const urls = pass === 'catalog' ? [x.artifactUrl ?? byFile.get(x.file)?.artifactUrl] : x.history?.artifactUrls ?? [];
    for (const u of urls.filter(Boolean)) { const id = u.split('/').pop(); if (!artifactToSlug.has(id)) artifactToSlug.set(id, x.slug); }
  }
  const unlinked = [];
  for (const [i, s] of found.entries()) {
    let html = s.buf.toString('utf8');
    html = html.replace(/<a ([^>]*?)href="https?:\/\/claude\.ai\/(?:code\/)?artifact\/([A-Za-z0-9-]+)(#[^"]*)?"([^>]*)>/g, (_, pre, id, frag, post) => {
      const target = artifactToSlug.get(id);
      if (!target) { unlinked.push(`${s.file}: ${id}`); return `<a ${pre}${post}>`; }
      return `<a ${pre}href="/sheet/${target}${frag ?? ''}" target="_top"${post}>`;
    });
    if (/claude\.ai\/(?:code\/)?artifact/.test(html)) unlinked.push(`${s.file}: artifact URL left outside a link`);
    if (!DRY) fs.writeFileSync(path.join(SHEETS_DIR, `${sheets[i].slug}.html`), html);
  }
  for (const k of kept) {
    const { slug, file, location, title, bytes, sha256, sourceModified, contentChangedAt, syncedAt: at, textHash, outsideHash, lines, history } = k;
    sheets.push({ slug, file, location, title, bytes, sha256, sourceModified, contentChangedAt, syncedAt: at, textHash, outsideHash, lines, history, ...(byFile.get(file) ?? {}) });
  }
  const foundFiles = new Set([...found.map((s) => s.file), ...kept.map((s) => s.file)]);
  report.removed = previous.sheets.filter((s) => !foundFiles.has(s.file)).map((s) => s.file);
  if (ONLY) report.unchanged += kept.length;
  const missing = catalog.sheets.filter((c) => !foundFiles.has(c.file) && !DROP.has(c.file) && c.status !== 'retired').map((c) => c.file);

  // 2. Pipeline code and docs
  const stats = { files: 0, skipped: [] };
  const pipeSrc = path.join(SOURCE, 'pipeline');
  if (fs.existsSync(pipeSrc)) {
    if (!DRY) fs.rmSync(MIRROR, { recursive: true, force: true });
    copyPipeline(pipeSrc, MIRROR, stats);
  }

  // 3. Catalogue for the app
  sheets.sort((a, b) => a.slug.localeCompare(b.slug));
  if (!DRY) {
    fs.writeFileSync(
      path.join(REPO, 'data', 'sheets.json'),
      JSON.stringify({ _doc: 'Generated by tools/sync.mjs from data/catalog.json + data/provenance.json + the source folder. Do not edit.', source: SOURCE_LABEL, syncedAt, sheets }, null, 1) + '\n',
    );
  }

  console.log(`Source: ${SOURCE}${DRY ? '  (dry run)' : ''}`);
  if (ONLY) console.log(`--only: ${found.length} sheet(s) from the source, ${kept.length} kept as published, ${DROP.size} dropped`);
  console.log(`Sheets: ${found.length + kept.length} (${report.added.length} new, ${report.changed.length} changed, ${report.unchanged} unchanged, ${report.removed.length} gone)`);
  for (const f of report.added) console.log(`  + ${f}`);
  for (const f of report.changed) console.log(`  ~ ${f}`);
  for (const f of report.removed) console.log(`  - ${f}`);
  if (report.uncatalogued.length) console.log(`Not in data/catalog.json (add an entry):\n  ${report.uncatalogued.join('\n  ')}`);
  if (missing.length) console.log(`In catalog.json but no file in the source:\n  ${missing.join('\n  ')}`);
  if (unlinked.length) console.log(`Artifact links with no sheet here (link removed):\n  ${[...new Set(unlinked)].join('\n  ')}`);
  // 4. Lines the owner has built in the game (data/built.json, ticked on the site) whose card is no longer what they built
  const built = readJson(path.join(REPO, 'data', 'built.json'), { sheets: {} });
  const rep = builtReport(built, sheets);
  if (rep.changed.length || rep.orphans.length) {
    console.log('\nBuilt in the game and changed since (give the owner the in-game change list; they confirm each line on the site):');
    for (const r of rep.changed) console.log(`  ~ ${r.sheet}: ${r.lines.join(', ')}`);
    for (const r of rep.orphans) console.log(`  ? ${r.sheet}: marked built but no such card on the sheet any more: ${r.lines.join(', ')}`);
  }
  if (rep.outside.length) {
    console.log('Changed outside the line cards since the owner checked (stands, station plans, vehicle sections; often only counts):');
    console.log(`  ${rep.outside.join(', ')}`);
  }
  try {
    // BatchMode + SIGKILL: a stale SSH connection must not hang the sync (2 Dec 2026).
    execFileSync('git', ['-C', REPO, 'fetch', '--quiet', 'origin', 'main'], {
      stdio: 'ignore', timeout: 20000, killSignal: 'SIGKILL',
      env: { ...process.env, GIT_TERMINAL_PROMPT: '0', GIT_SSH_COMMAND: 'ssh -o BatchMode=yes -o ConnectTimeout=10' },
    });
    const behind = execFileSync('git', ['-C', REPO, 'rev-list', '--count', 'HEAD..origin/main', '--', 'data/built.json']).toString().trim();
    if (behind !== '0') console.log(`\nThe owner marked lines on the site since this checkout (${behind} commit(s) on origin/main): git pull before you commit.`);
  } catch { /* offline: nothing to compare */ }
  console.log(`Pipeline mirror: ${stats.files} files${stats.skipped.length ? `, skipped large: ${stats.skipped.join(', ')}` : ''}`);
}

main();
