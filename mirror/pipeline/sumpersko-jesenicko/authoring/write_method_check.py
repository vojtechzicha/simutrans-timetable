"""Writes method-check-2026-12-22.md from data/derived (schedule, trips), config.json and the snapshot of the 12 Dec draft: per public line the real trips 12:00-20:00 each way, what is typed,
what has no slot, and the buses draft -> now. The pairs of lines (one bus on two numbers) and the counts per stretch are read here too. Rerun after scripts/run.py --audits."""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); D = os.path.join(ROOT, 'data', 'derived')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S, T, CL, CF = lib.load('schedule.json'), lib.load('trips.json'), lib.load('line_class.json'), lib.CONFIG
OLD = json.load(open(os.path.join(PIPE, '_snapshots', 'olk-2026-12-22', 'sumpersko-jesenicko', 'data', 'derived', 'schedule.json'), encoding='utf-8'))
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60); IN = lambda m: 720 <= m < 1200
SB = lambda s: s.split(', ', 1)[-1]
DROP = {'936001', '936002', '902920'}
draft = collections.defaultdict(list); now = collections.defaultdict(list)
for X, out in ((OLD, draft), (S, now)):
    for L, x in X.items():
        if L[0] == '_' or L in DROP: continue
        for s in x['sim']:
            for k in sorted({q for g in s['legs'] for q in g['lines']}): out[k].append((s, L))
bus = lambda v: '; '.join(f"{s['name']} every {s['every']}, {s['need']}" for s, _ in v) or 'none'
tot = lambda X: (sum(1 for L, x in X.items() if L[0] != '_' and L not in DROP for s in x['sim']), sum(len(s['legs']) for L, x in X.items() if L[0] != '_' and L not in DROP for s in x['sim']), sum(s['need'] for L, x in X.items() if L[0] != '_' and L not in DROP for s in x['sim']))
OC = {k: v for k, *v in CF['owner_checks']}
# typed against real on every pair of neighbouring stops, each direction by itself, over the sheet's own lines
real = [([lib.nm(z) for z in t['stops']], t['times'], L) for L, tr in T.items() for t in tr]
runs = []
for L, x in S.items():
    if L[0] == '_': continue
    for s in x['sim']:
        for g in s['legs']:
            if g['untimed']: continue
            st = g['stops']; o = [0]
            for a, b in zip(st, st[1:]):
                d = [t[k + 1] - t[k] for z, t, l in real if l in g['lines'] for k in range(len(z) - 1) if z[k] == a and z[k + 1] == b]
                o.append(o[-1] + (sorted(d)[len(d) // 2] if d else 1))
            f = g['rt'] / o[-1]
            for r in g['real']:
                runs += [(st, [m + round(q * f) for q in o], s['name']) for m in range(r - 1440, 1441, s['every'])]
def count(tr, a, b):
    n = 0
    for z, t, _ in tr:
        if a in z and b in z[z.index(a) + 1:] and IN(t[z.index(a)]): n += 1
    return n
pairs = {(a, b) for z, t, _ in real for a, b, m in zip(z, z[1:], t) if IN(m)}
thin = sorted((a, b, count(real, a, b), count(runs, a, b)) for a, b in pairs); thin = [x for x in thin if x[2] > x[3]]
o = ['# Method check, Šumpersko · Jesenicko, 22 Dec 2026', '',
     'Timetable: CIS JŘ bus export of 9 Dec 2026 (`cr-plan/data/raw/jdf/2026-12-11`), Tue 15 Dec 2026. All 42 licences of the 40 lines have a version valid on the day; every trip used runs on at least 4 of the 5 '
     'workdays (some only on school days). Read and left out because they have no workday trip in term time: 930122, 930920 and 951122 (weekends), 930228 (no timetable).', '',
     '## Totals', '', '| | Simutrans lines | rows | buses |', '|---|---|---|---|',
     '| draft of 12 Dec without MHD Zábřeh | %d | %d | %d |' % tot(OLD), '| now | %d | %d | %d |' % tot(S), '',
     '## One bus on two numbers', '',
     'The export documents no run-on in this kraj, so each pair is judged by its own waits 12:00–20:00 and by the buses.', '',
     '| Pair | Real hand-overs 12:00–20:00 | Apart, every trip typed | Joined | Choice |', '|---|---|---|---|---|',
     '| 209 → 227 at Sklené | 14:43 → 14:45, 16:14 → 16:20; nothing else ends or starts there | 2 buses | 1 bus, 3 rows, every 160; the way back carries passengers as 209 | joined |',
     '| 213 ⇄ 230 at Staré Město | 12:36 → 12:40, 13:23 → 13:30, 14:20 → 14:35, 16:11 → 16:35, 17:08 → 17:09; only these two lines are there | 2 buses, 6 rows, all real minutes | 1 bus, 5 rows every 160, but 9 of 15 slots over 15 minutes from a real trip; on the real minutes it needs ten rows | apart; said on card 213 and under To check |',
     '| 206 → 219 | Olšany, závod 14:19 → 14:20, Bušín 16:49 → 16:50 | 4 buses (206, 206 Štíty, 219, 219 Olpa) | 4 at best | apart (tie); one sentence on card 219 |',
     '| 219 → 206 | Bušín 15:26 → 15:30, 18:46 → 18:47 | as above | as above | apart |',
     '| 121 → 118 at Žulová | 13:10 → 13:25, 15:00 → 15:10, 15:52 → 16:05 | 5 buses with 119 | 3 or 4 as a ring of three lines | apart: the ring needs 118 → 119 at Vidnava, and 119 leaves there at 14:30 and 15:30, before 118 comes in (14:34, 15:39) |',
     '| 126 → 119 at Vidnava | 14:28 → 14:30, 14:58 → 15:30 | 3 buses (126, 119) | 3 | apart (tie) |',
     '| 118 → 126 at Vidnava | 14:34 → 14:35, 15:39 → 15:40 | 2 | 2 | apart (tie) |',
     '| 203 → 232 (Třemešek) | bus station 14:43 → Lidická 15:50, not proved to be one bus | 2 buses | 1 bus, two typed rows and two empty runs, both trips exact | joined, so that no bus is needed for the 203 trip and Dolní Studénky – Třemešek stays |',
     '| MHD 2 → 232 at Lidická | 15:49 → 15:50, back 16:04 → 16:05 | 2 buses | only by typing the ring every 480 | apart (once in the afternoon) |', '',
     '## Stretches with fewer typed than real departures', '',
     f'Counted per direction between neighbouring stops, over the lines of this sheet: {len(thin)} of {len(pairs)}. ' + (lambda q: f'{sum(1 for x in q if x == 1)} are short by one trip, mostly the one that left before 12:00 and passes there after it; {sum(1 for x in q if x > 1)} by two or three, named under Reasons.')([x[2] - x[3] for x in thin]), '']
g = collections.OrderedDict()
for a, b, n, m in thin: g.setdefault((n, m), []).append(f'{a} → {b}')
for (n, m), v in sorted(g.items()): o.append(f'- real {n}, typed {m}: ' + '; '.join(v))
o += ['', 'Reasons: Oskava, Mostkov, kaple and Sobotín, škola are exceptions; Kolšov, hájenka and Vyšehoří have Zábřežsko lines, Zlatý Potok and Červený Potok line 951 (Orlickoústecko); the hospital loop of town line 3 has town '
      'line 4; inside Petrov nad Desnou really two or three buses leave in one minute (15:44 / 15:45, 17:45), nine different departures against ten typed; Sobotín, koliba → zdravotní středisko is the road of two trips to Vernířovice that turn aside to koliba, which the Rudoltice bus serves; Jeseník, nemocnice → railway station has line 112 from the bus station; Jakubovice, horní konec has Zábřežsko 273 and 283.', '',
      '## Audits', '',
      '- Step 4 (`audit-step4.md`): the interval lines bend the minutes, so their legs come out EMPTY or FEWER; each difference over 15 minutes is under To check on the page.',
      '- `audit-branch.txt`: BRANCH flags are lines that share a road and are read at one stop: 203 (Leština, Dlouhomilov), 215 (the 13:30 goes on to Vernířovice), 220 (the 13:30 goes on to Hanušovice), 120 (Bílá Voda).',
      '- `audit-path.txt`: none. `audit-passing.txt`: the EACH WAY lines are the interval lines; their counts are at least the real ones (table above).',
      '- `thin_both.py` lists two lines read alone: 126 Velká Kraš railway station – Vidnava (7 / 8 real, 4 / 4 typed; line 119 runs the rest) and town line 3 at the hospital (town line 4).',
      '- `scripts/oneway_check.py` (copy of Přerovsko) and a count over every pair of villages with a direct bus, each direction alone: what is left are single real trips by another road, each named on its card '
      '(206 by Vyšehoří and Jakubovice, 203 Brníčko – Leština, 204 Mostkov, 121 by Nová Červená Voda, 115 from Kolnovice, 215 Šumperk – Vernířovice and Rudoltice – Vernířovice, 220 Habartice – Hanušovice, 120 Vlčice 14:20) '
      'or left out with a reason (220 from Šumperk, 227 from Králíky).',
      '- Shared roads: mean wait typed against real worked out from the real stop times, joined lines and rings too; a little longer than really on Ruda nad Moravou – Šumperk (47 against 43 minutes) and Velká Kraš – Vidnava (29 against 27), shorter on the others.',
      '- `registers/PAK/settle_check.py --min 1` over the five sheets, the entries of this sheet. Calls: Petrov nad Desnou 25 → 21 (two real buses each at 15:43 and 17:43, the 15:30 from Šumperk that turns there and the 18:43 / 19:04 inside '
      'Petrov); Libina 34 → 32 (the 17:42 – 17:46 of 204 inside Libina, and line 325 of Olomoucko); Staré Město 11 → 10 (Chrastice and back is one row for two real trips); Jakubovice 15 → 14 (206, 12:35); Králíky 3 → 2 (227, 13:55). '
      'By direction, each one real trip: Jakubovice to Chromeč and Bludov (206, 12:35); the villages round Jindřichov from Šumperk, Vikýřovice and Rapotín (220, 11:30); Habartice and Pleče to Hanušovice (220, 13:30); Mostkov (204); Petrov from '
      'Rapotín (215, 15:30); Nová Červená Voda from Jeseník (121, 14:45); Vernířovice from Šumperk (215, 13:30); Vlčice to Javorník (120, 14:20, four minutes after another bus); Vyšehoří from Šumperk (206, 13:15); Králíky to Hanušovice '
      '(227, 13:55). Bohutín to Štíty and one trip Šumperk – Štíty are Zábřežsko lines 286 and 279.',
      '- Trains at Velká Kraš: 126 and 119 meet those of 14:42, 15:41, 16:42 and 18:42 within 9 minutes and miss those of 17:41 and 19:41 (under To check). For that 126 and 119 leave there together at 12:50 and 18:50, the one pair `double_check` lists.',
      '- `audit-simplify.txt`: LIMIT 0; SWITCH lists 209 + 227 and 203 + 232; the lost stops are MHD Zábřeh (now on Zábřežsko), renamed stops and the exceptions.', '',
      '## Line by line', '']
for L in T:
    x = S.get(L); d = {1: [], 0: []}
    for t in T[L]:
        if IN(t['dep']): d[t['sp'] % 2].append(t)
    o += [f"### {CF['line_labels'].get(L, L)} {CL[L]['name']}", '']
    for k in (1, 0):
        if d[k]: o.append(f"- real {'out' if k else 'back'} ({len(d[k])}): " + ', '.join(f"{hm(t['dep'])} {SB(lib.nm(t['stops'][0]))} → {SB(lib.nm(t['stops'][-1]))}" for t in sorted(d[k], key=lambda t: t['dep'])))
    for s, card in now[L]:
        for h in s['legs']:
            if L not in h['lines']: continue
            if h['untimed']: o.append(f"- {s['name']}: {SB(h['fr'])} → {SB(h['to'])}, empty, {h['rt']} min"); continue
            w = sorted(m for r in h['real'] for m in range(r % s['every'], 1440, s['every']) if IN(m))
            o.append(f"- typed {s['name']} (every {s['every']}): {SB(h['fr'])} → {SB(h['to'])}, {h['rt']} min, {len(w)}: {' '.join(map(hm, w))}; offsets {' '.join(map(str, h['set']))}")
    for k in (L, f'MHD Šumperk {L[-1]}' if L.startswith('935') else L, '213, 230' if L in ('213', '230') else L, '121, 118, 119' if L in ('118', '119', '121') else L):
        if k in OC: o.append(f'- left off: {OC[k][0]} The other way: {OC[k][1]}'); break
    o += [f'- buses, draft: {bus(draft[L])}; now: {bus(now[L])}', '']
f = os.path.join(ROOT, 'method-check-2026-12-22.md'); open(f, 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('written', f, len(o), 'lines; draft', tot(OLD), 'now', tot(S), '; thin pairs', len(thin), 'largest gap', max(n - m for *_, n, m in thin))
