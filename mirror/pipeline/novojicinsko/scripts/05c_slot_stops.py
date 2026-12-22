"""Stop lists follow the typed minutes (owner, 11 Dec 2026, "Every line lists its stops"): for every timed leg, the stops of the real trips
its window slots stand for (nearest own trip within 3 min, running the whole leg). Where most of them run another road than the leg's
commonest afternoon path, config.json gets that leg's `stops`. Where the slot trips run several roads, the road that puts more stops on a
Simutrans line that no other leg of the sheet has wins (coverage), then the road most slots run, then the first slot's, and 05_schedule is run again (scripts/run.py does it). Idempotent.
python3 -X utf8 scripts/05c_slot_stops.py   -> prints the legs it set"""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = lib.load('schedule.json'); T = lib.load('trips.json'); P = os.path.join(ROOT, 'config.json'); c = json.load(open(P, encoding='utf-8'))
byid = {(t['lic'], t['sp']): t for ts in T.values() for t in ts}
n = 0
cnt = collections.Counter(st for L, x in S.items() if not L.startswith('_') for s in x['sim'] for g in s['legs'] for st in set(g['stops']))
for L, x in S.items():
    if L.startswith('_'): continue
    for i, s in enumerate(x['sim']):
        for j, g in enumerate(s['legs']):
            if g.get('untimed') or not g.get('trips') or c['lines'][L]['sim'][i]['legs'][j].get('hand'): continue      # hand: the row's road is set in set_lines.py
            segs = []
            for sl in g['window']['slots']:
                near = min(g['trips'], key=lambda t: abs(t['d'] - sl))
                if abs(near['d'] - sl) > 3: continue
                t = byid[(near['lic'], near['sp'])]; st = [lib.AL(lib.nm(z)) for z in t['stops']]
                if g['fr'] not in st or g['to'] not in st[st.index(g['fr']) + 1:]: continue
                a = st.index(g['fr']); b = st.index(g['to'], a + 1); segs.append(tuple(st[a:b + 1]))
            pick = c.get('stops_from', {}).get(f'{s["name"]}|{j}')          # a slot chosen by hand (coverage): its trip's road
            if pick:
                h_, m_ = map(int, pick.split(':')); want = h_ * 60 + m_
                t = byid[(lambda tr: (tr['lic'], tr['sp']))(min(g['trips'], key=lambda tr: abs(tr['d'] - want)))]
                st = [lib.AL(lib.nm(z)) for z in t['stops']]; a = st.index(g['fr']); b = st.index(g['to'], a + 1); segs = [tuple(st[a:b + 1])]
            if not segs: continue
            own = collections.Counter(set(g['stops']))
            lone = lambda sg: sum(1 for z in set(sg) if cnt[z] - own[z] <= 0)       # stops no other leg has
            fq = collections.Counter(segs)
            seg = list(max(dict.fromkeys(segs), key=lambda sg: (lone(sg), fq[sg], -segs.index(sg))))
            if seg != g['stops']:
                c['lines'][L]['sim'][i]['legs'][j]['stops'] = seg; n += 1
                print(f'{s["name"]}: {g["fr"]} -> {g["to"]}: stops of the slot trips ({len(seg)})')
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(n, 'legs set to the stops of their slot trips')
