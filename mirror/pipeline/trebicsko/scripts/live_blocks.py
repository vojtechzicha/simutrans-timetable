"""What each bus did on Tue 24 Nov 2026, from the Kraj Vysočina live map (mapavdv.kr-vysocina.cz) polled by the Pelhřimov session that day
(../pelhrimov/data/raw/live/2026-11-24/points: every vehicle on the map, about once a minute, with its licence and the trip's last stop;
the map's point id stays with the vehicle when it changes line). Read only; nothing is written into the Pelhřimov folder.
Each run of one licence and one last stop is matched to the trip of that day (the versions valid on 24 Nov, the timetable before 13 Dec) that
ends there and overlaps the run most, in order: a trip must start after the vehicle's previous trip ended. Runs that match no trip are kept
as text. Only lines of this sheet and the lines they meet (licences 764, 795, 796, 790, 791, 846) are read.
-> data/derived/live_2026-11-24.json: {vehicle id: [[licence, trip, dep, arr, from, to] or [licence, None, first seen, last seen, '', last stop]]}
   and the line changes 12:00-19:30 at one stop within 45 min, listed at the end of the run.
The regional timetables of this sheet are the same on 24 Nov and 15 Dec except a few minutes on 421, 422, 452, 454 and 938 (checked by
comparing the two days' trips); the town lines of Třebíč are not on the map.  python3 -I -X utf8 scripts/live_blocks.py"""
import gzip, os, re, sys, json, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib
PTS = os.path.join(PIPE, 'pelhrimov', 'data', 'raw', 'live', '2026-11-24', 'points')
D = lib.day('2026-11-24'); outer = lib.jdf_open(lib.rel(lib.CONFIG['jdf']['zip'])); hm = lambda m: '%d:%02d' % (m // 60, m % 60)
runs = collections.defaultdict(list)
for f in sorted(os.listdir(PTS)):
    d = json.load(gzip.open(os.path.join(PTS, f))); t = int(d['fetched'][11:13]) * 60 + int(d['fetched'][14:16])
    for p in d['points']:
        if p['text'][:3] not in ('764', '795', '796', '790', '791', '846'): continue
        r = runs[p['id']]
        if r and r[-1][0] == p['text'] and r[-1][1] == p['finalStopName']: r[-1][3] = t
        else: r.append([p['text'], p['finalStopName'], t, t])
# the trips of 24 Nov of every licence seen (the version valid that day)
import zipfile, io, csv, datetime
lics = {r[0] for rr in runs.values() for r in rr}; vers = collections.defaultdict(list)
for n in outer.namelist():
    try: inner = zipfile.ZipFile(io.BytesIO(outer.read(n)))
    except zipfile.BadZipFile: continue
    ln = [x for x in inner.namelist() if x.lower().startswith('linky')]
    if not ln: continue
    for r in csv.reader(io.StringIO(inner.read(ln[0]).decode('cp1250').replace(';\r\n', '\n').replace(';\n', '\n'))):
        if r and r[0] in lics:
            ds = [datetime.datetime.strptime(x, '%d%m%Y').date() for x in r[3:] if re.fullmatch(r'\d{8}', x)]
            vers[r[0]].append(dict(inner=n, lic=r[0], name=r[1], valid_from=ds[0].isoformat(), valid_to=ds[1].isoformat(), diversion=len(r) > 5 and r[5] == '1'))
TR = {}
for lic, vs in vers.items():
    v = lib.pick_version(vs, D)
    if not v: continue
    tb = lib.jdf_tables(outer, v['inner']); tb['Caskody'] = [r for r in tb['Caskody'] if len(r) >= 7 and re.fullmatch(r'\d{8}', r[5])]
    TR[lic] = [(t['sp'], t['dep'], t['arr'], lib.nm(t['fr']), lib.nm(t['to'])) for t in lib.tramlib.jdf_trips(tb, D)]
def norm(s): return lib.nm(s.replace(',,', ',')) if s else None
out = {}
for vid, rr in runs.items():
    seq, last = [], -10
    for lic, fn, t0, t1 in rr:
        F = norm(fn); best = None
        for sp, dep, arr, fr, to in TR.get(lic, []):
            if dep < last - 2: continue
            ov = min(t1, arr) - max(t0, dep - 2)
            if ov < 0 or (F and not (to == F or F in to or to in F)): continue
            if best is None or ov > best[0]: best = (ov, [lic, sp, dep, arr, fr, to])
        if best:
            if not seq or seq[-1][:2] != best[1][:2]: seq.append(best[1]); last = best[1][3]
        else: seq.append([lic, None, t0, t1, '', F or ''])
    out[vid] = seq
json.dump(out, open(lib.dpath('live_2026-11-24.json'), 'w', encoding='utf-8'), ensure_ascii=False)
P = collections.defaultdict(list)
for vid, seq in out.items():
    ok = [x for x in seq if x[1] is not None]
    for a, b in zip(ok, ok[1:]):
        if a[0] != b[0] and 0 <= b[2] - a[3] <= 45 and 720 <= a[3] <= 1170 and a[5].split(', ')[0] == b[4].split(', ')[0]:
            P[(a[0], b[0], a[5])].append(f'{hm(a[3])}>{hm(b[2])} ({vid})')
print(len(out), 'vehicles;', sum(len(v) for v in out.values()), 'trips. Line changes 12:00-19:30 at one stop:')
for k, v in sorted(P.items(), key=lambda kv: (-len(kv[1]), kv[0])):
    print(f'  {k[0]} -> {k[1]} at {k[2]}: {len(v)}  ' + ', '.join(v))
