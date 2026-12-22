"""JDF export -> derived/trips.json, versions.json, line_class.json: the shared odis-regional-hko/scripts/02_timetable.py, run on this
sheet with the Pardubicko reader (the Svitavsko reader, extended), copied unchanged:
- a stop listed twice in a row on one trip (a terminal's arrival and departure rows, or a detour the trip does not make, which leaves
  both tariff rows of its turning stop at the same minute) is kept once; the count is printed as 'double rows';
- a trip that crosses the border (a stop named CLO or ZOLL: the coach 000273 Charkov - Pardubice, two days on the road) is put in its
  tariff order (kilometres up), its clock times made to run on past each midnight, and cut to its part in Czechia: the stops whose
  country (Zastavky) is CZ, customs points left out (CLO is not a stop: rules/bus-sheets.md "Coaches"). Its times then start on the day it
  enters or leaves Czechia.
Where two versions of a licence are valid on the same dates, config.jdf.prefer_inner names the one to read (650614).
Every other trip's running order is checked against the tariff order (the shared reader sorts a trip's stops by time alone): on this
export none is out of order.
Then the scope check: every licence of scope.json, its version valid on the service day, its trip count. A licence the dry run counted on an
earlier day (its `day` field) is reported with what it has on the service day (the Orlickoústecko check, extended: it may still run).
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

# two lines the shared step does not give as the sheet needs them (config.jdf.late, config.jdf.other_day):
# - late: a licence whose timetable from 13 Dec is only in a later export (780853, export of 22 Dec 2026): the named version, read by the same reader;
# - other_day: a line whose trips differ between workdays, read on a workday of the more frequent variant (780449: Mon, Thu, Fri against Tue, Wed).
import json
T_ = lib.load('trips.json'); V_ = lib.load('versions.json'); C_ = lib.load('line_class.json'); D_ = lib.day(lib.CONFIG['vehicle_day'])
def put(lic, area, name, v, tr, L):
    for t in tr: t['lic'] = lic
    T_[L] = sorted(tr, key=lambda t: t['dep']); V_['chosen'][lic] = dict(v, area=area, trips=len(tr)); dp = [t['dep'] for t in T_[L]]
    C_[L] = dict(cls='afternoon' if any(780 <= x < 1140 for x in dp) else 'day', lics=[lic], areas=[area], name=name, traction='A', trips=len(tr), first=lib.hm(dp[0]), last=lib.hm(dp[-1]),
                 afternoon=sum(1 for x in dp if 780 <= x < 1140))
iso = lambda x: f'{x[4:]}-{x[2:4]}-{x[:2]}'
for lic, x in lib.CONFIG['jdf'].get('late', {}).items():
    tb = lib.jdf_tables(lib.jdf_open(lib.rel(x['zip'])), x['inner']); ln = next(r for r in tb['Linky'] if r[0] == lic); a, b = iso(ln[13]), iso(ln[14])
    assert lib.day(a) <= D_ <= lib.day(b), (lic, a, b)
    tr = jdf_trips(tb, D_); L = lib.CONFIG['jdf']['line_numbers'].get(lic, lic[-3:])
    put(lic, x['area'], ln[1], dict(inner=x['inner'], lic=lic, name=ln[1], valid_from=a, valid_to=b, diversion=ln[5] == '1', export=x['zip'].split('/')[-2]), tr, L)
    print(lic, 'from the export of', x['zip'].split('/')[-2], a, '–', b, [(t['sp'], lib.hm(t['dep']), t['fr'], t['to'], lib.hm(t['arr'])) for t in tr])
for lic, d_ in lib.CONFIG['jdf'].get('other_day', {}).items():
    v = V_['chosen'][lic]; tr = jdf_trips(lib.jdf_tables(lib.jdf_open(lib.rel(lib.CONFIG['jdf']['zip'])), v['inner']), lib.day(d_)); L = lic[-3:]
    assert v['valid_from'] <= d_ <= v['valid_to']
    put(lic, v['area'], v['name'], dict({k: q for k, q in v.items() if k not in ('area', 'trips')}, read_on=d_), tr, L); print(lic, 'read on', d_, [(t['sp'], lib.hm(t['dep']), t['fr'], t['to'], lib.hm(t['arr'])) for t in tr])
lib.save('trips.json', T_); lib.save('versions.json', V_); lib.save('line_class.json', C_)

# the sheet's scope: every line of scope.json, its trips on the day as counted there
import json
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8')); C = lib.load('line_class.json'); V = lib.load('versions.json')['chosen']
bad = []; other_day = []
for x in sc['lines']:
    if x['day'] != sc['service_day']:
        # counted on an older day in the dry run: say whether the licence has a version and trips on the service day
        for lic in x['lic']: other_day.append((lic, x['day'], V[lic]['trips'] if V.get(lic) else 'no version'))
        continue
    for lic in x['lic']:
        v = V.get(lic)
        if not v or v['trips'] != x['trips'] and len(x['lic']) == 1: bad.append((lic, x['trips'], v and v['trips']))
        if v and not (v['valid_from'] <= sc['service_day'] <= v['valid_to']): bad.append((lic, 'not valid on the day', v['valid_from'], v['valid_to']))
    if len(x['lic']) > 1 and sum(V[l]['trips'] for l in x['lic'] if V.get(l)) != x['trips']: bad.append((x['lic'], x['trips'], [V.get(l, {}).get('trips') for l in x['lic']]))
print('scope check:', len(sc['lines']), 'lines,', 'all versions valid on', sc['service_day'], 'and trip counts equal' if not bad else bad,
      '; counted on another day in the dry run (licence, day, trips on the service day):', other_day,
      '; partners of other sheets:', [(x['lic'][0], x['partner']) for x in sc['lines'] if x.get('partner')])
