"""through-links.tsv: every place where a DPmÚL trip ends and another one leaves the same stop in the same minute (74 and 75 at the shopping centre: a minute later), the second trip leaving 12:00-20:00.
The export has no run-on for DPmÚL (Navaznosti.txt names only a connection at Vozovna DP for 71). Evidence: the stop boards recorded on Wednesday 23 December 2026 (registers/ULK/live/2026-12-23/usti.tsv), whose vehicle
ids last the whole day; the trip numbers are those of the January timetable. They show lines 70, 71, 73, 76, 78, 79, 81, 82, 83, 84, 85, 86, 89 and 90, never 72, 74, 75, 77, 80, 87 or 88.
mark: typed (which Simutrans line), dropped (going home) or dropped (turn, not a run-on).      Run after scripts/run.py:  python3 -I -X utf8 authoring/write_links.py"""
import collections, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(ROOT, 'data', 'derived', 'trips.json'), encoding='utf-8')); hm = lambda t: f'{t // 60}:{t % 60:02d}'
s = lambda x: x.split(',', 1)[1] if x.startswith('Ústí nad Labem,') else x
TR = {(t['lic'], t['sp']): t for tr in T.values() for t in tr}; seen = collections.defaultdict(lambda: collections.defaultdict(set))
for l in open(os.path.join(os.path.dirname(ROOT), 'registers', 'ULK', 'live', '2026-12-23', 'usti.tsv'), encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if '\0' in l or len(r) < 11 or not r[3].startswith('595') or not r[4].isdigit(): continue
    t = TR.get((r[3], int(r[4]))); g = r[7][11:16] or r[0][:5]; m = int(g[:2]) * 60 + int(g[3:5])
    if t and t['dep'] + 1 <= m <= t['arr'] + 12: seen[(r[3], int(r[4]))][r[2]].add((m, r[8]))
VEH = {k: {v for v, w in d.items() if len(w) >= 2} for k, d in seen.items()}
def evidence(t, u):
    a, b = VEH.get((t['lic'], t['sp'])), VEH.get((u['lic'], u['sp']))
    if not a or not b: return 'not recorded: ' + ' and '.join(str(int(x['lic'][3:])) for x, v in ((t, a), (u, b)) if not v)
    return 'recorded 23 Dec 2026: the same vehicle ' + ', '.join(sorted(a & b)) if a & b else 'recorded 23 Dec 2026: two vehicles'
inn, out = collections.defaultdict(list), collections.defaultdict(list)
for L, tr in T.items():
    if L == '901': continue
    for t in tr:
        inn[(t['to'], t['arr'])].append((L, t))
        if 720 <= t['dep'] < 1200: out[(t['fr'], t['dep'])].append((L, t))
D = lambda a, b: True
P = [('072', '088', 'Mírové náměstí', D, 'typed', '72 + 88', ''), ('088', '072', 'Divadlo', D, 'typed', '72 + 88', ''),
 ('079', '079', 'Kojetice', D, 'typed', '79 (one round)', ''), ('071', '071', 'Vozovna DP', D, 'typed', '71 (same number, leaves in the minute it comes)', ''),
 ('074', '075', 'Všebořice obchodní centrum', D, 'typed', '74 + 75 (everyone gets off)', ''), ('075', '074', 'Všebořice obchodní centrum', D, 'typed', '74 + 75 (everyone gets off)', ''),
 ('070', '084', 'Mírové náměstí', D, 'dropped (going home)', '70', 'the 16:03 and the 18:28 from Mojžíř: the trolleybus goes home; a line every 480 beside 70 and 84, one trolleybus more'),
 ('071', '084', 'Mírové náměstí', D, 'dropped (going home)', '84', 'once, in the evening'), ('080', '084', 'Mírové náměstí', D, 'dropped (going home)', '84', 'in the evening'),
 ('086', '078', 'Bukov rondel', D, 'dropped (going home)', '86, 78', '')]
GAP = {('074', '075'): 1, ('075', '074'): 1}
rows = []; ui, uo = set(), set()
for a, b, place, ok, st, where, takes in P:
    for (stop, m), oo in sorted(out.items(), key=lambda x: x[0][1]):
        if s(stop) != place: continue
        for M, u in oo:
            if M != b or (M, u['sp']) in uo: continue
            for L, t in inn.get((stop, m - GAP.get((a, b), 0)), []):
                if L == a and t is not u and (L, t['sp']) not in ui and ok(t, u):
                    ui.add((L, t['sp'])); uo.add((M, u['sp'])); rows.append((t, u, stop, m, st, where, takes)); break
for (stop, m), oo in sorted(out.items(), key=lambda x: x[0][1]):
    for M, u in oo:
        if (M, u['sp']) in uo: continue
        for L, t in inn.get((stop, m), []):
            if t is not u and (L, t['sp']) not in ui:
                ui.add((L, t['sp'])); uo.add((M, u['sp'])); rows.append((t, u, stop, m, 'dropped (turn, not a run-on)', '', 'both lines end there, or a chance meeting at a busy stop')); break
allout = collections.defaultdict(list)
for L, tr in T.items():
    for t in tr: allout[(t['fr'], t['dep'])].append(L)
def day(t, u, stop):
    """how often the two licences meet so at this stop over the whole workday"""
    g = u['dep'] - t['arr']; A, B = t['lic'][3:], u['lic'][3:]
    return sum(1 for x in T[A] if x['to'] == stop and B in allout.get((stop, x['arr'] + g), []))
rows.sort(key=lambda r: (r[3], r[0]['lic'], r[0]['sp']))
with open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8') as f:
    f.write('licence1\ttrip1\tlicence2\ttrip2\tplace\tarrival\tdeparture\tmark\tline_or_card\tside_effect\tlinks_per_workday\tevidence\tfrom1\tto2\n')
    for t, u, stop, m, st, where, takes in rows:
        f.write('\t'.join([t['lic'], str(t['sp']), u['lic'], str(u['sp']), stop, hm(t['arr']), hm(u['dep']), st, where, takes, str(day(t, u, stop)), evidence(t, u), f"{t['fr']} {hm(t['dep'])}", f"{u['to']} {hm(u['arr'])}"]) + '\n')
print(len(rows), dict(collections.Counter(r[4] for r in rows)))
for r in rows:
    if r[4] != 'typed' or r[5].startswith('72'): print(' ', hm(r[3]), r[0]['lic'][3:], '->', r[1]['lic'][3:], s(r[2]), '|', s(r[0]['fr']), '>', s(r[1]['to']), '|', r[4], '|', evidence(r[0], r[1]))
