import Link from 'next/link';
import { kraje } from '@/lib/kraje';
import { getSheet, sheetName } from '@/lib/data';
import styles from './kraje.module.css';

const STATE = { page: 'new page', designed: 'old sheets', partly: 'partly', new: 'to design' } as const;

/** The republic per kraj: each kraj's sheets, the new page where there is one, else the old sheets its cards come from. */
export default function Kraje() {
  const pages = kraje.flatMap((k) => k.sheets).filter((s) => s.page).length;
  const total = kraje.reduce((n, k) => n + k.sheets.length, 0);
  return (
    <section className={styles.wrap} aria-labelledby="kraje-h">
      <header className={styles.head}>
        <h2 id="kraje-h" className="display">Per kraj</h2>
        <p>{total} sheets planned, {pages} on the new page. Numbers: cards built / cards, or lines and trains still to design. A sheet without its new page links the old sheets its lines are on now.</p>
      </header>
      <div className={styles.grid}>
        {kraje.map((k) => (
          <article key={k.id} className={styles.kraj}>
            <h3>{k.name}<small className="mono">{k.built}/{k.cards} built</small></h3>
            <ul>
              {k.sheets.map((s) => (
                <li key={s.id} className={styles[s.state]}>
                  {s.page ? <Link href={`/sheet/${s.page.slug}`}>{s.name}</Link> : <span>{s.name}</span>}
                  <span className={styles.st}>{s.page?.status === 'pilot' ? 'pilot' : STATE[s.state]}</span>
                  <span className={`mono ${styles.n}`} title={s.state === 'page' || s.state === 'designed' ? 'cards built / cards' : 'lines and trains to design'}>{s.state === 'page' || s.state === 'designed' ? `${s.built}/${s.cards}` : `${s.lines + s.trains}`}</span>
                  {!s.page && s.from.length > 0 && (
                    <span className={styles.from}>
                      {s.state === 'partly' && <>{s.cards} card{s.cards === 1 ? '' : 's'} ({s.built} built) on </>}
                      {s.from.map((slug, i) => {
                        const o = getSheet(slug);
                        return o ? <span key={slug}>{i ? ' · ' : ''}<Link href={`/sheet/${slug}`}>{sheetName(o)}</Link></span> : null;
                      })}
                    </span>
                  )}
                </li>
              ))}
            </ul>
          </article>
        ))}
      </div>
    </section>
  );
}
