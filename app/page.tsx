import { createdAt, fmtDate, REGION_ORDER, sheetName, sheets, shortDay, updatedAt } from '@/lib/data';
import { gameChanged, gameSummary, sheetGame } from '@/lib/built';
import { bundledRegister } from '@/lib/built-data';
import SheetBoard, { type BoardRow } from './sheet-board';
import Kraje from './kraje';
import styles from './page.module.css';

export default function Home() {
  const rows: BoardRow[] = sheets.map((s) => {
    const g = sheetGame(s, bundledRegister.sheets[s.slug]);
    return {
    slug: s.slug,
    name: sheetName(s),
    file: s.file,
    summary: s.summary ?? null,
    region: s.region ?? 'Other',
    modes: s.modes ?? [],
    status: s.status ?? 'active',
    dataDay: [shortDay(s.vehicleDay) && `vehicles ${shortDay(s.vehicleDay)}`, shortDay(s.networkDate) && `network ${shortDay(s.networkDate)}`]
      .filter(Boolean).join(' · ') || null,
    created: createdAt(s),
    createdLabel: fmtDate(createdAt(s)),
    updated: updatedAt(s),
    updatedLabel: fmtDate(updatedAt(s)),
    publishCount: s.history?.latestVersion ?? 0,
    pipeline: s.pipeline ?? null,
    sourceCount: s.sources?.length ?? 0,
    game: gameSummary(g),
    gameBuilt: g.kind === 'lines' ? g.built : null,
    gameTotal: g.kind === 'lines' ? g.total : null,
    gameChanged: gameChanged(g),
  };
  });
  const regions = [...REGION_ORDER, ...new Set(rows.map((r) => r.region).filter((r) => !REGION_ORDER.includes(r)))];
  const count = (st: string) => rows.filter((r) => r.status === st).length;
  const inGame = rows.reduce((n, r) => n + (r.gameBuilt ?? 0), 0);

  return (
    <main className="wrap">
      <section className={`${styles.hero} rise`}>
        <div>
          <p className={styles.kicker}>Jízdní řády pro Simutrans</p>
          <h1 className="display">
            Every timetable sheet,<br />with where it came from.
          </h1>
          <p className={styles.lede}>
            Real Czech timetables and vehicle allocations, turned into the values typed into the Simutrans fork — one sheet per city,
            mode or rail corridor, with its dates and what is already built in the game.
          </p>
        </div>
        <dl className={styles.stats}>
          <div><dt>Sheets</dt><dd className="mono">{rows.length}</dd></div>
          <div><dt>Active</dt><dd className="mono">{count('active')}</dd></div>
          <div><dt>Archived</dt><dd className="mono">{count('archived') + count('superseded')}</dd></div>
          <div><dt>Lines in game</dt><dd className="mono">{inGame}</dd></div>
        </dl>
      </section>
      <Kraje />
      <SheetBoard rows={rows} regions={regions} />
    </main>
  );
}
