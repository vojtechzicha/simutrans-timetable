"""JDF export -> derived/trips.json, versions.json, line_class.json: the shared odis-regional-hko/scripts/02_timetable.py, run on this
sheet with one addition: a stop listed twice in a row on one trip (71 trips: a detour the trip does not make leaves both tariff rows of
its turning stop, at the same minute) is kept once. The trips' running order is also checked against the tariff order (the shared reader
sorts a trip's stops by time alone); on this export nothing is out of order and no two stops share a minute.
Then the scope check: every licence of scope.json, its version valid on the service day, its trip count. A licence the dry run counted on an
earlier day (its `day` field) must have no version on the service day: it ended before it (700917 and 700968 end on 12 Dec 2026).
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
print('local fixes:', dict(FIXED))
# the town line's JDF name has a typo ("Ústí nad Orlící"); the name on the card is corrected
import json as _j
_p = os.path.join(ROOT, 'data', 'derived', 'line_class.json'); _c = _j.load(open(_p, encoding='utf-8'))
if '705100' in _c: _c['705100']['name'] = _c['705100']['name'].replace('Orlící', 'Orlicí'); _j.dump(_c, open(_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# the sheet's scope: every line of scope.json, its trips on the day as counted there
import json
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8')); C = lib.load('line_class.json'); V = lib.load('versions.json')['chosen']
bad = []; ended = []
for x in sc['lines']:
    if x['day'] != sc['service_day']:
        # counted on an older day in the dry run: the licence must have no version on the service day (it ended before it)
        for lic in x['lic']:
            if V.get(lic): bad.append((lic, 'runs on the day although the dry run counted it on', x['day']))
            else: ended.append(lic)
        continue
    for lic in x['lic']:
        v = V.get(lic)
        if not v or v['trips'] != x['trips']: bad.append((lic, x['trips'], v and v['trips']))
        if v and not (v['valid_from'] <= sc['service_day'] <= v['valid_to']): bad.append((lic, 'not valid on the day', v['valid_from'], v['valid_to']))
print('scope check:', len(sc['lines']), 'lines,', 'all versions valid on', sc['service_day'], 'and trip counts equal' if not bad else bad,
      '; no version on the day (ended before it):', ended, '; partners of other sheets:', [(x['lic'][0], x['partner']) for x in sc['lines'] if x.get('partner')])
