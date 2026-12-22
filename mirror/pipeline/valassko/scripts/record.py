"""The record of the design, worked out from the timetable and the typed lines (run after scripts/run.py):  python3 -X utf8 scripts/record.py
- method-check-2026-12-22.md: per public line the real trips 12:00-20:00, what is typed, what is left off and why, buses; the hand decisions; the audits' flags
- through-links.tsv: every run-on whose second trip leaves 12:00-20:00, typed or dropped
- authoring/checks_1222.json: the To check entries (how far each line is from its real trips), read by authoring/set_lines.py: run run.py once more after a change
Prints every real trip that does not run from its first to its last stop on one typed line, so that each can be named on a card."""
import collections, csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); sys.path.insert(0, os.path.join(ROOT, 'authoring'))
import lib
from record_1222 import LEFT, WHY, HAND, LINKS, RUNON, DROPPED_STOPS, AUDITS, DATED, RUN_AS
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); IN = lambda m: 720 <= m < 1200
SC = json.load(open(os.path.join(ROOT, 'data', 'derived', 'schedule.json'), encoding='utf-8')); COV = SC.pop('_coverage'); T = lib.load('trips.json'); CL = lib.load('line_class.json')
CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); LAB = CF['line_labels']; lab = lambda L: LAB.get(L, L)
TR = [dict(L=L, lic=t['lic'], sp=t['sp'], S=[lib.AL(lib.nm(x)) for x in t['stops']], tm=t['times']) for L, tr in T.items() for t in tr]
byL = collections.defaultdict(list); [byL[t['L']].append(t) for t in TR]
def offs(ls, st, rt):
    """minutes from the first stop: the real trip that runs exactly these stops, else the even spread"""
    c = [[x - t['tm'][i] for x in t['tm'][i:i + len(st)]] for l in ls for t in byL[l] for i in range(len(t['S']) - len(st) + 1) if t['S'][i:i + len(st)] == st]
    o = min(c, key=lambda c: abs(c[-1] - rt)) if c else [round(rt * i / max(1, len(st) - 1)) for i in range(len(st))]
    return [round(x * rt / o[-1]) for x in o] if o[-1] and o[-1] != rt else o
R = []; need = collections.Counter(); sims = [y for x in SC.values() for y in x['sim']]
for c_, x in SC.items():
    for y in x['sim']:
        need[c_] += y['need']; prev = None
        for g in y['legs']:
            q = g.get('real') or []
            if g['untimed']:
                if (g.get('note') or '').startswith('empty'): prev = None; continue
                q = [(m + prev[1]) % y['every'] for m in prev[0]]
            prev = (q, g['rt']); R.append(dict(card=c_, name=y['name'], P=y['every'], ls=g['lines'], st=g['stops'], o=offs(g['lines'], g['stops'], g['rt']), q=q, rt=g['rt']))
def match(t):
    """the typed row that stands for a real trip: its own number, the longest shared road in running order, then the nearest slot"""
    best = None
    for r in R:
        if t['L'] not in r['ls'] or RUN_AS.get((t['L'], t['sp']), r['name']) != r['name']: continue
        st = r['st']; com = []; k = 0
        for i, s in enumerate(t['S']):
            if s in st[k:]: j = st.index(s, k); com.append((i, j)); k = j + 1
        if len(com) < 2: continue
        i, j = com[0]; d = min(abs((t['tm'][i] - r['o'][j] - q + r['P'] // 2) % r['P'] - r['P'] // 2) for q in r['q']); sh = len(com) / len(t['S'])
        if best is None or (-round(sh, 1), d, -sh) < best[0]: best = ((-round(sh, 1), d, -sh), r, d)
    return best
day = [t for t in TR if IN(t['tm'][0])]; M = {(t['lic'], t['sp']): match(t) for t in day}
def buses(tr):
    """the fewest buses that run these trips one after another, each next trip from the stop where the last one ended"""
    n = len(tr); adj = [[j for j in range(n) if j != i and tr[j]['S'][0] == tr[i]['S'][-1] and tr[j]['tm'][0] >= tr[i]['tm'][-1]] for i in range(n)]; m = [-1] * n
    def aug(i, seen):
        for j in adj[i]:
            if j in seen: continue
            seen.add(j)
            if m[j] < 0 or aug(m[j], seen): m[j] = i; return True
        return False
    return n - sum(aug(i, set()) for i in range(n))
def rowcount(tr):
    """the fewest rows that hold these trips every 480: one per pair of ends (a loop: one per way round), eight departures a row (Offset and seven Also at)"""
    G = collections.defaultdict(list)
    for t in tr:
        a, b = t['S'][0], t['S'][-1]; way = 0
        if a == b:
            for way, u in enumerate(g[0] for k, g in G.items() if k[:2] == (a, b)):
                c = [s for s in t['S'] if t['S'].count(s) == 1 and u['S'].count(s) == 1]; p = [u['S'].index(s) for s in c]
                if sum(x < y for x, y in zip(p, p[1:])) * 2 >= len(p) - 1: break
            else: way = sum(k[:2] == (a, b) for k in G)
        G[a, b, way].append(t)
    return sum(-(-len({t['tm'][0] % 480 for t in g}) // 8) for g in G.values())
def deps(r, i): return [m for q in r['q'] for m in range((q + r['o'][i]) % r['P'], 1440, r['P']) if IN(m)]
def busiest(L):
    """the stretch of the line with the most real trips (the smaller direction first): real and typed trips there, both ways, own number only"""
    tr = byL[L]; P = {(a, b) for t in tr for a, b, m in zip(t['S'], t['S'][1:], t['tm']) if IN(m)}
    real = lambda a, b: sum(1 for t in tr if a in t['S'] and b in t['S'][t['S'].index(a) + 1:] and IN(t['tm'][t['S'].index(a)]))
    typed = lambda a, b: sum(len(deps(r, r['st'].index(a))) for r in R if L in r['ls'] and a in r['st'] and b in r['st'][r['st'].index(a) + 1:])
    if not P: return None
    a, b = max(sorted(P), key=lambda p: (min(real(*p), real(p[1], p[0])), real(*p)))
    return a, b, real(a, b), real(b, a), typed(a, b), typed(b, a)
sh = lambda s: s.split(', ')[-1] if s.count(', ') else s
def place(s):
    for z in (', autobusová stanice', ', autobusové nádraží', ', dopravní terminál'): s = s.replace(z, '') if s != 'Vsetín' + z or z != ', dopravní terminál' else 'Vsetín'
    return s
# ---------------------------------------------------------------- To check entries
CH = []; order = [L for L in SC]
for L in sorted(byL, key=lambda l: (len(l) > 3, l)):
    tr = sorted((t for t in byL[L] if IN(t['tm'][0])), key=lambda t: t['tm'][0])
    if not tr or L in ('627', '945609', '940831', '641'): continue
    left = {k for k in LEFT if k[0] == L}; run = [t for t in tr if (L, t['sp']) not in left]; dv = [(M[t['lic'], t['sp']][2], t) for t in run if M[t['lic'], t['sp']]]
    if all(d == 0 for d, _ in dv): continue
    ex = sum(d == 0 for d, _ in dv); w = sum(d <= 10 for d, _ in dv); far = sorted((x for x in dv if x[0] > 10), key=lambda x: -x[0])[:3]
    own = SC[L]['sim']; n = sum(y['need'] for y in own)
    iv = list(dict.fromkeys(f"every {y['every']}" for y in own if y['every'] < 480)); z = lambda t: place(t['S'][0]) if len(L) == 3 else sh(t['S'][0])
    what = f"{' and '.join(iv)}, {n} bus{'es' if n > 1 else ''}. {w} of {len(dv)} real trips between 12:00 and 20:00 are within 10 minutes of a slot, {ex} on the minute"
    what += ('; furthest off: ' + ', '.join(f"{z(t)} {hm(t['tm'][0])} ({d} minutes)" for d, t in sorted(far, key=lambda x: x[1]['tm'][0])) + '.') if far else '.'
    what += (' ' + HAND[L][0]) if L in HAND and HAND[L][0] else ''
    k = buses(tr); rows = rowcount(tr)
    alt = HAND[L][1] if L in HAND and HAND[L][1] else f"the real departures trip by trip, every 480: at least {k} bus{'es' if k > 1 else ''} and {rows} row{'s' if rows > 1 else ''}."
    CH.append([L, what[0].upper() + what[1:], alt])
CH.insert(0, DATED)
json.dump(CH, open(os.path.join(ROOT, 'authoring', 'checks_1222.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# ---------------------------------------------------------------- trips that no single typed line runs from end to end
print('real trips 12:00-20:00:', len(day)); miss = []
for t in sorted(day, key=lambda t: (t['L'], t['tm'][0])):
    b = M[t['lic'], t['sp']]
    if not (b and t['S'][0] in b[1]['st'] and t['S'][-1] in b[1]['st']) and (t['L'], t['sp']) not in LEFT:
        miss.append(t); print('NOT NAMED', t['L'], t['sp'], hm(t['tm'][0]), t['S'][0], '->', t['S'][-1], b and (b[1]['name'], b[2]))
for k in LEFT:
    t = next((t for t in day if (t['L'], t['sp']) == k), None)
    if t is None: print('LEFT entry without a trip', k)
# ---------------------------------------------------------------- run-ons
D = {(t['lic'], str(t['sp'])): t for t in TR}; rows = []; seen = collections.Counter(); tsv = list(csv.DictReader(open(os.path.join(PIPE, 'registers', 'ZLK', 'through.tsv'), encoding='utf-8'), delimiter='\t'))
pr = lambda r: tuple(sorted((r['licence1'][-3:] if r['licence1'][:3] != '945' else r['licence1'], r['licence2'][-3:] if r['licence2'][:3] != '945' else r['licence2'])))
for r in tsv:
    if r['tue_15_dec'] == 'yes' and 'valassko' in (r['page1'], r['page2']): seen[pr(r)] += 1
for r in tsv:
    if 'valassko' not in (r['page1'], r['page2']) or r['second_leaves_12_20'] != 'yes': continue
    k = (r['licence1'][-3:] + '/' + r['trip1'], r['licence2'][-3:] + '/' + r['trip2']); st, by, side = LINKS.pop(k)
    rows.append([r['licence1'], r['trip1'], r['licence2'], r['trip2'], r['to1'].replace(',', ', '), r['arr1'], r['dep2'], st, by, seen[pr(r)], side])
if LINKS: print('LINKS without a row', list(LINKS))
with open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow('licence1 trip1 licence2 trip2 place arrival departure state line links_a_workday side_effect_or_note'.split()); w.writerows(rows)
print('run-ons', len(rows), dict(collections.Counter(r[7] for r in rows)))
# ---------------------------------------------------------------- the method check
def tt(q, P):
    r = sorted({m % P for m in q}); return ' '.join(f':{v:02d}' for v in sorted({v % 60 for m in r for v in range(m, 60, P)})) if 60 % P == 0 else ' '.join(hm(v) for v in range(720, 1200) if v % P in r)
B = [y for y in sims if y['every'] == 480]; o = ['# Method check, Vsetínsko · Valašsko, 22 Dec 2026', '',
 'Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026; 79 licences of 56 lines (scope.json), each read from its version valid on the day. 101, 100 and 502 run the versions valid 13 Dec 2026 – 12 Jun 2027, because of the closed railway Vsetín – Střelná. '
 'Written by `scripts/record.py` from the typed lines; the reasons are hand-written in `authoring/record_1222.py`. It replaces the check of 12 Dec 2026.', '', '## Summary', '',
 f"- {len(SC)} cards, {len(sims)} Simutrans lines, {sum(y['need'] for y in sims)} buses, {sum(1 for y in sims for g in y['legs'] if not g['untimed'])} timed rows, {sum(len(g['real']) for y in sims for g in y['legs'] if not g['untimed'])} typed departures; {len(B)} lines every 480, the longest with {max(sum(1 for g in y['legs'] if not g['untimed']) for y in B)} timed rows. Before: 62 lines, 91 buses, 160 rows, 180 typed departures, 7 lines every 480.",
 f"- {len(day)} real trips leave between 12:00 and 20:00. {sum(1 for t in day if M[t['lic'], t['sp']] and M[t['lic'], t['sp']][2] == 0)} are on the minute of a slot of their own number, {sum(1 for t in day if M[t['lic'], t['sp']] and M[t['lic'], t['sp']][2] <= 10)} within 10 minutes; {len(LEFT)} do not run from end to end on one typed line, each is named below.",
 f"- Coverage: {COV['served']} stops served 13:00–19:00, {COV['here']} on a line; the others: " + '; '.join(f'{s} ({DROPPED_STOPS[s]})' for s in COV['uncovered']) + '.', '', '## How it was decided', ''] + [f'- {x}' for x in WHY['_method']] + ['', '## Lines', '',
 'Real and typed: trips of the line\'s own number each way on its busiest stretch, 12:00–20:00. Off: real trips on the minute / within 10 minutes / all, and the furthest.', '',
 '| Line | Simutrans line | Every | Minutes out / back | Buses | Busiest stretch | Real | Typed | Off |', '|---|---|---|---|---|---|---|---|---|']
def table():
    out = []
    for L in sorted(byL, key=lambda l: (len(l) > 3, l)):
        own = [y for x in SC.values() for y in x['sim'] if any(L in g['lines'] for g in y['legs'])]; b = busiest(L); tr = [t for t in byL[L] if IN(t['tm'][0])]; dv = [M[t['lic'], t['sp']][2] for t in tr if M[t['lic'], t['sp']]]
        for i, y in enumerate(own or [None]):
            head = f"| {lab(L) if not i else ''} "
            if y is None: out.append(head + f"| not modelled | | | | {sh(b[0]) + ' – ' + sh(b[1]) if b else 'none'} | {b[2] if b else 0} / {b[3] if b else 0} | 0 / 0 | |"); continue
            mm = ' / '.join(tt(g['real'], y['every']) for g in y['legs'] if not g['untimed'])
            out.append(head + f"| {y['name']} | {y['every']} | {mm} | {y['need']} | " + (f"{sh(b[0])} – {sh(b[1])} | {b[2]} / {b[3]} | {b[4]} / {b[5]} | {sum(d == 0 for d in dv)} / {sum(d <= 10 for d in dv)} / {len(tr)}, {max(dv or [0])} |" if not i else '| | | |'))
    return out
TAB = table(); o += TAB + ['']
o += ['## Hand decisions, line by line', '']
for L in sorted(byL, key=lambda l: (len(l) > 3, l)):
    o.append(f"- **{lab(L)}** ({CL[L]['name']}): " + WHY[L] + (' Left out: ' + '; '.join(f"{sh(t['S'][0])} {hm(t['tm'][0])} → {sh(t['S'][-1])}: {LEFT[L, t['sp']]}" for t in sorted((t for t in day if t['L'] == L and (L, t['sp']) in LEFT), key=lambda t: t['tm'][0])) + '.' if any(k[0] == L for k in LEFT) else ''))
o += ['', '## Run-ons', ''] + [f'- {x}' for x in RUNON] + ['', '| First trip | Second trip | Where | Links a workday | | Line, or why not |', '|---|---|---|---|---|---|']
o += [f"| {r[0]}/{r[1]} (arr {r[5]}) | {r[2]}/{r[3]} (dep {r[6]}) | {r[4]} | {r[9]} | {r[7]} | {r[8]}{': ' if r[8] and r[10] else ''}{r[10]} |" for r in rows]
o += ['', '## Checks and their flags', ''] + [f'- {x}' for x in AUDITS] + ['']
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(o))
json.dump(dict(table=TAB), open(os.path.join(ROOT, 'data', 'derived', 'record.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('method check written,', len(CH), 'To check entries')
