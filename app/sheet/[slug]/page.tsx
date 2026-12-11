import type { Metadata } from 'next';
import Link from 'next/link';
import { notFound } from 'next/navigation';
import {
  fmtDate, getSheet, MODE_LABEL, sheetName, sheets, STATUS_LABEL, updatedAt, type Mode, type Status,
} from '@/lib/data';
import { bundledRegister } from '@/lib/built-data';
import Frame from './frame';
import InGame from './in-game';
import styles from './sheet.module.css';

export function generateStaticParams() {
  return sheets.map((s) => ({ slug: s.slug }));
}

export async function generateMetadata({ params }: PageProps<'/sheet/[slug]'>): Promise<Metadata> {
  const s = getSheet((await params).slug);
  return s ? { title: sheetName(s), description: s.summary ?? undefined } : {};
}

export default async function SheetPage({ params }: PageProps<'/sheet/[slug]'>) {
  const s = getSheet((await params).slug);
  if (!s) notFound();
  const superseded = s.supersededBy ? sheets.find((x) => x.slug === s.supersededBy) : null;
  const h = s.history;
  // Only the outside data sources: session hand-offs, save exports, pak builds and older sheets are for the pipelines.
  const sources = [...new Map((s.sources ?? [])
    .map((x) => ({
      name: x.name.replace(/\s*\([^)]*\b(?:session|poll(?:ed)?)\b[^)]*\)/gi, '').replace(/\s+(?:poll|via .*)$/i, '').trim(),
      url: x.url && !/[<>]|YYYY|…/.test(x.url) ? (x.url.startsWith('http') ? x.url : `https://${x.url}`) : null,
    }))
    .filter((x) => !/session|save-game|pak128|\bpak\b|\.html|sheet|legacy|\.json\b/i.test(x.name))
    .map((x) => [x.name.toLowerCase(), x] as const)).values()];

  return (
    <main className={styles.layout}>
      <aside className={styles.panel}>
        <Link href="/" className={styles.back}>← All sheets</Link>
        <div className={styles.badges}>
          {(s.modes ?? []).map((m) => <span key={m} className={`badge ${m}`}>{MODE_LABEL[m as Mode] ?? m}</span>)}
          <span className={`status ${s.status ?? 'active'}`}>{STATUS_LABEL[(s.status ?? 'active') as Status]}</span>
        </div>
        <h1 className="display">{sheetName(s)}</h1>
        {s.summary && <p className={styles.summary}>{s.summary}</p>}
        {superseded && (
          <p className={styles.callout}>Superseded by <Link href={`/sheet/${superseded.slug}`}>{sheetName(superseded)}</Link>.</p>
        )}

        {s.status === 'pilot' && (
          <p className={styles.callout}>A pilot to approve. Its built marks come from the sheets in use now, so tick lines there.</p>
        )}
        {s.status !== 'pilot' && <InGame slug={s.slug} lines={s.lines ?? []} textHash={s.textHash ?? ''} outsideHash={s.outsideHash ?? ''} initial={bundledRegister.sheets[s.slug]} frame="sheet" />}

        <h2>Data as of</h2>
        <dl className={styles.facts}>
          {s.vehicleDay && (<><dt>Vehicles</dt><dd>{s.vehicleDay}</dd></>)}
          {s.networkDate && (<><dt>Timetable</dt><dd>{s.networkDate}</dd></>)}
          <dt>Updated</dt>
          <dd className="mono">{fmtDate(updatedAt(s))}{h?.latestVersion ? <small>version {h.latestVersion}</small> : null}</dd>
        </dl>

        {!!s.refreshTriggers?.length && (
          <>
            <h2>Due for an update</h2>
            <ul className={styles.list}>{s.refreshTriggers.map((t) => <li key={t}>{t}</li>)}</ul>
          </>
        )}

        {!!sources.length && (
          <>
            <h2>Sources</h2>
            <ul className={styles.sources}>
              {sources.map((src) => (
                <li key={src.name}>
                  {src.url ? <a href={src.url} target="_blank" rel="noreferrer">{src.name}</a> : <span>{src.name}</span>}
                </li>
              ))}
            </ul>
          </>
        )}
      </aside>
      <Frame src={`/sheets/${s.slug}.html`} title={sheetName(s)} name="sheet" />
    </main>
  );
}
