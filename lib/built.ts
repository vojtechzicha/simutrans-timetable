// Which lines the owner has built in their save game (data/built.json). Client-safe: no server imports.
//
// A sheet listed in the register has been gone through by the owner: its marked lines are in the game, the rest are not.
// A sheet not listed is "not recorded": a session changing it must treat every line as built (kb/rules/in-game.md).
// Each mark keeps the hash of the card text it was built from (tools/lines.mjs); when the card's hash moves on, the line is
// "changed": built, but the game still has the old values until the owner enters the change and confirms it.

export interface LineInfo {
  id: string;
  label: string;
  title: string | null;
  aliases: string[];
  hash: string;
  /** the sheet has a change-list entry for this line (id="chg-<id>") */
  chg?: boolean;
}

export interface Mark {
  label?: string;
  at: string;
  hash: string;
}

export interface BuiltEntry {
  checked?: string;
  reference?: boolean;
  note?: string;
  lines?: Record<string, Mark>;
  whole?: Mark;
  /** The sheet's text outside its cards (stands, station plans, vehicle sections) when the owner last checked it. */
  outside?: { at: string; hash: string };
}

export interface Register {
  _doc?: string;
  sheets: Record<string, BuiltEntry>;
}

export type LineState = 'built' | 'changed' | 'not-built';

export interface GameLine extends LineInfo {
  state: LineState;
  at: string | null;
}

export type SheetGame =
  | { kind: 'unrecorded' }
  | { kind: 'reference'; checked: string | null; note: string | null }
  | { kind: 'whole'; checked: string | null; state: LineState; at: string | null }
  | {
      kind: 'lines'; checked: string | null; lines: GameLine[]; orphans: { id: string; label: string; at: string }[];
      built: number; changed: number; total: number;
      /** text outside the cards changed since the owner last checked it (often only counts; sometimes stands) */
      outsideChanged: boolean; outsideAt: string | null;
    };

/** The parts of a sheet's index the register is checked against (data/sheets.json). */
export interface SheetIndex {
  lines?: LineInfo[];
  textHash?: string;
  outsideHash?: string;
}

/** The game state of one sheet, from its line index and its register entry. */
export function sheetGame(sheet: SheetIndex, entry: BuiltEntry | undefined): SheetGame {
  if (!entry) return { kind: 'unrecorded' };
  const checked = entry.checked ?? null;
  if (entry.reference) return { kind: 'reference', checked, note: entry.note ?? null };
  const index = sheet.lines ?? [];
  if (!index.length) {
    const w = entry.whole;
    return { kind: 'whole', checked, state: !w ? 'not-built' : w.hash === sheet.textHash ? 'built' : 'changed', at: w?.at ?? null };
  }
  const marks = entry.lines ?? {};
  const lines: GameLine[] = index.map((l) => {
    const m = marks[l.id];
    return { ...l, state: !m ? 'not-built' : m.hash === l.hash ? 'built' : 'changed', at: m?.at ?? null };
  });
  const ids = new Set(index.map((l) => l.id));
  const orphans = Object.entries(marks)
    .filter(([id]) => !ids.has(id))
    .map(([id, m]) => ({ id, label: m.label ?? id, at: m.at }));
  const changed = lines.filter((l) => l.state === 'changed').length;
  const built = lines.filter((l) => l.state === 'built').length + changed;
  const outsideChanged = built > 0 && !!entry.outside && entry.outside.hash !== sheet.outsideHash;
  return { kind: 'lines', checked, lines, orphans, built, changed, total: lines.length, outsideChanged, outsideAt: entry.outside?.at ?? null };
}

/** One-word summary for the board and filters. */
export type GameSummary = 'unrecorded' | 'reference' | 'none' | 'partly' | 'all';
export function gameSummary(g: SheetGame): GameSummary {
  if (g.kind === 'unrecorded' || g.kind === 'reference') return g.kind;
  if (g.kind === 'whole') return g.state === 'not-built' ? 'none' : 'all';
  return g.built === 0 ? 'none' : g.built === g.total ? 'all' : 'partly';
}
export const gameChanged = (g: SheetGame) =>
  (g.kind === 'lines' ? g.changed + g.orphans.length : g.kind === 'whole' && g.state === 'changed' ? 1 : 0);

/** confirm tokens that are not line ids */
export const CONFIRM_WHOLE = '*';
export const CONFIRM_OUTSIDE = '*outside';

/** What the owner sends when saving a sheet. */
export interface BuiltEdit {
  slug: string;
  /** Line ids to keep or mark built (orphaned marks included when kept). */
  built: string[];
  /** Built line ids whose change the owner has entered in the game: their mark takes the card's current text.
   *  CONFIRM_WHOLE for a sheet without cards, CONFIRM_OUTSIDE for the text outside the cards. */
  confirm: string[];
  /** Sheets without line cards: the whole sheet is built. */
  whole?: boolean;
  /** The sheet is not used in the game at all (termini reference sheets). */
  reference?: boolean;
}

/** The register entry after the owner's edit. Pure: the server applies it to the live register. */
export function applyEdit(
  prev: BuiltEntry | undefined,
  sheet: SheetIndex,
  edit: BuiltEdit,
  today: string,
): BuiltEntry {
  const index = new Map((sheet.lines ?? []).map((l) => [l.id, l]));
  const old = prev?.lines ?? {};
  const confirm = new Set(edit.confirm);
  const lines: Record<string, Mark> = {};
  if (!edit.reference) {
    for (const id of edit.built) {
      const l = index.get(id);
      if (old[id] && !(l && confirm.has(id))) lines[id] = old[id];
      else if (l) lines[id] = { label: l.label, at: today, hash: l.hash };
    }
  }
  const next: BuiltEntry = { checked: today, lines };
  if (edit.reference) {
    next.reference = true;
    if (prev?.note) next.note = prev.note;
  } else if (!index.size && edit.whole) {
    next.whole = prev?.whole && !confirm.has(CONFIRM_WHOLE) ? prev.whole : { at: today, hash: sheet.textHash ?? '' };
  }
  if (Object.keys(lines).length && sheet.outsideHash) {
    next.outside = prev?.outside && !confirm.has(CONFIRM_OUTSIDE) ? prev.outside : { at: today, hash: sheet.outsideHash };
  }
  if (!edit.reference && prev?.note && !prev.reference) next.note = prev.note;
  return next;
}

export const todayIso = () => new Date().toISOString().slice(0, 10);
