// The register of lines built in the game: GET for the live state (and whether this browser is the owner's),
// POST for the owner to save one sheet's marks (one commit to data/built.json on main).
import type { NextRequest } from 'next/server';
import { applyEdit, todayIso, type BuiltEdit, type BuiltEntry } from '@/lib/built';
import { getSheet, sheetName } from '@/lib/data';
import { isOwner, OWNER_COOKIE, sameOrigin } from '@/lib/owner';
import { Conflict, readRegister, storeWritable, writeRegister } from '@/lib/register-store';

export async function GET(request: NextRequest) {
  const owner = isOwner(request.cookies.get(OWNER_COOKIE)?.value);
  // ?slug=: the sheet's text hash in this deployment, so a page opened before the sheet changed can tell it is out of date.
  const slug = request.nextUrl.searchParams.get('slug');
  const textHash = slug ? getSheet(slug)?.textHash ?? null : undefined;
  try {
    const { register, live } = await readRegister();
    return Response.json({ owner, writable: owner && storeWritable(), live, register, textHash }, { headers: { 'Cache-Control': 'no-store' } });
  } catch (e) {
    return Response.json({ owner, writable: false, live: false, error: String(e) }, { status: 502 });
  }
}

const isIds = (v: unknown): v is string[] =>
  Array.isArray(v) && v.length <= 2000 && v.every((x) => typeof x === 'string' && x.length > 0 && x.length <= 120);

function describe(prev: BuiltEntry | undefined, next: BuiltEntry, labels: Map<string, string>, confirmed: string[]) {
  const before = new Set(Object.keys(prev?.lines ?? {}));
  const after = new Set(Object.keys(next.lines ?? {}));
  const name = (id: string) => labels.get(id) ?? prev?.lines?.[id]?.label ?? id;
  const parts: string[] = [];
  const added = [...after].filter((id) => !before.has(id)).map(name);
  const removed = [...before].filter((id) => !after.has(id)).map(name);
  const conf = confirmed.filter((id) => after.has(id) && before.has(id)).map(name);
  if (added.length) parts.push(`built ${added.join(', ')}`);
  if (removed.length) parts.push(`not built ${removed.join(', ')}`);
  if (conf.length) parts.push(`changes entered for ${conf.join(', ')}`);
  if (next.whole && !prev?.whole) parts.push('whole sheet built');
  if (!next.whole && prev?.whole) parts.push('whole sheet not built');
  if (next.whole && prev?.whole && next.whole !== prev.whole) parts.push('changes entered');
  if (next.outside && prev?.outside && next.outside !== prev.outside) parts.push('checked outside the cards');
  if (next.reference && !prev?.reference) parts.push('not used in the game');
  if (!prev) parts.push('first recorded');
  return parts.join('; ') || 'checked, no change';
}

export async function POST(request: NextRequest) {
  if (!sameOrigin(request)) return Response.json({ error: 'Cross-site request refused.' }, { status: 403 });
  if (!isOwner(request.cookies.get(OWNER_COOKIE)?.value)) return Response.json({ error: 'Sign in first.' }, { status: 401 });
  if (!storeWritable()) return Response.json({ error: "Saving isn't set up yet." }, { status: 503 });

  let edit: BuiltEdit;
  let seen: unknown;
  try {
    const b = await request.json();
    if (typeof b?.slug !== 'string' || !isIds(b.built) || !isIds(b.confirm)) throw new Error();
    edit = { slug: b.slug, built: b.built, confirm: b.confirm, whole: b.whole === true, reference: b.reference === true };
    seen = b.textHash;
  } catch {
    return Response.json({ error: 'Malformed request.' }, { status: 400 });
  }
  const sheet = getSheet(edit.slug);
  if (!sheet) return Response.json({ error: `No sheet ${edit.slug}.` }, { status: 404 });
  // Marks take the sheet's current text: refuse a page that shows older text, or the owner would confirm what they never saw.
  if (typeof seen === 'string' && seen !== (sheet.textHash ?? '')) {
    return Response.json({ error: 'This sheet changed after you opened the page. Reload it and check again.', stale: true }, { status: 409 });
  }
  const labels = new Map((sheet.lines ?? []).map((l) => [l.id, l.label]));

  // Read, apply to this sheet only, write against the sha we read; another save in between means read again.
  for (let attempt = 0; ; attempt++) {
    const { register, sha } = await readRegister();
    const prev = register.sheets[edit.slug];
    const next = applyEdit(prev, sheet, edit, todayIso());
    const sheets = { ...register.sheets, [edit.slug]: next };
    const updated = { ...register, sheets: Object.fromEntries(Object.keys(sheets).sort().map((k) => [k, sheets[k]])) };
    const message = `In game: ${sheetName(sheet)} — ${describe(prev, next, labels, edit.confirm)}\n\nTicked on the site (app/api/built).`;
    try {
      await writeRegister(updated, sha, message);
      return Response.json({ register: updated });
    } catch (e) {
      if (e instanceof Conflict && attempt < 2) continue;
      return Response.json({ error: e instanceof Error ? e.message : String(e) }, { status: 502 });
    }
  }
}
