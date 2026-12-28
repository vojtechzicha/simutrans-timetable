"""Cards of the pages Frýdek-Místek, Třinec and Frýdecko · Těšínsko, drawn from the 15 Dec 2026 state of the ODIS Těšínsko / Třinecko / Frýdecko
sheet (odis-regional-tfj/states/2026-12-15, redesigned 22 Dec 2026): the values from schedule.json, the stop lists from data/tfj_stops.json, the
buses from the kraj-wide handout registers/MSK/<date>/roster.json (../tfj_buses.py), the notes from
odis-regional-tfj/authoring/notes_2026_12_22.py. data-src is the old sheet's card (odis-tesinsko-trinecko-frydecko#l-…), for 383 and 387 the
Ostrava bus sheet's (ostrava-bus-vypravenost#l383 / #l387)."""
import json, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(HERE); ROOT = os.path.dirname(PIPE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(PIPE, 'odis-regional-tfj', 'authoring'))
import build as b, tfj_buses
from tfj_check import stopname
from notes_2026_12_22 import NOTES
ST = os.path.join(PIPE, 'odis-regional-tfj', 'states', '2026-12-15'); ld = lambda *p: json.load(open(os.path.join(*p), encoding='utf-8'))
S = ld(ST, 'data', 'derived', 'schedule.json'); C = ld(ST, 'data', 'derived', 'line_class.json'); CF = ld(ST, 'config.json')
STOPS = ld(HERE, 'data', 'tfj_stops.json'); OLD = ld(PIPE, 'odis-regional-tfj', 'data', 'derived', 'schedule.json')
T_ = ld(ST, 'data', 'derived', 'trips.json')
os.environ['ODIS_BASE'] = ST; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); _a, sys.argv = sys.argv, sys.argv[:1]
import lib as _lib
sys.argv = _a; _n = {}; _nm = lambda x: _n.setdefault(x, _lib.nm(x))
TRIPS = {L: [([_nm(x) for x in t['stops']], t['times']) for t in tr] for L, tr in T_.items()}
AID = {a['id']: a for a in CF['areas']}; E = b.E; hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
OLDB = {'383': 2, '387': 2}
def clock(P, r):
    if 60 % P == 0: return ':%02d' % (r % 60)
    if P < 60: return ' '.join(sorted({hm(t) for t in range(720 + (r - 720) % P, 840, P)}, key=lambda z: int(z.replace(':', '')))) + ' …'
    ts = sorted(t % 1440 for t in range(r, r + 1440, P))
    return ' · '.join(hm(t) for t in ts) if P >= 240 else ' · '.join(hm(t) for t in ts if 720 <= t < 1200) + ' …'
def key(L): return ('l' if L in ('383', '387') else 'l-') + L
def Z(z): return E(stopname(z))
def ends(g):
    """the line number a row starts with and the one it ends with"""
    n = re.findall(r'\d{3}', g['nums'][0]); ch = g.get('change') or []
    return n[0], ch[-1][1] if ch else n[-1] if '+' in g['nums'][0] else n[0]
def rows(s, st):
    P = s['every']; out = ''; it = iter([g for g in st if g['sim'] == s['name'] and not g.get('gap')])
    for g in s['legs']:
        r = next(it); to = r['stops'][-1]
        num = re.findall(r'\d{3}', g['lines'][0]); ch = [(z, l) for z, l in r.get('change') or [] if l != num[0]]
        lab = ''
        if ch: lab = f'as {num[0]}' + ''.join(f', from {z} as {l}' for z, l in ch)
        elif len({q for x in s['legs'] if not x['untimed'] for l in x['lines'] for q in re.findall(r'\d{3}', l)}) > 1 and not g['untimed']: lab = f'as {num[0]}'
        if not lab and not g['untimed'] and sum((x['fr'], x['to']) == (g['fr'], g['to']) for x in s['legs']) > 1: lab = f'by {r["stops"][1].split(", ")[-1]} first'
        ent = f'{Z(r["stops"][0])} <span class="arr">→ {Z(to)}</span>' + (f'<br><small>{Z(lab)}</small>' if lab else '')
        if g['untimed']: out += f'<tr><td>{ent}</td><td class="n sv">0</td><td class="n">–</td><td>–</td><td class="fit">empty, leaves on arrival; {g["rt"]} min</td></tr>'; continue
        cell = lambda v: f'<span class="sv">{v}</span><small class="real">{clock(P, (v + 61) % P)}</small>'
        order = sorted(g['set'], key=lambda v: ((v + 61) % P - 720) % P)
        out += (f'<tr><td>{ent}</td><td class="n sv">{P}</td><td class="n">{cell(order[0])}</td><td>{" ".join(cell(v) for v in order[1:]) or "–"}</td>'
                f'<td class="fit">{g["rt"]} min</td></tr>')
    return out
def order(st):
    """the entries of one Simutrans line in building order: [(stop, timed, what happens there)]. A row's last stop is the next row's first where the
    bus stays; it is an entry of its own where the bus runs on empty (a gap to another stop, or an empty run back)."""
    t = [g for g in st if not g.get('gap')]; out = []
    for i, g in enumerate(t):
        if g.get('untimed'): continue
        nx, pv = t[(i + 1) % len(t)], t[i - 1]; ch = {z: l for z, l in g.get('change') or [] if l != ends(g)[0]}
        joins = not nx.get('untimed') and nx['stops'][0] == g['stops'][-1]
        for j, z in enumerate(g['stops'][:-1] if joins else g['stops']):
            tag = ''
            if j == 0 and len(t) > 1 and not pv.get('untimed') and pv['stops'][-1] == z and ends(pv)[1] != ends(g)[0]: tag = f'everyone gets off, from here {ends(g)[0]}'
            if not out and not tag and (any(q.get('change') or ends(q)[0] != ends(q)[1] for q in t) or len({ends(q)[0] for q in t if not q.get('untimed')}) > 1): tag = f'numbered {ends(g)[0]} from here'
            if j and z in ch: tag = f'numbered {ch.pop(z)} from here'
            if not joins and j == len(g['stops']) - 1: tag = 'everyone gets off, the bus runs on empty' if nx.get('untimed') or _lib.AL(nx['stops'][0]) != _lib.AL(z) else 'everyone gets off'
            out.append((z, j == 0, tag))
    return out
def stops(st):
    notes = []; ent = order(st); n = len(ent)
    li = ''.join(f'<li>{"<b>" + Z(z) + "</b>" if b_ else Z(z)}{f" <small>({E(tag)})</small>" if tag else ""}</li>' for z, b_, tag in ent)
    for g in st:
        if g.get('other') and len(g['other']) <= 6:
            for o in g['other']:
                bit = ([f'skip {", ".join(o["without"][:6])}{" …" if len(o["without"]) > 6 else ""}'] if o['without'] else []) + ([f'also stop at {", ".join(o["also"][:6])}{" …" if len(o["also"]) > 6 else ""}'] if o['also'] else [])
                notes.append(f'{g["stops"][0]} {", ".join(o["times"])}: these real trips {" and ".join(bit)}')
    assert n < 256, (st[0]['sim'], n)
    return (f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol><p>Then {Z(st[0]["stops"][0])} again, stop 1.</p></div>', notes)
def kind(L): return tfj_buses.KIND[C[L]['areas'][0]]
def day(g, r, P):
    """every real departure of the row's line numbers from its first stop onto its road, whole day"""
    nx = set(r['stops'][1:6]); fr = r['stops'][0]; d = set()
    for l in {q for l in g['lines'] for q in re.findall(r'\d{3}', l)}:
        for st, tm in TRIPS.get(l, []):
            for i, z in enumerate(st[:-1]):
                if z == fr and st[i + 1] in nx: d.add(tm[i]); break
    dev = lambda m: min(min((m - x) % P, (x - m) % P) for x in g['real'])
    return ' '.join(f'<b>{hm(m)}</b>' if dev(m) == 0 else hm(m) if dev(m) <= 3 else f'<span class="warn">{hm(m)}</span>' for m in sorted(d) if 240 <= m < 1440)
def card(cid, opt, spec, group):
    L = re.search(r'\d+', cid).group(0); x, c, st = S[L], C[L], STOPS[key(L)]; need = sum(s['need'] for s in x['sim'])
    ops = sorted({AID[a].get('operator', 'Transdev Slezsko') for a in c['areas']})
    old = OLDB.get(L) or sum(s['need'] for s in OLD.get(L, {}).get('sim', []))
    body = (f'<p class="lnote"><b>{len(x["sim"])} Simutrans line{"s" if len(x["sim"]) > 1 else ""}:</b> ' + '; '.join(f'{E(s["name"])} every {s["every"]}, {s["need"]} bus{"es" if s["need"] > 1 else ""}' for s in x['sim'])
            + '.' + '</p>'
            + f'<p class="lnote">{E(NOTES[L])}{(" " + E(opt["simplified"])) if opt.get("simplified") else ""}</p>')
    for s in x['sim']:
        sl = [g for g in st if g['sim'] == s['name']]; lst, notes = stops(sl)
        body += (f'<div class="sched"><h4>Simutrans line {E(s["name"])} · every {s["every"]} min · {s["need"]} bus{"es" if s["need"] > 1 else ""}</h4>'
                 f'<div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Running time</th></tr></thead><tbody>{rows(s, sl)}</tbody></table></div>' + lst
                 + '<details><summary>Real departures</summary>' + ''.join(f'<p><b>{Z(g["fr"])} →</b> {day(g, r_, s["every"]) or "none starts here"}</p>' for g, r_ in zip(s['legs'], [y for y in sl if not y.get('gap')]) if not g['untimed'])
                 + ''.join(f'<p class="win">{Z(z)}.</p>' for z in notes) + '<p class="win">Whole day. Bold = on the minute, orange = more than 3 min from a slot.</p></details></div>')
        body += f'<p class="brsub">Buses on {E(s["name"])}</p><ul class="vs">{"".join(tfj_buses.li(v, kind(L)) for v in tfj_buses.of(s["name"], s["need"]))}</ul>'
    home = f'ostrava-bus-vypravenost#l{L}' if L in ('383', '387') else f'odis-tesinsko-trinecko-frydecko#l-{L}'
    sub = f'{E(", ".join(ops))} · licence {", ".join(c["lics"])} · {c["trips"]} trips a day, {c["first"]}–{c["last"]}'
    name = E(re.sub(r'\s*-\s*', ' – ', re.sub(r',(?=\S)', ', ', c['name']).replace('Frýdek-Místek', 'Frýdek=Místek').replace('žel.st.', 'železniční stanice').replace('aut.st.pod', 'autobusová stanice pod').replace('aut.st.', 'autobusová stanice').replace('nám.T.G.Masaryka', 'nám. T. G. Masaryka').replace('rest.', 'restaurace ').replace('st.hr.', 'státní hranice')).replace('=', '-').rstrip())
    return b.article(cid, group['mode'], opt.get('label') or L, name, sub, need, 'buses needed', body, f'data-src="{home}" data-hash="HASH"')
