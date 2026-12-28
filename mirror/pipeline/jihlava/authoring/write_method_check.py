"""method-check-2026-12-22.md from the output of scripts/run.py --audits: counts, minutes, typed values, turns and buses are read here, never typed; the decisions are the texts below.
                                                        python3 -X utf8 authoring/write_method_check.py
Stops when a vehicle count on a card is not the need of the output, a typed value is not (real - 61) mod every, a turn is under 2 minutes without a reason in TURN, or a row's road is no real trip's."""
import json, os, re, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
S = lib.load('schedule.json'); T = lib.load('trips.json'); C = lib.CONFIG; hm = lib.hm; sh = lambda s: s.replace('Jihlava, ', '')
TR = {L: [([lib.AL(lib.nm(x)) for x in t['stops']], t['times'], t) for t in tr] for L, tr in T.items()}
TURN = {('A', 'Hlavní nádraží'), ('D', 'Poliklinika'), ('D Březinova konečná', 'Poliklinika'), ('F', 'Purmerendská'), ('H', 'Poliklinika'), ('2 Smrčenská', 'Smrčenská'), ('9', 'NC AVENTIN')}
SIM = [(L, s) for L, x in S.items() if L[0] != '_' for s in x['sim']]; rows = []; slow = []
for L, s in SIM:
    P = s['every']; n = int(re.search(r'(\d+) (?:bus(?:es)?|trolleybus(?:es)?)\b', s['why']).group(1)); assert n == s['need'], (s['name'], n, s['need'])
    for i, g in enumerate(s['legs']):
        pv = s['legs'][i - 1]
        if g['untimed']: continue
        assert sorted((r - 61) % P for r in g['real']) == sorted(g['set']), (s['name'], g['fr'])
        ls = g['lines']; k = len(g['stops']); same = [(tm[a + k - 1] - tm[a], tm[a]) for l in ls for st, tm, t in TR[l] for a in range(len(st) - k + 1) if st[a:a + k] == g['stops']]
        assert any(x[0] == g['rt'] for x in same), (s['name'], g['fr'], 'no real trip has this road and running time')
        d = [x[0] for x in same if 720 <= x[1] < 1080]; slow.append((s['name'], sh(g['fr']), g['rt'], max(d) if d else None))
        if not pv['untimed']:
            t = min((r - q - pv['rt']) % P for q in pv['real'] for r in g['real'])
            assert t >= 2 or (s['name'], sh(g['fr'])) in TURN, (s['name'], g['fr'], 'turn', t)
        w = s['window']; real = [x['dk'] for x in g['trips']]; cnt = lambda a, b: (sum(a <= x['d'] < b for x in g['trips']), sum(1 for m in range(a, b) if m % P in g['real']))
        rows.append((s['name'] if i == next(j for j, q in enumerate(s['legs']) if not q['untimed']) else '', P, sh(g['fr']), sh(g['to']), ' '.join(':%02d' % (r % 60) for r in sorted({(r + q) % 60 for r in g['real'] for q in range(0, 60, P)})) if P <= 60 else ' '.join(hm(m) for m in range(720, 1200) if m % P in g['real']),
                     ', '.join(map(str, g['set'])), g['rt'], s['need'] if rows is not None and i == next(j for j, q in enumerate(s['legs']) if not q['untimed']) else '', '%d / %d (%s–%s)' % (*cnt(*w), hm(w[0]), hm(w[1])), '%d / %d' % cnt(720, 1200)))
def common(a, b):
    """real and typed departures of all trips over one stretch (stop a, later stop b), 15:00-17:00 and 12:00-20:00"""
    out = []
    for lo, hi in ((900, 1020), (720, 1200)):
        r = sum(1 for L in TR for st, tm, t in TR[L] if a in st and b in st[st.index(a):] and lo <= tm[st.index(a)] < hi); y = 0
        for L, s in SIM:
            q = None
            for g in s['legs']:
                dep = g['real'] or q; q = [(m + g['rt']) % s['every'] for m in dep]; st = g['stops']
                if a in st and b in st[st.index(a):]:
                    o = next((tm[x.index(a, x.index(st[0]))] - tm[x.index(st[0])] for l in g['lines'] for x, tm, t in TR[l] if st[0] in x and a in x[x.index(st[0]):] and x[x.index(st[0]):][:len(st)] == st), 0)
                    y += sum(1 for m in range(lo, hi) if any((m - o - d) % s['every'] == 0 for d in dep))
        out.append(f'{r} / {y}')
    return out
import importlib.util, statistics
_s = importlib.util.spec_from_file_location('waits', os.path.join(ROOT, 'scripts', '08_waits.py')); W8 = importlib.util.module_from_spec(_s); _s.loader.exec_module(W8)
def WT(a, b): q = W8.run(a, b); return f"{hm(a)}–{hm(b)} real {statistics.mean(x['wr'] for x in q):.1f}, typed {statistics.mean(x['wt'] for x in q):.1f} minutes"
J = 'Jihlava, '; ST = [('Horní Kosov', 'Masarykovo náměstí dolní', 'G'), ('Masarykovo náměstí horní', 'Horní Kosov', 'C'), ('Kaufland', 'Zadní Bedřichov', 'G, H, 12'), ('Zadní Bedřichov', 'Kaufland', 'G, H, 12'), ('Staré Hory', 'Romana Havelky', 'E'), ('Kaufland', 'Staré Hory', 'E'),
      ('V Ráji', 'Masarykovo náměstí dolní', 'E, 4'), ('Znojemská ulice', 'V Ráji', 'E, 4'), ('Poliklinika', 'Vysoká škola polytechnická', 'D, H'), ('Nemocnice Jihlava', 'Dům kultury', 'B, F'), ('Hruškové Dvory', 'Henčov', '4'), ('Henčov', 'Hruškové Dvory', '4'), ('Swoboda CZ', 'Hruškové Dvory', '4'), ('Smrčenská', 'Kaufland', '2'), ('Kaufland', 'Smrčenská', '2')]
o = ['# Method check, Jihlava (city page), 22 Dec 2026', '',
 'The record of the design in `authoring/set_lines.py`; it replaces `method-check-2026-12-12.md`. Timetable: CIS JŘ bus and city-transport exports of 22 Dec 2026, trips of Tue 12 Jan 2027, the 21 licences of `scope.json`. '
 'Rules: `kb/rules/city-fleet-sheets.md` (own busiest two hours of 13:00–18:00, 15:00–17:00 where that is within one departure; every terminus a loop, typed = (real − 61) mod the interval) and the brief `registers/VYS/briefs/BRIEF.md`. Written by `authoring/write_method_check.py`; it stops when a card and the output differ.', '',
 '## Totals', '', '| | 12 Dec draft | now |', '|---|---|---|', f'| Simutrans lines | 23 | {len(SIM)} |', f'| Rows with a time | 88 | {len(rows)} |', f"| Lines every 480 | 10 | {sum(s['every'] == 480 for _, s in SIM)} |",
 f"| Vehicles | 39 | {sum(s['need'] for _, s in SIM)} |", f"| of them trolleybuses | 27 | {sum(s['need'] for L, s in SIM if L[:4] == '7651')} |", '',
 'Real vehicles from 15:00 to 17:00: at least 31 trolleybuses and 13 buses, runs to and from the depot and the second school-day buses counted in (least number of vehicles that can run the real trips, going on from the stop where they end).', '',
 '## Every row', '', 'Real / typed: departures read at the first stop, or at the reading point of the row where trips start elsewhere.', '',
 '| Simutrans line | Every | From | To | Real minutes | Typed (Offset, Also at) | Min | Vehicles | Model window real / typed | 12:00–20:00 real / typed |', '|---|---|---|---|---|---|---|---|---|---|'] + ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows]
o += ['', '## Shared stretches, all lines together', '', '| From | To | Lines | 15:00–17:00 real / typed | 12:00–20:00 real / typed |', '|---|---|---|---|---|'] + [f"| {a} | {b} | {l} | {common(J + a, J + b)[0]} | {common(J + a, J + b)[1]} |" for a, b, l in ST]
o += ['', 'Mean wait over all pairs of neighbouring stops (`scripts/08_waits.py`): ' + '; '.join(WT(a, b) for a, b in ((900, 1020), (780, 900), (720, 1200))) + '.', '',
 '## Running times', '', 'Every row has the road and the minutes of one real trip. Slowest real trip on the same road from 12:00 to 18:00 where it is slower than the typed one: ' + ('; '.join(f'{n} from {f} {r} → {m}' for n, f, r, m in slow if m and m > r) or 'none') + '.', '',
 open(os.path.join(ROOT, 'authoring', 'method_text.md'), encoding='utf-8').read()]
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(o))
print('written;', len(SIM), 'lines,', len(rows), 'rows,', sum(s['need'] for _, s in SIM), 'vehicles; slower real trips:', [x for x in slow if x[3] and x[3] > x[2]])
