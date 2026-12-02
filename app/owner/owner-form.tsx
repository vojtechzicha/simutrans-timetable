'use client';

import Link from 'next/link';
import { useRouter, useSearchParams } from 'next/navigation';
import { useEffect, useState } from 'react';
import styles from './owner.module.css';

export default function OwnerForm() {
  const router = useRouter();
  const next = useSearchParams().get('next');
  const back = next && next.startsWith('/') && !next.startsWith('//') ? next : '/';
  const [state, setState] = useState<{ owner: boolean; configured: boolean } | null>(null);
  const [password, setPassword] = useState('');
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  useEffect(() => {
    fetch('/api/owner', { cache: 'no-store' }).then((r) => r.json()).then(setState).catch(() => setState({ owner: false, configured: false }));
  }, []);

  async function signIn(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    setErr(null);
    const r = await fetch('/api/owner', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ password }) });
    const j = await r.json().catch(() => ({}));
    setBusy(false);
    if (!r.ok) return setErr(j.error ?? `HTTP ${r.status}`);
    router.push(back);
  }

  async function signOut() {
    await fetch('/api/owner', { method: 'DELETE' });
    setState((s) => (s ? { ...s, owner: false } : s));
  }

  if (!state) return <p className={styles.muted}>Checking…</p>;
  if (state.owner)
    return (
      <div className={styles.card}>
        <p>You are signed in on this browser.</p>
        <div className={styles.row}>
          <Link href={back} className={styles.primary}>Back</Link>
          <button className={styles.button} onClick={signOut}>Sign out</button>
        </div>
      </div>
    );
  if (!state.configured)
    return <p className={styles.err}>Sign-in is not set up on this server: OWNER_PASSWORD is missing.</p>;
  return (
    <form className={styles.card} onSubmit={signIn}>
      <label htmlFor="pw">Password</label>
      <input id="pw" type="password" autoComplete="current-password" value={password} onChange={(e) => setPassword(e.target.value)} autoFocus />
      <div className={styles.row}>
        <button className={styles.primary} disabled={busy || !password}>{busy ? 'Signing in…' : 'Sign in'}</button>
      </div>
      {err && <p className={styles.err}>{err}</p>}
    </form>
  );
}
