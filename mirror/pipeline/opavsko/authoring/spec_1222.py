"""kraj/sheets/opava.json and kraj/sheets/opavsko.json (22 Dec 2026): the cards (drawn by kraj/adapters/opavsko.py), the trains (kraj/data/opavsko_rail.json
when it exists, else the cards the plan gives the page), and the sections To check, In the game, Left out, Operators, Pak128 objects.
Run: python3 -X utf8 authoring/spec_1222.py   (then python3 kraj/build.py opava opavsko)"""
import collections, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(os.path.dirname(HERE)); KRAJ = os.path.join(PIPE, 'kraj')
sys.path.insert(0, KRAJ); sys.path.insert(0, HERE); os.chdir(KRAJ)
import build as B
from adapters import opavsko as A
import texts_1222 as TX, vehicles as VE
E = A.E; hm = A.hm; ld = A.ld; short = A.short
BUILT = {'075': ['075'], '290': ['290'], '292': ['292', '292 Strahovice']}
CITY_T = ['201', '202', '203', '204']; CITY_B = ['211', '212', '213', '214', '215', '216', '217', '218', '219', '220', '222', '223']
EVERY = {12: 'every 12 minutes', 20: 'every 20 minutes', 30: 'every 30 minutes', 40: 'every 40 minutes', 60: 'every hour', 80: 'every 80 minutes', 90: 'every 90 minutes', 120: 'every 2 hours', 160: 'every 160 minutes', 480: 'every 8 hours'}

def checks(b, Ls):
    """one item per line whose typed departures are not all real buses: real trips without a departure, departures without a real bus"""
    out = []
    for L in Ls:
        x = b.S[L]; ps = [y for y in x['sim'] if y['every'] < 480]
        no = collections.OrderedDict()
        for t in b.T['lines'][L]['none']: no.setdefault((t['fr'], t['to']), []).append(t['d'])
        emp = []
        for y in x['sim']:
            for r in b.T['sims'][y['name']]['rows']:
                e = [q['t'] for q in r['slots'] if not q['real'] and not (q['other'] and y['every'] == 480)]
                if e: emp.append(f'{E(short(r["fr"]))} {", ".join(e)}' + (f' ({E(y["name"])})' if len(x['sim']) > 1 else ''))
        if not no and not emp: continue
        txt = f'<b>{E(L)}</b>' + (f', {" and ".join(dict.fromkeys(EVERY[y["every"]] for y in ps))}' if ps else '') + '. '
        if no: txt += 'Real buses more than 10 minutes from a departure: ' + '; '.join(f'{E(short(a))} – {E(short(z))} {", ".join(ts)}' for (a, z), ts in no.items()) + '. '
        if emp: txt += 'Departures with no real bus within 10 minutes: ' + '; '.join(emp) + '. '
        if L in TX.EXACT and L not in BUILT:
            n, k = TX.EXACT[L]; now = sum(y['need'] for y in x['sim'])
            if (n, k) != (len(x['sim']), now): txt += f'''The other way: every real trip at its own minute, {n} line{"s" if n > 1 else ""} every 480 and {k} bus{"es" if k > 1 else ""}''' + (f' instead of {now}.' if k != now else ', as now.')
        out.append(txt.strip())
    return out
def one_way(bases, Ls_all):
    """stops the real buses serve both ways and the typed rows of both pages only one way"""
    sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = os.path.join(PIPE, 'opavsko'); sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
    K = lambda z: re.sub(r'[ ,]', '', z.lower()).replace('kom.chaloupky', 'kom.chal.'); NAME = {}     # the town and the regional timetable spell some stops differently
    use = collections.defaultdict(set)                       # stop -> {(the stop before, the stop after)}
    pairs = collections.defaultdict(set)
    for b in bases:
        for L, x in b.S.items():
            for s in x['sim']:
                for g in s['legs']:
                    st = [K(z) for z in g['stops']]
                    for a, z in zip(st, st[1:]): pairs[a].add(('>', z)); pairs[z].add(('<', a))
    out = {}
    for b in bases:
        for L, x in b.S.items():
            if not x['sim']: continue
            for t in b.TR.get(L, []):
                if not 780 <= t['times'][0] < 1140: continue
                st = [lib.AL(lib.nm(z)) for z in t['stops']]
                for z in st: NAME.setdefault(K(z), z)
                st = [K(z) for z in st]
                for a, z in zip(st, st[1:]):
                    use[(a, z)].add(L)
    for (a, z), ls in use.items():
        if (z, a) not in use: continue
        if ('>', z) in pairs[a] and ('>', a) not in pairs[z]:
            for q in (a, z):
                nb_out = {k for d, k in pairs[q] if d == '>'}; nb_in = {k for d, k in pairs[q] if d == '<'}
                if len(nb_out) == 1 and len(nb_in) == 1 and nb_out != nb_in: out.setdefault(NAME[q], set()).update(ls)
    return out
def thinner(bases):
    """stops where the typed lines of both pages leave at most three quarters as often as the real buses, 12:00-20:00, and no other page has a line"""
    import lib
    real, typed, use = collections.Counter(), collections.Counter(), collections.defaultdict(set)
    for b in bases:
        for L, ts in b.TR.items():
            if L in ('555', '228', '229'): continue
            for t in ts:
                if not 720 <= t['times'][0] < 1200: continue
                for z in t['stops'][:-1]: z = lib.AL(lib.nm(z)); real[z] += 1; use[z].add(L)
        for L, x in b.S.items():
            for s in x['sim']:
                start = []
                for g in s['legs']:
                    if g['untimed'] and not A.is_on(g): start = []; continue
                    if not g['untimed']: start = g['real']
                    for z in g['stops'][:-1]: typed[z] += sum(1 for t in range(720, 1200) for m in start if (t - m) % s['every'] == 0)
    away = {z for p in ('novojicinsko', 'bruntalsko') for L, x in ld(os.path.join(PIPE, p, 'data', 'derived', 'schedule.json')).items() if L[0] != '_' for s in x['sim'] for g in s['legs'] for z in g['stops']}      # another page has the stop
    return {z: (typed[z], n, use[z]) for z, n in real.items() if typed[z] <= .75 * n and z not in away}
def operators_and_pak(b, Ls):
    """the Operators and Pak128 objects sections, from the same handout as the cards"""
    vs = [(y['name'], v) for L in Ls for y in b.S[L]['sim'] for v in VE.of(b.folder, y['name'], y['need'])]; c = collections.Counter(v['src'] for _, v in vs); word = 'vehicles' if b.folder == 'opava' else 'buses'
    dep = collections.defaultdict(list); pk = collections.Counter()
    for n, v in vs: dep[VE.owner(v) if v['src'] != 'extra' else 'Extra'].append((n, v)); pk[v['type'], v['paint'], VE.pak(v)] += 1
    said = f'{c["seen"]} seen on their lines' + (f', {c["designed"]} free ones of the same garage' if c['designed'] else '') + (f', {c["extra"]} extra, because the operator has no free one left' if c['extra'] else '')
    ops = (f'<h2 id="depots">Operators</h2><p class="sub">{len(vs)} {word}: {said}.</p><div class="depots">'
           + ''.join(f'<div class="depot"><header><h3>{E(o)}</h3><b class="core">{len(us)}</b></header><ul class="vs">' + ''.join(VE.li(v, n) for n, v in sorted(us, key=lambda u: VE.num(u[1]))) + '</ul></div>' for o, us in sorted(dep.items(), key=lambda x: (x[0] == 'Extra', -len(x[1])))) + '</div>')
    pak = ('<h2 id="pak">Pak128 objects</h2><div class="types"><table class="tlist"><thead><tr><th>Type and paint</th><th>Object</th><th class="n">' + word.capitalize() + '</th></tr></thead><tbody>'
           + ''.join(f'<tr><td>{E(t)}<br><span class="pak">{E(p)}</span></td><td class="mono">{VE.pak_text(*o)}</td><td class="n">{n}</td></tr>' for (t, p, o), n in sorted(pk.items(), key=lambda x: (x[0][2][1], -x[1]))) + '</tbody></table></div>')
    print(b.folder, 'vehicles', dict(c), 'from', os.path.relpath(VE.FILE, PIPE), '| to draw:', [(t, p, n, VE.pak_text(*o)) for (t, p, o), n in pk.items() if not o[1]] or 'none')
    return ops, pak
def wire():
    """204 leaves the wire at two places: any of its trolleybuses that cannot is a job for the owner"""
    bad = [VE.num(v) for v in VE.of('opava', '204', next(y['need'] for y in bo.S['204']['sim'])) if not VE.off_wire(v)]
    if bad: print('204: cannot leave the wire:', bad, '- the line needs battery trolleybuses pinned in registers/MSK/pin.json')
    return [f'<b>204</b>, trolleybuses. {E(", ".join(bad))} can only run under the wire; the line needs a battery trolleybus (314–323) instead, 322 or 323 of lines 202 and 203.'] if bad else []
ul = lambda items: '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
bo, br = A.base('201'), A.base('245')
ow = one_way((br, bo), None); few = thinner((br, bo))
def sections(b, Ls, city, rail=None):
    ck = checks(b, Ls) + (TX.CHECKS_CITY + wire() if city else TX.CHECKS); less = {z: v for z, v in few.items() if v[2] & set(Ls)}; mine = {q for q, ls in ow.items() if ls & set(Ls)}
    c = ('<h2 id="checks">To check</h2><p class="sub">Where the typed departures and the real buses of 12:00–20:00 do not meet, line by line, and for a simplified line the other way to build it.</p>' + ul(ck)
         + (f'<p class="sub"><b>Stops with a bus one way only</b> (the real line serves them both ways): ' + '; '.join(f'{E(A.nice(q))} ({E(", ".join(sorted(ow[q] & set(Ls))))})' for q in sorted(mine)) + '.</p>' if mine else '')
         + (f'<p class="sub"><b>Stops with clearly fewer buses than in reality</b> (typed / real, trips that start in 12:00–20:00): ' + '; '.join(f'{E(A.nice(z))} {k} / {n} ({E(", ".join(sorted(ls & set(Ls))))})' for z, (k, n, ls) in sorted(less.items())) + '.</p>' if less else ''))
    out = [dict(id='checks', nav='To check', place='top', html=c)]
    if not city:
        items = [f'<li id="chg-l-{L}"><a href="#l-{L}">{L}</a> · {E(TX.GAME_NAME[L])}<ul>' + ''.join(f'<li>{i}</li>' for i in TX.GAME[L]) + '</ul></li>' for L in TX.GAME]
        if rail:
            for x in rail.get('changes', []): items.append(f'<li id="chg-t-{x["id"].removeprefix("chg-")}"><a href="#t-{x["id"].removeprefix("chg-")}">{E(x["line"])}</a>: {E(x["text"])}</li>')
        out.append(dict(id='game', nav='In the game', place='top', html='<h2 id="game">In the game</h2><p class="sub">Your save of 22 Dec 2026 has times on these bus lines' + (' and the trains below' if rail else '') + '. Every other bus card is a line to build as it stands.</p><ul class="sub" style="padding-left:20px">' + ''.join(items) + '</ul>'
                   '<h3>Cards changed on 28 Dec 2026</h3><p class="sub">Only for a line you had already built from this page. No line needs another bus.</p><ul class="sub" style="padding-left:20px">'
                   + ''.join(f'<li id="chg-l-{L}"><a href="#l-{L}">{L}</a> · {x}</li>' for L, x in TX.CHANGED.items()) + '</ul><h3>Old lines to delete</h3><p class="sub">' + TX.OLD923 + '</p>'))
    lo = [f'<b>{E(k)}:</b> {E(v)}' for k, v in b.CF['unmodelled'].items()] + (TX.RUN_ON_CITY if city else TX.RUN_ON)
    lo += [f'<b>{E(A.nice(s))}</b> ({E(", ".join(v["lines"]))}): {E(v.get("why") or "")}' for s, v in b.cov['uncovered'].items()]
    h = '<h2 id="unmodelled">Left out</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in lo) + ((rail or {}).get('not_modelled_html') or '') + '</ul>' + ''.join(f'<p class="sub">{x}</p>' for x in (TX.NETWORK_CITY if city else TX.NETWORK))
    ops, pak = operators_and_pak(b, Ls)
    return out + [dict(id='unmodelled', nav='Left out', html=h), dict(id='stations', nav='Stations and stops', html=json.load(open(os.path.join(PIPE, 'registers', 'MSK', 'stations.json'), encoding='utf-8'))['opava' if city else 'opavsko']), dict(id='depots', nav='Operators', html=ops), dict(id='pak', nav='Pak128 objects', html=pak)]
HOW = ['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7); Leave up to stays automatic. Offsets count from 01:00 and every terminal is a loop, so each value is the real departure minus 61 (mod the interval); the real time is shown under it.',
       '<b>Stops:</b> each Simutrans line lists its stops in the order to type them.',
       f'<b>Vehicles:</b> as seen on {VE.days()} (ODIS live map) and 20 Oct 2026. A green frame is one seen on the line (or on it in the game), a dashed one is chosen.']
def totals(b, Ls): return sum(y['need'] for L in Ls for y in b.S[L]['sim']), sum(len(b.S[L]['sim']) for L in Ls)
Lo = CITY_T + CITY_B; n, m = totals(bo, Lo); assert set(Lo) == set(bo.S), set(Lo) ^ set(bo.S)
spec = dict(slug='opava', page_title='Opava', output='Opava.html', title='Opava', eyebrow='Moravskoslezský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
            lede='The trolleybuses and town buses of Opava (Městský dopravní podnik Opava). Each card lists its stops in the order to build them.', stats=[[str(n), 'vehicles needed'], [str(m), 'Simutrans lines']],
            how=HOW + ['<b>Trolleybuses:</b> each trolleybus card has an Overhead wire table; 204 runs off the wire in two places.'],
            groups=[dict(id='trol', label='Trolleybuses', title='Trolleybuses', mode='trolley', cards=[['%opava', 'l-' + L] for L in CITY_T]), dict(id='town', label='Town buses', title='Town buses', mode='town', cards=[['%opava', 'l-' + L] for L in CITY_B])],
            sections=sections(bo, Lo, True))
json.dump(spec, open(os.path.join(KRAJ, 'sheets', 'opava.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('opava', len(Lo), 'cards', m, 'Simutrans lines', n, 'vehicles')
Lr = sorted(br.S, key=lambda l: (l == '075', len(l), l)); n, m = totals(br, Lr)
P = ld(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'plan.json'))['S']['opavsko']; moved = [list(c[:2]) for c in P['cards'] if c[0].startswith('trains-')]
rf = os.path.join(KRAJ, 'data', 'opavsko_rail.json'); RAIL = ld(rf) if os.path.exists(rf) else None
rail = [c for c in moved if c[0] == 'trains-long-distance'] + [['@opavsko_rail', l['id'], {}] for l in RAIL['lines'] if not l['id'].endswith('-built')] if RAIL else moved
spec2 = dict(slug='opavsko', page_title='Opavsko · Hlučínsko', output='Opavsko - Hlucinsko.html', title='Opavsko · Hlučínsko',
             eyebrow='Moravskoslezský kraj · okres Opava · buses: timetable of Tuesday 15 Dec 2026 · trains: 11–15 Jan 2027',
             lede='The regional buses of Opavsko, Vítkovsko and Hlučínsko (ODIS) and the trains of okres Opava. Each card lists its stops in the order to build them.',
             stats=[[str(n), 'buses needed on the bus lines'], [str(m), 'bus lines in Simutrans']],
             how=HOW + ['<b>Buses for the trains:</b> the replacement buses of S11 and S12 are on the train cards and come on top of the buses counted above.',
                        '<b>Lines that change number:</b> the bus goes on under the next number with the passengers on board; the stop list says where. At a stop that is not bold the bus does not wait.',
                        '<b>Typing the trains.</b> Offset is the real time minus 60 (mod the interval), odd hours first; stations keep the real minute. Leave up to: 30 min on lines every 120 or more, automatic on the others.'],
             groups=[dict(id='bus', label='Buses', title='Regional buses', mode='bus', cards=[['%opavsko', 'l-' + L] for L in Lr]), dict(id='rail', label='Trains', title='Trains', mode='rail', cards=rail)], sections=sections(br, Lr, False, RAIL))
json.dump(spec2, open(os.path.join(KRAJ, 'sheets', 'opavsko.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('opavsko', len(Lr), 'bus cards +', len(rail), 'trains', m, 'Simutrans lines', n, 'buses')
