"""JDF export -> derived/trips.json, versions.json, line_class.json: the shared odis-regional-hko/scripts/02_timetable.py, run on this
sheet with one addition: a stop listed twice in a row on one trip (121 trips: a detour the trip does not make leaves both tariff rows of
its turning stop, at the same minute) is kept once. The trips' running order is also checked against the tariff order (the shared reader
sorts a trip's stops by time alone); on this export nothing is out of order and no two stops share a minute.
Then the scope check: every licence of scope.json, its version valid on the service day, its trip count.
Run:  python3 -I -X utf8 scripts/02_timetable.py      (-I: the export is untrusted data)"""
import os, sys, runpy, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
sys.path.insert(0, HKO); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib

FIXED = collections.Counter()
def jdf_trips(tables, d):
    trips = lib.tramlib.jdf_trips(tables, d)             # which trips run on the day: the shared rule
    zast = {r[0]: ','.join(x for x in r[1:4] if x) for r in tables['Zastavky']}
    mins = lib.tramlib._mins; raw = collections.defaultdict(list)
    for r in tables['Zasspoje']:
        ia, idp = (10, 11) if len(r) >= 15 else (9, 10) if len(r) >= 12 else (8, 9)
        a, dp = mins(r[ia]), mins(r[idp]); t = dp if dp is not None else a
        if t is None: continue
        raw[r[1]].append((int(r[2]), zast[r[3]], a if a is not None else t, t))
    for tr in trips:
        st = raw[str(tr['sp'])]
        ts = [x[3] for x in st]
        if max(ts) >= 1320 and min(ts) < 240: st = [(n, s, a + (1440 if a < 240 else 0), t + (1440 if t < 240 else 0)) for n, s, a, t in st]; FIXED['past midnight'] += 1
        st = sorted(st)                                  # tariff order
        up = sum((y[3] > x[3]) - (y[3] < x[3]) for x, y in zip(st, st[1:]))
        assert up != 0, (tr['sp'], st)
        st.sort(key=lambda x: (x[3], x[0] if up > 0 else -x[0]))
        # the order must be the tariff order or its exact reverse, or the trip's times contradict the stop list
        nums = [x[0] for x in st]
        if nums != sorted(nums, reverse=up < 0): FIXED['not in tariff order'] += 1; print('  trip', tr['sp'], 'is not in tariff order', nums)
        new = [x[1] for x in st]
        if new != tr['stops']: FIXED['trips re-ordered'] += 1
        tr.update(stops=new, times=[x[3] for x in st], fr=new[0], to=new[-1], dep=st[0][3], arr=st[-1][2])
        # a stop twice in a row (a terminal's arrival and departure rows): keep one
        k = [i for i in range(len(new)) if i == 0 or new[i] != new[i - 1]]
        if len(k) != len(new): tr.update(stops=[new[i] for i in k], times=[tr['times'][i] for i in k]); FIXED['double rows'] += 1
    return trips
lib.jdf_trips = jdf_trips
runpy.run_path(os.path.join(HKO, '02_timetable.py'), run_name='__main__')
# lines that do not run on the service day (scope.json other_days {date: [trip numbers]}): the named trips of those days are added to the derived files
import json, re
def other_days():
    sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8')); T = lib.load('trips.json'); C = lib.load('line_class.json'); V = lib.load('versions.json')
    outer = lib.jdf_open(lib.rel(lib.CONFIG['jdf']['zip'])); LN = lib.CONFIG['jdf']['line_numbers']
    for x in sc['lines']:
        if not x.get('other_days'): continue
        lic = x['lic'][0]; L = LN.get(lic, lic[-3:]); got = []
        for d, sps in x['other_days'].items():
            v = lib.pick_version([z for z in V['all'] if z['lic'] == lic], lib.day(d)); tb = lib.jdf_tables(outer, v['inner'])
            tb['Caskody'] = [r for r in tb['Caskody'] if len(r) >= 7 and re.fullmatch(r'\d{8}', r[5])]
            tb['Pevnykod'] = [[r[0], '7'] + list(r[2:]) if r[1] == '+' else r for r in tb['Pevnykod']]      # '+' = Sundays and holidays; the shared reader knows only 7
            new = [dict(t, lic=lic, day=d) for t in jdf_trips(tb, lib.day(d)) if t['sp'] in sps]
            assert [t['sp'] for t in new] == sorted(sps), (lic, d, sps, [t['sp'] for t in new]); got += new
        got.sort(key=lambda t: t['dep']); T[L] = got; V['chosen'][lic] = dict(v, area=lib.CONFIG['jdf']['extra_lics'][lic], trips=len(got))
        C[L] = dict(C[L], cls='afternoon', trips=len(got), first=lib.hm(got[0]['dep']), last=lib.hm(got[-1]['dep']), afternoon=len(got))
        print('other days:', lic, [(t['day'], t['sp'], t['fr'], lib.hm(t['dep']), t['to'], lib.hm(t['arr'])) for t in got])
    for n, o in (('trips.json', T), ('line_class.json', C), ('versions.json', V)): lib.save(n, o)
other_days()
print('local fixes:', dict(FIXED))

# the sheet's scope: every line of scope.json, its trips on the day as counted there
import json
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8')); C = lib.load('line_class.json'); V = lib.load('versions.json')['chosen']
bad = []
for x in sc['lines']:
    for lic in x['lic']:
        v = V.get(lic)
        if not v or v['trips'] != x['trips']: bad.append((lic, x['trips'], v and v['trips']))
        if v and not (v['valid_from'] <= sc['service_day'] <= v['valid_to']): bad.append((lic, 'not valid on the day', v['valid_from'], v['valid_to']))
print('scope check:', len(sc['lines']), 'lines,', 'all versions valid on', sc['service_day'], 'and trip counts equal' if not bad else bad)
