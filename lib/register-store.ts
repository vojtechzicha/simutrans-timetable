// Read and write data/built.json where it lives: the GitHub repo (production) or this checkout (local dev). Server only.
//
// Production commits through the GitHub contents API with GITHUB_TOKEN (a fine-grained token for this repo with
// Contents: read and write). Each save is one commit on main, so the register keeps its history in git, sessions read it
// after `git pull`, and Vercel redeploys the board with the new counts.
import fs from 'node:fs/promises';
import path from 'node:path';
import type { Register } from './built';
import { bundledRegister } from './built-data';

const REPO = process.env.GITHUB_REPO ?? 'vojtechzicha/simutrans-timetable';
const BRANCH = process.env.GITHUB_BRANCH ?? 'main';
const FILE = 'data/built.json';
const API = `https://api.github.com/repos/${REPO}/contents/${FILE}`;
const LOCAL = path.join(process.cwd(), FILE);

const token = () => process.env.GITHUB_TOKEN ?? '';
const localDev = () => !token() && process.env.NODE_ENV === 'development';

/** Whether saving works here: a GitHub token in production, the local file in `next dev`. */
export const storeWritable = () => !!token() || localDev();

const headers = () => ({
  Authorization: `Bearer ${token()}`,
  Accept: 'application/vnd.github+json',
  'X-GitHub-Api-Version': '2022-11-28',
  'User-Agent': 'simutrans-timetable-site',
});

export interface Stored {
  register: Register;
  sha: string | null;
  live: boolean;
}

export async function readRegister(): Promise<Stored> {
  if (localDev()) return { register: JSON.parse(await fs.readFile(LOCAL, 'utf8')), sha: null, live: true };
  if (!token()) return { register: bundledRegister, sha: null, live: false };
  const res = await fetch(`${API}?ref=${BRANCH}`, { headers: headers(), cache: 'no-store' });
  if (!res.ok) throw new Error(`GitHub read ${res.status}`);
  const j = (await res.json()) as { content: string; sha: string };
  return { register: JSON.parse(Buffer.from(j.content, 'base64').toString('utf8')), sha: j.sha, live: true };
}

export class Conflict extends Error {}

export async function writeRegister(register: Register, sha: string | null, message: string) {
  const text = JSON.stringify(register, null, 1) + '\n';
  if (localDev()) {
    await fs.writeFile(LOCAL, text);
    return;
  }
  const res = await fetch(API, {
    method: 'PUT',
    headers: { ...headers(), 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, content: Buffer.from(text).toString('base64'), sha, branch: BRANCH }),
    cache: 'no-store',
  });
  if (res.status === 409 || res.status === 422) throw new Conflict(`GitHub write ${res.status}`);
  if (!res.ok) throw new Error(`GitHub write ${res.status}: ${(await res.text()).slice(0, 200)}`);
}
