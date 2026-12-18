"""The stops of every Simutrans line of the ODIS Těšínsko / Třinecko / Frýdecko sheet in its 15 Dec 2026 state (odis-regional-tfj/states/
2026-12-15), in building order, both ways -> data/tfj_stops.json {card id: [{sim, line, fr, to, stops, times, other, show, untimed}]}, for the
per-kraj pages Frýdek-Místek, Třinec and Frýdecko · Těšínsko (adapters/tfj_common.py).

As olomouc_stops.py / pardubice_stops.py: the route variant of a leg is the one its own typed minutes run: the real trips the leg stands for
that are on the pattern (within 3 min of a slot) in 12:00-20:00 vote, the commonest stop sequence from the leg's stop to its end wins (the trip
nearest the model window breaks a tie). The other variants of the leg's trips in 12:00-20:00 are kept with their times ("Not this variant").
Stop names are the real ones (no terminus alias: Třinec, autobusová stanice and Třinec, autobusová stanice pod Kanadou stay two stops).
383 and 387 (cards of the Ostrava bus sheet, trips unchanged on 15 Dec) are read the same way from their typed real minutes.
Checks printed: legs that start and end at their rows' stops, legs of a line that join up, fewer than 256 entries per Simutrans line.
python3 -I kraj/tfj_stops.py"""
import collections, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
BASE = 'odis-regional-tfj/states/2026-12-15'
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = os.path.join(PIPE, BASE)
import lib
S = lib.load('schedule.json'); T = lib.load('trips.json')
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
BY = {(t['lic'], t['sp']): t for tr in T.values() for t in tr}
def seg(t, fr, to):
    """the trip's stops from fr to to (alias-matched, real names), or None"""
    al = [lib.AL(lib.nm(x)) for x in t['stops']]; real = [lib.nm(x) for x in t['stops']]
    if fr not in al: return None
    i = al.index(fr)
    j = [k for k in range(i + 1, len(al)) if al[k] == to]
    if not j: return None
    return tuple(real[i:j[-1] + 1] if fr == to else real[i:j[0] + 1]), t['times'][i]

# where the typed minutes run several variants equally often, the one with a stop no other line serves (as PREFER in pardubice_stops.py):
# 721's three slots run three ways round; Lípová, prům. zóna is only on 14:51's (the cemetery of 14:20's is on 724)
PREFER = {('721', '721'): 'Český Těšín, Lípová prům.zóna'}
def leg_stops(L, s, g):
    if g['untimed']:
        return dict(sim=s['name'], line=L, fr=g['fr'], to=g['to'], stops=list(g['stops']), times=[], other=[], show=False, untimed=True)
    W = s['window']; mid = (W[0] + W[1]) // 2
    on, allv = [], collections.defaultdict(list)
    for x in g.get('trips', []):
        t = BY.get((x['lic'], x['sp']))
        if not t: continue
        r = seg(t, g['fr'], g['to'])
        if not r: continue
        st, dep = r
        if 720 <= x['d'] < 1200: allv[st].append(dep)
        if x['dev'] <= 3 and 720 <= x['d'] < 1200: on.append((st, x['d']))
    # the vote is taken in the line's model hours (an hour either side) where the line has on-pattern trips there, else 12:00-20:00
    near = [(st, d) for st, d in on if W[0] - 60 <= d < W[1] + 60]
    if near: on = near
    if not on: on = [(st, d) for st, ds in allv.items() for d in ds]
    if not on:      # no real trip runs the whole leg (a leg read to a core point short of its end): the pipeline's stops
        return dict(sim=s['name'], line=L, fr=g['fr'], to=g['to'], stops=list(g['stops']), times=[], other=[], show=False)
    c = collections.Counter(st for st, _ in on); top = max(c.values())
    # a tie between the typed minutes' variants goes to the one with more stops (it is the one that also serves the others' stops), then
    # to the trip nearest the model window
    cand = [x for x in on if c[x[0]] == top]
    pf = PREFER.get((L, s['name']))
    if pf and any(pf in st for st, _ in cand): cand = [x for x in cand if pf in x[0]]
    best = min(cand, key=lambda x: (-len(set(x[0])), abs(x[1] - mid)))[0]
    sv = g.get('stops_via') or []
    pref = [st for st, _ in on if all(v in st or any(v == lib.AL(z) for z in st) for v in sv)] if sv else []
    if sv and pref: best = collections.Counter(pref).most_common(1)[0][0]
    other = [dict(times=[hm(m) for m in sorted(v)], without=[z for z in best if z not in st], also=[z for z in st if z not in best])
             for st, v in sorted(allv.items(), key=lambda kv: min(kv[1])) if st != best]
    other = [o for o in other if o['without'] or o['also']]
    return dict(sim=s['name'], line=L, fr=best[0], to=best[-1], stops=list(best), times=sorted({hm(m) for st, m in on if st == best},
                key=lambda x: int(x.replace(':', ''))), other=other, show=True)

out = {}
for L, x in S.items():
    if L.startswith('_'): continue
    for s in x['sim']:
        legs = [leg_stops(L, s, g) for g in s['legs']]
        # a leg that ends at another stop than the next one starts from (358 Steel: Hyundai Steel -> PZ IZS): the bus runs there empty
        full = []
        for i, g in enumerate(legs):
            full.append(g); nx = legs[(i + 1) % len(legs)]
            if len(legs) > 1 and lib.AL(g['to']) != lib.AL(nx['fr']):
                full.append(dict(sim=s['name'], line=L, fr=g['to'], to=nx['fr'], stops=[g['to'], nx['fr']], times=[], other=[], show=False, untimed=True))
        out.setdefault('l-' + L, []).extend(full)

# 383 and 387: the Ostrava bus sheet's cards (Hranečník hub), trips unchanged on 15 Dec; read at their typed real minutes
def by_minute(L, fr, to, minute, every, sim):
    v = collections.defaultdict(list)
    for t in T.get(L, []):
        r = seg(t, fr, to)
        if r: v[r[0]].append(r[1])
    hit = [st for st, ds in v.items() if any(min((d - minute) % every, (minute - d) % every) <= 3 for d in ds)] or list(v)
    best = max(hit, key=lambda st: sum(1 for d in v[st] if min((d - minute) % every, (minute - d) % every) <= 3))
    other = [dict(times=[hm(m) for m in sorted(ds) if 720 <= m < 1200], without=[z for z in best if z not in st], also=[z for z in st if z not in best])
             for st, ds in v.items() if st != best and any(720 <= m < 1200 for m in ds)]
    return dict(sim=sim, line=L, fr=best[0], to=best[-1], stops=list(best), times=[hm(m) for m in sorted(v[best]) if 720 <= m < 1200], other=other, show=True)
HR = 'Ostrava, Hranečník'
out['o-l383'] = [by_minute('383', HR, 'Řepiště, u kříže', 16 * 60 + 40, 72, '383'), by_minute('383', 'Řepiště, u kříže', HR, 15 * 60 + 44, 72, '383')]
o387 = by_minute('387', HR, 'Soběšovice, Na husarůvce', 15 * 60 + 45, 60, '387')
out['o-l387'] = [o387, dict(sim='387', line='387', fr=o387['to'], to=HR, stops=[o387['to'], HR], times=[], other=[], show=False, untimed=True)]

bad = 0
for k, v in out.items():
    for i, g in enumerate(v):
        nx = v[(i + 1) % len(v)]
        if g['sim'] == nx['sim'] and lib.AL(g['to']) != lib.AL(nx['fr']) and len({y['sim'] for y in v}) >= 1:
            same = [y for y in v if y['sim'] == g['sim']]
            if len(same) > 1 and lib.AL(g['to']) != lib.AL(same[(same.index(g) + 1) % len(same)]['fr']): print('DOES NOT JOIN', k, g['sim'], g['to'], '->', nx['fr']); bad += 1
    for sim in {y['sim'] for y in v}:
        legs = [y for y in v if y['sim'] == sim]
        n = sum(len(g['stops']) - 1 for g in legs) if len(legs) > 1 or legs[0]['fr'] == legs[0]['to'] else len(legs[0]['stops'])
        if n >= 256: print('256 OR MORE ENTRIES', k, sim, n); bad += 1
# coverage on these stop lists: every stop a line of the sheet serves 13:00-19:00 is on some stop list here, or on another sheet's line
cov = S['_coverage']; on = {lib.AL(z) for v in out.values() for g in v for z in g['stops']}
miss = sorted(z for z in cov['served_by'] if z not in on and z not in cov['elsewhere'])
print('afternoon stops not on any stop list here or elsewhere:', miss)
print('cards', len(out), '| most entries in one Simutrans line:', max((sum(len(g['stops']) - 1 for g in v if g['sim'] == s_), k, s_) for k, v in out.items() for s_ in {y['sim'] for y in v}), '| problems', bad)
json.dump(out, open(os.path.join(HERE, 'data', 'tfj_stops.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
