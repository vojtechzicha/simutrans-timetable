"""method-check-2026-12-22.md: the numbers from trips.json and schedule.json, the reasoning by hand. Run after scripts/run.py:  python3 authoring/write_method_check_1222.py"""
import os, sys, json, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json'); S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; hm = lib.hm
sh = lambda s: s.replace('Chomutov, ', '').replace('Jirkov, autobusové nádraží', 'Jirkov AN').replace('autobusové nádraží', 'bus station')
WAY = {  # public line: the last stops of its first direction (the other trips are the second); a ring has one direction
 '340': ['poliklinika', 'Zahradní TIP'], '350': ['poliklinika'], '351': ['autobusové nádraží'], '352': ['poliklinika'], '353': ['autobusové nádraží'], '301': ['Globus'], '302': ['Kaufland'], '303': ['Jezero', 'Aquasvět', 'Zadní Vinohrady', 'SD aréna'],
 '304': ['poliklinika'], '306': ['Globus', 'Lipská II'], '308': ['Droužkovice', 'u pekárny'], '309': ['Černovice', 'Nové Spořice'], '312': ['Důl Jana Žižky'], '313': ['Kaufland'], '316': ['Chomutov, autobusové nádraží'], '317': ['Přečaply', 'Údlice, náměstí', 'Průmyslová zóna II']}
IN = lambda m: 720 <= m < 1200
ORDER = ['340', '341', '350', '351', '352', '353', '301', '302', '303', '304', '306', '307', '308', '309', '310', '312', '313', '314', '316', '317']
rows = []; det = {}
for L in ORDER:
    e = lambda t: lib.AL(lib.nm(t['stops'][-1])); f = lambda t: lib.AL(lib.nm(t['stops'][0]))
    tr = [t for t in T[L] if IN(t['dep'])]; a = [t for t in tr if L not in WAY or any(e(t).endswith(z) for z in WAY[L])]; b = [t for t in tr if t not in a]
    sims = [(y, [g for g in y['legs'] if g['lines'][0] == L]) for x in S.values() for y in x['sim'] if any(g['lines'][0] == L for g in y['legs'])]
    ta = tb = 0; mins = []
    for y, gs in sims:
        for g in gs:
            n = sum(1 for q in g['real'] for m in range(q, 1440, y['every']) if IN(m))
            if L not in WAY or any(g['to'].endswith(z) for z in WAY[L]): ta += n
            else: tb += n
            P = y['every']; mins.append(sh(g['fr']) + ' ' + (' '.join(':%02d' % (m % 60) for m in range(g['real'][0] % 60, 60, P)) if 60 % P == 0 else ' '.join(hm(m) for m in range(g['real'][0], 1440, P) if IN(m))) + f" ({g['rt']} min)")
    rows.append((L, ' and '.join(dict.fromkeys(y['name'] for y, _ in sims)) or 'left out', ' / '.join(str(y['every']) for y, _ in sims) or '–', '; '.join(mins) or '–', ' + '.join(str(y['need']) for y, _ in sims) or '–',
                 f'{len(a)}' + (f' / {len(b)}' if L in WAY else ' (ring)') if tr else '0', f'{ta}' + (f' / {tb}' if L in WAY else '')))
    g_ = collections.OrderedDict()
    for t in tr: g_.setdefault((sh(f(t)), sh(e(t))), []).append(hm(t['dep']))
    det[L] = '; '.join(f"{k[0]} – {k[1]} {', '.join(v)}" for k, v in g_.items())
sim = [y for x in S.values() for y in x['sim']]; legs = [g for y in sim for g in y['legs']]
TXT = json.load(open(os.path.join(ROOT, 'authoring', 'method_text_1222.json'), encoding='utf-8'))
o = ['# Method check, Chomutov · Jirkov, 22 Dec 2026', '', *TXT['head'], '', '## 1. Totals', '', '| | before | now |', '|---|---|---|', f'| Simutrans lines | 0 | {len(sim)} |', f'| rows | 0 | {len(legs)} |',
     f"| typed departures (Offset + Also at) | 0 | {sum(len(g['set']) for g in legs)} |", f"| every-480 lines | 0 | {sum(y['every'] == 480 for y in sim)} |", f"| vehicles | 0 | {sum(y['need'] for y in sim)} (trolleybuses {sum(y['need'] for L, x in S.items() for y in x['sim'] if L >= '340')}, buses {sum(y['need'] for L, x in S.items() for y in x['sim'] if L < '340')}) |",
     '', *TXT['totals'], '', '## 2. Hand decisions', '', *[f'{i}. {x}' for i, x in enumerate(TXT['decisions'], 1)], '', '## 3. Every public line', '', '"Real" and "typed" are departures 12:00–20:00, first direction / second; short trips count. The minutes are real minutes; the typed Offset is 61 less, mod the interval.', '',
     '| Line | Simutrans line | Every | Minutes (running time) | Vehicles | Real | Typed |', '|---|---|---|---|---|---|---|'] + ['| ' + ' | '.join(r) + ' |' for r in rows] + ['', '350 and 351 share 3 trolleybuses, 352 and 353 share 3.', '']
for L in ORDER: o += [f'**{L}.** Real: {det[L] or "none in the afternoon"}. {TXT["lines"][L]}', '']
o += ['## 4. Shared roads', '', *TXT['roads'], '', '## 5. Checks', '', *TXT['checks'], '', '## 6. Left out', '', *TXT['left'], '', '## 7. Not settled', '', *TXT['open'], '']
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(o)); print('written', len(o), 'lines')
