"""Novojičínsko cards (spec card slug "%novojicinsko"), drawn from pipeline/novojicinsko: schedule.json (the lines of authoring/set_lines.py on the
timetable of Tue 15 Dec 2026), page/slots.json (which real trip each typed departure stands for, scripts/06_slots.py) and the kraj-wide bus handout
(registers/MSK/<date>/roster.json, read by novojicinsko/authoring/vehicles.py).
Each card keeps data-src="odis-novojicinsko-bilovecko#l-<line>", the card id of the old sheet. card(cid, opt, spec, group): opt may carry "label"."""
import collections, html, json, os, re
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(HERE); ROOT = os.path.dirname(PIPE)
BASE = os.path.join(PIPE, 'novojicinsko'); SRC = 'odis-novojicinsko-bilovecko'
E = lambda s: html.escape(str(s), quote=True)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
ld = lambda p: json.load(open(p, encoding='utf-8'))
_D = {}
def D():
    if not _D:
        d = os.path.join(BASE, 'data', 'derived')
        _D.update(S=ld(os.path.join(d, 'schedule.json')), C=ld(os.path.join(d, 'line_class.json')), T=ld(os.path.join(d, 'trips.json')), CF=ld(os.path.join(BASE, 'config.json')),
                  SL=ld(os.path.join(BASE, 'page', 'slots.json')))
    return _D
_L = []
def nm(s):
    if not _L:
        import importlib, sys
        sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = BASE
        import lib; importlib.reload(lib); _L.append(lib)
    return _L[0].AL(_L[0].nm(s))
GEN = {'autobusové nádraží': '', 'autobusová stanice': '', 'železniční stanice': ' station', 'náměstí': ', náměstí', 'střed': ', střed', 'škola': ', škola', 'restaurace Beseda': ', Beseda', 'obecní úřad': ', obecní úřad'}
def short(s):
    """a stop name short enough for a note: the town alone for its bus station, the part after the town where that names the place"""
    t, r = s.split(', ', 1) if ', ' in s else (s, None)
    return s if r is None else t + GEN[r] if r in GEN else r
plural = lambda n, w='bus', ws='buses': f'{n} {w if n == 1 else ws}'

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

def fit(y, k, g):
    """what the row's departures of 12:00-20:00 are in reality"""
    v = D()['SL']['rows'][y['name']][str(k)]; real = [x for x in v if 'dep' in x]; out = [f'{g["rt"]} min to {E(short(g["to"]))}']; small = []
    if y['every'] < 480:
        e = sum(x['off'] == 0 for x in real)
        out.append(f'12:00–20:00: {len(v)} departures, a real bus within 3 min of {len(real)}' + (f' ({e} on the minute)' if e else ''))
    else:
        if len(real) == len(v): out.append('a real bus' if len(v) == 1 else 'all real buses')
        for x in v:
            if 'dep' not in x and (say := next(z for z in D()['CF']['lines'][y['card']]['sim'] if z['name'] == y['name'])['legs'][k].get('say')): small.append(f'{x["t"]}: {say}')
            elif 'dep' not in x: small.append(f'{x["t"]}: no afternoon bus' + (f', the time of the {x["other"]} bus' if x['other'] else ''))
    for x in real:
        b = []
        if x['starts'] and x['starts'] != x['ends']: b.append(f'starts at {short(x["starts"])} at {x["dep"]}')
        if x['before']: b.append(f'comes from {short(x["before"])}')
        if x['ends']: b.append(f'ends at {short(x["ends"])}')
        if x['beyond']: b.append(f'goes on to {x["beyond"]}')
        if y['every'] == 480 and b: small.append(f'the real {x["t"]} ' + ' and '.join(b))
        if x['also']:
            a = x['also']; small.append(f'the real {x["t"]} also stops at ' + (', '.join(short(z) for z in a) if len(a) <= 4 else f'{short(a[0])} – {short(a[-1])} ({len(a)} stops) instead of this road'))
    return '; '.join(out) + ''.join(f'<small>{E(s)}</small>' for s in small)

def rows(y):
    out = ''; multi = len({l for g in y['legs'] for l in g['lines']}) > 1; P = y['every']
    for k, g in enumerate(y['legs']):
        ent = f'{E(g["fr"])} <span class="arr">→ {E(g["to"])}</span>' + (f'<br><small>as {E(g["lines"][0])}</small>' if multi and g['note'] != 'empty' else '')
        if g['untimed']:
            t = 'the bus runs straight on, no time to type' if g['note'] == 'through' else 'everyone gets off; the bus goes on empty as soon as it arrives'
            out += f'<tr><td>{ent}</td><td class="n sv">0</td><td class="n">–</td><td>–</td><td class="fit">{t}; {"about " if g["note"] == "empty" else ""}{g["rt"]} min</td></tr>'; continue
        Q, sets = fold(P, g['set']); cell = lambda v: f'<span class="sv">{v}</span><small class="real">{clock(Q, (v + 61) % Q)}</small>'
        out += f'<tr><td>{ent}</td><td class="n sv">{Q}</td><td class="n">{cell(sets[0])}</td><td>{" ".join(cell(v) for v in sets[1:]) or "–"}</td><td class="fit">{fit(y, k, g)}</td></tr>'
    return out

def stops(y):
    li = ''; L = y['legs']; n = 0
    for i, g in enumerate(L):
        nx = L[(i + 1) % len(L)]; joins = nx['stops'][0] == g['stops'][-1]; seq = g['stops'][:-1] if joins else g['stops']
        for j, z in enumerate(seq):
            n += 1; tag = ''
            if j == 0:
                if g['note'] == 'empty': tag = ' <small>(everyone gets off; empty from here)</small>'
                elif L[i - 1]['note'] != 'empty' and L[i - 1]['lines'][0] != g['lines'][0] or (i == 0 or L[i - 1]['note'] == 'empty') and len({l for x in L for l in x['lines']}) > 1: tag = f' <small>(numbered {E(g["lines"][0])} from here)</small>'
            if j == len(seq) - 1 and not joins: tag += ' <small>(everyone gets off)</small>'
            li += f'<li>{"<b>" + E(z) + "</b>" if j == 0 and not g["untimed"] else E(z)}{tag}</li>'
    assert n < 256, (y['name'], n)
    return f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol><p>Then {E(L[0]["stops"][0])} again, stop 1.</p></div>'

def day(L):
    """every real trip of the card's own numbers, whole day, by pair of ends; bold = the bus has a departure within 3 minutes here"""
    d = D(); mine = [q for q in [L] + [k for k, c in d['CF']['on_card'].items() if c == L]]; out = ''
    for q in mine:
        no = {(x['dep'], x['fr'], x['to']) for x in d['SL']['lines'].get(q, {}).get('noslot', [])}; g = collections.OrderedDict()
        for t in sorted(d['T'].get(q, []), key=lambda t: t['times'][0]):
            a, b, m = nm(t['stops'][0]), nm(t['stops'][-1]), t['times'][0]; x = hm(m)
            if 720 <= m < 1200: x = f'<span class="warn">{x}</span>' if (x, a, b) in no else f'<b>{x}</b>'
            g.setdefault((a, b), []).append((m, x))
        for (a, b), v in sorted(g.items(), key=lambda kv: -len(kv[1])):
            out += f'<p><b>{E(q) + ": " if len(mine) > 1 else ""}{E(a)} → {E(b)}</b> ' + ' '.join(x for _, x in v) + '</p>'
    return f'<details><summary>Real buses, whole day</summary>{out}<p class="win">Bold = a departure here within 3 minutes, orange = none (12:00–20:00 only).</p></details>'

def V():
    """authoring/vehicles.py of the track: the buses of the kraj-wide handout"""
    if 'V' not in D():
        import importlib.util
        s = importlib.util.spec_from_file_location('novojicinsko_vehicles', os.path.join(BASE, 'authoring', 'vehicles.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); D()['V'] = m
    return D()['V']
def F():
    """authoring/full_names.py of the track: stop names written out"""
    if 'F' not in D():
        import importlib.util
        s = importlib.util.spec_from_file_location('novojicinsko_names', os.path.join(BASE, 'authoring', 'full_names.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); D()['F'] = m
    return D()['F']
def buses(y): return f'<p class="brsub">Buses on {E(y["name"])}</p><ul class="vs">{"".join(V().li(v) for v in V().of(y["name"], y["need"]))}</ul>'

def simplified(L, x):
    """one sentence: how the interval compares with the real line"""
    q = D()['SL']['lines'][L]; iv = [y for y in x['sim'] if y['every'] < 480]; cut = D()['CF']['lines'][L].get('cut')
    if not iv or not sum(q['real']): return ''
    r = [v for y in iv for k in D()['SL']['rows'][y['name']].values() for v in k]; hit = sum('dep' in v for v in r) / len(r); real = len(q['noslot']) <= .25 * sum(q['real'])
    if real and hit >= .8 and not cut: return ''
    n = lambda v: plural(v[0] or v[1], 'departure', 'departures') if not min(v) and min(q['real']) == 0 else f'{v[0]} departures each way' if v[0] == v[1] else f'{v[0]} and {v[1]} departures'
    nr = lambda v: str(v[0] or v[1]) if not min(v) else f'{v[0]} each way' if v[0] == v[1] else f'{v[0]} and {v[1]}'
    if real and any(v == L for v in D()['CF']['on_card'].values()): return 'The real times, repeated all day.'
    lead = 'The real times, repeated all day' if real else '<b>Simplified:</b> even intervals instead of the real times'
    more = [k for k, v in D()['CF']['on_card'].items() if v == L and any(k in g['lines'] and not g['untimed'] for y in iv for g in y['legs'])]      # another number with interval departures on this card
    typed, true = list(q['typed']), list(q['real'])
    for k in more:                                                # added up in the same direction: turned round where it starts where the first number ends
        z = D()['SL']['lines'][k]; t = lambda s: s.split(', ')[0]; o = -1 if t(z['frm'][0]) == t(q['frm'][1]) or t(z['frm'][1]) == t(q['frm'][0]) else 1; typed = [a + b for a, b in zip(typed, z['typed'][::o])]; true = [a + b for a, b in zip(true, z['real'][::o])]
    return f'{lead}; between 12:00 and 20:00 {n(typed)} here, in reality {nr(true)}{", " + E(cut) if cut else ""}.'

def card(cid, opt, spec, group):
    import build as b
    d = D(); L = cid[2:]; x = d['S'][L]; c = d['C'][L]; CF = d['CF']; need = sum(y['need'] for y in x['sim'])
    qs = {q for y in x['sim'] for g in y['legs'] for q in g['lines']}; own = [L] + [k for k, v in CF['on_card'].items() if v == L]
    lics = sorted({k for q in own for k in d['C'][q]['lics']}); al = sorted({k for q in qs for k in d['C'][q]['lics']})
    ops = sorted({a['operator'] for a in CF['areas'] for k in lics if k.startswith(a['prefix'])} | {n for p, n in (('863', 'Transdev Slezsko'), ('902', 'Z-Group bus'), ('903', 'Z-Group bus')) if any(k.startswith(p) for k in lics)})
    body = f'<p class="lnote"><b>{len(x["sim"])} Simutrans line{"s" if len(x["sim"]) > 1 else ""}:</b> ' + '; '.join(f'{E(y["name"])} every {y["every"]}, {plural(y["need"])}' for y in x['sim']) + '.</p>'
    body += f'<p class="lnote">{E(x["note"])}</p>'
    s = simplified(L, x)
    if s: body += f'<p class="lnote">{s}</p>'
    for y in x['sim']:
        y['card'] = L; ends = collections.OrderedDict()
        for k, v in y['waits'].items(): ends.setdefault(short(re.sub(r' \(\d+\)$', '', k)), []).extend(v)
        waits = '; '.join(f'{E(k)} {", ".join(str(z) for z in v)} min' for k, v in ends.items() if any(v))
        body += (f'<div class="sched"><h4>Simutrans line {E(y["name"])} · every {y["every"]} min · {plural(y["need"])}</h4>' + (f'<p class="lnote">{E(y["why"])}</p>' if y.get('why') else '')
                 + f'<div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{rows(y)}</tbody></table></div>'
                 + f'<p class="need">Waits at the ends: {waits}.</p>' + stops(y) + '</div>' + buses(y))
    body += day(L)
    sub = f'{E(", ".join(ops))} · licence {", ".join(lics)} · {sum(d["C"][q]["trips"] for q in own)} trips on Tue 15 Dec 2026'
    return b.article(cid, group['mode'], opt.get('label') or L, E(F().full(re.sub(r'^MHD [^:]*: ?', '', c['name']))), sub, need, 'buses needed', F().full(body), f'data-src="{SRC}#{E(cid)}" data-hash="HASH"')
