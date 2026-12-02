"""List JR2027 workday trains (all of Mon–Fri 11–15 Jan 2027) by CIS line number or station (2 Dec 2026).

python pipeline/local-rail/jr27_list.py --svc 1075 [--svc ...] [--at Beroun --at Zbečno ...] [--from 12:00] [--to 20:00] [--any]
--at: show the arrival–departure at these stations (default: first and last stop). --any: trains on any day (marks days).
--station X: every train that stops at X (any line number).
"""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402


def args(k):
    return [sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == k]


def tmin(s):
    h, m = s.split(':')
    return int(h) * 60 + int(m)


svcs, ats, sts = set(args('--svc')), args('--at'), args('--station')
lo = tmin(args('--from')[0]) if args('--from') else 0
hi = tmin(args('--to')[0]) if args('--to') else 1440 * 2
by_num, wd = base.load()
pool = list(by_num.values()) if '--any' in sys.argv else wd
rows = []
for r in pool:
    nm = [s['name'] for s in r['stops']]
    if svcs and r['svc'] not in svcs:
        continue
    if sts and not all(s in nm for s in sts):
        continue
    t0 = r['stops'][0]['dep']
    key = next((s for s in r['stops'] if s['name'] in (ats or sts)), r['stops'][0])
    kt = key['dep'] if key['dep'] is not None else key['arr']
    if not (lo <= kt % 1440 <= hi):
        continue
    cells = []
    for a in (ats or []):
        s = next((s for s in r['stops'] if s['name'] == a), None)
        if s is None:
            cells.append(f'{a[:14]:>14} —        ')
        else:
            ar = base.hm(s['arr']) if s['arr'] is not None else ''
            dp = base.hm(s['dep']) if s['dep'] is not None else ''
            cells.append(f'{a[:14]:>14} {ar:>5}-{dp:<5}')
    days = '' if r['all5'] else ' (not every workday)'
    rows.append((kt, f"{r['num']:>6} {str(r['svc']):>5} {nm[0][:22]:>22} {base.hm(t0):>5} → {nm[-1][:22]:<22} {base.hm(r['stops'][-1]['arr']):>5} | " + ' '.join(cells) + days))
for _, s in sorted(rows):
    print(s)
