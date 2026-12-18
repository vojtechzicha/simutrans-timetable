"""CIS JŘ (JDF 1.11) reader for the Brno bus lines (stdlib only; added 18 Dec 2026 for the state of 15 Dec 2026).

The national export (cr-plan/data/raw/jdf/<date>/JDF_bus.zip, JDF_mestske.zip) is a zip of zips, one inner zip per line version.
- versions(lics): every version of the given licences, with the public line name (LinExt) and validity.
- pick(vs, day): among versions valid on the day, the latest "valid from" wins, ties go to the shortest validity (shared rule).
- trips(v, day): the trips running on the day (fixed codes and time codes), each with every stop it calls at, in running order
  (odd trips up the tariff numbers, even ones down; times past midnight run on past 1440), its trip number and fixed codes.
- links(v): Navaznosti "M" rows (the trip goes on as another line's trip).
Stop names come as JDF gives them ("Brno,,Úzká"); name_map() turns them into the IDS JMK GTFS names the state uses.
"""
import collections, csv, datetime, io, os, re, zipfile

PIPE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))      # pipeline/
EXPORT = os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf')

def _rows(b):
    t = b.decode('cp1250', 'replace').replace(';\r\n', '\n').replace(';\n', '\n')
    return [r for r in csv.reader(io.StringIO(t)) if r]

def _d(s): return datetime.datetime.strptime(s, '%d%m%Y').date()

_Z = {}
def _zip(path):
    if path not in _Z: _Z[path] = zipfile.ZipFile(path)
    return _Z[path]

def versions(lics, export_date='2026-12-11', files=('JDF_bus.zip', 'JDF_mestske.zip')):
    out = []
    for fn in files:
        z = _zip(os.path.join(EXPORT, export_date, fn))
        for n in z.namelist():
            iz = zipfile.ZipFile(io.BytesIO(z.read(n)))
            names = {x.split('.')[0].lower(): x for x in iz.namelist()}
            L = _rows(iz.read(names['linky']))
            for r in L:
                if r[0] not in lics: continue
                ext = _rows(iz.read(names['linext'])) if 'linext' in names else []
                pub = next((e[3] for e in ext if e[0] == r[0] and e[3]), r[0][3:].lstrip('0') or r[0])
                out.append(dict(lic=r[0], name=r[1], op=r[2], pub=pub, frm=_d(r[13]), to=_d(r[14]), file=fn, inner=n,
                                export=export_date))
    return out

def pick(vs, day):
    ok = [v for v in vs if v['frm'] <= day <= v['to']]
    ok.sort(key=lambda v: (-v['frm'].toordinal(), v['to'].toordinal()))
    return ok[0] if ok else None

def tables(v):
    iz = zipfile.ZipFile(io.BytesIO(_zip(os.path.join(EXPORT, v['export'], v['file'])).read(v['inner'])))
    names = {x.split('.')[0].lower(): x for x in iz.namelist()}
    return {k: _rows(iz.read(n)) for k, n in names.items()}

def _t(s):
    if not s or not s[:1].isdigit() or len(s) < 4: return None
    return int(s[:2]) * 60 + int(s[2:4])

def stop_name(r):
    """Zastavky row -> 'Obec,Část,Místo' as JDF gives it"""
    return ','.join(r[1:4])

def trips(v, day, T=None):
    T = T or tables(v)
    zast = {r[0]: stop_name(r) for r in T.get('zastavky', [])}
    pk = {r[0]: r[1] for r in T.get('pevnykod', [])}
    cas = collections.defaultdict(list)
    for r in T.get('caskody', []): cas[r[1]].append(r)
    st = collections.defaultdict(list)
    for r in T.get('zasspoje', []):
        ia, idp = (10, 11) if len(r) >= 15 else (9, 10) if len(r) >= 12 else (8, 9)
        a, dp = _t(r[ia]), _t(r[idp])
        if a is None and dp is None: continue
        st[r[1]].append((int(r[2]), zast[r[3]], a, dp, r[5] if len(r) >= 15 else ''))
    wd = day.isoweekday(); out = []
    for r in T.get('spoje', []):
        sp = r[1]; codes = [pk.get(c, '') for c in r[2:12] if c]
        dayc = [c for c in codes if c and c in 'X+1234567']
        ok = (not dayc) or ('X' in dayc and wd <= 5) or str(wd) in dayc
        only = []
        for c in cas.get(sp, []):
            typ = c[4]; od = _d(c[5]) if c[5] else datetime.date.min; do = _d(c[6]) if c[6] else (od if c[5] else datetime.date.max); inr = od <= day <= do
            if typ == '4' and inr: ok = False
            if typ in ('1', '3'): only.append(inr)
            if typ == '2' and inr: ok = True
            if typ in ('5', '6'):
                wk = day.isocalendar()[1]
                if (wk % 2 == 1) != (typ == '5'): ok = False
        if only and not any(only): ok = False
        if not ok or sp not in st: continue
        s = sorted(st[sp], key=lambda x: x[0], reverse=int(sp) % 2 == 0)
        tm = []; last = -1; add = 0
        for q, z, a, dp, _ in s:
            aa = a if a is not None else dp; dd = dp if dp is not None else a
            if aa + add < last: add += 1440
            tm.append((z, aa + add, dd + add)); last = dd + add
        out.append(dict(sp=int(sp), lic=v['lic'], line=v['pub'], stops=[x[0] for x in tm], arrs=[x[1] for x in tm], deps=[x[2] for x in tm],
                        dep=tm[0][2], arr=tm[-1][1], fr=tm[0][0], to=tm[-1][0], codes=codes))
    return out

def links(v, T=None):
    """Navaznosti rows of type M (the bus goes on as another trip): [(line, trip, row...)]"""
    T = T or tables(v)
    return [r for r in T.get('navaznosti', []) if r and r[0] == 'M']

# ---- JDF stop names -> IDS JMK GTFS names --------------------------------------------------------------------
def name_map(pairs):
    """pairs: [(jdf trip, gtfs stop-name list)] of trips matched by time; returns {jdf name: gtfs name} by position"""
    votes = collections.defaultdict(collections.Counter)
    for jt, gs in pairs:
        if len(jt['stops']) != len(gs): continue
        for a, b in zip(jt['stops'], gs): votes[a][b] += 1
    return {a: c.most_common(1)[0][0] for a, c in votes.items()}

def guess_name(j):
    """fallback for a JDF stop never matched to the GTFS: Brno stops by their place, others 'Town, place'"""
    o, c, m = (j.split(',') + ['', ''])[:3]
    if o == 'Brno': return m or c
    return ', '.join(x for x in (o, c, m) if x)
