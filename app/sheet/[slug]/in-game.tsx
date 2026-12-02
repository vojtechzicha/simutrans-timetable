'use client';

import Link from 'next/link';
import { useEffect, useMemo, useState } from 'react';
import { fmtDate } from '@/lib/format';
import { CONFIRM_OUTSIDE, CONFIRM_WHOLE, sheetGame, type BuiltEntry, type LineInfo, type Register } from '@/lib/built';
import styles from './in-game.module.css';

interface Props {
  slug: string;
  lines: LineInfo[];
  textHash: string;
  outsideHash: string;
  initial: BuiltEntry | undefined;
  /** name of the iframe the sheet is shown in, so a line opens at its card */
  frame: string;
}

interface Live {
  owner: boolean;
  writable: boolean;
}

/** "In the game": which lines of this sheet the owner has built in the save, and ticking them. */
export default function InGame({ slug, lines, textHash, outsideHash, initial, frame }: Props) {
  const [entry, setEntry] = useState<BuiltEntry | undefined>(initial);
  const [live, setLive] = useState<Live>({ owner: false, writable: false });
  const [editing, setEditing] = useState(false);
  const [draft, setDraft] = useState<Set<string>>(new Set());
  const [whole, setWhole] = useState(false);
  const [reference, setReference] = useState(false);
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<{ ok: boolean; text: string } | null>(null);

  useEffect(() => {
    let gone = false;
    fetch('/api/built', { cache: 'no-store' })
      .then((r) => r.json())
      .then((j: Live & { register?: Register; live?: boolean }) => {
        if (gone) return;
        setLive({ owner: !!j.owner, writable: !!j.writable });
        if (j.live && j.register) setEntry(j.register.sheets[slug]);
      })
      .catch(() => {});
    return () => { gone = true; };
  }, [slug]);

  const game = useMemo(() => sheetGame({ lines, textHash, outsideHash }, entry), [lines, textHash, outsideHash, entry]);
  const href = (id: string) => `/sheets/${slug}.html#${id}`;

  function startEdit() {
    setDraft(new Set(Object.keys(entry?.lines ?? {})));
    setWhole(!!entry?.whole);
    setReference(!!entry?.reference);
    setMsg(null);
    setEditing(true);
  }

  async function save(built: string[], confirm: string[], opts: { whole: boolean; reference: boolean }) {
    setBusy(true);
    setMsg(null);
    try {
      const r = await fetch('/api/built', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ slug, built, confirm, ...opts }),
      });
      const j = await r.json();
      if (!r.ok) throw new Error(j.error ?? `HTTP ${r.status}`);
      setEntry((j.register as Register).sheets[slug]);
      setEditing(false);
      setMsg({ ok: true, text: 'Saved to the register. The list of all sheets catches up after the redeploy (a minute or two).' });
    } catch (e) {
      setMsg({ ok: false, text: `Not saved: ${e instanceof Error ? e.message : String(e)}` });
    } finally {
      setBusy(false);
    }
  }

  /** "I've entered this change in the game": keep the marks, take the card's current text for these lines. */
  const confirm = (ids: string[]) =>
    save(Object.keys(entry?.lines ?? {}), ids, { whole: !!entry?.whole, reference: false });

  const toggle = (id: string) =>
    setDraft((d) => {
      const n = new Set(d);
      if (n.has(id)) n.delete(id);
      else n.add(id);
      return n;
    });

  const owner = live.owner;
  const canEdit = owner && live.writable;

  return (
    <section className={styles.game} aria-labelledby="in-game">
      <h2 id="in-game">In the game</h2>

      {/* ——— summary ——— */}
      {game.kind === 'unrecorded' && (
        <p className={styles.unrecorded}>
          <b>Not recorded yet.</b> Until you go through this sheet, every line on it counts as built: any change comes with the
          in-game change list.
        </p>
      )}
      {game.kind === 'reference' && <p className={styles.lede}><b>Not used in the game.</b> {game.note}</p>}
      {game.kind === 'whole' && (
        <p className={styles.lede}>
          {game.state === 'not-built' ? <b>Not built in the game.</b> : <><b>Built in the game</b> as one unit (the sheet has no line cards){game.at && <>, {fmtDate(game.at)}</>}.</>}
        </p>
      )}
      {game.kind === 'lines' && !editing && (
        <>
          <p className={styles.lede}>
            <b className="mono">{game.built}</b> of <span className="mono">{game.total}</span> lines built
            {game.changed > 0 && <>, <b className={styles.warnText}>{game.changed} changed since</b></>}
          </p>
          <div className={styles.bar} role="img" aria-label={`${game.built} of ${game.total} built, ${game.changed} changed since`}>
            <span className={styles.barBuilt} style={{ flexGrow: game.built - game.changed }} />
            <span className={styles.barChanged} style={{ flexGrow: game.changed }} />
            <span className={styles.barNot} style={{ flexGrow: game.total - game.built }} />
          </div>
        </>
      )}
      {'checked' in game && game.checked && <p className={styles.small}>Checked by you on {fmtDate(game.checked)}.</p>}

      {/* ——— changed since built ——— */}
      {!editing && game.kind === 'lines' && game.changed > 0 && (
        <div className={styles.alert}>
          <p>
            These cards changed after you built them. The game still has the old values: enter the change, then mark it
            entered.
          </p>
          <ul>
            {game.lines.filter((l) => l.state === 'changed').map((l) => (
              <li key={l.id}>
                <a href={href(l.id)} target={frame} className={styles.lineLink}>{l.label}</a>
                <span className={styles.small}>built {fmtDate(l.at)}</span>
                {canEdit && <button className={styles.mini} disabled={busy} onClick={() => confirm([l.id])}>Entered</button>}
              </li>
            ))}
          </ul>
          {canEdit && game.changed > 1 && (
            <button className={styles.mini} disabled={busy} onClick={() => confirm(game.lines.filter((l) => l.state === 'changed').map((l) => l.id))}>
              All entered
            </button>
          )}
        </div>
      )}
      {!editing && game.kind === 'whole' && game.state === 'changed' && (
        <div className={styles.alert}>
          <p>The sheet changed after you built it ({fmtDate(game.at)}). Enter the change in the game, then mark it entered.</p>
          {canEdit && <button className={styles.mini} disabled={busy} onClick={() => save([], [CONFIRM_WHOLE], { whole: true, reference: false })}>Entered</button>}
        </div>
      )}
      {!editing && game.kind === 'lines' && game.outsideChanged && (
        <div className={styles.alert}>
          <p>
            The sheet outside the line cards changed since you checked it on {fmtDate(game.outsideAt)}: station stands, plans or
            vehicle sections, or often just the counts. Check whether anything there is in the game.
          </p>
          {canEdit && <button className={styles.mini} disabled={busy} onClick={() => confirm([CONFIRM_OUTSIDE])}>Checked</button>}
        </div>
      )}
      {game.kind === 'lines' && game.orphans.length > 0 && (
        <div className={styles.alert}>
          <p>
            Marked built, but the sheet no longer has these cards (merged, split or renamed). Check them in the game and mark
            the card that replaced them.
          </p>
          <ul>{game.orphans.map((o) => <li key={o.id}><b>{o.label}</b> <span className={styles.small}>built {fmtDate(o.at)}</span></li>)}</ul>
        </div>
      )}

      {/* ——— the lines ——— */}
      {game.kind === 'lines' && !editing && (
        <ul className={styles.lines} aria-label="Lines">
          {game.lines.map((l) => (
            <li key={l.id}>
              <a
                href={href(l.id)}
                target={frame}
                className={`${styles.line} ${styles[l.state]}`}
                title={[l.title, l.aliases.length ? `with ${l.aliases.join(', ')}` : null, l.state === 'not-built' ? 'not built' : `built ${fmtDate(l.at)}${l.state === 'changed' ? ', changed since' : ''}`].filter(Boolean).join(' · ')}
              >
                {l.label}
              </a>
            </li>
          ))}
        </ul>
      )}
      {game.kind === 'lines' && !editing && (
        <p className={styles.legend}>
          <span className={`${styles.key} ${styles.built}`} /> built <span className={`${styles.key} ${styles.changed}`} /> changed since{' '}
          <span className={`${styles.key} ${styles['not-built']}`} /> not built · click a line to open its card
        </p>
      )}

      {/* ——— editing ——— */}
      {editing && (
        <div className={styles.edit}>
          {!reference && lines.length > 0 && (
            <>
              <p className={styles.small}>
                Tick every line you have built in the save. <b className="mono">{lines.filter((l) => draft.has(l.id)).length}</b> of {lines.length} ticked.
              </p>
              <div className={styles.row}>
                <button className={styles.mini} onClick={() => setDraft(new Set([...draft, ...lines.map((l) => l.id)]))}>All</button>
                <button className={styles.mini} onClick={() => setDraft(new Set([...draft].filter((id) => !lines.some((l) => l.id === id))))}>None</button>
              </div>
              <ul className={styles.lines} aria-label="Tick built lines">
                {lines.map((l) => (
                  <li key={l.id}>
                    <button
                      className={`${styles.line} ${draft.has(l.id) ? styles.built : styles['not-built']}`}
                      aria-pressed={draft.has(l.id)}
                      title={l.title ?? undefined}
                      onClick={() => toggle(l.id)}
                    >
                      {l.label}
                    </button>
                  </li>
                ))}
              </ul>
              {game.kind === 'lines' && game.orphans.length > 0 && (
                <>
                  <p className={styles.small}>Marks on cards that are gone (untick to drop):</p>
                  <ul className={styles.lines}>
                    {game.orphans.map((o) => (
                      <li key={o.id}>
                        <button className={`${styles.line} ${draft.has(o.id) ? styles.changed : styles['not-built']}`} aria-pressed={draft.has(o.id)} onClick={() => toggle(o.id)}>
                          {o.label}
                        </button>
                      </li>
                    ))}
                  </ul>
                </>
              )}
            </>
          )}
          {!reference && !lines.length && (
            <label className={styles.check}>
              <input type="checkbox" checked={whole} onChange={(e) => setWhole(e.target.checked)} /> Built in the game (whole sheet)
            </label>
          )}
          <label className={styles.check}>
            <input type="checkbox" checked={reference} onChange={(e) => setReference(e.target.checked)} /> Not used in the game (a reference sheet)
          </label>
          <div className={styles.row}>
            <button className={styles.primary} disabled={busy} onClick={() => save([...draft], [], { whole, reference })}>
              {busy ? 'Saving…' : 'Save'}
            </button>
            <button className={styles.mini} disabled={busy} onClick={() => setEditing(false)}>Cancel</button>
          </div>
        </div>
      )}

      {/* ——— owner controls ——— */}
      {!editing && canEdit && (
        <div className={styles.row}>
          <button className={styles.primary} onClick={startEdit}>
            {game.kind === 'unrecorded' ? 'Go through this sheet' : 'Mark built lines'}
          </button>
        </div>
      )}
      {owner && !live.writable && <p className={styles.small}>Saving is not set up on this server (GITHUB_TOKEN).</p>}
      {!owner && (
        <p className={styles.small}>
          <Link href={`/owner?next=/sheet/${slug}`}>Sign in</Link> to mark lines.
        </p>
      )}
      {msg && <p className={msg.ok ? styles.ok : styles.err} role="status">{msg.text}</p>}
    </section>
  );
}
