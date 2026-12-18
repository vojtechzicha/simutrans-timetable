"""Novojičínsko cards (spec card slug "%novojicinsko"): the ODIS Novojičínsko Bílovecko lines on the timetable of Tue 15 Dec 2026, drawn from
pipeline/novojicinsko (schedule.json of the shared ODIS steps, config.json written by authoring/new_state_2026_12_15.py) with the buses of
the 20 Oct sheet (its roster and its own bus lines, word for word). Each card keeps data-src="odis-novojicinsko-bilovecko#l-<line>", so a
mark on the old sheet's card meets this one. card(cid, opt, spec, group): cid is the old card id (l-288), opt may carry "label".
Every Simutrans line lists its stops in typing order (both ways, the variant the typed minutes run) and names the other variants."""
import collections, html, json, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(HERE); ROOT = os.path.dirname(PIPE)
BASE = os.path.join(PIPE, 'novojicinsko'); OLD = os.path.join(PIPE, 'odis-regional-novojicinsko')
SRC = 'odis-novojicinsko-bilovecko'
E = lambda s: html.escape(str(s), quote=True)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
ld = lambda p: json.load(open(p, encoding='utf-8'))
_D = {}
def D():
    if _D: return _D
    d = os.path.join(BASE, 'data', 'derived')
    _D.update(S=ld(os.path.join(d, 'schedule.json')), C=ld(os.path.join(d, 'line_class.json')), T=ld(os.path.join(d, 'trips.json')),
              CF=ld(os.path.join(BASE, 'config.json')), R=ld(os.path.join(OLD, 'data', 'derived', 'roster.json'))['lines'],
              HTML=open(os.path.join(ROOT, 'ODIS Novojicinsko Bilovecko.html'), encoding='utf-8').read(),
              GAME=ld(os.path.join(BASE, 'page', 'game.json')))
    return _D

_L = []
def nm(s):
    if not _L:
        sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = BASE
        import importlib, lib; importlib.reload(lib); _L.append(lib)
    return _L[0].AL(_L[0].nm(s))

def fold(P, sets):
    """Every / slots as typed: evenly spaced slots fold to the shorter interval (every 120 at 20 and 80 is every 60 at 20)"""
    ss = sorted({v % P for v in sets}); Q = P
    for p in range(1, P):
        if P % p == 0 and len(ss) >= 2 and {(v + p) % P for v in ss} == set(ss): Q = p; ss = sorted({v % p for v in ss}); break
    return Q, ss

def clock(P, r):
    if 60 % P == 0: return ' '.join(':%02d' % x for x in range(r % 60, 60, P))
    ts = sorted(t % 1440 for t in range(r, r + 1440, P))
    if P >= 240: return ' · '.join(hm(t) for t in ts)
    return ' · '.join(hm(t) for t in ts if 720 <= t < 1200) + ' …'

def short(s): return s.split(', ', 1)[1] if ', ' in s else s

def rows(y):
    out = ''; multi = len({l for g in y['legs'] for l in g['lines']}) > 1; P = y['every']
    for g in y['legs']:
        ent = f'{E(g["fr"])} <span class="arr">→ {E(g["to"])}</span>' + (f'<br><small>as {E(g["lines"][0])}</small>' if multi else '')
        if g['untimed']:
            out += f'<tr><td>{ent}</td><td class="n sv">0</td><td class="n">–</td><td>–</td><td class="fit">no timetable, leaves on arrival; {g["rt"]} min</td></tr>'; continue
        Q, sets = fold(P, g['set'])
        cell = lambda v: f'<span class="sv">{v}</span><small class="real">{clock(Q, (v + 61) % Q)}</small>'
        st = g['stat']; emp = g['window']['empty']
        kn = f'; times read at {E(short(g["knot"]["stop"]))}, {g["knot"]["rt"]} min after leaving' if g.get('knot') else ''
        fit = (f'{st["exact"]} of {st["n"]} real departures on the minute, {st["w3"]} within 3 min; {g["rt"]} min to {E(short(g["to"]))}{kn}'
               + (f'<small>no real bus at {", ".join(hm(t) for t in emp)}</small>' if emp else ''))
        out += f'<tr><td>{ent}</td><td class="n sv">{Q}</td><td class="n">{cell(sets[0])}</td><td>{" ".join(cell(v) for v in sets[1:]) or "–"}</td><td class="fit">{fit}</td></tr>'
    return out

def variants(g):
    """the leg's other roads in the afternoon: own trips (12:00-20:00) running from fr to to on another stop list"""
    T = D()['T']; P = set(g['stops']); out = collections.defaultdict(list)
    for l in g['lines']:
        for t in T.get(l, []):
            st = [nm(x) for x in t['stops']]
            if g['fr'] not in st or g['to'] not in st[st.index(g['fr']) + 1:]: continue
            a = st.index(g['fr']); b = st.index(g['to'], a + 1); seg = st[a:b + 1]; d = t['times'][a]
            if not 720 <= d < 1200 or seg == g['stops']: continue
            out[(tuple(x for x in g['stops'] if x not in seg), tuple(x for x in seg if x not in P))].append(d)
    res = []
    for (skip, also), ds in sorted(out.items(), key=lambda kv: min(kv[1])):
        bits = ([f'skip {", ".join(short(x) for x in skip)}'] if skip else []) + ([f'also stop at {", ".join(short(x) for x in also)}'] if also else [])
        if bits: res.append(f'Not this variant: {short(g["fr"])} {", ".join(hm(d) for d in sorted(ds))}, which {" and ".join(bits)}')
    return res

def stops(y):
    li = ''; L = y['legs']; multi = len({l for g in L for l in g['lines']}) > 1; n = 0; notes = []
    for i, g in enumerate(L):
        nx = L[(i + 1) % len(L)]; joins = nx['stops'][0] == g['stops'][-1]
        seq = g['stops'][:-1] if joins else g['stops']
        for j, z in enumerate(seq):
            n += 1; tag = ''
            if j == 0 and multi and L[i - 1]['lines'][0] != g['lines'][0]: tag = f' <small>(numbered {E(g["lines"][0])} from here)</small>'
            if j == len(seq) - 1 and not joins: tag += ' <small>(everyone gets off)</small>'
            li += f'<li>{"<b>" + E(z) + "</b>" if j == 0 and not g["untimed"] else E(z)}{tag}</li>'
        if not g['untimed']: notes += variants(g)
    assert n < 256, (y['name'], n)
    return (f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol><p>Then {E(L[0]["stops"][0])} again, stop 1.</p>'
            + ''.join(f'<p>{E(x)}.</p>' for x in notes) + '</div>')

def day(g):
    return ' '.join((f'<b>{hm(t["d"])}</b>' if t['dev'] == 0 else hm(t['d']) if t['dev'] <= 3 else f'<span class="warn">{hm(t["d"])}</span>')
                    for t in sorted(g.get('trips', []), key=lambda t: t['d']) if 300 <= t['d'] < 1380)

def bus_lis(L_old):
    """{bus number: <li> as drawn on the 20 Oct card} for an old card"""
    h = D()['HTML']; m = re.search(rf'<article\b[^>]*\bid="l-{re.escape(L_old)}"', h)
    if not m: return {}
    a = h[m.start():h.find('</article>', m.start())]
    return {re.search(r'data-v="([^"]+)"', x).group(1): x for x in re.findall(r'<li class="v [^"]*">[\s\S]*?</li>', a)}

def buses(name):
    """the buses of a Simutrans line: the 20 Oct roster's of the game line it is typed into, the first `need` of them used"""
    G = D()['GAME']['buses'][name]; out = ''; spare = ''
    for num, old_card, state, why in G:
        if state == 'extra':
            out += f'<li class="v added"><span class="num veh"><b>{E(num)}</b></span><span class="addn">{E(why)}</span></li>'; continue
        li = bus_lis(old_card).get(num, f'<li class="v seen"><span class="num veh" data-v="{E(num)}"><b>{E(num)}</b></span></li>')
        if state == 'spare':
            li = re.sub(r'<li class="v [^"]*">', '<li class="v spare">', li, 1)
            li = re.sub(r'<span class="addn"[^>]*>[\s\S]*?</span>', f'<span class="addn">{E(why)}</span>', li, 1); spare += li
        else:
            li = re.sub(r'<li class="v spare">', '<li class="v seen">', li, 1)
            if why: li = re.sub(r'(<span class="addn"[^>]*>)([\s\S]*?)(</span>)', lambda m: m.group(1) + m.group(2) + ' · ' + E(why) + m.group(3), li, 1)
            out += li
    ns = spare.count('<li')
    return f'<ul class="vs">{out}</ul>' + (f'<details class="nn"><summary>{ns} more, not needed now (park)</summary><ul class="vs">{spare}</ul></details>' if spare else '')

def card(cid, opt, spec, group):
    import build as b
    d = D(); L = cid[2:]; x = d['S'][L]; c = d['C'][L]; CF = d['CF']
    need = sum(y['need'] for y in x['sim'])
    lics = sorted({k for y in x['sim'] for g in y['legs'] for q in g['lines'] for k in d['C'][q]['lics']})
    ops = sorted({a['operator'] for a in CF['areas'] for k in lics if k.startswith(a['prefix'])} | ({'Transdev Slezsko'} if any(k.startswith('863') for k in lics) else set()))
    body = f'<p class="lnote"><b>{len(x["sim"])} Simutrans line{"s" if len(x["sim"]) > 1 else ""}:</b> ' + '; '.join(
        f'{E(y["name"])} every {y["every"]}, {y["need"]} bus{"es" if y["need"] > 1 else ""}' + (f' (typed into your game line {E(d["GAME"]["game"][y["name"]])})' if d['GAME']['game'].get(y['name']) not in (None, y['name']) else ' (a line to build)' if y['name'] in d['GAME']['new'] else '')
        for y in x['sim']) + '.</p>'
    if x.get('note'): body += f'<p class="lnote">{E(x["note"])}</p>'
    th = CF.get('through_notes', {}).get(L)
    if th: body += f'<p class="lnote"><b>Through buses:</b> {E(th)}</p>'
    if x.get('core'): body += f'<p class="lnote"><b>Core points:</b> {" · ".join(E(s) for s in x["core"])}</p>'
    for y in x['sim']:
        waits = '; '.join(f'{E(short(k.split(" (")[0]))} {", ".join(map(str, v))} min' for k, v in y['waits'].items())
        body += (f'<div class="sched"><h4>Simutrans line {E(y["name"])} · every {y["every"]} min · {y["need"]} bus{"es" if y["need"] > 1 else ""}</h4>'
                 + (f'<p class="lnote">{E(y["why"])}</p>' if y.get('why') else '')
                 + f'<div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{rows(y)}</tbody></table></div>'
                 + f'<p class="need">Model hours {hm(y["window"][0])}–{hm(y["window"][1])}. Waits at the ends: {waits}.</p>' + stops(y)
                 + '<details><summary>Real departures, whole day</summary>' + ''.join(f'<p><b>{E(g["fr"])} →</b> {day(g)}</p>' for g in y['legs'] if not g['untimed'])
                 + '<p class="win">Bold = on the minute, orange = more than 3 min off the typed minutes.</p></details></div>')
        body += f'<p class="brsub">Buses on {E(y["name"])}</p>' + buses(y['name'])
    title = E(re.sub(r'^MHD [^:]*: ?', '', c['name']))
    sub = f'{E(", ".join(ops))} · licence {", ".join(lics)} · {sum(d["C"][q]["trips"] for q in {q for y in x["sim"] for g in y["legs"] for q in g["lines"]})} trips on Tue 15 Dec 2026'
    data = f'data-src="{SRC}#{E(cid)}" data-hash="HASH"'
    return b.article(cid, group['mode'], opt.get('label') or L, title, sub, need, 'buses needed', body, data)
