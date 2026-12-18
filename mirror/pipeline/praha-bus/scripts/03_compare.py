"""Game lines (engine export) vs the current PID timetable -> data/derived/<state>/compare.json

Halt names. Game halts look like "Praha, Zličín [B] / Praha, AN Zličín",
"Praha-Holešovice (Ex5)[S4,R15] <090,091>/ Praha, Nádraží Holešovice [C] / Praha, AN Holešovice" or
"Jesenice, Budějovická". Every " / " part (and the text after a "<…>" rail code) is a candidate; each candidate
loses its "[stand]" suffix and a "Praha, " / "Praha. " prefix, and ", " becomes "," (PID writes "Jesenice,Budějovická").
A game halt is a PID stop of the line when a candidate is equal, or failing that when a candidate is a misspelling or
abbreviation of it (fuzzy: abbreviated tokens "nádr." as prefixes, else accent-free similarity >= 0.85), or listed in
the state's "halt_aliases". Fuzzy/alias matches count as the same stop and are reported as "name fixes".

Directions. A game schedule is one round trip. For every PID pattern p of direction 0 whose two termini are both on the
game line, the round trip is rotated to start at p's origin and split at p's destination: the first half is compared
with the best PID pattern of direction 0, the second half (plus the return to the start) with the best pattern of
direction 1. The split with the highest score wins. Circular lines (one direction) are compared as a whole.
Per half:
  missing  = stops of the PID pattern the game half does not serve,
  extra    = game stops of the half that the PID pattern does not serve,
  replaced = a missing and an extra stop between the same two common neighbours (a renamed, moved or substituted stop),
  order    = the common stops are not in the same order.
A line is "aligned" when both halves have no missing, extra or replaced stops and the order is right.

Usage: python 03_compare.py --state 2026-09-29
"""
import argparse, os, re, collections, unicodedata, difflib
from common import state, load, save, RAW, DER

def cands(name):
    out = []
    for part in re.split(r'/|<[^>]*>', name):
        p = re.sub(r'\([^)]*\)|\[[^\]]*\]', ' ', part).strip()
        p = re.sub(r'^Praha[,.]\s*', '', p)
        p = re.sub(r',\s+', ',', re.sub(r'\s+', ' ', p)).strip(' ,')
        if p and not p.startswith('Praha-'): out.append(p)
    return out

def fold(x):
    x = unicodedata.normalize('NFKD', x).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9. ]+', ' ', x).split()

def fuzzy(cand, names):
    best, bs = None, 0
    ct = fold(cand)
    for nm in names:
        nt = fold(nm)
        if len(ct) == len(nt) and all((a.endswith('.') and b.startswith(a[:-1])) or a == b for a, b in zip(ct, nt)):
            return nm
        r = difflib.SequenceMatcher(None, ' '.join(ct), ' '.join(nt)).ratio()
        if r > bs: best, bs = nm, r
    return best if bs >= 0.85 else None

def abbrev_eq(a, b):
    """Same stop written in full and abbreviated: "Řitka,hlavní silnice" / "Řitka,hl.sil.", "Škvorec,Náměstí" / "Škvorec,nám."."""
    tok = lambda x: re.findall(r'[a-z0-9]+\.?', ' '.join(fold(x)))
    ta, tb = tok(a), tok(b)
    return len(ta) == len(tb) and ta != tb and all(x == y or (x.endswith('.') and y.startswith(x[:-1])) or (y.endswith('.') and x.startswith(y[:-1]))
                                                   for x, y in zip(ta, tb))

def tail_eq(a, b):
    """Same town and same last part, the game repeating the town: "Brandýs n.L.-St.Bol.,Brandýs n.Labem,Pekárny" / "…,pekárny"."""
    pa, pb = a.split(','), b.split(',')
    return len(pa) > len(pb) >= 2 and pa[0] == pb[0] and (fold(pa[-1]) == fold(pb[-1]) or abbrev_eq(pa[-1], pb[-1]))

def eq(g, x):
    return x in g            # g: frozenset of PID names a game halt may stand for

def show(g):
    return sorted(g)[0].lstrip('?')

def lcs_pairs(a, b):
    """Longest common subsequence of game stops a (sets) and PID stops b as index pairs."""
    n, m = len(a), len(b)
    T = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            T[i][j] = T[i + 1][j + 1] + 1 if eq(a[i], b[j]) else max(T[i + 1][j], T[i][j + 1])
    i = j = 0; out = []
    while i < n and j < m:
        if eq(a[i], b[j]): out.append((i, j)); i += 1; j += 1
        elif T[i + 1][j] >= T[i][j + 1]: i += 1
        else: j += 1
    return out

def collapse(seq):
    out = []
    for s in seq:
        if not out or out[-1] != s: out.append(s)
    while len(out) > 1 and out[0] == out[-1]: out.pop()
    return out

def compare_half(g, p):
    """g: game stops of one direction (in order), p: PID pattern stops. Returns dict of differences."""
    pairs = lcs_pairs(g, p)
    gi = {i for i, _ in pairs}; pj = {j for _, j in pairs}
    missing = [p[j] for j in range(len(p)) if j not in pj]
    extra = [show(g[i]) for i in range(len(g)) if i not in gi]
    # replaced in place: a gap on both sides between the same two matched neighbours
    replaced = []
    anchors = [(-1, -1)] + pairs + [(len(g), len(p))]
    for (i0, j0), (i1, j1) in zip(anchors, anchors[1:]):
        ge = [show(g[i]) for i in range(i0 + 1, i1)]; pe = [p[j] for j in range(j0 + 1, j1)]
        for a, b in zip(ge, pe): replaced.append([a, b])
    rep_g = {a for a, _ in replaced}; rep_p = {b for _, b in replaced}
    missing = [x for x in missing if x not in rep_p]; extra = [x for x in extra if x not in rep_g]
    ps = set(p)
    common_g = [x for x in g if x & ps]
    order_ok = len(pairs) >= len({show(x) for x in common_g})   # every PID stop the game serves is matched in order
    score = 2 * len(pairs) - len(missing) - len(extra) - len(replaced)
    return dict(missing=missing, extra=extra, replaced=replaced, order_ok=order_ok, score=score, game_stops=len(g), pid_stops=len(p))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--state', required=True)
    s = state(ap.parse_args().state)
    G = load(os.path.join(RAW, 'game', s['game_raw'], 'lines.json'))
    P = load(os.path.join(DER, s['name'], 'gtfs_lines.json'))['lines']
    aliases = s.get('halt_aliases', {})
    # regional companions (state "regional", owner 30 Oct 2026) come from a second export of the save (lines 100300 and up, 30 Oct):
    # only the lines on the sheet; a through or pooled line's game line goes on its city line's card
    RG = s.get('regional', {})
    home = {R: C for how in ('through', 'pooled') for C, Rs in RG.get(how, {}).items() for R in Rs}
    home.update({R: R for R in RG.get('interleaved', {})})
    # an export of the whole PID block (100100-100999, from 29 Nov 2026) serves as both exports: the city check keeps 100100-100299
    glines = [dict(gl, _src='main') for gl in G['lines'] if 100100 <= int(str(gl['licence_number'])[:6]) <= 100299]
    G2 = None
    if RG.get('game_raw'):
        G2 = load(os.path.join(RAW, 'game', RG['game_raw'], 'lines.json'))
        glines += [dict(gl, _src='regional') for gl in G2['lines'] if str(gl.get('pid_number')) in home]
        # the extra city lines the save already has (state x_lines.game_lines, licence -> PID line; owner, 18 Nov 2026: AE, BB1,
        # BB2 as 100890, 100921, 100922): checked like the city lines; a pooled one (BB2) goes on its host card
        XG = (s.get('x_lines') or {}).get('game_lines', {})
        glines += [dict(gl, _src='xline') for gl in G2['lines'] if str(gl['licence_number']) in XG]
    seen = set()   # one export serving as both (2 Dec 2026): a pooled city line (158) would come in twice
    glines = [gl for gl in glines if not (gl['line_id'] in seen or seen.add(gl['line_id']))]
    res = []
    for gl in glines:
        gl['licence_number'] = str(gl['licence_number'])
        pid = str(gl['pid_number']) if gl.get('pid_number') is not None else gl['licence_number'][3:].lstrip('0')
        if gl['_src'] == 'xline': pid = s['x_lines']['game_lines'][gl['licence_number']]
        # state game_pid: a game line checked against another PID line than its licence says (owner, 21 Nov 2026: 100242/243 → 243)
        pid = s.get('game_pid', {}).get(gl['name'].split(' ')[0], pid)
        xt = re.search(r'\{(X\d+)\}', gl['name'])   # 100130X {X130} (built since 29 Sep): checked against X130
        if xt and xt.group(1) in P: pid = xt.group(1)
        # a pooled city line (195 + 158, owner 7 Nov 2026) has its game line in the main export: it goes on its host card too
        regional = pid if (gl['_src'] == 'regional' or (pid in home and home[pid] != pid)) and pid in home else None
        if regional: pid = home[regional]
        base = gl['name'].split(' ')[0] == gl['licence_number']
        halts = [e['halt_name'] for e in gl['entries'] if e.get('halt_name')]
        r = dict(line_id=gl['line_id'], name=gl['name'], pid=pid, variant=not base, convoys=gl['convoy_count'], vehicles=gl['vehicle_count'],
                 stop_entries=gl['stop_entry_count'], unique_halts=gl['unique_halt_count'], waypoints=gl['waypoint_count'],
                 wait_for_load=sum(1 for e in gl['entries'] if e.get('minimum_loading_pct')))
        if regional: r['regional'] = regional; r['variant'] = regional != pid
        p = P.get(pid)
        if not p or not p.get('patterns'):
            r.update(status='not in the current PID timetable' if not p else 'no PID trips on the service date', aligned=False); res.append(r); continue
        pats = p['patterns']
        if '/' in gl['name'].split(' ')[0]: pass   # a game line named for both (100235/236, 100111/329): every pattern of the card
        elif regional and regional != pid: pats = [pt for pt in pats if pt.get('via') == regional] or pats   # a companion: its own trips
        elif pid in s.get('game_pid_own', []):   # the host's own game line, not a companion's trips (242: 100242L, 21 Nov 2026)
            pats = [pt for pt in pats if not pt.get('via')] or pats
        if p.get('through_block'):   # state regional.through_block (318 -> 448, 17 Dec 2026): the joined trips of the whole day too, and only the
            # patterns of the card's own rows: the save's legs are checked against what the card types, not against trips it leaves out
            rod = {(r_['o'], r_['d']) for r_ in p.get('schedule_rows', [])}
            pats = [pt for pt in pats + p.get('through_block_patterns', []) if (pt['o'], pt['d']) in rod] or pats
        pid_names = {re.sub(r',\s+', ',', x): x for pt in pats for x in pt['stops']}
        gseq, name_fix, unknown = [], {}, []
        stands = s.get('layover_stand_words', ['odstav'])
        def gset(h):
            c = [pid_names[x] for x in cands(h) if x in pid_names]
            if not c:
                al = [aliases[x] for x in cands(h) if x in aliases and aliases[x] in pid_names.values()]
                fz = [f for f in (fuzzy(x, list(pid_names)) for x in cands(h)) if f] or [k for x in cands(h) for k in pid_names if abbrev_eq(x, k) or tail_eq(x, k)]
                c = al or [pid_names[f] for f in fz]
                if c: name_fix[h] = c[0]
            if c: return frozenset(c + [n for n in pid_names.values() if any(abbrev_eq(n, x) for x in c)])
            nm = (cands(h) or [h])[-1]
            if h not in unknown: unknown.append(h)
            return frozenset(['?' + nm])
        ents = []   # (stop set, timed) per halt entry, for circuit lines below
        tst = set()   # timed entries of the fork's T (terminal) stop type: they depart at the real minute (owner, 2 Dec 2026)
        for e in gl['entries']:
            h = e.get('halt_name')
            if not h: continue
            if any(w in h.lower() for w in stands):          # layover stand, not a passenger stop; a timed one (102's Kobylisy stand)
                if e.get('departure_interval_min') and ents: ents[-1] = (ents[-1][0], True)   # splits the round at the stop before it
                continue
            g = gset(h); gseq.append(g); ents.append((g, bool(e.get('departure_interval_min'))))
            if e.get('departure_interval_min') and e.get('stop_type') == 1: tst |= {x for x in g if not x.startswith('?')}
        if tst: r['t_stops'] = sorted(tst)
        gseq = collapse(gseq)
        d0 = [pt for pt in pats if pt['dir'] == '0'] or pats
        d1 = [pt for pt in pats if pt['dir'] == '1']
        best = None
        idx = lambda seq, name: next((i for i, x in enumerate(seq) if name in x), None)
        for po in d0:
            if po['o'] == po['d'] or idx(gseq, po['o']) is None or idx(gseq, po['d']) is None: continue
            k = idx(gseq, po['o']); rot = gseq[k:] + gseq[:k]
            sp = idx(rot, po['d'])
            out_g, ret_g = rot[:sp + 1], rot[sp:] + [rot[0]]
            # terminus hand-over: trips end at one stop and start from another (Letiště / Terminál 1)
            d1_origins = {x['o'] for x in d1}; d1_dests = {x['d'] for x in d1}
            if len(ret_g) > 2 and not (ret_g[0] & d1_origins) and (ret_g[1] & d1_origins): ret_g = ret_g[1:]
            if len(ret_g) > 2 and not (ret_g[-1] & d1_dests) and (ret_g[-2] & d1_dests): ret_g = ret_g[:-1]
            h0 = max((dict(compare_half(out_g, x['stops']), pattern=f"{x['o']} → {x['d']}", n=x['all_day']) for x in d0), key=lambda z: (z['score'], z['n']))
            h1 = max((dict(compare_half(ret_g, x['stops']), pattern=f"{x['o']} → {x['d']}", n=x['all_day']) for x in d1), key=lambda z: (z['score'], z['n'])) if d1 else None
            sc = h0['score'] + (h1['score'] if h1 else 0)
            if best is None or sc > best[0]: best = (sc, [h0] + ([h1] if h1 else []))
        if best is None:          # circular line, or the game line does not reach both PID termini
            def circ(x):
                g = gseq
                k = idx(g, x['o'])
                if k is not None:
                    g = g[k:] + g[:k]
                    if x['o'] == x['d']: g = g + [g[0]]          # a loop ends where it starts
                return dict(compare_half(g, x['stops']), pattern=f"{x['o']} → {x['d']}", n=x['all_day'])
            halves = [max((circ(x) for x in pats), key=lambda z: (z['score'], z['n']))]
            r['split'] = False
        else:
            halves = best[1]; r['split'] = True

        # Also a plain line the two-halves split misses (224: the game turns at Dolnopočernický hřbitov, the main PID pattern
        # starts at Vinice Dolní Počernice, so the whole round was compared with one direction).
        # A circuit game line (one round over several PID trips, e.g. 100139 since 2 Dec 2026: Želivského → Komořany → Želivského
        # → Sídliště Zbraslav → Želivského) has more than two timed entries. Two halves would count a whole loop as extra stops:
        # split the round at every timed entry and compare each leg with its best PID pattern; keep it if it differs less.
        ti = [i for i, (_, tm) in enumerate(ents) if tm]
        if len(ti) >= 2:
            legs = []
            for a, b in zip(ti, ti[1:] + [ti[0] + len(ents)]):
                seg = [ents[k % len(ents)][0] for k in range(a, b + 1)]
                seg = [x for i, x in enumerate(seg) if not i or seg[i - 1] != x]
                ends_ok = lambda x: x['o'] in seg[0] and x['d'] in seg[-1]   # a pattern with the leg's own ends first (103: Ládví → Ďáblice)
                legs.append(max((dict(compare_half(seg, x['stops']), pattern=f"{x['o']} → {x['d']}", n=x['all_day'], _e=ends_ok(x)) for x in pats),
                                key=lambda z: (z['_e'], z['score'], z['n'])))
                legs[-1].pop('_e')
            bad = lambda hs: sum(len(h['missing']) + len(h['extra']) + len(h['replaced']) + (not h['order_ok']) for h in hs)
            if bad(legs) < bad(halves): r['halves2'] = halves; halves = legs; r['split'] = 'legs'   # halves2: 05_render's game-line labels
        r['halves'] = halves
        r['name_fixes'] = name_fix; r['unknown_halts'] = unknown
        r['aligned'] = all(not h['missing'] and not h['extra'] and not h['replaced'] and h['order_ok'] for h in halves)
        r['status'] = 'aligned' if r['aligned'] else 'stops differ'
        r['pid_need'] = p.get('need'); r['pid_peak'] = p.get('peak')
        res.append(r)
    game_pids = {r['pid'] for r in res}
    absent = [dict(pid=L, long_name=v['long_name'], trips=v['trips'], peak=v.get('peak'), need=v.get('need'), route_type=v['route_type'],
                   operators=v['operators']) for L, v in P.items() if L not in game_pids]
    save(dict(lines=res, absent_in_game=absent, game_source=G['source'], regional_source=G2['source'] if G2 else None), os.path.join(DER, s['name'], 'compare.json'))
    c = collections.Counter(r['status'] for r in res)
    print(dict(c), '| zero vehicles:', [r['name'] for r in res if not r['convoys']], '| PID lines absent in game:', len(absent),
          '| name fixes:', sum(len(r.get('name_fixes', {})) for r in res))

if __name__ == '__main__':
    main()
