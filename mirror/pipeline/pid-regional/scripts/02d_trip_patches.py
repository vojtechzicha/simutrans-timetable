"""Patches of trips.json that 02_gtfs.py does not make yet (Benešovsko 553, 18 Dec 2026; Příbramsko 523, 28 Dec 2026). Run after every 02_gtfs.py (it rewrites
trips.json), before run_oblast:   python3 -I scripts/02d_trip_patches.py <pid-regional dir>   (idempotent)
553 (Benešovsko): config.gtfs.trips_from_frozen took its trips from 2 Nov, but the export of 3 Dec holds all 15 weekday trips of
   Tue 15 Dec; two changed from 14 Dec: Jankov, Odlochovice 13:30 → 13:36 (553_281_261214) and 15:30 → 15:36 (553_282_261214). The
   two trips are set from the export (same 29 stops). 553 stays in trips_from_frozen: the 14 Dec trips are the export's only ones of the new
   timetable (the "about 2 a day" of that entry), so 02_gtfs.py writes the 2 Nov trips again and this patch is needed after every run.
523 (Příbramsko): PID's feed lacks the stop Spálené Poříčí, Hořehledy, rozcestí 1.1 of the trips to Rožmitál (between Hvížďalka and Borovno, not on
   the way back). The national export of 22 Dec (440523, valid to 20 Jul 2027) has it on all seven, 1 minute after Hvížďalka; the other times stay PID's.
   Recheck when the works timetable ends on 20 Jul 2027."""
import csv, io, json, os, sys, zipfile
H = sys.argv[1]
def path(o, n='trips.json'): return os.path.join(H, 'oblasti', o, 'data', 'derived', n)
def load(p): return json.load(open(p, encoding='utf-8'))
def save(p, d): json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# 553 from the export
CFG = load(os.path.join(H, 'config.json')); G = CFG['gtfs']
WANT = {'553_281_261214': 'benesovsko', '553_282_261214': 'benesovsko'}
z = zipfile.ZipFile(os.path.join(H, G['zip']))
st = {}
with z.open('stop_times.txt') as f:
    for r in csv.DictReader(io.TextIOWrapper(f, encoding='utf-8-sig')):
        if r['trip_id'] in WANT: st.setdefault(r['trip_id'], []).append((int(r['stop_sequence']), r['departure_time'], r['arrival_time']))
def mins(s): h, m, _ = s.split(':'); return int(h) * 60 + int(m)
T = load(path('benesovsko')); n = 0
for tid, o in WANT.items():
    seq = sorted(st[tid]); dep = mins(seq[0][1])
    cand = [t for t in T['553'] if t['tid'] == tid or (abs(t['dep'] - dep) <= 10 and len(t['stops']) == len(seq) and t['tid'].startswith('553_'))]
    assert len(cand) == 1, (tid, [(t['tid'], t['dep']) for t in cand])
    t = cand[0]; new = [mins(x[1]) for x in seq]
    if t['times'] != new or t['tid'] != tid:
        t.update(times=new, dep=new[0], arr=mins(seq[-1][2]), tid=tid); n += 1
T['553'].sort(key=lambda t: (t['dep'], t['sp']))
if n: save(path('benesovsko'), T)
print('553 trips set from the export:', n)
# 523: the stop PID's feed lacks
ST, AFTER, BEFORE = 'Spálené Poříčí, Hořehledy, rozcestí 1.1', 'Spálené Poříčí, Hvížďalka', 'Borovno'
P = load(path('pribramsko')); n = have = 0
for t in P['523']:
    s = t['stops']
    if ST in s: have += 1; continue
    i = next((i for i in range(len(s) - 1) if s[i] == AFTER and s[i + 1] == BEFORE), None)
    if i is None: continue
    s.insert(i + 1, ST); t['times'].insert(i + 1, t['times'][i] + 1); n += 1
assert n + have == sum(1 for t in P['523'] if t['to'].startswith('Rožmitál')), (n, have)
if n: save(path('pribramsko'), P)
print('523 trips given the stop Hořehledy, rozcestí 1.1:', n)
