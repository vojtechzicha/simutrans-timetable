"""Lines with no trip on Tue 15 Dec 2026 that still belong on the sheet, read on a day they run -> added to derived/trips.json and
line_class.json after the shared 02_timetable (which reads only the timetable day).
- 850152 coach Krnov – Bruntál – Olomouc – Brno (Zdeněk Jelínek): from 13 Dec 2026 it runs Mon, Thu and Fri (and back on Sunday),
  not on Tuesday; read on Thu 17 Dec 2026. A coach with more than one stop in Czechia is on a sheet (owner, 11 Dec 2026).
- 853907 (907) and 852824 (824) have, beside the regular version, a diversion version valid as long (13 Dec 2026 – 11 Dec 2027). A long diversion is modelled as
  run (kb/rules/bus-sheets.md), so those are read. Seen on the live map on 22 Dec 2026, 17:06: 907/26 ran from Mnichov, Rákosí straight to Dřevokombinát, past both rozcestí stops.
Run with -I (the export is untrusted data):  python3 -I -X utf8 scripts/02b_other_days.py"""
import os, sys, re, datetime, csv, io, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib
OTHER = {'850152': '2026-12-17'}
outer = lib.jdf_open(lib.rel(lib.CONFIG['jdf']['zip']))
T = lib.load('trips.json'); C = lib.load('line_class.json'); V = lib.load('versions.json')
DIVERSION = ('853907', '852824')
for code, ds in list(OTHER.items()) + [(c, lib.CONFIG['vehicle_day']) for c in DIVERSION]:
    d = datetime.date.fromisoformat(ds); vs = [v for v in V['all'] if v['lic'] == code]
    if code in DIVERSION: vs = [v for v in vs if v['diversion'] and v['valid_to'] >= '2027-01-01']; assert len(vs) == 1, (code, vs)
    v = lib.pick_version(vs, d); assert v, (code, ds)
    tb = lib.jdf_tables(outer, v['inner']); tb['Caskody'] = [r for r in tb['Caskody'] if len(r) >= 7 and re.fullmatch(r'\d{8}', r[5])]
    tr = lib.jdf_trips(tb, d)
    for t in tr: t['lic'] = code
    if code in OTHER:
        for t in tr: t['day'] = ds
    L = code[-3:]; T[L] = sorted(tr, key=lambda t: t['dep']); deps = [t['dep'] for t in tr]
    C[L] = dict(cls='afternoon' if any(780 <= x < 1140 for x in deps) else 'day', lics=[code], areas=[lib.CONFIG['jdf']['extra_lics'][code]] if code in OTHER else C[L]['areas'], name=v['name'],
                traction='A', trips=len(tr), first=lib.hm(min(deps)), last=lib.hm(max(deps)), afternoon=sum(1 for x in deps if 780 <= x < 1140), **({'day': ds} if code in OTHER else {}))
    V['chosen'][code] = dict(v, area=C[L]['areas'][0], trips=len(tr), **({'day': ds} if code in OTHER else {}))
    print(code, 'read on', ds, v['valid_from'], '-', v['valid_to'], 'diversion' if v['diversion'] else '', len(tr), 'trips')
lib.save('trips.json', T); lib.save('line_class.json', C); lib.save('versions.json', V)
