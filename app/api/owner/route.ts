// Owner sign-in (POST with the password) and sign-out (DELETE). Sets an HttpOnly, SameSite=Strict cookie for a year.
import type { NextRequest } from 'next/server';
import { NextResponse } from 'next/server';
import { isOwner, OWNER_COOKIE, ownerConfigured, ownerToken, passwordMatches, sameOrigin } from '@/lib/owner';

export async function GET(request: NextRequest) {
  return Response.json({ owner: isOwner(request.cookies.get(OWNER_COOKIE)?.value), configured: ownerConfigured() }, { headers: { 'Cache-Control': 'no-store' } });
}

export async function POST(request: NextRequest) {
  if (!sameOrigin(request)) return Response.json({ error: 'Cross-site request refused.' }, { status: 403 });
  if (!ownerConfigured()) return Response.json({ error: 'Sign-in is not set up: OWNER_PASSWORD is missing on the server.' }, { status: 503 });
  let given = '';
  try {
    given = String((await request.json())?.password ?? '');
  } catch {}
  if (!passwordMatches(given)) {
    await new Promise((r) => setTimeout(r, 800));
    return Response.json({ error: 'Wrong password.' }, { status: 401 });
  }
  const res = NextResponse.json({ owner: true });
  res.cookies.set(OWNER_COOKIE, ownerToken(), {
    httpOnly: true, sameSite: 'strict', secure: process.env.NODE_ENV === 'production', path: '/', maxAge: 60 * 60 * 24 * 365,
  });
  return res;
}

export async function DELETE(request: NextRequest) {
  if (!sameOrigin(request)) return Response.json({ error: 'Cross-site request refused.' }, { status: 403 });
  const res = NextResponse.json({ owner: false });
  res.cookies.delete(OWNER_COOKIE);
  return res;
}
