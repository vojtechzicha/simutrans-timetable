"""The passenger's side of the design: for every pair of neighbouring stops of the page, the mean wait of somebody who comes at any minute, with the real buses and with the typed
ones, all lines together.            python3 -X utf8 scripts/08_waits.py [from H:MM] [to H:MM]     (default 15:00 17:00)
Typed buses run the stop times of a real trip with the same stops and running time, the one nearest to the middle of the hours looked at. Prints the pairs that wait a minute or more longer than really and those with two or more departures fewer."""
import collections, os, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = sys.argv[1:]; sys.argv = sys.argv[:1]
os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'odis-regional-hko', 'scripts'))
import lib
def starts(sim):
    """minutes at which the bus leaves the first stop of each leg; a leg without a timetable goes on where the one before it arrives (19 + 18 at Rudolfov)"""
    out = []
    for i, g in enumerate(sim['legs']): out.append([(x + sim['legs'][i - 1]['rt']) % sim['every'] for x in out[-1]] if g['untimed'] else g['real'])
    return out
def run(W0=900, W1=1020):
    T = lib.load('trips.json'); S = lib.load('schedule.json'); real = collections.defaultdict(list); typed = collections.defaultdict(list)
    R = [(L, [lib.AL(lib.nm(x)) for x in t['stops']], t['times']) for L, tr in T.items() for t in tr]
    for L, st, tm in R:
        for a, b, m in zip(st, st[1:], tm): real[(a, b)].append((m, L))
    for L, x in S.items():
        if L[0] == '_': continue
        for s in x['sim']:
            for g, mins in zip(s['legs'], starts(s)):
                st, n, c = g['stops'], len(g['stops']), []
                for l, s2, tm in R:
                    if l in g['lines']: c += [(abs(tm[i + n - 1] - tm[i] - g['rt']), abs(tm[i] - (W0 + W1) // 2), [m - tm[i] for m in tm[i:i + n]]) for i in range(len(s2) - n + 1) if s2[i:i + n] == st]
                assert c, (s['name'], g['fr'], g['to'], 'no real trip has these stops in this order')
                for r in mins:
                    for m0 in range(r, 1440, s['every']):
                        for a, b, o in zip(st, st[1:], min(c)[2]): typed[(a, b)].append((m0 + o, s['name']))
    def wait(ms): return sum(next((m for m in ms if m >= x), x + 60) - x for x in range(W0, W1)) / (W1 - W0)
    out = []
    for k in real:
        r = sorted(m for m, _ in real[k]); t = sorted(m for m, _ in typed.get(k, [])); nr, nt = (sum(W0 <= m < W1 for m in q) for q in (r, t))
        if nr >= 2 or nt >= 2: out.append(dict(pair=k, real=nr, typed=nt, wr=wait(r), wt=wait(t), lines=sorted({l for m, l in real[k] if W0 <= m < W1}), sims=sorted({l for m, l in typed.get(k, []) if W0 <= m < W1})))
    return out
if __name__ == '__main__':
    W = [lib.tmin(a) for a in A] or [900, 1020]; O = run(*W); f = lambda s: s.replace('Liberec, ', '')
    print(f"{lib.hm(W[0])}-{lib.hm(W[1])}: {len(O)} pairs of stops, mean wait real {statistics.mean(o['wr'] for o in O):.1f}, typed {statistics.mean(o['wt'] for o in O):.1f} min; "
          f"departures real {sum(o['real'] for o in O)}, typed {sum(o['typed'] for o in O)}")
    for t, c in (('a minute or more longer', lambda o: o['wt'] - o['wr'] >= 1), ('two or more departures fewer', lambda o: o['typed'] <= o['real'] - 2)):
        print(t + ':')
        for o in sorted(filter(c, O), key=lambda o: o['wr'] - o['wt']):
            print(f"  {f(o['pair'][0])} > {f(o['pair'][1])}: departures {o['real']} -> {o['typed']}, wait {o['wr']:.1f} -> {o['wt']:.1f}  ({', '.join(o['lines'])} | {', '.join(o['sims'])})")
