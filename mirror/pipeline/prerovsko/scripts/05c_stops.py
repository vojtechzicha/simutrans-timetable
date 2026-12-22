"""Stops with a real bus between 12:00 and 20:00, held against the typed lines. The shared 05_schedule counts 13:00-19:00 only; this rewrites its _coverage in schedule.json with the window of the page."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'odis-regional-hko', 'scripts'))
import lib
S = lib.load('schedule.json'); T = lib.load('trips.json'); C = S['_coverage']; here = {}; served = {}
for L, x in S.items():
    if L[0] == '_': continue
    for s in x['sim']:
        for g in s['legs']:
            for z in g['stops']: here.setdefault(z, set()).add(s['name'])
for L, tr in T.items():
    for t in tr:
        for z, m in zip(t['stops'], t['times']):
            if 720 <= m < 1200: served.setdefault(lib.AL(lib.nm(z)), set()).add(L)
els = C['elsewhere']; new = sorted(z for z in served if z not in here and z not in els and z not in C['uncovered'])
C.update(served=len(served), here=sum(z in here for z in served), served_by={z: sorted(v) for z, v in served.items()}, by={z: sorted(here.get(z, set())) + els.get(z, []) for z in served},
         uncovered={z: dict(lines=sorted(v), why=lib.CONFIG.get('coverage_exceptions', {}).get(z, '')) for z, v in served.items() if z not in here and z not in els})
lib.save('schedule.json', S)
print(f"stops 12:00-20:00: {C['served']}, {C['here']} typed, {len(C['uncovered'])} not; beyond the shared count: {', '.join(new) or '-'}")
