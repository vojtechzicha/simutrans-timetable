"""The card texts against the numbers:  python3 -X utf8 scripts/text_check.py   (part of scripts/run.py; stops the run on a fault)
1. the bus count in each `why` = the need of 05_schedule;
2. "Every N" in each `why` = the interval; every clock time and :MM in it that the row texts give is a slot of that line or named as a real minute;
3. every stop of a line under Left out is on a typed line; every coverage exception is still uncovered, and every uncovered stop has a reason;
4. the entries of a Simutrans line stay under 256; every slot is a whole minute, at most 8 a row, inside its interval, which divides 1440 and is at most 480."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = lib.load('schedule.json'); C = lib.CONFIG; T = lib.load('trips.json'); bad = []; note = []; most = 0; typed = set()
for L, x in S.items():
    if L[0] == '_': continue
    for s in x['sim']:
        n = s['need']; w = s['why']; P = s['every']; nm = f"{L} {s['name']}"; typed |= {z for g in s['legs'] for z in g['stops']}
        m = re.match(r'Every (\d+), (\d+) (?:bus|coach)', w.replace(' with three departures at each end', ''))
        if not m or int(m[1]) != P or int(m[2]) != n: bad.append(f'{nm}: the text says {w[:40]!r}')
        if 1440 % P or P > 480: bad.append(f'{nm}: every {P}')
        e = sum(len(g['stops']) - 1 for g in s['legs']); most = max(most, e)
        if e >= 256: bad.append(f'{nm}: {e} entries')
        if P == 480 and len(s['legs']) > 4: bad.append(f'{nm}: {len(s["legs"])} rows')
        if len({len(g['set']) for g in s['legs'] if not g['untimed']}) > 1: bad.append(f'{nm}: the rows have a different number of departures')
        slots = {(r + P * k) % 1440 for g in s['legs'] if not g['untimed'] for r in g['real'] for k in range(1440 // P)}
        pas = {(r + P * k + round(o)) % 1440 for g in s['legs'] if not g['untimed'] for r in g['real'] for k in range(1440 // P) for o in range(g['rt'] + 1)}
        for h, mi in re.findall(r'(?<![\d:])(\d{1,2}):(\d\d)', w):
            v = int(h) * 60 + int(mi)
            if v not in slots and not re.search(r'(real|leave|round at|really)[^.;]*' + h + ':' + mi, w): bad.append(f'{nm}: {h}:{mi} in the text is no slot')
        rts = {g['rt'] for g in s['legs']}
        for n_ in re.findall(r'(\d+) minutes', w):
            if int(n_) not in rts: note.append(f'{nm}: {n_} minutes is no running time {sorted(rts)}')
        for mi in re.findall(r'(?<![\d]):(\d\d)', w):
            if int(mi) not in {v % 60 for v in slots}: (bad if int(mi) not in {v % 60 for v in pas} else note).append(f'{nm}: :{mi} is no slot' + (' (passing time)' if int(mi) in {v % 60 for v in pas} else ''))
        if P == 480:                                     # a slot typed before 12:00 comes round again eight hours later: the card or To check has to name it
            said = w + ' '.join(o[1] for o in C['owner_checks'] if o[0] == L or o[0] == 'Coaches' and L.startswith('000'))
            for g in s['legs']:
                near = [t['times'][q.index(g['fr'])] for l in g['lines'] for t in T[l] for q in [[lib.AL(lib.nm(z)) for z in t['stops'][:-1]]] if g['fr'] in q]
                for d in (r + 480 * k for r in g['real'] for k in range(3)):
                    if 720 <= d < 1200 and not any(abs(m - d) <= 5 for m in near) and f'{d // 60}:{d % 60:02d}' not in said: bad.append(f"{nm}: {g['fr']} {d // 60}:{d % 60:02d} has no real bus and is named nowhere")
        for a, b in zip(s['legs'], s['legs'][1:] + s['legs'][:1]):
            if a['to'] != b['fr']: bad.append(f"{nm}: ends at {a['to']}, goes on from {b['fr']}")
        for g in s['legs']:
            if g['untimed']: continue
            if len(g['set']) > 8 or any(v != int(v) or not 0 <= v < P for v in g['set']): bad.append(f"{nm}: slots {g['set']}")
            if g['set'] != sorted((r - 61) % P for r in g['real']): bad.append(f"{nm}: typed {g['set']} for {g['real']}")
for L in C['unmodelled']:
    if L not in T: continue
    miss = {lib.AL(lib.nm(z)) for t in T[L] for z in t['stops']} - typed
    if miss: bad.append(f'{L} left out, but on no typed line: {sorted(miss)}')
U = set(S['_coverage']['uncovered']); X = set(C['coverage_exceptions'])
if U - X: bad.append(f'uncovered without a reason: {sorted(U - X)}')
if X & typed: bad.append(f'a reason for a stop that is covered: {sorted(X & typed)}')
print('text check:', 'all counts, intervals, slots and reasons agree;' if not bad else f'{len(bad)} faults;', 'longest line', most, 'entries')
for b in bad: print('  ', b)
for b in note: print('   note', b)
sys.exit(1 if bad else 0)
