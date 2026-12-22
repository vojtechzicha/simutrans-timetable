"""Writes sheets/ostrava-koleje.json, the per-kraj page "Ostrava: trams, trolleybuses":  python3 -I kraj/ostrava_koleje_spec.py
Order: ostrava_koleje.py (stops), ostrava_koleje_game.py (the game's lines against the cards), this, build.py ostrava-koleje,
ostrava_koleje_check.py. Every card is drawn by adapters/ostrava-koleje.py (spec slug "%ostrava-koleje").
What to type (In the game) comes from data/ostrava_koleje_game.json: changes() writes the entries and stops if a difference has none; the
ones that are right in the game are in RIGHT_IN_GAME, with the reason."""
import collections, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); ROOT = os.path.dirname(PIPE)
E = lambda s: html.escape(str(s), quote=False)
load = lambda *p: json.load(open(os.path.join(PIPE, *p), encoding='utf-8'))
ST = load('kraj', 'data', 'ostrava_koleje_stops.json'); GAME = load('kraj', 'data', 'ostrava_koleje_game.json')
def needs(name):
    st = load(name, 'states', '2026-12-15.json')
    return {L: sum(x['need'] for x in v) for L, v in load(name, st['derived'], 'roster.json')['branches'].items()}
SCH = {}; TRIPS = {}
for _p in ('ostrava', 'ostrava-trolleybus'):
    for _f, _d in (('schedule.json', SCH), ('trips.json', TRIPS)): _d.update(load(_p, 'data', 'derived', '2026-12-15', _f))
NT, NB = needs('ostrava'), needs('ostrava-trolleybus')
TR, TB = 'ostrava-tram-vypravenost', 'ostrava-trolleybus-vypravenost'
A = '%ostrava-koleje'
ul = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

# ---- what differs in the game (save of 22 Dec 2026)
# right in the game, nothing to type: 107 has no time at sídliště Fifejdy. The real 107s run on there without a stand, and the stop is the one 108 and
# 109 use on the way to Hulváky, so a 107 waiting 10 min for the card's minute would hold them up. Both game lines wait at their other end instead.
RIGHT_IN_GAME = {('107A', 'Moravská Ostrava, sídliště Fifejdy'), ('107B', 'Moravská Ostrava, sídliště Fifejdy')}

def stop_no(cid, sim, to, stop):
    """the number of a stop in the card's list (build.stops_html): the legs in build.chain order, a leg's last stop is the next one's first"""
    left = [g for g in ST[cid] if g['sim'] == sim]; ch = [left.pop(0)]
    while left: ch.append(left.pop(next((i for i, g in enumerate(left) if g['fr'] == ch[-1]['to']), 0)))
    n = 0
    for g in ch:
        if g['to'] == to: return n + g['stops'].index(stop) + 1
        n += len(g['stops']) - 1
short = lambda s: s.split(', ')[-1]
def stop_items(sim):
    d = GAME[sim]; out = []
    for x in d['stops']:
        assert x['add'] and not x['drop'], (sim, x)
        out.append((x['to'], f'{E(short(x["add"][0]))} (stop {stop_no(d["card"], sim, x["to"], x["add"][0])} of the card’s list) between {E(short(x["after"]))} and {E(short(x["before"]))}'))
    return out
def value_item(sim, why):
    """old value in the game -> new; the owner's pair (All off at the typed value, the departure entry after it at the real minute) keeps its form"""
    d = GAME[sim]; (x,) = [v for v in d['values'] if (sim, v['fr']) not in RIGHT_IN_GAME]; (new,), (real,) = x['set'], x['real']
    ent = x['game']['entries']; assert all(e['every'] == x['every'] and len(e['offs']) == 1 for e in ent), (sim, x)
    if len(ent) == 1: v = f'Offset {ent[0]["offs"][0]} → {new}'
    else: v = f'Offset {ent[0]["offs"][0]} → {new} at the {ent[0]["kind"]} entry and {ent[1]["offs"][0]} → {real} at the departure entry after it'
    mins = ', '.join(f':{m:02d}' for m in range(real, 60, x['every']))
    return f'Game line {d["game"]}, {E(x["fr"])}: <b>{v}</b>. Every {x["every"]} stays. {why.format(mins=mins)}'
def changes():
    G = lambda s: GAME[s]['vehicles']; nums = lambda s, k: [x[0] for x in G(s)[k]]; out = {}
    (to_a, a1), (_, a2) = stop_items('4A'); (to_b, b1), (_, b2) = stop_items('4B')
    out['l4'] = ('two stops are missing on the way from Martinov', [
        f'Game line {GAME["4A"]["game"]} (4A), towards {E(to_a)}: add {a1}, and {a2}.', f'Game line {GAME["4B"]["game"]} (4B), towards {E(short(to_b))}: add {b1}, and {b2}.',
        'Both are on its track: 8 stops at Daliborova, 12 at Karolina in the same direction.'])
    trams = lambda s, n_from='': f'Game line {GAME[s]["game"]}{f" ({s})" if s[-1] in "AB" else ""}: {G(s)["game"]} trams → {G(s)["card"]}.'
    assert nums('3', 'missing') == ['1723'] == nums('5', 'extra') and not nums('3', 'extra') + nums('5', 'missing')
    out['l3'] = ('one tram short', [f'{trams("3")} In: 1723 (Tango NF2), from line 5.',
        'With 4, a tram would have 1 min to turn at Poruba, vozovna (in at :12, out at :13). The real trams stand there longer: on 22 Dec 5 ran the line.'])
    out['l5'] = ('one tram too many', [f'{trams("5")} Out: 1723 (Tango NF2), it goes to line 3.'])
    assert nums('7A', 'missing') == ['1756'] == nums('8B', 'extra') and not nums('7A', 'extra') + nums('8B', 'missing')
    out['l7'] = ('one tram short on 7A', [f'{trams("7A")} In: 1756 (39T), from 8B.',
        f'Its four trams stay as they are. They carry the same numbers as 7B’s (1758, 1771, 1722, 1256), which does no harm.'])
    out['l8'] = ('one tram too many on 8B', [f'{trams("8B")} Out: 1756 (39T), it goes to 7A.'])
    out['l15'] = ('Výškovice', [value_item('15', 'Real {mins}. Now 15 leaves in the same minute as 2.')])
    out['l17'] = ('17B at Poruba, vozovna', [value_item('17B', 'Real {mins}.')])
    out['l105'] = ('Karolina U lávky', [value_item('105', 'Real {mins}: this Only load entry is your departure entry.')])
    ((to, t),) = stop_items('109')
    out['l109'] = ('one stop is missing on the way back from Hulváky', [f'Game line {GAME["109"]["game"]}, towards {E(short(to))}: add {t}. 108 stops there in the same direction.'])
    out = dict(sorted(out.items(), key=lambda kv: int(kv[0][1:])))
    diff = {d['card'] for s, d in GAME.items() if d['stops'] or [v for v in d['values'] if (s, v['fr']) not in RIGHT_IN_GAME] or d['vehicles']['missing'] or d['vehicles']['extra']}
    assert diff == set(out), ('differences without an entry, or entries without a difference', diff ^ set(out))
    return out
CHG = changes()

# ---- one sentence per card where the real vehicles do something the card does not
TWICE = 'Nová Ves, vodárna comes twice in a row in the list: the timetable calls at two stands there, 1 min apart. One entry, as in your game on the way from Poruba, is fine.'
def swap(x, y, at, wx, wy, why, seen):
    """the sentence of two lines whose vehicles change line at a shared end: in as x, out wx min later as y; in as y, out wy min later as x"""
    return (f'{seen[0]} change line at {at}: in as {x}, out {wx} min later as {y}, and in as {y}, out {wy} min later as {x} ({seen[1]}). {why}, so {x} and {y} stay two lines.')
TRAMS, TROLS = ('The real trams', 'every turn seen on 22 Dec'), ('In the peak the real trolleybuses', 'seen on 29 Sep and 22 Dec')
W12, W1215 = 'One line of both would need 16 trams, apart they need 15', 'One line of both would need 13 trams at best, as many as apart'
def tie(joined, apart, at, stand): return (f'By the typed times one line of both would need {joined} trolleybuses against {apart}, but the real ones stand {stand} min at {at} and '
                                           f'{apart} of them run, as many as apart')
W35, W89 = tie(5, 6, 'Karolina U lávky', '20 to 27'), tie(9, 10, 'Hlavní nádraží', '25 to 30')
LONG = '11 to 14'          # 12 -> 15 at Dubina, 22 Dec: 1335 16:55-17:09, 1214 17:04-17:19, 1729 17:16-17:29, 1330 17:34-17:46, 1731 17:54-18:06
NOTE = {
    'l1': [swap(1, 2, 'Hlavní nádraží', 8, 8, W12, TRAMS)], 'l2': [swap(2, 1, 'Hlavní nádraží', 8, 8, W12, TRAMS)],
    'l7': [TWICE],
    'l8': ['The real trams serve both ends in turn (seen on 22 Dec). One line of both ends would need 18 trams, apart they need 17, so 8A and 8B stay two lines.'],
    'l11': [TWICE, 'At Zábřeh the 13s that come in at 13:22 and 13:42 go on as 11 at 13:27 and 13:47: the start of 11’s service, not modelled.'],
    'l12': [swap(12, 15, 'Dubina', LONG, 8, W1215, (TRAMS[0], 'seen on 22 Dec'))],
    'l13': ['At Zábřeh the 13s that come in at 13:22 and 13:42 go on as 11 at 13:27 and 13:47: the start of 11’s service, not modelled.'],
    'l15': [swap(15, 12, 'Dubina', 8, LONG, W1215, (TRAMS[0], 'seen on 22 Dec'))],
    'l17': [TWICE, 'The real trams serve both ends in turn (see To check).'],
    'l101': ['At Hlavní nádraží some trolleybuses change between 101 and 106 and others turn on their own line, with no fixed pattern (seen on 29 Sep and 22 Dec), so 101 '
             'and 106 stay two lines. At Hranečník some 107 trolleybuses go back as 101 at the end of the peak (see 107).'],
    'l103': [swap(103, 105, 'Koblov', 5, 6, W35, TROLS), '3912 (SOR TNB 12) has its own pak object now: SOR_TNB_12, white with blue roof.'],
    'l105': [swap(105, 103, 'Koblov', 6, 5, W35, TROLS)],
    'l106': ['At Hlavní nádraží some trolleybuses change between 106 and 101 and others turn on their own line, with no fixed pattern (seen on 29 Sep and 22 Dec), so 106 '
             'and 101 stay two lines.'],
    'l107': ['The real trolleybuses run on at sídliště Fifejdy without a stand and serve Bartovice and Hranečník in turn (see To check). Your game has no time there: leave '
             'it so (see In the game). No 107 starts at Hranečník '
             'for Fifejdy between 16:33 and 18:19: the ones that end there go back as 101 or to the depot.',
             'Bartovice, Ještěrka comes twice in a row in the list: the timetable calls at two stands there, 1 min apart.'],
    'l108': [swap(108, 109, 'Hulváky', 7, 7, W89, TROLS)], 'l109': [swap(109, 108, 'Hulváky', 7, 7, W89, TROLS)],
}
cards = [[A, 'l' + L, {'src': TR}] for L in ('1', '2', '3', '4', '5', '7', '8', '10', '11', '12', '13', '15', '17')], \
        [[A, f'l{L}', {'src': TB}] for L in range(101, 110)]
for c in cards[0] + cards[1]:
    if c[1] in NOTE: c[2]['notes'] = NOTE[c[1]]
    if c[1] in CHG: c[2]['chg'] = ul(CHG[c[1]][1])

# ---- sections carried from the two sheets, their headings told apart
def carry(slug, hid, new_id, title, edits=()):
    sys.path.insert(0, HERE); import importlib; AD = importlib.import_module('adapters.ostrava-koleje')
    h = AD.paints(AD.state_h2(slug, hid)); h = re.sub(r'<h2[^>]*>[\s\S]*?</h2>', f'<h2 id="{new_id}">{E(title)}</h2>', h, count=1)
    for a, z in edits: assert h.count(a) == 1, (hid, h.count(a), a[:80]); h = h.replace(a, z)
    return h
TNB = 'VZ-DPOstrava-SOR_TNB_12-bilamodrastrecha-SOR_TNB_12 · engine_type=electric'        # in the game and the pak since the September sheet
PAK_EDITS = [("<b class='core'>≈ SolarisTrollino_12AC</b><div class='pak'>VZ-DPOstrava-SolarisTrollino_12AC-dpomodrozluta-SolarisTrollino_12AC · engine_type=electric</div>"
              "<div class='pak subst'>nearest: no SOR TNB 12 object; nearest 12 m two-axle object is SolarisTrollino_12AC; real paint white with blue roof is shown in blue-yellow</div></td>"
              "<td>blue-yellow (dpomodrozluta)", f"<b class='core'>SOR_TNB_12</b><div class='pak'>{TNB}</div></td><td>white with blue roof (bilamodrastrecha)"),
             (' 27TrSolaris_partial (no battery 27Tr in the fleet),', '')]
spec = dict(
    page_title='Ostrava: trams, trolleybuses', output='Ostrava trams and trolleybuses.html', title='Ostrava: trams, trolleybuses', slug='ostrava-koleje',
    eyebrow='Moravskoslezský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
    lede='The trams and trolleybuses of Ostrava (DPO) in the afternoon peak. Timetable of Tuesday 15 Dec 2026; trams as chosen for Friday 25 Sep 2026 '
         '(no record of that day), trolleybuses as seen on Tuesday 29 Sep 2026. Each card lists its stops in the order to build them.',
    stats=[[str(sum(NT.values())), 'trams needed'], [str(sum(NB.values())), 'trolleybuses needed']],
    how=['<b>Typing the values.</b> Offsets count from 01:00. Every Ostrava tram and trolleybus terminus is a loop, so each value is 1 min early, with the real '
         'minute under it; the T stops of 4B and 5 and the Only load entry of 105 take the real minute. Leave up to stays automatic. Lines with two ends (4, 7, 8, 17, 101, 107) are two Simutrans lines each, A and B.',
         '<b>Battery:</b> the trolleybus branches marked battery take only trolleybuses with a traction battery. <b>Dashed:</b> designed, not seen that day. '
         '<b>Dimmed:</b> not needed.',
         '<b>Line badges:</b> pale = not built, full = built, orange frame = something to type (see In the game).'],
    groups=[dict(id='tram', label='Trams', title='Trams', mode='tram', cards=cards[0]), dict(id='trol', label='Trolleybuses', title='Trolleybuses', mode='trolley', cards=cards[1])])
num = lambda c: c[1:]
rest = [c[1] for c in cards[0] + cards[1] if c[1] not in CHG]
chg = ('<h2 id="chg">In the game: changes for 15 Dec 2026</h2><p class="sub">Your save of 22 Dec 2026 against the cards. The timetable of 13 Dec changes no value. '
       f'{len(CHG)} lines have something to put right. Nothing to type on {", ".join(map(num, rest[:-1]))} and {num(rest[-1])}.</p><ul class="sub" style="padding-left:20px">'
       + ''.join(f'<li id="chg-{c}"><a href="#{c}"><b>{num(c)}</b></a>: {E(h)}.{ul(it)}</li>' for c, (h, it) in CHG.items()) + '</ul>'
       '<p class="sub"><b>Different from the cards, and fine as it is:</b> 107 has no time at sídliště Fifejdy in either game line (the real trolleybuses run on there, and 108 and 109 '
       'use the same stop); Nová Ves, vodárna is one entry on the way from Poruba on 7, 11 and 17 (the lists have it twice).</p>')
def run(L, fr, to):
    """running time of the trips one row really fits"""
    p = row(L, fr, to); name = lambda x: re.sub(r'^Ostrava, ?', '', x).replace('Mor.Ostrava', 'Moravská Ostrava').replace(',', ', ').replace('  ', ' ')
    r = [t['arr'] - t['dep'] for t in TRIPS[L] if name(t['fr']) == fr and name(t['to']) == to and p['first'] <= t['dep'] <= p['last'] and t['dep'] % p['every'] in p['real']]
    return collections.Counter(r).most_common(1)[0][0]
def row(L, fr, to): return next(p for p in SCH[L] if p.get('every') and p['fr'] == fr and p['to'] == to)
def one_line(L, legs, turns):
    """a line of two ends as one round: legs [(from, to)] in order, turns [shortest turn before each leg]. Returns vehicles, minutes, waits"""
    P = [row(L, *x) for x in legs]; best = None
    for s0 in (t for t in range(930, 990) if t % P[0]['every'] in P[0]['real']):
        t = s0; waits = []
        for i, x in enumerate(legs):
            k = (i + 1) % len(legs); arr = t + run(L, *x); t = next(m for m in range(arr + turns[k], arr + 99) if m % P[k]['every'] in P[k]['real']); waits.append(t - arr)
        c = (sum(1 for m in range(s0, t) if m % P[0]['every'] in P[0]['real']), t - s0, waits)
        if best is None or c[:2] > best[:2]: best = c
    return best
def table(rows):
    """entries in typing order: [(entry, what follows, every, offset, real)]"""
    return ('<div class="tw0"><table class="st2"><thead><tr><th>Entry, in order</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Then</th></tr></thead><tbody>'
            + ''.join(f'<tr><td>{E(e)}</td>' + (f'<td class="n sv">{ev}</td><td class="n sv">{o}<small class="real">real {r}</small></td><td class="sv">—</td>' if ev else '<td class="n">—</td><td class="n">no time</td><td>—</td>')
                      + f'<td>{E(t)}</td></tr>' for e, t, ev, o, r in rows) + '</tbody></table></div>')
V, Z, F, H, J = 'Poruba, Vřesinská', 'Poruba, vozovna', 'Moravská Ostrava, sídliště Fifejdy', 'Hranečník', 'Bartovice, Ještěrka'
def ent(L, fr, to, then): p = row(L, fr, to); return (short(fr) if fr in (F,) else fr, then, p['every'], p['set'][0], p['real'][0])
N17 = one_line('17', [(V, 'Dubina'), ('Dubina', Z), (Z, 'Dubina'), ('Dubina', V)], [2, 2, 2, 2]); N107 = one_line('107', [(J, F), (F, H), (H, F), (F, J)], [2, 0, 2, 0])
assert (N17[0], N107[0]) == (8, 6), (N17, N107)
G17, G107 = GAME['17A']['vehicles']['card'] + GAME['17B']['vehicles']['card'], GAME['107A']['vehicles']['card'] + GAME['107B']['vehicles']['card']
P12 = 'the trams that came in from 16:55 to 17:47 stood 20 to 23 min'
TOCHECK = [
    f'<b>17</b> as one line: {N17[0]} trams instead of {G17}. The real trams serve both ends in turn (seen on 22 Dec): at Dubina a tram in from {V} leaves 5 min later for {Z}, and one in from '
    f'{Z} leaves 5 min later for {V}. Your two lines are right too, so nothing has to change. To type it, in game line 800017:'
    + table([ent('17', V, 'Dubina', '17A’s road to Dubina, All off'), ent('17', 'Dubina', Z, '17B’s road to Poruba, vozovna, All off'),
             ent('17', Z, 'Dubina', '17B’s road to Dubina, All off'), ent('17', 'Dubina', V, '17A’s road to Poruba, Vřesinská, All off')])
    + f'<p class="sub">New are the second and third rows: 800017V’s round, put in at Dubina before the old departure. Move the trams of 800017V over, park one, delete 800017V.</p>',
    f'<b>107</b> as one line: {N107[0]} trolleybuses instead of {G107}. The real trolleybuses serve both ends in turn and run on at sídliště Fifejdy with the passengers (seen on 29 Sep and 22 Dec). '
    'Your two lines are right too, so nothing has to change. To type it, in game line 800107:'
    + table([ent('107', J, F, '107B’s road by Hranečník to sídliště Fifejdy'), ('sídliště Fifejdy', '107A’s road to Hranečník, All off', None, None, None),
             ent('107', H, F, '107A’s road to sídliště Fifejdy'), ('sídliště Fifejdy', '107B’s road by Hranečník to Bartovice, Ještěrka, All off', None, None, None)])
    + f'<p class="sub">New are the second and third rows: 800107H’s round, put in at sídliště Fifejdy. Every trolleybus then runs to Bartovice, so all need a traction battery; the seven on the card '
    'have one. Move the trolleybuses of 800107H over, park one, delete 800107H.</p>',
    f'<b>12</b> has 8 trams, with a 2-min turn at Hranečník (in at :06, out at :08). On 22 Dec {P12} there. If yours leave Hranečník late, add a ninth tram; the values stay.',
    '<b>Paint</b> (optional): 1602 (8B), 1651 (17A) and 1652 (1) are blue-yellow in your game. The real ones are blue with a white stripe: the turquoise VarioLF3 and VarioLF3_s2.',
]
spec['sections'] = [
    dict(id='chg', nav='In the game', place='top', html=chg),
    dict(id='tocheck', nav='To check', place='top', html='<h2 id="tocheck">To check</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in TOCHECK) + '</ul>'),
    dict(id='leftout', nav='Left out', html=
         '<h2 id="leftout">Left out</h2><ul class="sub" style="padding-left:20px">'
         '<li><b>Tram 14:</b> a few shift trips (Hlavní nádraží – Kunčice, Nová huť jižní brána, 13:xx and 14:xx), no tram at 16:00. All its stops are on other cards.</li>'
         '<li><b>Night lines:</b> trams 18 and 19, trolleybuses 111, 112 and 113 (no afternoon trips).</li>'
         '<li><b>Depot runs</b> to Moravská Ostrava, Plynárny (10, 13), Poruba, vozovna (5) and the Vozovna trolejbusů: folded into the line’s row, as each card says.</li></ul>'),
    dict(id='network', nav='Network state', html=
         '<h2 id="network">Network state, 15 Dec 2026</h2><ul class="sub" style="padding-left:20px">'
         '<li><b>Hlučínská underpass closed</b> 15 Apr 2026 – 31 Oct 2027: line 8 ends alternately at Hlavní nádraží and Moravská Ostrava, Plynárny; 14 has no tram at 16:00. Modelled.</li>'
         '<li><b>Náměstí Republiky</b> interchange rebuild: tram platforms reached by detour paths since 8 Dec 2026; trolleybuses 103 and 104 board at the provisional '
         'stop C on Českobratrská. Routes and running times are as in the timetable.</li>'
         '<li><b>Battery operation</b> on 101 (Radvanice), 107 (Bartovice) and all of 106: see Battery sections.</li></ul>'),
    dict(id='battery', nav='Battery sections', html=carry(TB, 'battery', 'battery', 'Battery sections')),
    dict(id='dep-tram', nav='Depots: trams', html=carry(TR, 'depots', 'dep-tram', 'Depots: trams')),
    dict(id='dep-trol', nav='Depot: trolleybuses', html=carry(TB, 'depots', 'dep-trol', 'Depot: trolleybuses', [('<div class="pak subst">≈ SolarisTrollino_12AC</div>', '<div class="pak">SOR_TNB_12</div>')])),
    dict(id='pak-tram', nav='Pak objects: trams', html=carry(TR, 'pak', 'pak-tram', 'Pak128 objects: trams')),
    dict(id='pak-trol', nav='Pak objects: trolleybuses', html=carry(TB, 'pak', 'pak-trol', 'Pak128 objects: trolleybuses', PAK_EDITS)),
    dict(id='fleet-tram', nav='Vehicle types: trams', html=carry(TR, 'fleet', 'fleet-tram', 'Vehicle types: trams')),
    dict(id='fleet-trol', nav='Vehicle types: trolleybuses', html=carry(TB, 'fleet', 'fleet-trol', 'Vehicle types: trolleybuses')),
]
json.dump(spec, open(os.path.join(HERE, 'sheets', 'ostrava-koleje.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote sheets/ostrava-koleje.json;', len(CHG), 'change entries')
if __name__ == '__main__' and '-v' in sys.argv: print(re.sub(r'<[^>]+>', '|', chg))
