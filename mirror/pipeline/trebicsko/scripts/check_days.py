"""Which trips of Tue 15 Dec 2026 do not run every workday of that week (Mon 14 - Fri 18 Dec)?  python3 -I -X utf8 scripts/check_days.py
A trip that runs on the Tuesday only (or not on some other workday) is not an every-workday trip; the design must not stand on it.
Reads the export with the sheet's own version rule (each day's version), compares (licence, trip) sets; also prints the trip the local
reader may put in another stop order than the shared reader (two stops at one minute; the 're-ordered' count of 02_timetable)."""
import os, sys, json, re, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib
V = lib.load('versions.json'); T = lib.load('trips.json'); outer = lib.jdf_open(lib.rel(lib.CONFIG['jdf']['zip']))
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
def day_trips(d):
    out = {}
    for lic in V['chosen']:
        v = lib.pick_version([x for x in V['all'] if x['lic'] == lic], lib.day(d))
        if not v: continue
        tb = lib.jdf_tables(outer, v['inner']); tb['Caskody'] = [r for r in tb['Caskody'] if len(r) >= 7 and re.fullmatch(r'\d{8}', r[5])]
        for t in lib.tramlib.jdf_trips(tb, lib.day(d)): out[(lic, t['sp'])] = (t['dep'], lib.nm(t['fr']), lib.nm(t['to']), v['inner'])
    return out
days = {d: day_trips(d) for d in ('2026-12-14', '2026-12-15', '2026-12-16', '2026-12-17', '2026-12-18')}
tue = days['2026-12-15']
bad = collections.defaultdict(list)
for k, (dep, fr, to, inner) in sorted(tue.items(), key=lambda kv: kv[1][0]):
    miss = [d[8:] for d, x in days.items() if k not in x]
    if miss: bad[k[0]].append(f"{k[1]} {hm(dep)} {fr} > {to} (not on {', '.join(miss)} Dec)")
print('Tuesday trips that do not run every workday 14-18 Dec:', sum(len(v) for v in bad.values()))
for lic, v in sorted(bad.items()):
    for x in v: print(' ', lic, x)
other = collections.Counter(k[0] for d, x in days.items() if d != '2026-12-15' for k in x if k not in tue)
print('trips on other workdays of the week that the Tuesday lacks, per licence:', dict(other))
# trips with two stops at one minute (the shared reader sorts by time alone, so their order may differ from the tariff order; 02_timetable
# keeps the tariff order and counts such a trip as 're-ordered')
for lic, v in V['chosen'].items():
    tb = lib.jdf_tables(outer, v['inner']); tb['Caskody'] = [r for r in tb['Caskody'] if len(r) >= 7 and re.fullmatch(r'\d{8}', r[5])]
    shared = lib.tramlib.jdf_trips(tb, lib.day('2026-12-15'))
    for t in shared:
        st, ts = t['stops'], t['times']
        if any(b < a for a, b in zip(ts, ts[1:])) or len(set(ts)) < len(ts) and any(st[i] != st[i + 1] and ts[i] == ts[i + 1] for i in range(len(ts) - 1)):
            print('same minute or out of order:', lic, t['sp'], hm(t['dep']), [(lib.nm(st[i]), hm(ts[i])) for i in range(len(ts) - 1) if ts[i] >= ts[i + 1] and st[i] != st[i + 1]])
