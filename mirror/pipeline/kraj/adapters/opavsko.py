"""Adapter for the pages Opavsko · Hlučínsko and Opava (timetable of Tue 15 Dec 2026, designed 22 Dec 2026).

The cards are drawn from the pipeline folders ../opavsko and ../opava (data/derived/schedule.json, typed.json, line_class.json, trips.json; the vehicles through opavsko/authoring/vehicles.py;
config.json for the notes; opavsko/authoring/roads.json for the real trip each row's stop list belongs to). card(cid, opt, spec, group) is called by
build.py for spec cards ["%opavsko", "l-NNN"] / ["%opava", "l-NNN"]; opavsko/authoring/spec_1222.py writes the sections with the helpers here.
Only the lines the game has with times (GAME) carry a change list, against the save export of 22 Dec 2026; the other cards are simply the line to build."""
import collections, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); KRAJ = os.path.dirname(HERE); PIPE = os.path.dirname(KRAJ)
if KRAJ not in sys.path: sys.path.insert(0, KRAJ)
B = sys.modules['__main__'] if hasattr(sys.modules['__main__'], 'article') else __import__('build')
import regional
SLUG = 'odis-opavsko-vitkovsko-hlucinsko'
E = lambda s: html.escape(str(s), quote=False)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
ld = lambda p: json.load(open(p, encoding='utf-8'))
AUTH = os.path.join(PIPE, 'opavsko', 'authoring'); ROADS = ld(os.path.join(AUTH, 'roads.json'))
sys.path.insert(0, AUTH); import texts_1222 as TX, vehicles as VE
UNIT = {'201': 'trolleybus', '202': 'trolleybus', '203': 'trolleybus', '204': 'trolleybus'}
ON_CARD = {'237': '237', '255': '252', '267': '247'}          # numbers without a card of their own
OPS = {'902': 'Z-Group bus', '903': 'Z-Group bus', '904': 'Transdev Slezsko', '905': 'Městský dopravní podnik Opava', '882': 'Transdev Morava', '884': 'Transdev Morava', '853': 'Transdev Morava', '854': 'Transdev Morava'}
FULL = [('č.46', 'č. 46'), ('n.Bud.', 'nad Budišovkou'), ('n.Moravicí', 'nad Moravicí'), ('Mor.Ostrava', 'Moravská Ostrava'), ('n.Opavou', 'nad Opavou'), ('n.Odrou', 'nad Odrou'), ('N.Jičína', 'Nového Jičína'), ('Kom.Chal.', 'Komárovské Chaloupky, '),
        ('Kom.Chaloupky', 'Komárovské Chaloupky'), ('Hoř.Kunčice', 'Hořejší Kunčice'), ('Malé Heral.', 'Malé Heraltice'), ('Mor.Harty', 'Moravské Harty'), ('Drůb.záv.', 'Drůbežářské závody'), ('has.zbroj.', 'hasičská zbrojnice'), ('hor.konec', 'horní konec'),
        ('dol.konec', 'dolní konec'), ('St.Oldřůvky', 'Staré Oldřůvky'), ('nem.', 'nemocnice'), ('hl.nádr.', 'hlavní nádraží'), ('Tř.', 'Třída '), ('Zem.tech.', 'Zemědělsko-technická '), ('rekr.stř.', 'rekreační středisko'), ('zdrav.stř.', 'zdravotní středisko'),
        ('Nové Těch.', 'Nové Těchanovice'), ('n.Des.', 'nad Desnou'), ('ObÚ', 'obecní úřad'), ('u konečné žst', 'u konečné železniční stanice'), ('hosp.', 'hospodářské '), ('B.Němcové', 'Boženy Němcové'), ('sv.Mikuláše', 'svatého Mikuláše'), ('vrát.', 'vrátnice '), ('Hor.Lhota', 'Horní Lhota')]
def nice(x):
    """a stop name written out"""
    for a, b in FULL: x = x.replace(a, b)
    x = re.sub(r'(?<=náměstí)(?=[A-ZČŠŽŘ])', ' ', x)
    return re.sub(r'\s+', ' ', re.sub(r',(?=\S)', ', ', x)).replace(' ,', ',').strip().rstrip(',')
END = [('Opava, Bílovecká TQM', 'Opava'), (', autobusová stanice', ''), (', autobusové nádraží', ''), (', železniční stanice', ''), ('Ostrava, Moravská Ostrava, Muglinovská', 'Ostrava, Muglinovská'), ('Ostrava, Přívoz, sad Boženy Němcové', 'Ostrava, sad Boženy Němcové')]
def short(x):
    """a terminus in running text"""
    x = nice(x)
    for a, b in END: x = x.replace(a, b)
    return re.sub(r'^Opava, (?=\S)', '', x) if x != 'Opava' else x
class Base:
    def __init__(s, folder):
        D = os.path.join(PIPE, folder, 'data', 'derived'); s.folder = folder
        s.S = ld(os.path.join(D, 'schedule.json')); s.cov = s.S.pop('_coverage'); s.C = ld(os.path.join(D, 'line_class.json')); s.T = ld(os.path.join(D, 'typed.json'))
        s.CF = ld(os.path.join(PIPE, folder, 'config.json')); s.TR = ld(os.path.join(D, 'trips.json')); s.V = ld(os.path.join(D, 'versions.json'))['chosen']
_B = {}
def base(L):
    for f in ('opavsko', 'opava'):
        b = _B.setdefault(f, Base(f))
        if L in b.S: return b
    raise KeyError(L)
_SRC = {}
def src_html():
    if 'h' not in _SRC: _SRC['h'] = B.src(SLUG).html
    return _SRC['h']
def wire_table(L):
    a = B.src(SLUG).article('l-' + L) or ''; m = re.search(r'<div class="sched"><h4>Overhead wire</h4>[\s\S]*?</table></div>', a)
    return m.group(0) + '</div>' if m else ''

# ---------------------------------------------------------------- lines the game has with times (save export of 22 Dec 2026)
def changes(L): return TX.GAME.get(L, [])
# ---------------------------------------------------------------- one Simutrans line
def fold(P, sets):
    Q = P; ss = {v % P for v in sets}; sets = sorted(sets)
    for p in range(1, P):
        if P % p == 0 and len(ss) >= 2 and {(v + p) % P for v in ss} == ss: Q = p; sets = sorted({v % p for v in sets}); break
    return Q, sets
is_on = lambda g: g['untimed'] and (g.get('note') or '').startswith('runs on')
def rows(b, s):
    P = s['every']; out = ''; T = b.T['sims'][s['name']]['rows']; legs = s['legs']; k = -1; i = 0
    multi = len({l for g in legs for l in g['lines'] if not g['untimed'] or is_on(g)}) > 1
    while i < len(legs):
        g = legs[i]
        if g['untimed']:
            out += f'<tr><td>{E(nice(g["fr"]))} <span class="arr">→ {E(nice(g["to"]))}</span></td><td class="n sv">0</td><td class="n">–</td><td>–</td><td class="fit">no timetable: empty run, {g["rt"]} min</td></tr>'; i += 1; continue
        k += 1; tail = []; rt = g['rt']; i += 1
        while i < len(legs) and is_on(legs[i]): tail.append(legs[i]); rt += legs[i]['rt']; i += 1
        end = (tail or [g])[-1]['to']; mid = g['to'] if tail else g['stops'][len(g['stops']) // 2]      # a loop is named by where it turns
        ent = f'{E(nice(g["fr"]))} <span class="arr">→ {E(nice(end)) if end != g["fr"] else E(nice(mid)) + " and back"}</span>'
        nums = [g['lines'][0]] + [x['lines'][0] for x in tail]
        if multi: ent += '<br><small>as ' + E(nums[0]) + ''.join(f', from {E(short(x["fr"]))} as {E(x["lines"][0])}' for j, x in enumerate(tail) if x['lines'][0] != nums[j]) + '</small>'
        if g['stops'][0] != g['fr']: ent += f'<br><small>in the game the timed entry is one stop before, at {E(nice(g["stops"][0]))}</small>'
        Q, sets = fold(P, g['set']); cell = lambda v: f'<span class="sv">{v}</span><small class="real">{regional.clock(Q, (v + 61) % Q)}</small>'
        sl = T[k]['slots']; n = len(sl); real = sum(1 for x in sl if x['real']); other = [(x['t'], x['other']) for x in sl if not x['real'] and x['other']]
        fit = f'{rt} min'
        if P == 480:
            if other: fit += '<small>' + ', '.join(f'{a} is the real {o}' for a, o in other) + '</small>'
            no = [x['t'] for x in sl if not x['real'] and not x['other']]
            if no: fit += f'<small>no real bus at {", ".join(no)}</small>'
        else: fit += f'<small>with a real bus within 10 min: {real} of {n} departures in 12:00–20:00</small>'
        out += f'<tr><td>{ent}</td><td class="n sv">{Q}</td><td class="n">{cell(sets[0])}</td><td>{" ".join(cell(v) for v in sets[1:]) or "–"}</td><td class="fit">{fit}</td></tr>'
    return out
def stops(L, b, s):
    li = ''; legs = s['legs']; n = 0; multi = len({l for g in legs for l in g['lines'] if not g['untimed'] or is_on(g)}) > 1; last = None; prev = None
    for i, g in enumerate(legs):
        empty = g['untimed'] and not is_on(g); seq = list(g['stops']); pv = legs[i - 1]
        nx = legs[(i + 1) % len(legs)]
        if empty:
            continue
        joins = nx['stops'][0] == seq[-1]
        for j, z in enumerate(seq[:-1] if joins else seq):
            n += 1; tag = ''; timed = not g['untimed'] and j == 0
            if j == 0 and multi and (prev is None or timed and prev != g['lines'][0]): tag = f' <small>(numbered {E(g["lines"][0])} from here)</small>'
            if is_on(g) and j == 0 and pv['lines'][0] != g['lines'][0]: tag = f' <small>(numbered {E(g["lines"][0])} from here, passengers stay on)</small>'
            if j == len(seq) - 1 and not joins: tag = f' <small>(everyone gets off{", then empty to " + E(nice(nx["to"])) if nx["untimed"] and not is_on(nx) and nx["to"] != nx["fr"] else ""})</small>'
            if joins and j == 0 and pv['untimed'] and not is_on(pv) and not timed: tag = tag
            li += f'<li>{"<b>" + E(nice(z)) + "</b>" if timed else E(nice(z))}{tag}</li>'
        if joins and nx['untimed'] and not is_on(nx):       # the row ends where an empty run starts
            n += 1; li += f'<li>{E(nice(seq[-1]))} <small>(everyone gets off, then empty to {E(nice(nx["to"]))})</small></li>'
        prev = g['lines'][0]
    assert n < 256, (s['name'], n)
    rd = [r for r in ROADS[b.folder][L][s['name']]]; say = []
    for g, r in zip(legs, rd):
        if not g['untimed'] and r.get('trip'): say.append(f'{r["d"]} from {E(short(g["fr"]))}' + (f' (it skips {E(", ".join(nice(z) for z in r["plus"]))}, where others stop)' if r.get('plus') else ''))
    first = legs[0]['stops'][0]; end = next(g for g in reversed(legs) if not (g['untimed'] and not is_on(g)))['stops'][-1]
    back = f'<p>Then {E(nice(first))} again, stop 1.</p>'
    return f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol>{back}' + (f'<p>These are the stops of the real {", ".join(dict.fromkeys(say))}.</p>' if say else '') + '</div>'
def real_day(b, nums):
    """every real trip of the day by its two ends"""
    import importlib; out = ''
    os.environ.setdefault('ODIS_BASE', os.path.join(PIPE, 'opavsko')); sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); av = sys.argv; sys.argv = sys.argv[:1]; import lib; sys.argv = av
    for l in nums:
        g = collections.OrderedDict()
        for t in sorted(b.TR.get(l, []), key=lambda t: t['times'][0]): g.setdefault((lib.AL(lib.nm(t['stops'][0])), lib.AL(lib.nm(t['stops'][-1]))), []).append(t['times'][0])
        for (a, z), ts in sorted(g.items(), key=lambda kv: -len(kv[1])):
            out += f'<p><b>{l + " · " if len(nums) > 1 else ""}{E(short(a))} → {E(short(z))}</b> ' + ' '.join(f'<b>{hm(t)}</b>' if 720 <= t < 1200 else hm(t) for t in ts) + '</p>'
    return '<div class="sched"><details><summary>Real departures, whole day</summary>' + out + '<p class="win">Bold = 12:00–20:00.</p></details></div>'
def card(cid, opt, spec, group):
    L = cid[2:]; b = base(L); x = b.S[L]; c = b.C[L]; unit = UNIT.get(L, 'bus'); us = unit + 'es'; need = sum(y['need'] for y in x['sim']); num = lambda n: f'{n} {unit if n == 1 else us}'
    body = f'<p class="lnote"><b>{len(x["sim"])} Simutrans line{"s" if len(x["sim"]) > 1 else ""}:</b> ' + '; '.join(f'{E(y["name"])} every {y["every"]}, {num(y["need"])}' for y in x['sim']) + '.' + '</p>'
    if b.CF['lines'][L].get('note'): body += f'<p class="lnote">{E(nice(b.CF["lines"][L]["note"]))}</p>'
    for y in x['sim']:
        w = []
        for fr, v in y['waits'].items(): w.append(f'{E(short(fr))} {", ".join(str(max(q, 0)) for q in v)} min')
        body += (f'<div class="sched"><h4>Simutrans line {E(y["name"])} · every {y["every"]} min · {num(y["need"])}</h4>' + (f'<p class="lnote">{E(y["why"])}</p>' if y.get('why') else '')
                 + f'<div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Running time</th></tr></thead><tbody>{rows(b, y)}</tbody></table></div>'
                 + f'<p class="need">Waits before leaving: {"; ".join(w)}.</p>' + stops(L, b, y) + '</div>')
        body += f'<p class="brsub">{"Trolleybuses" if unit != "bus" else "Buses"} on {E(y["name"])}</p><ul class="vs">' + ''.join(VE.li(v) for v in VE.of(b.folder, y['name'], y['need'])) + '</ul>'
    nums = [L] + [k for k, v in ON_CARD.items() if v == L and k != L]
    body += real_day(b, nums) + wire_table(L)
    name = max((b.V[k] for k in c['lics']), key=lambda v: (v['trips'], len(v['name'])))['name']          # the licence with most trips names the line
    title = E(nice(regional.full(re.sub(r'^\(M\.Hoštice\)\s*|^\d{3} (?=\D)', '', name))))
    ops = ' · '.join(dict.fromkeys(OPS[k[:3]] for k in c['lics']))
    sub = f'{E(ops)} · licence {", ".join(c["lics"])} · {c["trips"]} trips on the day, {c["first"]}–{c["last"]}'
    for k in nums[1:]: sub += f' · with {k} ({", ".join(b.C[k]["lics"])}, {b.C[k]["trips"]} trips)'
    idx = B.src(SLUG).lines.get(cid); data = f'data-src="{SLUG}#{cid}" data-hash="HASH"' if idx else f'data-src="{spec["slug"]}#{cid}" data-hash="HASH" data-new="1"'
    h = B.article(cid, group['mode'], L, title, sub, need, f'{us} needed', body, data)
    ch = changes(L)
    if ch: h = h.replace('</header>', '</header><!--chg--><div class="chgbox"><p>In your save with times. To type:</p><ul>' + ''.join(f'<li>{i}</li>' for i in ch) + '</ul></div><!--/chg-->', 1)
    return h
