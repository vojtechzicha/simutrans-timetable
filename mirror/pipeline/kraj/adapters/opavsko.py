"""Adapter for the moved ODIS Opavsko / Vítkovsko / Hlučínsko + MHD Opava cards (pages opavsko and opava), state of Tue 15 Dec 2026.

The cards are drawn from the new-state pipeline folders pipeline/opavsko and pipeline/opava (schedule.json, line_class.json, roster.json,
config.json; authoring/stops_1215.json for each leg's road and the trips of the row that run another road; authoring/moves_1215.json),
in the PID look (build.article), with the source card's id and data-src="odis-opavsko-vitkovsko-hlucinsko#l-NNN". A card whose game values,
stops and buses did not change keeps the source card's hash (nothing to type); a changed card gets its own hash, a "To type" box and an
entry in the sheet's change list. Each bus is the source sheet's own vehicle cell (same number, type, paint, pak object).
card(cid, opt, spec, group) is called by build.py for spec cards ["%opavsko", "l-NNN"] / ["%opava", "l-NNN"]; sections() gives the
sheet's To check, Left out, In the game, Operators and Pak128 sections (spec_1215.py writes them into kraj/sheets/<page>.json)."""
import collections, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); KRAJ = os.path.dirname(HERE); PIPE = os.path.dirname(KRAJ)
if KRAJ not in sys.path: sys.path.insert(0, KRAJ)
B = sys.modules['__main__'] if hasattr(sys.modules['__main__'], 'article') else __import__('build')
import regional
SLUG = 'odis-opavsko-vitkovsko-hlucinsko'
E = lambda s: html.escape(str(s), quote=True)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
ld = lambda p: json.load(open(p, encoding='utf-8'))
SRC_DIR = os.path.join(PIPE, 'odis-regional-opavsko')
SRC_S = ld(os.path.join(SRC_DIR, 'data', 'derived', 'schedule.json')); SRC_S.pop('_coverage', None)
SRC_R = ld(os.path.join(SRC_DIR, 'data', 'derived', 'roster.json'))['lines']
AUTH = os.path.join(PIPE, 'opavsko', 'authoring')
STOPS = ld(os.path.join(AUTH, 'stops_1215.json')); MOVES = ld(os.path.join(AUTH, 'moves_1215.json'))
GONE = {'237': '236', '255': '252'}          # lines drawn on another card (switching rounds)
UNIT = {'201': 'trolleybus', '202': 'trolleybus', '203': 'trolleybus', '204': 'trolleybus'}

class Base:
    def __init__(s, folder):
        D = os.path.join(PIPE, folder, 'data', 'derived')
        s.S = ld(os.path.join(D, 'schedule.json')); s.cov = s.S.pop('_coverage'); s.C = ld(os.path.join(D, 'line_class.json'))
        s.R = ld(os.path.join(D, 'roster.json'))['lines']; s.CF = ld(os.path.join(PIPE, folder, 'config.json'))
        s.off = {v: k for k, v in s.CF.get('terminus_alias', {}).items()}; s.lab = {}
    # regional.Region's row, stop list and whole-day helpers, on this sheet's data
    L = regional.Region.L; end = regional.Region.end; rows = regional.Region.rows; stops = regional.Region.stops; day = regional.Region.day
_B = {}
def base(L):
    for f in ('opavsko', 'opava'):
        b = _B.setdefault(f, Base(f))
        if L in b.S: return b
    raise KeyError(L)

# ---------------------------------------------------------------- the source sheet: vehicle cells, wire tables, card hashes
_SRC = {}
def src_html():
    if 'h' not in _SRC: _SRC['h'] = B.src(SLUG).html
    return _SRC['h']
def src_li(num, plate=None):
    """the source sheet's cell of a bus (the same <li> wherever the bus is listed as used)"""
    h = src_html()
    for m in re.finditer(r'<li class="v (?:seen|added)"><span class="num veh" data-v="' + re.escape(num) + r'">', h):
        li = B.element(h, m.start(), 'li')
        if plate is None or plate in li: return li
    raise KeyError((num, plate))
def wire_table(L):
    a = B.src(SLUG).article('l-' + L) or ''
    m = re.search(r'<div class="sched"><h4>Overhead wire</h4>[\s\S]*?</table></div>', a)
    return m.group(0) + '</div>' if m else ''

# ---------------------------------------------------------------- what changed against the source (typed values, stops, buses)
def fold(P, sets):
    Q = P; ss = {v % P for v in sets}; sets = sorted(sets)
    for p in range(1, P):
        if P % p == 0 and len(ss) >= 2 and {(v + p) % P for v in ss} == ss: Q = p; sets = sorted({v % p for v in sets}); break
    return Q, sets
def typed(sim):
    out = []
    for g in sim['legs']:
        if g['untimed']: out.append((g['fr'], g['to'], 0, [], g['lines'])); continue
        Q, st = fold(sim['every'], g['set']); out.append((g['fr'], g['to'], Q, st, g['lines']))
    return out
def buses(R, name):
    for v in R.values():
        for s in v:
            if s['name'] == name: return [(b['num'], b.get('plate')) for k in ('seen', 'designed') for b in s[k]]
    return []
def val(Q, st): return 'no timetable' if not Q else f'every {Q}, offset {st[0]}' + (f', also at {" ".join(map(str, st[1:]))}' if st[1:] else '')
def changes(L):
    """[html items] of what to type for this card's Simutrans lines (old source state -> 15 Dec state); [] = nothing"""
    b = base(L); new = {s['name']: s for s in b.S[L]['sim']}
    olds = {s['name']: s for l in [L] + [k for k, v in GONE.items() if v == L] for s in SRC_S.get(l, {}).get('sim', [])}
    items = []
    for n, s in new.items():
        o = olds.get(n)
        if not o:
            items.append(f'<b>Build {E(n)}</b> (every {s["every"]}, {s["need"]} bus{"es" if s["need"] > 1 else ""}): a new Simutrans line, entries and stops as on the card.'); continue
        bits = []
        for (fr, to, q0, s0, _), (fr1, to1, q1, s1, _) in zip(typed(o), typed(s)):
            if (q0, s0) != (q1, s1): bits.append(f'{E(fr)} → {E(to)}: {val(q0, s0)} → <b>{val(q1, s1)}</b>')
        for i, (g0, g1) in enumerate(zip(o['legs'], s['legs'])):
            st0 = g0['stops']; st1 = g1['stops']
            if st0 != st1:
                drop = [x for x in st0 if x not in st1]; add = [x for x in st1 if x not in st0]
                if drop or add: bits.append(f'stops {E(g1["fr"])} → {E(g1["to"])}: ' + '; '.join(([f'remove {E(" · ".join(drop))}'] if drop else []) + ([f'add {E(" · ".join(add))}'] if add else [])))
                else:
                    dup = collections.Counter(st0) - collections.Counter(st1)
                    bits.append(f'stops {E(g1["fr"])} → {E(g1["to"])}: ' + ('; '.join(f'{E(z)} once (it was in the list twice)' for z in dup) if dup else 'new order as on the card'))
        if o['need'] != s['need']: bits.append(f'buses {o["need"]} → <b>{s["need"]}</b>')
        bo, bn = buses(SRC_R, n), buses(b.R, n)
        inn = [x for x in bn if x not in bo]; out = [x for x in bo if x not in bn]
        if inn: bits.append('bus in: ' + ', '.join(E(x[0] if x[0] != '?' else x[1]) + (f' (from {E(next((m["frm"] for m in MOVES if m["bus"] == x[0] and m["to"] == n), ""))})' if any(m['bus'] == x[0] and m['to'] == n and m['frm'] for m in MOVES) else '') for x in inn))
        if out: bits.append('bus out: ' + ', '.join(E(x[0] if x[0] != '?' else x[1]) + (f' (to {E(next(m["to"] for m in MOVES if m["bus"] == x[0] and m["frm"] == n))})' if any(m['bus'] == x[0] and m['frm'] == n and m['to'] for m in MOVES) else ' (park it)') for x in out))
        if bits: items.append(f'<b>{E(n)}</b>: ' + '; '.join(bits))
    for n, o in olds.items():
        if n not in new:
            bo = buses(SRC_R, n)
            items.append(f'<b>Delete {E(n)}</b> (its trips are on {", ".join(E(x) for x in new if x not in olds)} now); its bus{"es" if len(bo) > 1 else ""} '
                         + ', '.join(E(x[0] if x[0] != '?' else x[1]) + (f' to {E(next(m["to"] for m in MOVES if m["bus"] == x[0] and m["frm"] == n))}' if any(m['bus'] == x[0] and m['frm'] == n and m['to'] for m in MOVES) else ' parked') for x in bo) + '.')
    return items

# ---------------------------------------------------------------- the card
def variant_notes(L, s):
    out = ''
    for i, g in enumerate(s['legs']):
        st = STOPS.get(L, {}).get(s['name'], {}).get(str(i))
        if not st or g['untimed']: continue
        txt = f'This variant: {E(g["fr"])} {", ".join(st["times"])}.'
        for o in st['other']:
            bit = ([f'skip {", ".join(o["without"])}'] if o['without'] else []) + ([f'also stop at {", ".join(o["also"])}'] if o['also'] else [])
            txt += f' Not this variant: {E(g["fr"])} {", ".join(o["times"])}, which {E(" and ".join(bit))}.'
        out += f'<p>{txt}</p>'
    return out
def card(cid, opt, spec, group):
    L = cid[2:]; b = base(L); x = b.S[L]; c = b.C[L]; unit = UNIT.get(L, 'bus'); us = unit + 'es'
    need = sum(y['need'] for y in x['sim'])
    body = f'<p class="lnote"><b>{len(x["sim"])} Simutrans line{"s" if len(x["sim"]) > 1 else ""}:</b> ' + '; '.join(
        f'{E(y["name"])} every {y["every"]}, {y["need"]} {unit if y["need"] == 1 else us}' for y in x['sim']) + '.</p>'
    note = b.CF['lines'][L].get('note') or x.get('note')
    if note: body += f'<p class="lnote">{E(note)}</p>'
    if x.get('core'): body += f'<p class="lnote"><b>Core points:</b> {" · ".join(E(z) for z in x["core"])}</p>'
    for y in x['sim']:
        waits = '; '.join(f'{E(k)} {", ".join(map(str, v))} min' for k, v in y['waits'].items())
        body += (f'<div class="sched"><h4>Simutrans line {E(y["name"])} · every {y["every"]} min · {y["need"]} {unit if y["need"] == 1 else us}</h4>'
                 + f'<div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{b.rows(y)}</tbody></table></div>'
                 + f'<p class="need">Window {hm(y["window"][0])}–{hm(y["window"][1])}. Waits at the ends: {waits}.</p>'
                 + b.stops(y).replace('</div>', variant_notes(L, y) + '</div>', 1)
                 + '<details><summary>Real departures, whole day</summary>' + ''.join(f'<p><b>{E(g["fr"])} →</b> {b.day(g)}</p>' for g in y['legs'] if not g['untimed'])
                 + '<p class="win">Bold = on the minute, orange = more than 3 min off.</p></details></div>')
        rs = next(s for s in b.R[L] if s['name'] == y['name'])
        lis = ''.join(src_li(v['num'], v.get('plate')) for k in ('seen', 'designed') for v in rs[k])
        body += f'<p class="brsub">{"Trolleybuses" if unit != "bus" else "Buses"} on {E(y["name"])}</p><ul class="vs">{lis}</ul>'
    body += wire_table(L)
    AR = {a['id']: a for a in b.CF['areas']}
    ops = ' · '.join(dict.fromkeys(f"{AR[a]['name']}, {AR[a]['operator']}" for a in c['areas'] if a in AR)) or 'other contract area'
    title = E(regional.full(re.sub(r'^\(M\.Hoštice\)\s*', '', c['name'])))
    sub = f'{E(ops)} · licence {", ".join(c["lics"])} · {c["trips"]} trips on the day, {c["first"]}–{c["last"]}'
    if L in GONE.values():
        k = next(k for k, v in GONE.items() if v == L); ck = base(k).C[k]
        sub += f' · with {k} ({", ".join(ck["lics"])}, {ck["trips"]} trips)'
    ch = changes(L)
    idx = B.src(SLUG).lines.get(cid)
    data = f'data-src="{SLUG}#{E(cid)}" data-hash="{"HASH" if ch or not idx else idx["hash"]}"'
    h = B.article(cid, group['mode'], L, title, sub, need, f'{us} needed', body, data)
    if ch: h = h.replace('</header>', '</header><!--chg--><div class="chgbox"><p>Changed since you built it. To type:</p><ul>' + ''.join(f'<li>{i}</li>' for i in ch) + '</ul></div><!--/chg-->', 1)
    return h
