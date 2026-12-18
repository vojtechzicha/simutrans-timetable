"""Writes sheets/brno-bus.json, the per-kraj page "Brno: buses" (output "Brno buses.html"), 18 Dec 2026.
   python3 -I kraj/brno_bus_spec.py; python3 kraj/build.py brno-bus; python3 kraj/check.py brno-bus; python3 -I kraj/brno_bus_check.py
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
CO = json.load(open(os.path.join(b.HERE, 'data', 'brno-bus_coaches.json'), encoding='utf-8')) if os.path.exists(os.path.join(b.HERE, 'data', 'brno-bus_coaches.json')) else {}
# coaches held back from this publish (coordinator, 18 Dec 2026, after the review): no card; listed under "Coaches: to come" below.
# kraj/brno_bus_coaches.py and its data stay for the later pass (adapters/brno-bus.py still draws a coach card from them).
cards['coach'] = []
NOTE = {
    'line-72L': 'To check: from 16:48 72 no longer serves Poliklinika Lesná (its buses run to Královo Pole, nádraží), so the typed 16:48 from Technologický park has no real trip.',
    'line-75': 'To check: the every-15 form of 75 holds until 15:46 (Tomkovo náměstí) and 16:29 (Slatina); the slots after it have no real trip.',
    'line-49P': 'To check: typed in its busiest form, every 15 (14:35–15:50): one bus more than its 16:00 form (every 30).',
    'line-47': 'To check: typed in its busiest form, every 15 (14:19–15:34): one bus more than its 16:00 form (every 30). 47 and 49 share kurzy and meet at Hlavní nádraží; 47 runs every 15 and 49 to Modřice every 15 with two slots, so they are not one Simutrans line.',
    'line-77L': 'To check: typed in its busiest form, every 30 (14:08–16:08 from Úzká, 14:12–17:12 from the airport).',
    'line-49M': 'To check: 49 also runs two rounds to Dvůr v lese (from Hlavní nádraží 14:11 and 14:41, back 15:07 and 15:37), the only bus of Modřice, čistička and Dvůr v lese. As their own line every 480: 1 bus for one round, 2 for both.',
    'line-64': 'In the morning some 64 buses run on at Hněvkovského as 67; not in the afternoon.',
    'line-57V': 'Twice an evening a 41 bus from Vranov, myslivna runs on as 57 (19:37 from Vranov, smyčka) and a 57 runs on as 41 (19:23); not in the afternoon pattern, and the 41 trip is a slot of the hourly 41V.',
    'line-E50': '54 buses run on as E50 at Kamechy twice a day (7:23, 20:55); not in the afternoon.',
}
for g in cards.values():
    for cid, opt in g:
        if cid in NOTE: opt['notes'] = [E(NOTE[cid])]

sec = []
# ---- to check
tc = [
    '<b>Timetable:</b> Tuesday 15 Dec 2026 from the IDS JMK data of 18 Dec (its term-time workday copy); the national export of 11 Dec has no DPMB bus timetable for 15 Dec. '
    'They agree on every line but 41 (from 13 Dec 1–4 min earlier, redesigned here), 63 (Pod Hády a minute earlier) and 62 (gone).',
    '<b>47, 49P, 77L</b> are typed in their busiest form (two hours before about 15:40, when they run more often than at 16:00): 47 and 49P one bus more each. The 16:00 form is the cheaper option.',
    '<b>Dvůr v lese and Modřice, čistička</b> (two rounds of 49, 14:11 and 14:41 from Hlavní nádraží) have no other bus: a line for them every 480 costs 1 bus (one round) or 2 (both).',
    '<b>Rows that are only partly real:</b> 72L Technologický park 16:48 (72 serves Lesná only until 16:38), 75 every 15 after 15:46 / 16:29 (it runs every 30 then).',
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
    '<b>With Brno-venkov</b>: a 151 bus runs on at Kobylnice, obecní úřad as 48 at 13:12 to Prace, točna and back as 151 at 13:38 (one round): typed on no page (neither trip is a slot of 48, and Brno-venkov does not type them). '
    '302 and 303 are designed there with all their operators\' trips (pointer cards here).',
    '<b>With Vyškovsko</b>: 73 + 611 and 73 + 610 are on this page (the through lines go where 73 is); 611 and 610 themselves are on Vyškovsko.',
]
sec.append(dict(id='runon', nav='Buses that run on', html='<h2 id="runon">Buses that run on as another line</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in rn) + '</ul>'))
# ---- left out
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
] + ['<b>Coaches</b>: to come, see below.']
sec.append(dict(id='leftout', nav='Left out', html='<h2 id="leftout">Left out</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in lo) + '</ul>'))
# ---- coaches: to come (held back from this publish; the designs stay in data/brno-bus_coaches.json)
def coach_days(body):
    """the run days of each way, as the coach card's fit cells give them (the week of 14-20 Dec)"""
    t = re.sub(r'<[^>]+>', ' ', body); out = []
    for m in re.finditer(r'real coach(?:es)? (a day|on the days it runs) \(([^)]*)\)', t):
        w_ = re.search(r'only on ([A-Za-z, ]+)', m.group(2)); out.append(w_.group(1).strip() if w_ else 'every day')
    return out
def coach_slots(body):
    xs = re.findall(r'(\d+) of the (\d+) slots a day have no real coach', re.sub(r'<[^>]+>', ' ', body))
    return sum(int(a) for a, _ in xs), sum(int(z) for _, z in xs)
cli = []; nslot = [0, 0]
for k, v in sorted(CO.items(), key=lambda kv: (num(kv[1]['label']), kv[0])):
    d = coach_days(v['body']); a, z = coach_slots(v['body']); nslot[0] += a; nslot[1] += z
    fr, to = [x.strip() for x in v['title'].split(' – ', 1)]
    if len(d) == 2 and d[0] != d[1]: days = f'{fr} → {to} {d[0]}; {to} → {fr} {d[1]}'
    else: days = d[0] if d else '?'
    if k == 'c-721370': days += ' (no trip on a Tuesday)'
    op = v['sub'].split(' · ')[0]
    cli.append(f'<b>{E(v["label"])}</b> {E(v["title"])}' + (f' ({E(op)})' if op != 'the operator' else '') + f': {E(days)}')
co_html = ('<h2 id="coaches">Coaches: to come</h2><p class="sub">The long-distance coaches with their end in Brno are not on this page yet: there are no real '
           'coach types for them yet (no coach of these lines is in the records), and their slots and run days still need fixing: 370 does not run on a '
           f'Tuesday, 380 runs Brno → Hulín on Fridays only, and {nslot[0]} of the {nslot[1]} coach slots a day have no real coach. '
           'They come in a later pass. Each coach line, its part in Czechia and the days it runs (week of 14–20 Dec 2026):</p>'
           '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in cli) + '</ul>'
           '<p class="sub">Not on this page at all: 101 (no Brno stop on Tue 15 Dec, Praha – Třebíč: Vysočina), 802 (no trip on a Tuesday), the Olomouc – Zlín '
           'trips of 308 and the Hulín – Vsetín trips of 380 (no Brno stop: Olomoucký and Zlínský kraj).</p>')
sec.append(dict(id='coaches', nav='Coaches: to come', html=co_html))
# ---- pak objects, garages, not counted: the render's own sections
R = b.Src.__new__(b.Src); R.html = open(os.path.join(b.ROOT, 'pipeline', 'brno-bus', 'data', 'derived', D, 'Brno Bus Peak Fleet.html'), encoding='utf-8').read()
for hid, nav, new in (('pak', 'Pak objects', 'pak'), ('depots', 'Garages', 'depots'), ('excluded', 'Not counted', 'excluded')):
    h = b.Src.h2(R, hid)
    h = re.sub(r'<p class="sub">BDS-BUS[^<]*</p>', '', h)
    sec.append(dict(id=new, nav=nav, html=h))

units = [u for v in F['lines'].values() for u in v if not u.get('spare')]
nbus = len(units); ndes = sum(1 for u in units if u.get('designed'))
spec = dict(
    page_title='Brno: buses', output='Brno buses.html', slug='brno-buses', title='Brno: buses',
    eyebrow='Jihomoravský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
    lede=('The city buses of Brno (DPMB, and BDS-BUS on 48 and 74) in the afternoon peak and the Bílovice nad Svitavou town line 211; the coaches '
          'with their end here are to come. Timetable of Tuesday 15 Dec 2026; city buses as logged in the afternoon of Friday 25 Sep 2026, the latest records. '
          'Each card lists its stops in the order to build them.'),
    stats=[[str(len(T['schedule'])), 'Simutrans lines'], [str(nbus), 'buses'], [str(ndes), 'designed']],
    groups=[dict(id='bus', label='City buses', title='City buses', mode='bus', cards=[['%brno-bus', c, o] for c, o in cards['bus']]),
            dict(id='reg', label='Regional lines (DPMB)', title='Regional lines run by DPMB', mode='town', cards=[['%brno-bus', c, o] for c, o in cards['reg']],
                 sub='211, the Bílovice nad Svitavou town line; 302 and 303, which DPMB runs with ČSAD Tišnov, are designed on Brno-venkov.')]
           + ([dict(id='coach', label='Coaches', title='Coaches', mode='coach', cards=[['%brno-bus', c, o] for c, o in cards['coach']],
                    sub='Long-distance coaches with their end here: the part in Czechia, every stop in the order to build it.')] if cards['coach'] else []),
    sections=sec,
    how=['<b>Typing the values.</b> Offsets count from 01:00. Where the bus turns (a loop or terminus), each value is the real minute − 1, with the real minute under it; '
         'a stop the bus passes keeps the real minute, as does a stop where a through bus waits before it runs on as another number (73+610 at Sokolnice). '
         'Every 0 = no timetable: the bus heads on at once (an empty run back, the far end of 63, or a stop where a through bus runs straight on as another number). Leave up to stays automatic. Each branch is its own Simutrans line.',
         '<b>Buses:</b> number · garage, type and length, pak core. <b>Designed:</b> a real bus free on the vehicle day, for a line with no record. Dimmed = not needed.',
         '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it.'])
json.dump(spec, open(os.path.join(b.HERE, 'sheets', 'brno-bus.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
merged = {'line-70': 'line-42', 'line-58N': 'line-78N', 'line-55': 'line-58Z', 'line-41L': 'line-41V'}
gone = {'line-62': 'line 62 left the network (not in the IDS JMK data of 18 Dec)'}
json.dump(dict(note='cards of the old sheet "Brno buses" whose Simutrans line is now part of a joint line on another card of "Brno: buses" (18 Dec 2026)',
               merged=merged, removed=gone, pointer_cards={'line-302': 'Brno-venkov', 'line-303': 'Brno-venkov'}), open(os.path.join(b.HERE, 'data', 'brno-bus_merged.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('brno-bus spec:', {k: len(v) for k, v in cards.items()}, 'cards;', nbus, 'buses,', ndes, 'designed; merged', merged)
