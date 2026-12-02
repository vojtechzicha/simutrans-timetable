// The register as of this build (server side; the sheet page and board read it, the API falls back to it).
import builtJson from '@/data/built.json';
import type { Register } from './built';

export const bundledRegister = builtJson as unknown as Register;
