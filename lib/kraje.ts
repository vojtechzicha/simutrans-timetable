// The per-kraj plan (data/kraje.json, from pipeline/cr-plan/scripts/10_site.py) with what the site knows now: the
// published per-kraj page of a sheet (catalog "planId") and the built marks of the cards that move to it.
import krajeJson from '@/data/kraje.json';
import { sheets, type Sheet } from './data';
import { bundledRegister } from './built-data';
import { sheetGame } from './built';

interface PlanSheet { id: string; name: string; lines: number; trains: number; cards: [string, string][] }
interface PlanKraj { id: string; name: string; sheets: PlanSheet[] }

export interface KrajSheet {
  id: string;
  name: string;
  lines: number;
  trains: number;
  page: Pick<Sheet, 'slug' | 'status'> | null;
  /** cards: on the page when there is one, else the existing cards that move here */
  cards: number;
  built: number;
  state: 'page' | 'designed' | 'partly' | 'new';
  from: string[];
}
export interface Kraj { id: string; name: string; sheets: KrajSheet[]; built: number; cards: number }

const plan = (krajeJson as unknown as { kraje: PlanKraj[] }).kraje;
const byPlan = new Map(sheets.filter((s) => s.planId && s.status !== 'archived' && s.status !== 'superseded').map((s) => [s.planId!, s]));
const bySlug = new Map(sheets.map((s) => [s.slug, s]));

function builtOf(slug: string, id: string) {
  const s = bySlug.get(slug);
  if (!s) return false;
  const g = sheetGame(s, bundledRegister.sheets[slug]);
  return g.kind === 'lines' ? g.lines.some((l) => l.id === id && l.state !== 'not-built') : g.kind === 'whole' && g.state !== 'not-built';
}

export const kraje: Kraj[] = plan.map((k) => {
  const ss: KrajSheet[] = k.sheets.map((p) => {
    const page = byPlan.get(p.id) ?? null;
    let cards: number, built: number;
    const fromCards = p.cards.filter(([slug, id]) => builtOf(slug, id)).length;
    if (page) {
      // A page's own marks, plus the marks its cards still read from the sheets they came from (train cards keep their marks on
      // Trains: PID; pages that have not taken over their marks yet read every moved card there). A card marked in both counts once.
      const g = sheetGame(page, bundledRegister.sheets[page.slug]);
      const own = new Set(g.kind === 'lines' ? g.lines.filter((l) => l.state !== 'not-built').map((l) => l.id) : []);
      const elsewhere = p.cards.filter(([slug, id]) => builtOf(slug, id) && !own.has(id) && !own.has(`t-${id}`)).length;
      cards = page.lines?.length ?? 0;
      built = own.size + elsewhere;
    } else {
      cards = p.cards.length;
      built = fromCards;
    }
    const covered = p.cards.length / Math.max(1, p.lines + p.trains);
    const state = page ? 'page' : covered >= 0.8 ? 'designed' : p.cards.length ? 'partly' : 'new';
    const from = [...new Set(p.cards.map(([slug]) => slug))].filter((s) => bySlug.has(s));
    return { id: p.id, name: p.name, lines: p.lines, trains: p.trains, page: page && { slug: page.slug, status: page.status }, cards, built, state, from };
  });
  return { id: k.id, name: k.name, sheets: ss, built: ss.reduce((n, s) => n + s.built, 0), cards: ss.reduce((n, s) => n + s.cards, 0) };
});
