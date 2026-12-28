"""JDF export -> derived/trips.json, versions.json, line_class.json: the shared odis-regional-hko/scripts/02_timetable.py, run on this
sheet with the Zlín reader:
- the city export (JDF_mestske.zip, config.jdf.extra_zips) holds the tram licences (575001-575004, 575840), the bus export the bus licences.
  Both are read, one version rule over both (the latest "valid from" valid on the day, ties to the shortest validity);
- one licence comes from a newer bus export (config.jdf.only_inner: 576023 from the export of 25 Dec 2026, its version of 4 Jan - 26 Sep 2027); of that
  export only the inner zip named there is opened;
- a stop listed twice in a row on one trip is kept once ('double rows');
- every other trip is put in tariff order (or its exact reverse) by its times: a loop that passes a stop twice keeps both passes.
Then the scope check (every licence of scope.json, its version valid on the service day, its trip count), and last the closure in Litvínov
that the export does not know (config.closure): the tram trips are cut at Litvínov, nádraží, and their part to Citadela becomes the line NAD (the
bus that runs instead, trip numbers + 9000).
Run:  python3 -I -X utf8 scripts/02_timetable.py      (-I: the export is untrusted data)"""
import os, sys, runpy, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
sys.path.insert(0, HKO); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib

FIXED = collections.Counter(); DAYS = []
def jdf_trips(tables, d):
    trips = lib.tramlib.jdf_trips(tables, d)             # which trips run on the day: the shared rule
    if lib.CONFIG['jdf'].get('every_workday'):
        # a trip counts only if it runs on the ordinary workdays of the service day's week (Mon-Fri), at least four of five (a Mon-Thu
        # trip whose Friday twin has other minutes stays); a Tuesday-only trip or one run on fewer days is dropped and named
        wk = [d + datetime.timedelta(days=i - d.weekday()) for i in range(5)]
        runs = collections.Counter(t['sp'] for x in wk for t in lib.tramlib.jdf_trips(tables, x))
        for t in trips:
            if runs[t['sp']] < 5: DAYS.append((t['sp'], lib.tramlib.hm(t['dep']), t['fr'], runs[t['sp']]))
        trips = [t for t in trips if runs[t['sp']] >= 4]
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
# an export of which only some inner zips are read (config.jdf.only_inner {zip: {licence: inner zip}}): the reader sees no other file of it
ONLY = {lib.rel(z): v for z, v in lib.CONFIG['jdf'].get('only_inner', {}).items()}; _open = lib.jdf_open
class Part:
    def __init__(s, z, names): s.z, s.names = z, names; assert set(names) <= set(z.namelist()), names
    def namelist(s): return list(s.names)
    def read(s, n): assert n in s.names, n; return s.z.read(n)
def jdf_open(p): return Part(_open(p), sorted(ONLY[p].values())) if p in ONLY else _open(p)
lib.jdf_open = jdf_open
runpy.run_path(os.path.join(HKO, '02_timetable.py'), run_name='__main__')
print('local fixes:', dict(FIXED))
print('trips not on every workday of the week (trip, departure, from, days of 5; under 4 dropped):', DAYS)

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
ZIPS = [lib.CONFIG['jdf']['zip']] + lib.CONFIG['jdf'].get('extra_zips', []); src = lambda v: '/'.join(ZIPS[v.get('zip', 0)].split('/')[-2:])
for z, w in lib.CONFIG['jdf'].get('only_inner', {}).items():
    for l, n in w.items(): assert src(V[l]) == '/'.join(z.split('/')[-2:]) and V[l]['inner'] == n, (l, V[l])          # the version named in the config is the one used
print('versions read:', {l: (v['inner'], src(v), v['valid_from'], v['valid_to']) for l, v in sorted(V.items())})

# ---------------------------------------------------------------- the closure in Litvínov (config.closure)
CL = lib.CONFIG['closure']; T = lib.load('trips.json'); nad = []
def piece(t, a, b, **k):
    s, m = t['stops'][a:b], t['times'][a:b]; return dict(t, stops=s, times=m, fr=s[0], to=s[-1], dep=m[0], arr=m[-1], **k)
for L in CL['tram']['lines']:
    for i, t in enumerate(T[L]):
        k = t['stops'].index(CL['tram']['cut_at']); out = CL['tram']['beyond'] in t['to']; assert out != (CL['tram']['beyond'] in t['fr']), (L, t['sp'])
        if L in CL['bus']['lines']:
            q = piece(t, k, None) if out else piece(t, 0, k + 1); q['stops'] = [CL['bus']['stop_instead'].get(x, x) for x in q['stops']]; q['sp'] += 9000; nad.append(q)
        T[L][i] = piece(t, 0, k + 1) if out else piece(t, k, None)
    T[L].sort(key=lambda t: t['dep'])
    C[L]['name'] = C[L]['name'].replace('Litvínov,Citadela', CL['tram']['cut_at'])
N = CL['bus']['key']; T[N] = sorted(nad, key=lambda t: t['dep'])
C[N] = dict(C['004'], lics=sorted({t['lic'] for t in nad}), name=CL['bus']['name'], traction='A', trips=len(nad), first=lib.hm(T[N][0]['dep']), last=lib.hm(T[N][-1]['dep']),
            afternoon=sum(780 <= t['dep'] < 1140 for t in nad), cls='afternoon')
for L in CL['tram']['lines']: C[L]['first'], C[L]['last'] = lib.hm(T[L][0]['dep']), lib.hm(T[L][-1]['dep'])
lib.save('trips.json', T); lib.save('line_class.json', C)
print('closure: trams cut at', CL['tram']['cut_at'], {L: len(T[L]) for L in CL['tram']['lines']}, '; bus instead', len(nad), 'trips')
