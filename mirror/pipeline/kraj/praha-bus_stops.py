"""Stops to build, in order, for every card of the Prague bus sheet on the per-kraj page "Praha: buses".
    python3 -I kraj/praha-bus_stops.py  ->  data/praha-bus_stops.json, data/praha-bus_stops_report.json

For each Simutrans line of a card (the card's schedule table, as published: one group per "Simutrans line X" heading, or the card's one
line), each terminus entry is a leg o -> d. Its stops are those of the trips the row's own typed minutes stand for: the trips of the
line (and of its companions, joined as the sheet joins them) from o to d whose departure falls on a typed slot (real minute = typed + 60,
+1 more at a loop terminus, mod every), read in 13:00-19:00 (the whole day for a line with no trips then; within 3 min for an
approximate row). Their commonest stop sequence is the leg; the other o -> d trips of 13:00-19:00 that stop elsewhere are named.
Timing points a row's fit text names (333's hubs) are kept on the leg ("timed"), so the card shows them bold with their values; each
Simutrans line carries the day of the timetable its card was read on ("day").
Trips come from the feed and day the card was made from (praha-bus_trips.py). A row the card calls an empty run has no stops.
The report lists every leg whose stops differ from the card's own "PID stops of the main patterns" for that direction."""
import collections, html, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b
SLUG = 'prague-bus-lines-check'
MERGED = {k: v for k, v in json.load(open(os.path.join(HERE, 'data', 'praha-bus_merged.json'), encoding='utf-8')).items() if not k.startswith('_')}   # cards merged into a joint line (18 Dec 2026)
SCR = os.path.join(HERE, 'data')
TRF = os.path.join(SCR, 'praha-bus_trips.json')        # the trips cache, written by praha-bus_trips.py
if not os.path.exists(TRF): subprocess.run([sys.executable, '-I', os.path.join(HERE, 'praha-bus_trips.py'), '--cache', SCR], check=True)
T = json.load(open(TRF, encoding='utf-8'))
ST = json.load(open(os.path.join(os.path.dirname(HERE), 'praha-bus', 'states', '2026-12-13.json'), encoding='utf-8'))
RG = ST['regional']
COMP = collections.defaultdict(list)
for how in ('through', 'pooled', 'through_block'):
    for C, Rs in RG.get(how, {}).items():
        if not C.startswith('_'): COMP[C] += [(how, R) for R in Rs]
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)

def with_companions(C):
    """praha-bus 02_gtfs_lines.with_companions: C's trips plus its pooled lines' trips; a through line's trip joined to the C trip it continues"""
    ts = [dict(t, via=None) for t in T[C]['trips']]
    for how, Rl in COMP[C]:
        rt = [dict(t, via=Rl) for t in T[Rl]['trips']]
        if how == 'pooled': ts += rt; continue
        if how == 'through_block':   # 02_gtfs_lines: the trip of the same PID block at the same stop (wait up to 5 min); the others stay off
            used = set()
            for i, c in enumerate(ts):
                if c.get('via') or not c.get('block'): continue
                j = next((j for j, r in enumerate(rt) if j not in used and r['block'] == c['block'] and r['o'] == c['d'] and 0 <= r['dep'] - c['arr'] <= 5), None)
                if j is not None:
                    r = rt[j]; used.add(j); ts[i] = dict(c, seq=c['seq'] + r['seq'][1:], tm=c['tm'] + r['tm'][1:], d=r['d'], arr=r['arr'], via=Rl, join=c['d'], first=C, then=Rl); continue
                j = next((j for j, r in enumerate(rt) if j not in used and r['block'] == c['block'] and r['d'] == c['o'] and 0 <= c['dep'] - r['arr'] <= 5), None)
                if j is not None:
                    r = rt[j]; used.add(j); ts[i] = dict(c, seq=r['seq'] + c['seq'][1:], tm=r['tm'] + c['tm'][1:], o=r['o'], dep=r['dep'], via=Rl, join=c['o'], first=Rl, then=C)
            continue
        used = set()
        for i, c in enumerate(ts):
            if c.get('via'): continue
            j = next((j for j, r in enumerate(rt) if j not in used and r['o'] == c['d'] and r['dep'] == c['arr']), None)
            if j is not None:
                r = rt[j]; used.add(j); ts[i] = dict(c, seq=c['seq'] + r['seq'][1:], tm=c['tm'] + r['tm'][1:], d=r['d'], arr=r['arr'], via=Rl, join=c['d'], first=C, then=Rl); continue
            j = next((j for j, r in enumerate(rt) if j not in used and r['d'] == c['o'] and r['arr'] == c['dep']), None)
            if j is not None:
                r = rt[j]; used.add(j); ts[i] = dict(c, seq=r['seq'] + c['seq'][1:], tm=r['tm'] + c['tm'][1:], o=r['o'], dep=r['dep'], via=Rl, join=c['o'], first=Rl, then=C)
        ts += [r for j, r in enumerate(rt) if j not in used]
    return ts

def num(x):
    m = re.match(r'\s*(\d+)', b.text_of(re.sub(r'<small[\s\S]*?</small>', '', x))); return int(m.group(1)) if m else None
def nums(x):
    t = b.text_of(re.sub(r'<small[\s\S]*?</small>', '', x)); return [int(v) for v in re.findall(r'\d+', t)]

def timing_points(fit):
    """the timed stops a row's fit text names ("Timing points (hubs, real minute): <stop> stand A, Every 30, Offset 15 (:15 / :45); ...")"""
    m = re.search(r'Timing points \([^)]*\):\s*(.*)', fit)
    if not m: return []
    return [dict(stop=x.group(1).strip(), stand=x.group(2), every=int(x.group(3)), offset=int(x.group(4)), real=x.group(5).strip())
            for x in re.finditer(r'([^;:]+?) stand (\S+), Every (\d+), Offset (\d+) \(([^)]*)\)', m.group(1))]
squash = lambda z: re.sub(r'\s+', '', z)

def parse(cid):
    """the card's schedule: [dict(sim, head, rows=[dict(o, d, every, typed, loop, fit, k)])]"""
    a = b.src(SLUG).article(cid); lab = b.text_of(b.inner('a', a, 'lb'))
    st = re.search(r'<table class="st">[\s\S]*?</table>', a).group(0)
    groups = []
    for m in re.finditer(r'<tr( class="[^"]*")?>([\s\S]*?)</tr>', st):
        cls, tr = m.group(1) or '', m.group(2)
        cells = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
        if 'slh' in cls:
            s = re.search(r'<b>Simutrans line ([^:]+):', cells[0]); groups.append(dict(sim=b.text_of(s.group(1)), head=b.text_of(cells[0]), rows=[])); continue
        if len(cells) != 6: continue
        if not groups: groups.append(dict(sim=lab, head='', rows=[]))
        e = cells[0]; lp = b.text_of(b.inner('span', e, 'lp'))
        ent = re.sub(r'<span class="lp">[\s\S]*?</span>', '', re.sub(r'<span class="k">[\s\S]*?</span>', '', e))
        o, d = [b.text_of(x) for x in ent.split('<span class="arr">→</span>')]
        fit = b.text_of(cells[5])
        groups[-1]['rows'].append(dict(o=o, d=d, every=num(cells[1]), typed=nums(cells[2]) + nums(cells[3]), loop=not lp.startswith('T stop'),
                                       fit=fit, approx='approximate' in fit, timed=timing_points(fit)))
    main = {}
    for h5, ol in re.findall(r'<h5>([\s\S]*?)</h5><ol>([\s\S]*?)</ol>', b.inner('details', a, 'stops') or ''):
        k = re.sub(r'\s*\(\d+\)\s*$', '', b.text_of(h5)); main[k] = [b.text_of(x) for x in re.findall(r'<li>([\s\S]*?)</li>', ol)]
    return lab, groups, main

POOLED_OF = {C: set(Rs) for C, Rs in ST.get('regional', {}).get('pooled', {}).items() if not C.startswith('_')}   # card line -> its pooled lines
def leg(L, ts, r):
    if 'empty, no stops' in r['fit'] or r['fit'].startswith('Back to') and 'empty' in r['fit']:
        return dict(empty=True, fr=r['o'], to=r['d'], line=L)
    E = r['every']; slots = {(x + 60 + (1 if r['loop'] else 0)) % E for x in r['typed']}
    od = [t for t in ts if t['o'] == r['o'] and t['d'] == r['d']]
    win = [t for t in od if 780 <= t['dep'] < 1140] or od
    near = lambda ts_, tol: [t for t in ts_ if any(min((t['dep'] - s) % E, (s - t['dep']) % E) <= tol for s in slots)]
    hit = []; how = ''
    for tol in (0, 1, 2, 3):                 # the afternoon first, then the whole day (lines fitted over the whole day)
        for ts_, w in ((win, ''), (od, ', whole day')):
            if not hit: hit = near(ts_, tol); how = ('exact' if tol == 0 else f'within {tol} min') + w
    if not hit: hit = win; how = 'no trip on the slots: all trips of the direction'
    if not hit: return dict(fr=r['o'], to=r['d'], line=L, stops=[], missing=True)
    c = collections.Counter(tuple(t['seq']) for t in hit); seq = list(c.most_common(1)[0][0])
    mine = [t for t in hit if list(t['seq']) == seq]
    vias = collections.Counter(t.get('via') or L for t in mine)
    g = dict(fr=r['o'], to=r['d'], line=(vias.most_common(1)[0][0] if not any(t.get('join') for t in mine) else L), stops=seq, times=[hm(t['dep']) for t in sorted(mine, key=lambda t: t['dep'])], how=how, n=len(mine), of=len(hit))
    jn = {t.get('join') for t in mine if t.get('join')}
    if jn: g['join'] = sorted(jn)[0]; g['first'] = mine[0]['first']; g['then'] = mine[0]['then']; g['line'] = g['first']
    if r['timed']:                           # timing points on the way: the stop of the leg each one names
        g['timed'] = []
        for x in r['timed']:
            z = next((z for z in seq if squash(z) == squash(x['stop'])), None)
            assert z, (L, r['o'], r['d'], x['stop'])
            g['timed'].append(dict(x, stop=z))
    oth = collections.defaultdict(list)
    for t in od:
        # a pooled line's own trips with the same ends are its own row, not a variant of this one (245 + 248, 364 + 366; 18 Dec 2026)
        if g['line'] in POOLED_OF.get(L, ()) or (t.get('via') or L) in POOLED_OF.get(L, ()):
            if (t.get('via') or L) != g['line']: continue
        if 780 <= t['dep'] < 1140 and list(t['seq']) != seq: oth[tuple(t['seq'])].append(t['dep'])
    g['other'] = [dict(times=[hm(x) for x in sorted(v)], without=[s for s in seq if s not in k], also=[s for s in k if s not in seq],
                       order=(not [s for s in seq if s not in k] and not [s for s in k if s not in seq]))
                  for k, v in sorted(oth.items(), key=lambda kv: min(kv[1]))]
    return g

def entries(legs):
    """stops typed for one Simutrans line, as build.stops_html counts them"""
    n = 0; live = [g for g in legs if not g.get('empty')]
    for i, g in enumerate(legs):
        if g.get('empty'): continue
        nx = next((x for x in legs[i + 1:] + legs[:i + 1] if not x.get('empty')), None)
        joins = nx is not None and nx['stops'] and g['stops'] and nx['stops'][0] == g['stops'][-1] and not (i + 1 < len(legs) and legs[i + 1].get('empty'))
        n += len(g['stops']) - (1 if joins else 0)
    return n

if __name__ == '__main__':
    out = {}; rep = []
    for cid in b.src(SLUG).lines:
        if cid in MERGED or b.src(SLUG).article(cid) is None: continue      # merged, or gone from the sheet before the repo index drops it (214)
        lab, groups, main = parse(cid)
        L = lab if lab in T else None
        assert L, (cid, lab)
        ts = with_companions(L)
        out[cid] = []
        for gr in groups:
            legs = [leg(L, ts, r) for r in gr['rows']]
            for g, r in zip(legs, gr['rows']):
                if g.get('missing'): rep.append(dict(card=cid, sim=gr['sim'], leg=f"{g['fr']} -> {g['to']}", what='no trip of the line runs this direction'))
                elif not g.get('empty'):
                    k = f"{g['fr']} → {g['to']}"
                    if k in main and main[k] != g['stops']:
                        rep.append(dict(card=cid, sim=gr['sim'], leg=k, what='the typed minutes run another variant than the card\'s main pattern',
                                        typed_variant=g['stops'], main=main[k], times=g['times'], how=g['how']))
                    if g['how'] not in ('exact', 'exact, whole day'): rep.append(dict(card=cid, sim=gr['sim'], leg=k, what='slots matched ' + g['how'], times=g['times']))
            n = entries(legs)
            if n >= 256: rep.append(dict(card=cid, sim=gr['sim'], what=f'{n} stop entries, over the limit'))
            out[cid].append(dict(sim=gr['sim'], legs=legs, entries=n, day=T[L]['day']))
    json.dump(out, open(os.path.join(HERE, 'data', 'praha-bus_stops.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(rep, open(os.path.join(HERE, 'data', 'praha-bus_stops_report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(out), 'cards;', sum(len(v) for v in out.values()), 'Simutrans lines; max entries', max(x['entries'] for v in out.values() for x in v))
    for r in rep: print({k: (v if not isinstance(v, list) or len(v) < 6 else f'[{len(v)}]') for k, v in r.items()})
