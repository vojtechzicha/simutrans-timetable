"""The Bruntálsko cards and sections in the PID look, from data/derived (schedule, check_trips, trips, line_class) of this folder; the buses from the kraj-wide handout (vehicles.py).
Used by kraj/adapters/bruntalsko.py (cards, at build time) and scripts/make_spec.py (the page's sections).
"""
import collections, glob, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT); W = os.path.dirname(PIPE)
D = os.path.join(ROOT, 'data', 'derived')
E = lambda s: html.escape(str(s), quote=True)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
ld = lambda n: json.load(open(os.path.join(D, n), encoding='utf-8'))
OLD_SLUG = 'odis-bruntalsko-krnovsko-rymarovsko'; NEW_SLUG = 'bruntalsko'
S = ld('schedule.json'); COV = S.pop('_coverage'); C = ld('line_class.json'); K = ld('check_trips.json'); JN = ld('joined.json'); T = ld('trips.json')
CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); LOOP = CF['all_termini_are_loops']
OLDP = json.load(open(os.path.join(ROOT, 'data', 'published', 'schedule_2026-10-20.json'), encoding='utf-8'))
OLD_LINES = {k for k in OLDP if not k.startswith('_')}
AREA = {a['id']: a['name'] for a in CF['areas']}
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ.setdefault('ODIS_BASE', ROOT)
_argv = sys.argv; sys.argv = sys.argv[:1]
from lib import nm, AL                    # noqa: E402  (stop names as the pipeline writes them)
sys.argv = _argv
import vehicles as VH                      # noqa: E402
V = VH.load(S)                              # {Simutrans line: its buses}, exactly as many as it needs, or the build stops
BYSP = {(t['lic'], t['sp']): t for L in T for t in T[L]}

# ---------------------------------------------------------------- vehicles
def core(o): return ' · '.join(o.split('-')[2:4])      # VZ-ODIS-SOR_CN_12-transdev -> SOR_CN_12 · transdev
def pak_text(b):
    if not b['obj']: return f'to draw: {b["type"]}, {b["paint"]}'
    return core(b['obj']) + (f' (still to come; until then {core(b["until"])})' if b['until'] else '')
def where(b): return b['operator'] + (f' · {b["garage"]}' if b['garage'] and b['garage'] not in b['operator'] else '')
def vcell(b):
    """number · operator · garage / full type · length (plate) / paint / pak object / where it was seen; a bus that was not seen on the line has a dashed frame and says so"""
    plate = f' <span class="pak">({E(b["plate"])})</span>' if b['plate'] and b['plate'] != b['num'].replace(' ', '') else ''
    why = re.sub(r'^extra bus: ', '', b['why']); why = why if b['src'] == 'seen' else f'{b["src"]}: {why}'
    return (f'<li class="v {"seen" if b["src"] == "seen" else "added"}"><span class="num veh" data-v="{E(b["num"])}"><b>{E(b["num"])}</b> · {E(where(b))}</span><span class="vt">{E(b["type"])} · {E(b["len"])}{plate}</span>'
            f'<span class="vt">{E(b["paint"])}</span><span class="pak{"" if b["obj"] else " miss"}">{E(pak_text(b))}</span><span class="addn"{" style=" + chr(34) + "color:var(--ok)" + chr(34) if b["src"] == "seen" else ""}>{E(why)}</span></li>')

# ---------------------------------------------------------------- typed values
def typed(g, P):
    sets = list(g['set']); Q = P
    rs = sorted(((v + 60 + (1 if LOOP else 0)) % P) for v in sets)
    if len(rs) >= 2 and P % len(rs) == 0 and all((rs[(i + 1) % len(rs)] - rs[i]) % P == P // len(rs) for i in range(len(rs))):
        Q = P // len(rs); sets = [sets[0] % Q]
    return Q, sets, [((v + 60 + (1 if LOOP else 0)) % Q) for v in sets]
def clock(Q, r, real=None):
    """the times a value stands for: minutes on an interval of an hour or less, else the clock times; every 480 the real one in bold"""
    if Q <= 60: return ' '.join(':%02d' % x for x in range(r % 60, 60, Q)) if 60 % Q == 0 else ':%02d' % r
    ts = sorted(t % 1440 for t in range(r, r + 1440, Q))
    if Q == 480: return ' · '.join(f'<b>{hm(t)}</b>' if real is not None and t in real else hm(t) for t in ts)
    return ' · '.join(hm(t) for t in ts if 720 <= t < 1200)
def really(z):
    """the real departure behind a typed one of another hour; on a row timed at a stop on the way (knot) the real trip may start there"""
    g = next(y for y in S[z['card']]['sim'] if y['name'] == z['sim'])['legs'][z['leg']]; k = g.get('knot'); t = z['real'][0]
    if not k: return t
    h, m = map(int, t.split(':')); return f'{hm(h * 60 + m + k["rt"])} from {k["stop"].split(", ", 1)[-1] if k["stop"].split(", ")[0] == g["fr"].split(", ")[0] else k["stop"]}'
SL = {}
for z in K['slots']: SL.setdefault((z['card'], z['sim'], z['leg']), []).append(z)
SP = {}
for z in K['spare']: SP.setdefault((z['card'], z['sim'], z['leg']), []).append(z)
def fit(card_, y, i, g):
    """what is real on a row, 12:00-20:00"""
    own = [z for z in SL.get((card_, y['name'], i), []) if z['own']]; sp = SP.get((card_, y['name'], i), []); P = y['every']; out = []
    bent = max((abs(z['own']['off']) for z in own), default=0)
    def lab(z):                                            # when the real trip leaves the row's first stop, or where it starts further on
        o = z['own']; return hm(z['t'] - o['off']) if o['fr'] == g['fr'] or o['fr'] not in g['stops'] else f'{hm(o["dep"])} from {o["fr"].split(", ", 1)[-1] if o["fr"].split(", ")[0] == g["fr"].split(", ")[0] else o["fr"]}'
    ls = [lab(z) for z in sorted(own, key=lambda z: z['own']['dep'])]
    if P == 480:
        if own: out.append('; '.join(['the real minutes'] + [f'{hm(z["t"])} is the ' + ('real ' if ' from ' not in lab(z) else '') + lab(z) for z in own if (z['own']['off'] or ' from ' in lab(z)) and z['t'] % 1440 not in {m % 1440 for m in here(g)}]))      # a real departure from this very stop needs no note
        for z in sp: out.append(f'{z["t"]}: no bus at that hour' + (f', the real trip is the {really(z)}' if z['real'] else ''))
    else:
        if own: out.append(('real: ' if bent <= 3 else f'bent by up to {bent} min; real: ') + ', '.join(ls))
        if sp: out.append('no real bus: ' + ', '.join(z['t'] for z in sp))
    return E('; '.join(out)) + f'; runs {g["rt"]} min'
def rows(card_, s):
    P = s['every']; out = ''; multi = len({l for g in s['legs'] for l in g['lines']}) > 1
    for i, g in enumerate(s['legs']):
        num = f'<br><small>as {E((", then " if g.get("change") else " / ").join(g["lines"]))}</small>' if multi and not g['untimed'] else ''
        ent = f'{E(g["fr"])} <span class="arr">→ {E(g["to"])}</span>{num}'
        if g['untimed']:
            out += f'<tr><td>{ent}</td><td class="n sv">0</td><td class="n">–</td><td>–</td><td class="fit">empty, leaves on arrival; {g["rt"]} min</td></tr>'; continue
        Q, sets, reals = typed(g, P); rd = {(t0 + d_) % 1440 for t0 in here(g) for d_ in range(-3, 4)} if P == 480 else None      # bold: a real departure from this stop
        cell = lambda v, r: f'<span class="sv">{v}</span><small class="real">{clock(Q, r, rd)}</small>'
        out += (f'<tr><td>{ent}</td><td class="n sv">{Q}</td><td class="n">{cell(sets[0], reals[0])}</td><td>{" ".join(cell(v, r) for v, r in zip(sets[1:], reals[1:])) or "–"}</td>'
                f'<td class="fit">{fit(card_, s, i, g)}</td></tr>')
    return out

# ---------------------------------------------------------------- stops in building order, and the other variants of each row
def names(st):
    """stop names, the town said once"""
    out = []; last = None
    for z in dict.fromkeys(st):
        t, _, r = z.partition(', '); out.append(r if r and t == last else z); last = t
    return ' · '.join(out)
def others(card_, y):
    """real trips of this line on another road, or longer than the line"""
    out = []; on = {z for g in y['legs'] if not g['untimed'] for z in g['stops']}
    for z in K['road']:
        if z['sim'] != y['name'] or not z['stops'] or z['lines'][0] not in {l for g in y['legs'] for l in g['lines']}: continue
        who = f'The {hm(z["dep"])} from {z["fr"]}'
        out.append((z['dep'], who + (f' in reality also stops at {names(z["stops"])}' if z['fr'] in on and z['to'] in on else f' to {z["to"]} counts as a departure of this line')))
    return [t for _, t in sorted(out)]
def stops(s, L):
    legs = s['legs']; li = ''; n = 0; multi = len({l for g in legs for l in g['lines']}) > 1; pend = None
    for i, g in enumerate(legs):
        nx = legs[(i + 1) % len(legs)]; joins = nx['stops'][0] == g['stops'][-1]
        if g['untimed']:                                   # the empty run has no stops of its own: the stop it starts from is the end of the row before
            continue
        seq = g['stops'][:-1] if joins and not nx['untimed'] else g['stops']; chg = {k: l for k, l in g.get('change', [])}; prev = next(h for h in [legs[(i - q) % len(legs)] for q in range(1, len(legs) + 1)] if not h['untimed'])
        for j, z in enumerate(seq):
            n += 1; tag = ''
            if j == 0 and multi and (i == 0 or prev['lines'][-1] != g['lines'][0]): tag = f' <small>(numbered {E(g["lines"][0])} from here)</small>'
            if j in chg: tag = f' <small>(numbered {E(chg[j])} from here, passengers stay on)</small>'
            if j == len(seq) - 1 and nx['untimed']: tag += f' <small>(everyone gets off; empty to {E(nx["to"])})</small>'
            elif j == len(seq) - 1 and not joins: tag += ' <small>(everyone gets off)</small>'
            li += f'<li>{"<b>" + E(z) + "</b>" if j == 0 else E(z)}{tag}</li>'
    assert n < 256, (L, s['name'], n)
    closed = legs[-1]['stops'][-1] == legs[0]['stops'][0]
    return (f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol>' + (f'<p>Then {E(legs[0]["stops"][0])} again, stop 1.</p>' if closed else '')
            + ''.join(f'<p>{E(x)}.</p>' for x in others(L, s)) + '</div>'), n

def here(g):
    """minutes at which real trips of the row really leave its first stop (a row read at a stop on the way also stands for trips that start there: not these)"""
    out = []
    for t in g.get('trips', []):
        tr = BYSP.get((t['lic'], t['sp'])); J_ = [j for q in g.get('joined', []) for j in JN[q] if [t['lic'], t['sp']] in j['parts']]
        if J_: out.append(J_[0]['times'][0]); continue
        st = [AL(nm(z)) for z in tr['stops']]
        if g['fr'] in st[:-1]: out.append(tr['times'][st.index(g['fr'])])
    return sorted(set(out))
def day(g):
    out = []
    for m in here(g):
        if 300 <= m < 1380: out.append(f'<b>{hm(m)}</b>' if any((m - r) % g['every'] == 0 for r in g['real']) else hm(m))
    return ' '.join(out)

# ---------------------------------------------------------------- one card
MAXSTOPS = {}
def card(L, label=None):
    x = S[L]; c = C[L]
    need = sum(s['need'] for s in x['sim'])
    ar = ', '.join(AREA.get(a, a) for a in x['areas'])
    day_ = c.get('day'); dp = sorted(t['dep'] for t in T[L] if t['times'][-1] - t['times'][0] < 300); tr = f'{len(dp)} trips on {"Thu 17 Dec" if day_ == "2026-12-17" else "the day"}, {hm(dp[0])}–{hm(dp[-1])}'
    sub = f'{E(ar)} · licence {", ".join(c["lics"])} · {tr}'
    b = f'<p class="lnote"><b>{len(x["sim"])} Simutrans line{"s" if len(x["sim"]) > 1 else ""}:</b> ' + '; '.join(
        f'{E(y["name"])} every {y["every"]}, {y["need"]} bus{"es" if y["need"] > 1 else ""}' for y in x['sim']) + '.</p>'
    if x.get('note'): b += f'<p class="lnote">{E(x["note"])}</p>'
    for y in x['sim']:
        waits = '; '.join(f'{E(k)} {min(v)}{"–" + str(max(v)) if max(v) != min(v) else ""} min' for k, v in y['waits'].items())
        sh, n = stops(y, L); MAXSTOPS[(L, y['name'])] = n
        b += (f'<div class="sched"><h4>Simutrans line {E(y["name"])} · every {y["every"]} min · {y["need"]} bus{"es" if y["need"] > 1 else ""}</h4>'
              f'<div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Real buses 12:00–20:00</th></tr></thead><tbody>{rows(L, y)}</tbody></table></div>'
              f'<p class="need">Waits at the ends: {waits}.</p>' + sh
              + '<details><summary>Real departures, whole day</summary>' + ''.join(f'<p><b>{E(g["fr"])} →</b> {day(g)}</p>' for g in y['legs'] if not g['untimed'])
              + '<p class="win">Bold = typed on that minute.</p></details></div>')
        b += f'<p class="brsub">Buses on {E(y["name"])}</p><ul class="vs">{"".join(vcell(v) for v in V[y["name"]])}</ul>'
    title = E(re.sub(r'^MHD Krnov ', '', c['name']).replace('-', ' – '))
    new = L not in OLD_LINES
    data = f'data-src="{NEW_SLUG if new else OLD_SLUG}#l-{E(L)}" data-hash="HASH"' + (' data-new="1"' if new else '')
    return label or L, title, sub, need, b, data

# ---------------------------------------------------------------- sections
def sec_checks():
    """typed departures with no real bus, real trips with no departure of their own"""
    oc = CF.get('owner_checks', []); link = lambda c, n: f'<a href="#l-{E(c)}"><b>{E(n)}</b></a>'
    g8, gi = collections.OrderedDict(), collections.OrderedDict()
    for z in K['spare']: (g8 if z['every'] == 480 else gi).setdefault((z['card'], z['sim']), []).append(z)
    def one(k, zs):
        by = collections.OrderedDict()
        for z in zs:
            w = CF['spare_why'].get(f'{z["sim"]}|{z["t"]}'); by.setdefault(z['fr'], []).append(z['t'] + (f' ({w})' if w else f' (really {really(z)})' if z['real'] else ''))
        return f'<li>{link(*k)}: ' + '; '.join(f'{E(f)} {", ".join(v)}' for f, v in by.items()) + '.</li>'
    host = {L: L for L, x in S.items() if x['sim']}; host.update(HOST); th = ''.join(f'<li>{E(x["text"])}</li>' for x in CF.get('thin_stops', []))
    import glob                                                            # and over all pages of the kraj: registers/MSK/kraj_check.py
    fs = sorted(glob.glob(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'registers', 'MSK', '*', 'kraj_thin.json')))
    known = ' '.join(x['text'] for x in CF.get('thin_stops', []))
    for x in (json.load(open(fs[-1], encoding='utf-8')) if fs else []):
        if 'bruntalsko' in x['pages'] and x['typed'] and x['stop'] not in known: th += f'<li>{E(x["stop"])}: {x["typed"]} buses instead of {x["real"]} ({", ".join(x["lines"])}, 12:00–20:00, both ways).</li>'
    def nos(z):
        k = z['d'].split(' ')[0]; why = CF['no_slot_why'].get(k); n = z.get('near')
        return (f'<li>{link(host[z["lines"][0]], z["lines"][0])}: {E(z["fr"])} {hm(z["dep"])} – {E(z["to"])} {hm(z["arr"])}: '
                + (E(why) if why else f'the nearest typed bus is there at {hm(round(n["at"]))}' if n else 'its stops are on the line') + '.</li>')
    ns = ''.join(nos(z) for z in K['noslot'])
    return ('<h2 id="checks">To check</h2>' + ''.join(f'<p class="sub"><b>{E(L)}:</b> {E(w)} The other way: {E(a)}</p>' for L, w, a in oc)
            + '<p class="sub"><b>Departures of the interval lines with no real bus (12:00–20:00):</b> the interval gives a few more than the real timetable.</p><ul class="sub" style="padding-left:20px">' + ''.join(one(k, v) for k, v in gi.items()) + '</ul>'
            + '<p class="sub"><b>Departures of the every-480 lines with no real bus at that hour:</b> the trip is real, but at the time in brackets. A line every 480 minutes leaves three times a day.</p><ul class="sub" style="padding-left:20px">' + ''.join(one(k, v) for k, v in g8.items()) + '</ul>'
            + '<p class="sub"><b>Real trips with no departure of their own (12:00–20:00):</b> they are short trips, or fall between the typed minutes of an interval.</p><ul class="sub" style="padding-left:20px">' + ns + '</ul>'
            + (f'<p class="sub"><b>Stops with fewer buses than in reality, or one way only:</b></p><ul class="sub" style="padding-left:20px">{th}</ul>' if th else ''))
HOST = {'852': '851'}
def sec_leftout(extra):
    lo = [f'<b>{E(L)}:</b> {E(w)}' for L, w in sorted(CF['unmodelled'].items(), key=lambda kv: (len(kv[0]), kv[0]))]
    lo += [f'<b>{E(st)}</b> ({E(", ".join(v["lines"]))}): stop with no line: {E(v["why"])}' for st, v in COV.get('uncovered', {}).items()]
    for st, what, why in CF.get('network_state', []):
        if st == 'out': lo.append(f'<b>{E(what)}:</b> {E(why)}')
    lo += [x for x in extra if x]
    return '<h2 id="unmodelled">Left out</h2><ul class="sub" style="padding-left:20px">' + ''.join(x if x.startswith('<li') else f'<li>{x}</li>' for x in lo) + '</ul>'
def sec_ops():
    g = collections.defaultdict(list); n = VH.totals(V)
    for name, bs in V.items():
        for b in bs: g[(b['operator'], b['garage'])].append((b, name))
    h = ''
    for (op, ga), us in sorted(g.items(), key=lambda x: -len(x[1])):
        h += (f'<div class="depot"><header><h3>{E(op)}<small>garage {E(ga)}</small></h3><b class="core">{len(us)}</b></header><ul class="vs">'
              + ''.join(f'<li class="v {"seen" if b["src"] == "seen" else "added"}"><span class="num veh" data-v="{E(b["num"])}"><b>{E(b["num"])}</b> · line {E(l)}</span><span class="vt">{E(b["type"])}</span></li>'
                        for b, l in sorted(us, key=lambda q: (q[0]['num'], q[1]))) + '</ul></div>')
    txt = f'{sum(n.values())} buses: {n["seen"]} seen or recorded on their line, {n["designed"]} designed (dashed frame: a bus of the same operator that was not seen on the line)' + (f', {n["extra"]} extra (more than the operator has)' if n['extra'] else '')
    return f'<h2 id="depots">Operators</h2><p class="sub">{txt}. Seen on the ODIS live map on {VH.DAYS}.</p><div class="depots">{h}</div>'
def carlen(o):
    """length of a pak object in car units, from its .dat in the pak repo ('' when it is not there)"""
    f = glob.glob(os.path.join(os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-custom-czech-pak128/build'), 'VZ-*', o + '.dat')); m = re.search(r'^length=(\d+)', open(f[0], encoding='utf-8', errors='replace').read(), re.M) if f else None
    return m.group(1) if m else ''
def sec_pak():
    cnt = collections.Counter((b['type'], b['paint'], b['obj'], b['until']) for bs in V.values() for b in bs); r = ''
    for (t, p, o, u), n in sorted(cnt.items(), key=lambda x: (-x[1], x[0])):
        r += (f'<tr><td>{E(t)}<br><span class="pak">{E(p)}</span></td><td class="mono">{E(o) if o else "to draw"}{f"<br>still to come; until then {E(u)}" if u else ""}</td><td class="n">{carlen(u or o) if o else ""}</td><td class="n">{n}</td></tr>')
    return ('<h2 id="pak">Pak128 objects</h2><p class="sub">The pak128 object for each bus type and paint; length in car units (16 = one tile).</p><div class="types"><table><thead><tr><th>Real type and paint</th><th>Pak128 object</th>'
            f'<th class="n">Length</th><th class="n">Buses</th></tr></thead><tbody>{r}</tbody></table></div>')
