"""How far every real trip of 12:00-20:00 is from a typed departure of its own public line -> data/derived/measure.json (read by texts.py for the To check list and by
write_method_check.py).   python3 -X utf8 teplicko-mostecko/authoring/measure.py   after scripts/run.py; then run scripts/run.py once more.
A real trip is compared at its first common stop with every typed run of its line (or of the lines that share its road: GROUPS), the same way, that has at least 60 % of its stops (through rows too); 'full' = the run calls at its first and last stop."""
import json, os, statistics, collections, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); D = os.path.join(ROOT, 'data', 'derived')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
T = json.load(open(os.path.join(D, 'trips.json'), encoding='utf-8')); S = {k: v for k, v in json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}
IN = lambda m: 720 <= m < 1200
R = {L: [dict(sp=t['sp'], lic=t['lic'], st=[lib.AL(lib.nm(x)) for x in t['stops']], tm=t['times']) for t in tr] for L, tr in T.items()}
def offs(ls, st, rt):
    o = [0]
    for a, b in zip(st, st[1:]):
        d = [t['tm'][k + 1] - t['tm'][k] for l in ls for t in R.get(l, []) for k in range(len(t['st']) - 1) if t['st'][k] == a and t['st'][k + 1] == b]
        d = d or [t['tm'][k + 1] - t['tm'][k] for v in R.values() for t in v for k in range(len(t['st']) - 1) if t['st'][k] == a and t['st'][k + 1] == b]          # a hop no real trip of the line runs: the other lines there
        o.append(o[-1] + (statistics.median(d) if d else 1))
    f = rt / o[-1] if o[-1] else 1
    return [x * f for x in o]
runs = []
for L, x in S.items():
    for y in x['sim']:
        prev = None
        for g in y['legs']:
            st, q = g['stops'], g['real']
            if g['untimed']:
                if prev is None or g['note'].startswith('empty'): prev = None; continue
                q = [(m + prev[1]) % y['every'] for m in prev[0]]
            prev = (q, g['rt']); runs.append((y['name'], y['every'], g['lines'], st, offs(g['lines'], st, g['rt']), q))
# public lines that share their road and their Simutrans lines: a trip counts as served by any typed run of the group
GROUPS = [{'105', '107'}, {'587281', '587282', '587283'}, {'486', '491'}, {'481', '482', '502', '503'}, {'485', '492'}, {'570923', '570930'}]
grp = lambda L: set().union({L}, *[g for g in GROUPS if L in g])
out = {}
for L in T:
    tr = [t for t in R[L] if IN(t['tm'][0])]; res = []
    for t in tr:
        b = None
        for n, P, ls, st, o, q in runs:
            if not grp(L) & set(ls): continue
            com = [x for x in t['st'] if x in st]
            if len(com) < 2 or len(set(com)) < .6 * len(set(t['st'])): continue
            i, k = st.index(com[0]), len(st) - 1 - st[::-1].index(com[-1])
            if k <= i or sum(x in st[i:k + 1] for x in com) < .6 * len(t['st']): continue
            u = [st[i:].index(x) for x in com if x in st[i:]]
            if sum(y > x for x, y in zip(u, u[1:])) < sum(y < x for x, y in zip(u, u[1:])): continue        # the run goes the other way
            ta = t['tm'][t['st'].index(com[0])]; full = t['st'][0] == com[0] and t['st'][-1] == com[-1]
            for m in q:
                d = abs((ta - m - o[i] + P / 2) % P - P / 2)
                if b is None or (round(d), not full) < (round(b[0]), not b[2]): b = (d, n, full)
        res.append(dict(sp=t['sp'], lic=t['lic'], dep=t['tm'][0], arr=t['tm'][-1], fr=t['st'][0], to=t['st'][-1], dev=None if b is None else round(b[0]), sim=b and b[1], full=bool(b and b[2])))
    out[L] = dict(trips=res)
json.dump(out, open(os.path.join(D, 'measure.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    hm = lambda t: '%d:%02d' % (t // 60, t % 60)
    for L, x in out.items():
        d = [t['dev'] for t in x['trips'] if t['dev'] is not None]; none = [t for t in x['trips'] if t['dev'] is None]
        if x['trips']: print(L, 'real', len(x['trips']), '| within 5:', sum(v <= 5 for v in d), '| within 15:', sum(v <= 15 for v in d), '| worst', max(d, default='-'), '| no run:', '; '.join(f"{hm(t['dep'])} {t['fr']} > {t['to']}" for t in none), '| off by more than 30:', '; '.join(f"{hm(t['dep'])} {t['fr'].split(',')[0]} {t['dev']}" for t in x['trips'] if t['dev'] and t['dev'] > 30))
