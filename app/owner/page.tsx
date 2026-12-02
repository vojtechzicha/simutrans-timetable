import type { Metadata } from 'next';
import { Suspense } from 'react';
import OwnerForm from './owner-form';
import styles from './owner.module.css';

export const metadata: Metadata = { title: 'Owner sign-in', robots: { index: false } };

export default function OwnerPage() {
  return (
    <main className={`wrap ${styles.page}`}>
      <h1 className="display">Owner sign-in</h1>
      <p className={styles.lede}>
        Signed in, each sheet page lets you tick the lines you have built in your save. Everyone else sees the same marks,
        read-only. One password, kept on the server; this browser stays signed in for a year.
      </p>
      <Suspense>
        <OwnerForm />
      </Suspense>
    </main>
  );
}
