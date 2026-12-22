"""The buses of every other licence at the stops where this page says something about them -> data/derived/other_buses.json {stop: {licence: [minutes 13:00-19:00]}}.
The stops: those our own lines serve but not between 13:00 and 19:00 (Left out: "no bus between 13:00 and 19:00"), and config.other_kraj (stops only a line of Olomoucký kraj serves then).
Reads all licences of the national export, bus and town (the shared 02_timetable reads only our own), on the timetable day by the shared version rule.
Run with -I (the export is untrusted data), after 02c:  python3 -I -X utf8 scripts/02d_other_buses.py"""
import collections, csv, datetime, io, os, re, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib
name = lambda z: lib.AL(lib.nm(z)); aft = lambda m: 780 <= m < 1140
T = lib.load('trips.json'); own = {c for x in lib.load('line_class.json').values() for c in x['lics']}; raw = collections.defaultdict(set); served = set()
for tr in T.values():
    for t in tr:
        for z, m in zip(t['stops'], t['times']):
            raw[name(z)].add(z)
            if aft(m): served.add(name(z))
want = {z for z in raw if z not in served} | {z for v in lib.CONFIG['other_kraj'].values() for z in v}
towns = {z.split(',')[0] for z in want} | {r.split(',')[0] for z in want for r in raw.get(z, ())}
rows = lambda b: csv.reader(io.StringIO(b.decode('cp1250').replace(';\r\n', '\n').replace(';\n', '\n'))); vers = collections.defaultdict(list); outer = []
for zi, f in enumerate(('JDF_bus.zip', 'JDF_mestske.zip')):
    o = lib.jdf_open(os.path.join(os.path.dirname(lib.rel(lib.CONFIG['jdf']['zip'])), f)); outer.append(o)
    for n in o.namelist():
        try: inner = zipfile.ZipFile(io.BytesIO(o.read(n)))
        except zipfile.BadZipFile: continue
        g = {x.lower().split('.')[0]: x for x in inner.namelist()}
        if 'linky' not in g or 'zastavky' not in g or not any(len(r) > 1 and r[1].split(',')[0].strip() in towns for r in rows(inner.read(g['zastavky']))): continue
        for r in rows(inner.read(g['linky'])):
            if not r or r[0] in own: continue
            ds = [datetime.datetime.strptime(x, '%d%m%Y').date().isoformat() for x in r[3:] if re.fullmatch(r'\d{8}', x)]
            vers[r[0]].append(dict(inner=n, lic=r[0], valid_from=ds[0], valid_to=ds[1], diversion=len(r) > 5 and r[5] == '1', zip=zi))
d = lib.day(lib.CONFIG['vehicle_day']); out = {z: {} for z in sorted(want)}; n = 0
for c, vs in sorted(vers.items()):
    v = lib.pick_version(vs, d)
    if not v: continue
    tb = lib.jdf_tables(outer[v['zip']], v['inner']); tb['Caskody'] = [r for r in tb['Caskody'] if len(r) >= 7 and re.fullmatch(r'\d{8}', r[5])]; n += 1
    for t in lib.jdf_trips(tb, d):
        for z, m in zip(t['stops'], t['times']):
            if aft(m) and name(z) in out: out[name(z)].setdefault(c, []).append(m)
lib.save('other_buses.json', {z: {c: sorted(set(m)) for c, m in x.items()} for z, x in out.items()})
print(n, 'other licences read;', len(want), 'stops,', sum(1 for x in out.values() if x), 'with a bus of another licence between 13:00 and 19:00')
