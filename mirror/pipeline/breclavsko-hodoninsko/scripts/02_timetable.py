"""JDF export -> derived/trips.json, versions.json, line_class.json: the shared odis-regional-hko/scripts/02_timetable.py, run on this
sheet with two additions (the Svitavsko reader, extended):
- a stop listed twice in a row on one trip (a terminal's arrival and departure rows, or a detour the trip does not make, which leaves
  both tariff rows of its turning stop at the same minute) is kept once; the count is printed as 'double rows';
- a trip that crosses the border (a stop named CLO or ZOLL: the coach 000273 Charkov - Pardubice, two days on the road) is put in its
  tariff order (kilometres up), its clock times made to run on past each midnight, and cut to its part in Czechia: the stops whose
  country (Zastavky) is CZ, customs points left out (CLO is not a stop: rules/bus-sheets.md "Coaches"). Its times then start on the day it
  enters or leaves Czechia.
- a trip that only passes through another country (001910 by Holíč and Skalica) keeps its Czech stops; the others are left out.
Where two versions of a licence are valid on the same dates, config.jdf.prefer_inner names the one to read (650614).
Every other trip's running order is checked against the tariff order (the shared reader sorts a trip's stops by time alone): on this
export none is out of order.
Then the scope check: every licence of scope.json, its version valid on the service day, and each line's trip count summed over its licences.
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
    cty = {zast[r[0]]: r[5] for r in tables['Zastavky'] if len(r) > 5}
    mins = lib.tramlib._mins; raw = collections.defaultdict(list)
    for r in tables['Zasspoje']:
        ia, idp = (10, 11) if len(r) >= 15 else (9, 10) if len(r) >= 12 else (8, 9)
        a, dp = mins(r[ia]), mins(r[idp]); t = dp if dp is not None else a
        if t is None: continue
        raw[r[1]].append((int(r[2]), zast[r[3]], a if a is not None else t, t, int(r[9 if len(r) >= 15 else 8]) if (r[9 if len(r) >= 15 else 8] or '').isdigit() else None))
    for tr in trips:
        st = [x[:4] for x in raw[str(tr['sp'])]]
        if any(x[1].endswith((',CLO', ',ZOLL')) for x in st):
            # a cross-border trip: tariff order by kilometres, times run on past midnight, cut to the Czech side of the border
            km = sorted(raw[str(tr['sp'])], key=lambda x: (x[4], x[0])); out, add, last = [], 0, -1
            for n, s_, a, t, _ in km:
                if a + add < last: add += 1440
                out.append((n, s_, a + add, t + add + (1440 if t < a else 0))); last = out[-1][3]
            # the part in Czechia: the stops whose country (Zastavky field 6) is CZ, customs points left out
            out = [x for x in out if cty.get(x[1]) == 'CZ' and not x[1].endswith((',CLO', ',ZOLL'))]
            sh = (out[0][3] // 1440) * 1440; out = [(n, s_, a - sh, t - sh) for n, s_, a, t in out]
            new = [x[1] for x in out]; FIXED['cross-border trips cut to Czechia'] += 1
            tr.update(stops=new, times=[x[3] for x in out], fr=new[0], to=new[-1], dep=out[0][3], arr=out[-1][2]); continue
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
        # a trip that runs through another country on the way (001910 Hodonín - Holíč - Skalica - Strážnice, SK in the middle) keeps its
        # Czech stops only, as the cross-border coaches above: the stops whose country (Zastavky field 6) is not CZ are left out
        if any(cty.get(x) not in (None, 'CZ') for x in new):
            k = [i for i, x in enumerate(new) if cty.get(x) in (None, 'CZ') and not x.endswith((',CLO', ',ZOLL'))]
            new = [new[i] for i in k]; tm = [tr['times'][i] for i in k]
            tr.update(stops=new, times=tm, fr=new[0], to=new[-1], dep=tm[0], arr=tm[-1]); FIXED['foreign stops left out'] += 1
        # a stop twice in a row (a terminal's arrival and departure rows): keep one
        k = [i for i in range(len(new)) if i == 0 or new[i] != new[i - 1]]
        if len(k) != len(new): tr.update(stops=[new[i] for i in k], times=[tr['times'][i] for i in k]); FIXED['double rows'] += 1
    return trips
lib.jdf_trips = jdf_trips
# two versions of one licence valid on the same dates (650614: 31.zip and 9490.zip, both 13 Dec 2026 - 11 Dec 2027): the shared rule
# takes the first; config.jdf.prefer_inner names the one to use (the version whose trips run every workday)
PREF = lib.CONFIG['jdf'].get('prefer_inner', {}); _pick = lib.pick_version
def pick_version(vs, d):
    v = _pick(vs, d)
    if v and v['lic'] in PREF:
        alt = [x for x in vs if x['inner'] == PREF[v['lic']] and x['valid_from'] == v['valid_from'] and x['valid_to'] == v['valid_to']]
        if alt: FIXED['version chosen by config'] += 1; return alt[0]
    return v
lib.pick_version = pick_version
runpy.run_path(os.path.join(HKO, '02_timetable.py'), run_name='__main__')
print('local fixes:', dict(FIXED))

# the sheet's scope: every line of scope.json, its trips on the day as counted there
import json
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8')); C = lib.load('line_class.json'); V = lib.load('versions.json')['chosen']
bad = []
for x in sc['lines']:
    # one IDS JMK line is several licences (one per operator and contract): the plan counts the line's trips over all of them
    n = sum(V[lic]['trips'] for lic in x['lic'] if V.get(lic))
    if n != x['trips']: bad.append((x['lic'], x['trips'], n))
    for lic in x['lic']:
        v = V.get(lic)
        if not v: bad.append((lic, 'no version on the day'))
        elif not (v['valid_from'] <= sc['service_day'] <= v['valid_to']): bad.append((lic, 'not valid on the day', v['valid_from'], v['valid_to']))
print('scope check:', len(sc['lines']), 'lines,', 'all versions valid on', sc['service_day'], 'and trip counts equal' if not bad else bad)
