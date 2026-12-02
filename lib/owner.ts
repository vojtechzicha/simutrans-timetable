// The owner's sign-in for ticking built lines on the site. Server only.
//
// OWNER_PASSWORD (Vercel env) is the only secret: the cookie holds an HMAC of a fixed string keyed with it, so changing
// the password signs every browser out. No user accounts; the site stays public and read-only for everyone else.
import { createHmac, timingSafeEqual } from 'node:crypto';

export const OWNER_COOKIE = 'st_owner';

const password = () => process.env.OWNER_PASSWORD ?? '';

export const ownerConfigured = () => password().length >= 8;

export function ownerToken() {
  return createHmac('sha256', password()).update('simutrans-timetable/owner/v1').digest('hex');
}

const same = (a: string, b: string) => {
  const x = Buffer.from(a);
  const y = Buffer.from(b);
  return x.length === y.length && timingSafeEqual(x, y);
};

export const passwordMatches = (given: string) => ownerConfigured() && same(given, password());

export function isOwner(cookieValue: string | undefined) {
  return ownerConfigured() && !!cookieValue && same(cookieValue, ownerToken());
}

/** State-changing requests must come from this site's own pages (the cookie is SameSite=Strict too). */
export function sameOrigin(request: Request) {
  const origin = request.headers.get('origin');
  if (!origin) return false;
  try {
    return new URL(origin).host === new URL(request.url).host;
  } catch {
    return false;
  }
}
