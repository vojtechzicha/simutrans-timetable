"""Writes sheets/brno-bus.json, the per-kraj page "Brno: buses" (output "Brno buses.html"), 18 Dec 2026.
   python3 -I kraj/brno_bus_spec.py; python3 kraj/build.py brno-bus; python3 kraj/check.py brno-bus; python3 -I kraj/brno_bus_check.py
(22 Dec 2026: the coach cards of brno_bus_coaches.py are on the page, and the coaches in the pak and garage tables.)
(after brno-bus/scripts: new_state_2026_12_15.py, 01c_feed_gtfs.py, run.py --state 2026-12-15, check_feed_2026_12_18.py; then brno_bus_stops.py, brno_bus_coaches.py)

Every card is drawn by adapters/brno-bus.py from the brno-bus state of 15 Dec 2026. A card that continues a card of the old sheet keeps its
id ("from"); the four merged into a joint line are listed in data/brno-bus_merged.json. The sections (to check, buses that run on, left out)
are written here from the state and the derived data; pak objects, garages and "not counted" are the render's own."""
import collections, json, os, re
import build as b
D = '2026-12-15'
BB = os.path.join(b.PIPE, 'brno-bus')
S = json.load(open(os.path.join(BB, 'states', D + '.json'), encoding='utf-8'))
T = json.load(open(os.path.join(BB, 'data', 'derived', D, 'timetable.json'), encoding='utf-8'))
F = json.load(open(os.path.join(BB, 'data', 'derived', D, 'fleet.json'), encoding='utf-8'))
OLDIDS = {l['id'] for l in b.IDX['brno-bus-peak-fleet']['lines']}
E = lambda s: b.E(s)

def num(i):
    m = re.match(r'[A-Za-z]*(\d+)', i); return (int(m.group(1)) if m else 999, i)
REG = {'211'}
cards = {'bus': [], 'reg': []}
for sl in sorted(S['simutrans_lines'], key=lambda x: num(x['id'])):
    cid = sl.get('card') or 'line-' + sl['id'].replace('+', '-'); rid = 'line-' + sl['id'].replace('+', '-')
    opt = dict(render=rid)
    if cid in OLDIDS: opt['from'] = cid
    cards['reg' if sl['id'] in REG else 'bus'].append([cid, opt])
for pid in sorted(S.get('pointers', {}), key=num):
    cards['reg'].append(['line-' + pid, dict(pointer=pid, where=S['pointers'][pid])])
CO = json.load(open(os.path.join(b.HERE, 'data', 'brno-bus_coaches.json'), encoding='utf-8'))          # the coach cards, brno_bus_coaches.py (22 Dec 2026)
cards['coach'] = [[k, dict(coach=True)] for k in CO]
CB = [(x, v) for x in CO.values() for v in x['coaches']]                       # (card, coach) of every coach on the page
nco = len(CB); nch = sum(1 for _, v in CB if v['chosen'])
def andl(xs): xs = list(xs); return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]
def far(x): return 'the airport' if x['label'] == '310' else x['title'].split(' – ', 1)[1].split(',')[0]
def per_end(key):
    """'100 8:10, 10:10 from Brno, 15:35 from Praha; …' of the coach slots with no real coach (empty) or the real coaches with no slot (miss)"""
    out = []
    for x in CO.values():
        t = [f'{", ".join(x["slots"][k][key])} from {n}' for k, n in (('A', 'Brno'), ('Z', far(x))) if x['slots'][k][key]]
        if key == 'miss' and x['miss_extra']: t.append(x['miss_extra'])
        if t: out.append(f'<b>{E(x["label"])}</b> {E(", ".join(t))}')
    return '; '.join(out)
NOTE = {
    'line-72L': 'To check: from 16:48 72 no longer serves Poliklinika Lesná (its buses run to Královo Pole, nádraží), so the typed 16:48 from Technologický park has no real trip.',
    'line-75': 'To check: the every-15 form of 75 holds until 15:46 (Tomkovo náměstí) and 16:29 (Slatina); the slots after it have no real trip.',
    'line-49P': 'To check: typed in its busiest form, every 15 (14:35–15:50): one bus more than its 16:00 form (every 30).',
    'line-47': 'To check: typed in its busiest form, every 15 (14:19–15:34): one bus more than its 16:00 form (every 30). 47 and 49 share kurzy and meet at Hlavní nádraží; 47 runs every 15 and 49 to Modřice every 15 with two slots, so they are not one Simutrans line.',
    'line-77L': 'To check: typed in its busiest form, every 30 (14:08–16:08 from Úzká, 14:12–17:12 from the airport).',
    'line-64': 'In the morning some 64 buses run on at Hněvkovského as 67; not in the afternoon.',
    'line-57V': 'Twice an evening a 41 bus from Vranov, myslivna runs on as 57 (19:37 from Vranov, smyčka) and a 57 runs on as 41 (19:23); not in the afternoon pattern, and the 41 trip is a slot of the hourly 41V.',
    'line-E50': '54 buses run on as E50 at Kamechy twice a day (7:23, 20:55); not in the afternoon.',
}
for g in cards.values():
    for cid, opt in g:
        if cid in NOTE: opt['notes'] = [E(NOTE[cid])]

# one card per real line, under its real number (owner, 31 Dec 2026); a bus that runs through two lines keeps its own card with both numbers (58+78)
JOIN = [dict(id='line-' + i, label=l, cards=c) for i, l, c in (
    ('33', '33', [['line-33B', '33']]),
    ('41', '41', [['line-41M', '41 Ivanovice'], ['line-41V', '41 Vranov']]),
    ('48', '48', [['line-48', '48'], ['line-48M', '48 Mohyla míru']]),
    ('49', '49', [['line-49M', '49 Modřice'], ['line-49P', '49 Přízřenice'], ['line-49D', '49 Dvůr v lese']]),
    ('57', '57', [['line-57U', '57 Útěchov'], ['line-57V', '57 Vranov']]), ('57-66', '57+66', [['line-57L', '57+66']]),
    ('58-78', '58+78', [['line-78N', '58+78']]), ('58-55', '58+55', [['line-58Z', '58+55']]), ('78', '78', [['line-78M', '78']]),
    ('68', '68', [['line-68', '68'], ['line-68M', '68 Myslivna']]),
    ('72', '72', [['line-72L', '72 Lesná'], ['line-72S', '72 Slatina']]),
    ('77', '77', [['line-77S', '77 Slatinka'], ['line-77L', '77 Letiště'], ['line-77A', '77 Areál Slatina']]))]
next(x for x in JOIN if x['id'] == 'line-58-55')['alias'] = {'58Z': '58+55'}      # the texts call the card 58Z
COJOIN = [dict(id='c-721308', label='308', title='Brno – Ostrava / Frýdek-Místek / Olomouc', cards=[['c-721308-ostrava', '308 Ostrava'], ['c-721308-frydek', '308 Frýdek-Místek'], ['c-721308-olomouc', '308 Olomouc']]),
          dict(id='c-800802', label='802', title='Brno – Valašské Klobouky', cards=[['c-800802-zlin', '802 Zlín'], ['c-800802-ub', '802 Uherský Brod']])]

sec = []
# ---- to check
tc = [
    '<b>Timetable:</b> Tuesday 15 Dec 2026 from the IDS JMK data of 18 Dec (its term-time workday copy); the national export of 11 Dec has no DPMB bus timetable for 15 Dec. '
    'They agree on every line but 41 (from 13 Dec 1–4 min earlier, redesigned here), 63 (Pod Hády a minute earlier) and 62 (gone).',
    '<b>47, 49P, 77L</b> are typed in their busiest form (two hours before about 15:40, when they run more often than at 16:00): 47 and 49P one bus more each. The 16:00 form is the cheaper option.',
    '<b>Rows that are only partly real:</b> 72L Technologický park 16:48 (72 serves Lesná only until 16:38), 75 every 15 after 15:46 / 16:29 (it runs every 30 then).',
    '<b>375</b> Brno – Opava is really driven with a van (Peugeot Expert), which carries only 8 passengers. The other way is to leave the line out.',
    '<b>No coach recorded</b> on 100: it has the FlixBus coach of the pak.',
    '<b>371</b> needs 2 coaches because the coach from Hradec Králové comes into Brno 5 min after a slot. Leaving Hradec Králové at 14:35 instead of 14:45 it needs 1.',
    '<b>063</b> Plzeň – Brno is typed from its timetable of 2027. The one of 2026 has only the Sunday coach from Plzeň and none back, but a coach was recorded on Wednesday 11 November 2026. The timetables of 2024 and 2025 had the same pause until 31 December, so 2027 may get one too. The other way is to leave the line out. '
    'It needs 3 coaches because the coach from Plzeň comes into Brno 15 min after a slot. Leaving Brno at 2:45 instead of 2:25 it needs 2.',
    '<b>309</b> runs every 4 hours with three values a row, 5 coaches. Every 2 hours needs 3 coaches, but leaves Praha 4 times between 12:00 and 20:00, the real one 5 times.',
    '<b>310</b> runs every 3 hours, 2 minibuses, with 4 of the 10 real departures at their minute. Every 2 hours needs 3 minibuses and has 7 or 8 of the 10. The two real Sprinters carry only 8 passengers each; a RegioJet coach is the other choice.',
    '<b>308 Olomouc</b> runs every 4 hours. Every 2 hours needs no more coaches, but every second one would leave Brno at the same minute as a coach to Ostrava or Frýdek-Místek.',
    f'<b>Coach slots with no real coach</b> on the day of the timetable, between the first and the last real one: {per_end("empty")}.',
    f'<b>Real coaches with no slot:</b> {per_end("miss")}.',
    '<b>Turns:</b> every turn is sized at the game\'s 2 min; a 0–1 min turn is kept only where the bus goes round a loop past the stop or where the real bus is seen making it.',
]
sec.append(dict(id='tocheck', nav='To check', place='top', html='<h2 id="tocheck">To check</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in tc) + '</ul>'))
# ---- buses that run on as another line
rn = [
    '<b>Through buses</b> (one bus, passengers stay on), each one Simutrans line. Where the bus runs straight on, the stop where the number changes has no time: '
    '<b>42 + 70</b> at Královo Pole, nádraží (all day; 5 buses), <b>58 + 78</b> at Novolíšeňská (every trip 14:43–17:52; 5 buses, card 58N+78N), <b>57 + 66</b> at '
    'Halasovo náměstí and Poliklinika Lesná (card 57L), <b>73 + 611</b> at Sokolnice, železniční stanice (14:06 from Areál Slatina), <b>75 + 78</b> at Areál Slatina '
    '(14:03 and 14:16 from Černovičky). Where it waits, the stop is timed like a terminus: <b>73 + 610</b> at Sokolnice, železniční stanice (15:21 from Areál Slatina, '
    'in 15:47, out as 610 at 15:56).',
    '<b>Switching buses</b> (everyone gets off), one Simutrans line where it needs fewer buses, counted with 2 min at every turn: <b>58 + 55</b> at Židenice, nádraží '
    '(6 against 3 + 4, card 58Z).',
    '<b>Apart</b>, no bus saved: 52 + 54 at Zoologická zahrada (13 either way), 46 + 66 at Haškova (8 against 4 + 3), 78 + 58 at Židenice, nádraží (10 either way), '
    '47 + 49 at Hlavní nádraží (the 49 to Modřice has two slots an interval).',
    '<b>Not in the afternoon pattern</b>: 52 and 54 run through each other at Kamechy and Ondrouškova 12:48–14:11 (the midday form of both, whose receiving trips '
    'are trips of the every-10 lines); 41 on as 57 at Vranov (19:23, 19:37; evening); 64 on as 67 at Hněvkovského and 70 on as 72 at Královo Pole in the morning; '
    '54 on as E50 at Kamechy at 7:23 and 20:55.',
    '<b>With Brno-venkov</b>: a 151 bus runs on at Kobylnice, obecní úřad as 48 at 13:12 to Prace, točna and back as 151 at 13:42 (one round). The 13:12 and the 13:42 have slots, on 48 here and 151 on Brno-venkov, but with two buses; the 13:38 from Prace has none. '
    '302 and 303 are designed there with all their operators\' trips (pointer cards here).',
    '<b>With Vyškovsko</b>: 73 + 611 and 73 + 610 are on this page (the through lines go where 73 is); 611 and 610 themselves are on Vyškovsko.',
]
sec.append(dict(id='runon', nav='Buses that run on', html='<h2 id="runon">Buses that run on as another line</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in rn) + '</ul>'))
# ---- left out
GONE = collections.defaultdict(list)                                          # the foreign coaches left out (ABROAD in brno_bus_coaches.py) and those nobody has looked up yet (UNREAD there)
for x in json.load(open(os.path.join(b.HERE, 'data', 'brno-bus_coaches_decisions.json'), encoding='utf-8')):
    if x.get('group') or x['decision'] == 'not known': GONE[x.get('group') or 'not known'].append(dict({'last': ''}, **x))
def abroad(g):
    """'000049 Teplice – Drahovo, 000143 and 000150 Praha – Chișinău': one route named once"""
    r = collections.OrderedDict()
    for x in GONE[g]: r.setdefault((x['route'], x['last']), []).append(x['lic'])
    return ', '.join(f'{andl(ls)} {E(ro)}' + (f' (last {"on" if la[0].isdigit() else "in"} {la})' if la else '') for (ro, la), ls in r.items())
lo = [
    '<b>62</b> Mendlovo náměstí – Červený kopec has left the network: the IDS JMK data of 18 Dec has no line 62 and no stop Červený kopec.',
    '<b>Night lines</b> N89–N99 and the night replacement x94: no afternoon service.',
    '<b>School lines</b> š85, š86, š88: school days only, one to three trips; their stops are on other lines.',
    '<b>Morning trips by other operators</b> on 41 (DOPAZ), 47 (ČSAD Ústí nad Orlicí) and 74 (ČSAD Hodonín): two trips each, before the peak; part of those lines.',
    '<b>69 via Labská and Vltavská</b>: two trips each way 13:31–14:19, before the peak.',
    '<b>47 from Faměrovo náměstí</b>: eight trips 13:24–14:40 into Hlavní nádraží (and 17:31, 18:33 out), outside the typed pattern.',
    '<b>78 Modřice → Slatina, sídliště</b> (17:55, one trip), <b>50 to Komárov</b>, <b>75 and E75 to Areál Slatina</b>: single trips to or from the garage.',
    '<b>72 Technologický park – Královo Pole, nádraží</b>: from 16:48, when 72 stops serving Poliklinika Lesná; the line\'s form after the peak.',
    '<b>77 Úzká → Areál Slatina</b>: three trips 15:00–18:00; the 77A buses go back to Areál Slatina empty, as most of them do.',
    '<b>391</b> Brno – Pardubice – Praha – Karlovy Vary – Jáchymov (Karel Mudroch): its timetable is from March 2017, the last timetables of the operator\'s two other licences are from 2017 and 2018, and no coach is recorded.',
    '<b>BOBOSPED 801</b> Bojkovice – Uherské Hradiště – Brno: Monday, Friday and Sunday only, with another timetable each day; all its towns have 802 Uherský Brod.',
    '<b>308 Olomouc – Přerov – Zlín</b>: no stop in Brno (Olomoucký and Zlínský kraj). <b>101</b> Praha – Jihlava – Třebíč (licence 172101): no stop in Brno before 1 July 2027 (then one coach a day each way to Praha); it is on <a href="/sheet/trebicsko" target="_top">Třebíčsko</a>.',
    '<b>Coaches on other pages:</b> 380 + 811 Brno – Kroměříž – Zlín – Vsetín is on <a href="/sheet/zlinsko" target="_top">Zlínsko</a>. Coaches whose last stop in Czechia is elsewhere are on that region\'s page, or left out there.',
    '<b>Foreign coaches that seem not to run:</b> their last stop in Czechia is Brno, but no coach has been recorded on them for a year or more. '
    + '; '.join((g[0].upper() + g[1:] if i == 0 else g) + ': ' + abroad(g) for i, g in enumerate(('to Ukraine', 'to Moldova', 'others'))) + f'. {andl(x["lic"] + " " + x["route"] for x in GONE["FlixBus"])} run with FlixBus; no coach of theirs could be found.',
] + ([f'<b>Foreign coaches not looked up yet:</b> {abroad("not known")}. Their timetables are valid; it is not known whether they still run.'] if GONE['not known'] else [])
sec.append(dict(id='leftout', nav='Left out', html='<h2 id="leftout">Left out</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in lo) + '</ul>'))
# ---- pak objects, garages, not counted: the render's own sections, with the coaches added to the two that count buses
def one(h, a, z):
    assert h.count(a) == 1, (h.count(a), a); return h.replace(a, z)
def pak_coaches(h):
    g = collections.OrderedDict()
    for x, v in sorted(CB, key=lambda t: (not t[1]['inpak'], not t[1]['type'][0].isupper())): g.setdefault((v['type'], v['op'] if not v['chosen'] or x['spare'] or any(not w['chosen'] for w in x['coaches']) else 'chosen coaches', v['paint'].split(', advert')[0], v['paktext']), []).append((x, v))
    rows = ''
    for (ty, op, paint, pak), L in g.items():
        inpak = L[0][1]['inpak']; name = L[0][1]['pak']; lines = andl(dict.fromkeys(x['label'].split()[0] for x, _ in L)); read = ty != 'type not read'
        state = pak.split(':')[0]      # "drawn, not installed yet", "to draw"
        note = '<span class="chip ok">in the pak</span>' if inpak else (state + (', needed only if 375 stays' if lines == '375' else '')) if read else 'type not known yet'
        rows += (f'<tr><td><b>{E(ty)}</b><br><span class="muted">{E(op)} · {E(lines)}</span></td><td class="n">{E(L[0][1]["length"] or "–")}</td><td class="vp big2">'
                 + (E(name.split('-')[2]) if inpak else f'<span class="near">{state.split(",")[0] if read else "–"}</span>') + f'</td><td class="n">{len(L)}</td><td class="note">{len(L)}× {E(paint or "paint not known")}</td><td>'
                 + (f'<span class="pak">{E(name)}</span>' if inpak else f'<span class="pakmiss">{E(pak if read else "–")}</span>') + f'</td><td class="n">–</td><td class="note">{note}</td></tr>')
    h = one(h, '<th>Buses in the peak</th>', '<th>Buses in the peak, coaches</th>')
    k = h.rindex('</table>'); return h[:k] + rows + h[k:]
def operators_coaches(h):
    ops = collections.Counter(v['op'].split(' (')[0] for _, v in CB); d = ''
    for x in CO.values():
        tr = ''.join(f'<tr><td>{E(v["op"].split(" (")[0])}</td><td><div class="vb"><span class="vn"><span class="veh" data-v="{E(v["id"])}">{E(v["plate"])}</span></span><span class="vt">{E(v["type"])}'
                     + (f' <span class="muted">· {E(v["length"])}</span>' if v['length'] else '') + (' <span class="muted">· chosen</span>' if v['chosen'] else '') + f'</span><span class="vp">{E(v["paktext"])}</span></div></td></tr>' for v in x['coaches'])
        n = len(x['coaches'])
        d += f'<div class="dline"><div class="lhead"><span class="badge">{E(x["label"])}</span><small>{n} coach{"es" if n > 1 else ""}</small></div><div class="scroll flat"><table class="dt"><tr><th>Operator</th><th>Coach · type · pak object</th></tr>{tr}</table></div></div>'
    art = (f'<article class="card depot" id="depot-coach"><header><div class="t"><h3>Coaches</h3><small>long-distance operators</small></div><div class="count"><b>{nco}</b><span>coaches out</span></div></header>'
           f'<div class="mix">{"".join(f"<span><b>{n}</b> {E(o)}</span>" for o, n in ops.most_common())}</div>{d}</article>')
    # the buses of the other operators (73+610, 73+611): the render lists only the garages of the state's `depots`
    oth = [(i, u) for i, v in F['lines'].items() for u in v if not u.get('spare') and u['depot'] not in S['depots']]; dl = ''
    for i, u in oth:
        vb = re.search(r'<div class="vb"><span class="vn">(?:<span class="dot[^"]*"></span>)?(<span class="veh" data-v="' + re.escape(u['car']) + r'">[^<]*</span>)[^\n]*?</span>(<span class="vt">[\s\S]*?</span></span><span class="vp">[^<]*</span></div>)', R.html)
        dl += (f'<div class="dline"><div class="lhead"><span class="badge">{E(i)}</span><small>1 bus</small></div><div class="scroll flat"><table class="dt"><tr><th>Garage</th><th>Bus · type · pak object</th></tr>'
               f'<tr><td>{E(u["depot"])}</td><td><div class="vb"><span class="vn">{vb.group(1)}</span>{vb.group(2)}</td></tr></table></div></div>')
    mix = ''.join(f'<span><b>{n}</b> {E(t)}</span>' for t, n in collections.Counter(u['type'] for _, u in oth).most_common())
    art = (f'<article class="card depot" id="depot-other"><header><div class="t"><h3>{E(andl(u["operator"] for _, u in oth))}</h3><small>other operators</small></div><div class="count"><b>{len(oth)}</b><span>buses out</span></div></header><div class="mix">{mix}</div>{dl}</article>') + art
    assert sum(int(n) for n in re.findall(r'<div class="count"><b>(\d+)</b><span>buses out', h)) + len(oth) == sum(1 for v in F['lines'].values() for u in v if not u.get('spare')), 'a bus in no garage'
    h = one(h, 'runs 48 and 74 with its own buses.', f'runs 48 and 74 with its own buses. {E(andl(i for i, _ in oth))} have a bus of another operator each. The coaches are listed by line.')
    k = h.rindex('</article>') + len('</article>'); return h[:k] + art + h[k:]
R = b.Src.__new__(b.Src); R.html = open(os.path.join(b.ROOT, 'pipeline', 'brno-bus', 'data', 'derived', D, 'Brno Bus Peak Fleet.html'), encoding='utf-8').read()
for hid, nav, new in (('pak', 'Pak objects', 'pak'), ('depots', 'Garages', 'depots'), ('excluded', 'Not counted', 'excluded')):
    h = b.Src.h2(R, hid)
    h = re.sub(r'<p class="sub">BDS-BUS[^<]*</p>', '', h)
    if new == 'pak': h = pak_coaches(h)
    if new == 'depots': h = operators_coaches(h)
    sec.append(dict(id=new, nav=nav, html=h))

units = [u for v in F['lines'].values() for u in v if not u.get('spare')]
nbus = len(units); ndes = sum(1 for u in units if u.get('designed'))
spec = dict(
    page_title='Brno: buses', output='Brno buses.html', slug='brno-buses', title='Brno: buses',
    eyebrow='Jihomoravský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
    lede=('The city buses of Brno (DPMB, and BDS-BUS on 48 and 74) in the afternoon peak, the Bílovice nad Svitavou town line 211 and the long-distance coaches '
          'with their end in Brno. Timetable of Tuesday 15 Dec 2026; city buses as logged in the afternoon of Friday 25 Sep 2026, coaches as recorded in 2026. '
          'Each card lists its stops in the order to build them.'),
    stats=[[str(len(T['schedule']) + len(CO)), 'Simutrans lines'], [str(nbus), 'buses'], [str(nco), 'coaches'], [str(ndes + nch), 'designed or chosen']],
    groups=[dict(id='bus', label='City buses', title='City buses', mode='bus', cards=[['%brno-bus', c, o] for c, o in cards['bus']], join=JOIN),
            dict(id='reg', label='Regional lines (DPMB)', title='Regional lines run by DPMB', mode='town', cards=[['%brno-bus', c, o] for c, o in cards['reg']],
                 sub='211, the Bílovice nad Svitavou town line; 302 and 303, which DPMB runs with ČSAD Tišnov, are designed on Brno-venkov.')]
           + ([dict(id='coach', label='Coaches', title='Coaches', mode='coach', cards=[['%brno-bus', c, o] for c, o in cards['coach']], join=COJOIN,
                    sub='Long-distance coaches with their end here, typed between their first and last stop in Czechia. The game repeats a line all day, so slots before the first and after the last real coach are normal.')] if cards['coach'] else []),
    sections=sec,
    how=['<b>Typing the values.</b> Offsets count from 01:00. Where the bus turns (a loop or terminus), each value is the real minute − 1, with the real minute under it; '
         'a stop the bus passes keeps the real minute, as does a stop where a through bus waits before it runs on as another number (73+610 at Sokolnice). '
         'Every 0 = no timetable: the bus heads on at once (an empty run back, the far end of 63, or a stop where a through bus runs straight on as another number). Leave up to stays automatic. A line with branches is one card: each branch is its own Simutrans line, named after its end, and shows the real line number.',
         '<b>Buses:</b> number · garage, type and length, pak core. <b>Designed:</b> a real bus free on the vehicle day, for a line with no record. Dimmed = not needed.',
         '<b>Coaches:</b> plate · operator, type, length, paint, pak object' + ''.join(f' ("{k}" = {t})' for k, t in (('drawn, not installed yet', 'it comes with the next pak install'), ('to draw', 'no object yet')) if any(v['paktext'].startswith(k) for _, v in CB)) + '. <b>Chosen, not recorded:</b> no real coach is known for that place.',
         '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it.'])
json.dump(spec, open(os.path.join(b.HERE, 'sheets', 'brno-bus.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
merged = {'line-70': 'line-42', 'line-58N': 'line-78N', 'line-55': 'line-58Z', 'line-41L': 'line-41V'}
gone = {'line-62': 'line 62 left the network (not in the IDS JMK data of 18 Dec)'}
json.dump(dict(note='cards of the old sheet "Brno buses" whose Simutrans line is now part of a joint line on another card of "Brno: buses" (18 Dec 2026)',
               merged=merged, removed=gone, pointer_cards={'line-302': 'Brno-venkov', 'line-303': 'Brno-venkov'}), open(os.path.join(b.HERE, 'data', 'brno-bus_merged.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('brno-bus spec:', {k: len(v) for k, v in cards.items()}, 'cards;', nbus, 'buses,', ndes, 'designed;', nco, 'coaches,', nch, 'chosen; merged', merged)
