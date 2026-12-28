"""Bus 57 runs only in term time and has no trip on the service day (Tue 12 Jan 2027, exam time): its trips of a term day, Tue 2 March 2027, are read from the same timetable file and put into
derived/trips.json and line_class.json after 02_timetable (coordinator, 28 Dec 2026: it runs on more than half of the workdays of 2027, so it gets a card). versions.json says so in chosen -> term_day.
Safe to run twice: the line's trips are written anew.                      python3 -I -X utf8 scripts/02b_term.py"""
import collections, datetime, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
L, DAY = '545057', datetime.date(2027, 3, 2); FROM, TO = datetime.date(2027, 1, 4), datetime.date(2027, 12, 10)
V = lib.load('versions.json'); v = V['chosen'][L]; assert v['valid_from'] <= DAY.isoformat() <= v['valid_to'], (L, v)
J = lib.CONFIG['jdf']; Z = [J['zip']] + J.get('extra_zips', []); tb = lib.jdf_tables(lib.jdf_open(lib.rel(Z[v.get('zip', 0)])), v['inner'])
runs = lambda d: lib.jdf_trips(tb, d)
towns = set(lib.CONFIG['towns']) | {'Liberec'}; full = lambda x: (lambda y: y if y.split(',')[0] in towns else 'Liberec,' + y)(x.replace(',,', ','))
out = []
for t in runs(DAY):
    k = [i for i in range(len(t['stops'])) if i == 0 or t['stops'][i] != t['stops'][i - 1]]          # a stop twice in a row (arrival and departure) is kept once, as in registers/LBK/reader.py
    s, m = [full(t['stops'][i]) for i in k], [t['times'][i] for i in k]; assert m == sorted(m) and len(s) > 2, t
    out.append(dict(t, stops=s, times=m, fr=s[0], to=s[-1], dep=m[0], arr=m[-1], lic=L))
out.sort(key=lambda t: (t['dep'], t['sp'])); assert out, 'no trip on the term day'
T = lib.load('trips.json'); C = lib.load('line_class.json'); assert not T.get(L) or C[L].get('term_day'), 'the line has trips on the service day: this step is not needed any more'
T[L] = out; dep = [t['dep'] for t in out]
C[L].update(cls='afternoon', trips=len(out), first=lib.hm(dep[0]), last=lib.hm(dep[-1]), afternoon=sum(780 <= d < 1140 for d in dep), term_day=DAY.isoformat()); v['term_day'] = DAY.isoformat(); v['trips'] = len(out)
lib.save('trips.json', {k: T[k] for k in sorted(T)}); lib.save('line_class.json', C); lib.save('versions.json', V)
days = [FROM + datetime.timedelta(k) for k in range((TO - FROM).days + 1)]; days = [d for d in days if d.isoweekday() < 6]; n = collections.Counter(len(runs(d)) for d in days)
print(f"57 on {DAY}: {len(out)} trips, {sum(720 <= d < 1200 for d in dep)} of them 12:00-20:00, {C[L]['afternoon']} 13:00-19:00 | workdays {FROM} - {TO}: {len(days)}, with trips {sum(c for k, c in n.items() if k)}, by number of trips {dict(n)}")
