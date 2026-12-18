"""Timing points at the real hubs (owner, 4 Dec 2026: "use the 'anything timed' rule to just find the real hubs (not random
dependencies) ... if we picked hub, all lines should be timed for there to be a chance for them to meet"): the hubs are in
data/derived/transfer_plan_2026-12-03/hubs.json (a bus waits there on the timetable and another guaranteed line meets it in 3+
afternoon hours); at each, every bus line of its guaranteed connections (transfers.json) gets a timed row at its real minute.
Replaced the earlier rule below.
(earlier:) Timing points only where a bus waits (owner, 3 Dec 2026: "The waiting one should only count. Aka at least one line is
waiting (different arrival / departure)"): a regional line gets a timed row at a guaranteed-connection stop only if it waits
there (arrival before departure) on at least half its trips 13:00-19:00 (data/derived/transfer_plan_2026-12-03/
waiting_stops.json). Every other timed_stops entry is removed. Built lines and the Prague bus sheet's lines are never changed
here: they are listed for the owner (406 at Ostředek / Divišov is kept as set by hand).
usage: python 08a_waiting_timed.py [--dry]"""
import collections, csv, io, json, os, sys, zipfile
from common import HOME
D = os.path.join(HOME, 'data', 'derived', 'transfer_plan_2026-12-03')
HUBS = json.load(open(os.path.join(D, 'hubs.json'), encoding='utf-8'))['hubs']
TRF = json.load(open(os.path.join(D, 'transfers.json'), encoding='utf-8'))
K = {g: {l: {} for l, v in TRF[g]['lines'].items() if v['mode'] == 'bus'} for g in HUBS}
SH = json.load(open(os.path.join(HOME, 'config.json'), encoding='utf-8')); OB = [o['id'] for o in SH['oblasti']]
H = {o: json.load(open(os.path.join(HOME, 'oblasti', o, 'lines.json'), encoding='utf-8')) for o in OB}
C = {o: json.load(open(os.path.join(HOME, 'oblasti', o, 'data', 'derived', 'line_class.json'), encoding='utf-8')) for o in OB}
TR = {}
for o in OB:
    for L, tr in json.load(open(os.path.join(HOME, 'oblasti', o, 'data', 'derived', 'trips.json'), encoding='utf-8')).items():
        for t in tr: TR[t['tid']] = (o, L, t)
BUILT = {'pid-benesovsko': None}
built = set()
try:
    B = json.load(open(os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-timetable/data/built.json'), encoding='utf-8'))['sheets']
    for slug, s in B.items():
        if slug.startswith('pid-'): built |= {m['label'] for m in s.get('lines', {}).values()}
except OSError: pass
prague = set()
for kind in ('through', 'pooled', 'interleaved'):
    for a, v in json.load(open(os.path.join(os.path.dirname(HOME), SH['praha_bus']['state']), encoding='utf-8'))['regional'][kind].items():
        prague |= set(v) | {a}
z = zipfile.ZipFile(os.path.join(HOME, SH['gtfs']['zip'])); rd = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8-sig'))
stops = {r['stop_id']: r['stop_name'] for r in rd('stops.txt')}
def tm(s): h, m = s.split(':')[:2]; return int(h) * 60 + int(m)
names = collections.defaultdict(collections.Counter)      # (gtfs stop, oblast, key) -> sheet stop name
for r in rd('stop_times.txt'):
    g = stops.get(r['stop_id'])
    if g not in K or r['trip_id'] not in TR: continue
    o, L, t = TR[r['trip_id']]; lab = C[o][L].get('label', L)
    if not any(lab == x or (x.startswith('MHD ') and lab.startswith('MHD ') and lab.endswith(' ' + x[4:])) for x in K[g]): continue
    d = tm(r['departure_time'])
    for s, x in zip(t['stops'], t['times']):
        if x == d: names[(g, o, L)][s] += 1; break
want = collections.defaultdict(set); held = []
for (g, o, L), ns in names.items():
    lab = C[o][L].get('label', L)
    # owner, 3 Dec 2026: "you can do all hold back, just mark as changed because of this": built lines are timed too and go on
    # the sheet's in-game change list
    if lab in built and lab != '406': held.append((g, lab, 'built: on the change list'))
    if lab in prague: held.append((g, lab, 'Prague bus sheet')); continue
    if L in H[o]['lines']: want[(o, L)].add(ns.most_common(1)[0][0])
added = removed = 0
for o in OB:
    for L, x in H[o]['lines'].items():
        # lines.json timed_stops_keep (west fix 2, 18 Dec 2026): a hub a joint line of this card passes although the card's own line
        # has no guaranteed connection there (304 + 404 Kralovice at Rakovník)
        old = set(x.get('timed_stops', [])); new = want.get((o, L), set()) | set(x.get('timed_stops_keep', []))
        removed += len(old - new); added += len(new - old)
        for s in new:
            if s not in x['core']: x['core'].append(s)   # route order is only needed for the reading; the knot is computed anyway
        if new:
            x['timed_stops'] = sorted(new)
            x['timed_stops_why'] = 'Owner, 4 Dec 2026: a hub (buses meet there on purpose); every line of its guaranteed connections is timed at its real minute.'
        else:
            x.pop('timed_stops', None); x.pop('timed_stops_why', None)
print('timed line-stop pairs:', sum(len(v) for v in want.values()), '| added', added, '| removed', removed)
print('held back:', sorted(set(held)))
if '--dry' not in sys.argv:
    for o in OB: json.dump(H[o], open(os.path.join(HOME, 'oblasti', o, 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
