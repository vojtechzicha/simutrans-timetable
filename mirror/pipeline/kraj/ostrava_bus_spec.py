"""sheets/ostrava-bus.json: the per-kraj page "Ostrava: buses" (DPO city buses and coach 000273) on the 15 Dec 2026 timetable.
    python3 -I kraj/ostrava_bus_spec.py && python3 kraj/build.py ostrava-bus && python3 kraj/check.py ostrava-bus
Cards: %ostrava-bus (adapters/ostrava-bus.py). Sections: To check, In the game (changes for 15 Dec), Network state, Buses that change
line, Left out (with the stop coverage check), and the published sheet's pak and vehicle-type tables."""
import collections, html, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); ROOT = os.path.dirname(PIPE)
OB = os.path.join(PIPE, 'ostrava-bus'); D = '2026-12-15'
E = lambda s: html.escape(str(s), quote=False)
C = json.load(open(os.path.join(OB, 'config.json'), encoding='utf-8'))
ST = json.load(open(os.path.join(OB, 'states', D + '.json'), encoding='utf-8')); S = ST['cards']; CL = ST['line_class']
TR = json.load(open(os.path.join(OB, 'data', 'derived', D, 'trips.json'), encoding='utf-8'))
SW = json.load(open(os.path.join(OB, 'data', 'derived', D, 'switching.json'), encoding='utf-8'))
STOPS = json.load(open(os.path.join(HERE, 'data', 'ostrava-bus_stops.json'), encoding='utf-8'))
SRC = open(os.path.join(ROOT, C['output_html']), encoding='utf-8').read()
ids = [i for i in re.findall(r'<article class="card" id="(l\d+)">', SRC) if int(i[1:]) < 300]
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
def nm(s):
    if s.startswith(C['stop_name_strip_prefix']): s = s[len(C['stop_name_strip_prefix']):]
    s = C['stop_name_fixed'].get(s, s)
    if ',' in s and ', ' not in s: s = s.replace(',', ', ')
    for a, b in C['stop_name_expansions']: s = s.replace(a, b)
    return re.sub(r',\s*$', '', s.replace('  ', ' ')).strip()

notes = {
    'l41': 'The 41 buses come back from Vratimov to Výškovice and run on to Hrabůvka, Poliklinika as line 27 (live map, Tue 20 Oct 2026: 8 of 8 '
           'arrivals; wait 26 min). The circuit\'s untimed Výškovice → Poliklinika stretch is that trip, so the bus there carries 27\'s passengers.',
    'l27': 'Výškovice → Poliklinika: the 41 buses also run this stretch, as 27, on their way back to Poliklinika (card 41). At Hrabová, statek 3 of '
           '5 arrivals of 27 went on as 39 on 20 Oct, at 22 min: too few for one line.',
    'l68': 'At Šilheřovice, Paseky 4 of 5 buses that came in as 68 went back as 52 on 20 Oct, at waits of 4 to 23 min. Not one Simutrans line: 68 to '
           'Paseky runs every 80 and 52 every 30, so the 68 buses\' trips back would be 52 trips typed twice.',
    'l47': 'At Studentská 3 of 5 buses that came in as 47 went on as 58 on 20 Oct (4 min later on the timetable): too few for one line.',
    'l31': 'At Výškovice 4 of 9 buses that came in as 31 went on as 61 on 20 Oct: too few for one line.',
    'l34': 'Křižíkova and Hlučín are a pool of 34, 52, 56, 67 and 68: buses change between them all afternoon, but no pair is regular (at most 38 % '
           'of a line\'s arrivals on 20 Oct), so the lines stay apart.',
}
groups = [dict(id='bus', label='Buses', title='City buses (DPO)', mode='bus',
               cards=[['%ostrava-bus', i, ({'notes': [notes[i]]} if i in notes and i not in S else {})] for i in ids]),
          dict(id='coach', label='Coach', title='Coach', mode='coach', cards=[['%ostrava-bus', 'l273', {}]])]

# ---- In the game: one entry per changed card
chg = ''.join(f'<li id="chg-{c}"><a href="#{c}"><b>{E(c[1:])}</b></a><ul>' + ''.join(f'<li><b>{E(a)}:</b> {E(b)}</li>' for a, b in s['chg']) + '</ul></li>'
              for c, s in sorted(S.items(), key=lambda kv: int(kv[0][1:])) if s.get('chg'))
ingame = (f'<h2 id="chg">In the game: changes for 15 Dec 2026</h2><p class="sub">Every line here is built. These are the entries to type, '
          f'compared with the cards you built (sheet of 2 Dec 2026). Every other card is unchanged.</p><ul class="sub" style="padding-left:20px">{chg}</ul>')

# ---- To check: rows that stay approximate (values as built) and the one choice
ap = [('26', 'Proskovice → Dubina: every 30, Offset 25, up to 5 min off (15:31, 15:51, 16:31, 16:51).'),
      ('27', 'Hrabová, statek → Proskovice (27C): typed :38, the trips leave at :35.'),
      ('28', 'The circuit\'s legs to Václavovice via U Slívy and back via střed hit 1 of 3 slots in 15:30–17:30 (the paths alternate irregularly after 16:00).'),
      ('29', 'both ways every 60, up to 3 min off.'),
      ('38', 'both ways every 30, up to 7 and 9 min off. The slower option: every 40, Hranečník :24, Bartovice :25 (its own pattern 13:00–17:00), 2 buses.'),
      ('45', 'Hobbymarket → Poruba, Dílny: every 20 at :02 is exact from 15:02; before it the trips are irregular (13:26, 13:49, 14:04, 14:16, 14:26, 14:46).'),
      ('52', 'Šilheřovice, Paseky → Křižíkova: every 30, up to 10 min off (13:35, 14:05, 14:35, 14:55, 15:15).'),
      ('54', 'The 54 + 49 circuit\'s 49 legs: 49 runs every 20 until 16:57; after that the slots have no trip.'),
      ('56', '56B Hlučín, autobusové nádraží → Křižíkova at :51: the trips leave at :49 (13:49, 14:49), 15:29, 15:59.'),
      ('57', '57 garáže: every 480 at 14:08; the evening trip is 22:13 (5 min after its slot).'),
      ('62', 'every 60 at :06: two trips (14:10, 15:02), up to 4 min off.'),
      ('67', 'both ways every 60, up to 15 and 10 min off (13:16, 13:56, 14:46 / 13:26, 14:06).'),
      ('76', 'The 64 legs of the 76 + 64 circuit: 64 has no regular afternoon pattern (Svinov, mosty 16:05, 16:25, 17:25), up to 10 min off.'),
      ('79', 'every 120, one real trip each way in the afternoon (17:40 / 17:46).'),
      ('96', 'both ways every 60, up to 5 and 3 min off.')]
tocheck = ('<h2 id="tocheck">To check</h2><ul class="sub" style="padding-left:20px">'
           '<li><b><a href="#l83">83</a> (airport):</b> from 13 Dec it runs on no every-workday pattern: Mon 13:32 and 19:09 out, 15:40 and 21:00 back; '
           'Tue, Thu and Fri 12:57 out, 14:40 back; Wed nothing. The card keeps the Tue/Thu/Fri pair, every 480, 1 bus. The other way: the Monday '
           'pattern (two round trips), or leave 83 out.</li></ul>'
           '<p class="sub">Rows that stay approximate (the real timetable is irregular there; values as built unless the card says otherwise):</p>'
           '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li><b><a href="#l{L}">{L}</a>:</b> {E(t)}</li>' for L, t in ap) + '</ul>')

# ---- Network state on 15 Dec
net = [('Na Karolině (21, 25, 81, 92)', 'From 25 May 2026, until further notice: 21 and 81 via Škrobálkova, Vratimovská, Lihovarská and Šenovská streets, 25 and 92 via Frýdecká street; Důl Alexander and Hradní náměstí closed; at Hranečník 21 and 81 leave from stand 6. The 15 Dec timetables run it.'),
       ('Klimkovice, centrum (59, 64, 76)', 'Until further notice: served at Klimkovice, výkupní závod on Lidická street (before the roundabout towards Svinov and Vítkovice, past it towards Hýlov). The timetable data still lists centrum and Požárnická; in the game the three lines run via Lidická street. Minutes unchanged.'),
       ('Polanka, Hraničky (46, 59, 76)', 'From 13 Dec moved for good to new stops on 1. května street. Same name, same minutes: move the stop.'),
       ('Vítkovice, PZ Rudná and Hobbymarket (45, 62)', 'From 13 Dec the old PZ Rudná (45\'s terminus, by the Hornbach store) is named Vítkovice, Hobbymarket, and a new Vítkovice, PZ Rudná is by the P3 industrial park.'),
       ('Most Mládeže (45)', 'From 1 Oct 2026, until further notice: the stop towards Městský stadion is 160 m further on, on Rudná street. A stop move only.'),
       ('Náměstí Republiky (50, 99)', 'From 13 Dec 50 runs towards Porážková via Náměstí Republiky again, and 99 towards Hladnov via Náměstí Republiky, Karolina, Elektra and Stodolní.'),
       ('Vrablovec bridge (67)', 'Ended 20 Nov 2026: towards Křižíkova 67 runs straight from Ludgeřovice, Vrablovec to Petřkovice, náměstí again; towards Hlučín its afternoon trips call at Ludgeřovice, Nádražní before Motel TAXI.')]
network = '<h2 id="net">Network state, 15 Dec 2026</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li><b>{E(a)}:</b> {E(b)}</li>' for a, b in net) + '</ul>'

# ---- Buses that change line
done = {('33', '32'): 'one line: card 32', ('32', '33'): 'one line: card 32', ('81', '21'): 'one line: card 21', ('21', '81'): 'one line: card 21',
        ('30', '22'): 'one line: card 22', ('76', '64'): 'one line: card 76', ('49', '54'): 'one line: card 54', ('54', '49'): 'one line: card 54',
        ('41', '27'): 'in the 41 circuit (card 41)', ('68', '52'): 'apart: every 80 against every 30 (card 68)'}
sw = ''.join(f"<tr><td>{E(r['a'])} → {E(r['b'])}</td><td>{E(nm('Ostrava,' + r['at']) if ',' in r['at'] else r['at'])}</td><td class='n'>{r['handed']} of {r['arrivals']}</td>"
             f"<td class='n'>{r['buses']}</td><td class='n'>{r['seen_30_sep'] or '–'}</td><td class='n'>{r['wait_15dec'] if r['wait_15dec'] is not None else '–'}</td>"
             f"<td>{E(done.get((r['a'], r['b']), 'apart: not regular' if not r['rotation'] else ''))}</td></tr>" for r in SW)
switching = ('<h2 id="switch">Buses that change line</h2><p class="sub">Afternoon hand-overs at a terminus: the ODIS live map of Tue 20 Oct 2026 '
             '(every DPO bus, each minute), the DPO feed\'s course numbers of Wed 30 Sep 2026, the 15 Dec waits. Two of three arrivals going on, by two or more '
             'buses, seen on both days: one Simutrans line.</p><div class="tw"><table class="tlist"><thead><tr><th>Lines</th><th>At</th><th class="n">20 Oct</th>'
             f'<th class="n">Buses</th><th class="n">Courses 30 Sep</th><th class="n">Wait 15 Dec</th><th>On the page</th></tr></thead><tbody>{sw}</tbody></table></div>')

# ---- Left out: lines with no afternoon trip, the coverage check, the regional lines at Hranečník
lo = []
for L in sorted(CL, key=int):
    x = CL[L]
    if x['cls'] == 'peak': continue
    what = {'morning': 'no trip 13:00–19:00', 'night': 'night only', 'none': 'no trip on a workday'}[x['cls']]
    lo.append(f'<b>{L}</b> ({E(x["name"])}): {what}' + (f', {x["trips"]} trips {x["first"]}–{x["last"]}' if x['trips'] else '') + '.')
srv = collections.defaultdict(set); trips_at = collections.defaultdict(list)
DEP = set(C['depot_stops']) | {'Poruba, vozovna', 'Poruba, garáže', 'Hranečník, garáže'}
for L, tr in TR.items():
    for t in tr:
        ns = [('Svinov, průmyslová zóna Dubí' if L in ('44', '79') and nm(s) == 'Vítkovice, průmyslová zóna Rudná' else nm(s)) for s in t['stops']]
        if ns[0] in DEP or ns[-1] in DEP or not any(780 <= m < 1140 for m in t['times']): continue
        for n_, m in zip(ns, t['times']):
            if 780 <= m < 1140: srv[n_].add(L); trips_at[n_].append(f'{L} {hm(t["dep"])} {ns[0]} → {ns[-1]}')
on = {z for v in STOPS.values() for x in v for g in x['legs'] for z in g['stops']}
unc = sorted(n_ for n_ in srv if n_ not in on)
cov = (f'<b>Stop coverage:</b> {len(srv)} stops are served by DPO buses 13:00–19:00 (trips to and from the garages left out); '
       f'{len(srv) - len(unc)} are on a modelled Simutrans line. ' + ('The rest, only on single trips outside the model hours: '
       + '; '.join(f'{E(n_)} ({E(", ".join(trips_at[n_][:3]))})' for n_ in unc) + '.' if unc else ''))
lo.append(cov)
lo.append('<b>383, 387 (Transdev, at Hranečník):</b> on the Frýdecko · Těšínsko page by the plan; <b>440, 441, 442, 531, 534, 535</b>: on the '
          'Karvinsko · Orlovsko · Havířovsko page. They were cards of the old Ostrava bus sheet (built there); they are not drawn here.')
leftout = '<h2 id="leftout">Left out</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in lo) + '</ul>'

spec = dict(slug='ostrava-bus', page_title='Ostrava: buses', output='Ostrava buses.html', title='Ostrava: buses',
            eyebrow='Moravskoslezský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
            lede='The city buses of Ostrava (DPO) in the afternoon peak, and the coach 000273. Timetable of Tuesday 15 Dec 2026; buses as DPO\'s live '
                 'feed showed them on Wednesday 30 Sep 2026 (no newer record). Each card lists its stops in the order to build them.',
            stats=[], how=['<b>Typing the values.</b> Offsets count from 01:00. Every terminus is a loop, so each value is 1 min early, with the real '
                           'minute under it; 41\'s Poliklinika entries keep the timetable minute. Leave up to stays automatic.',
                           '<b>Two lines on one card</b> (21 + 81, 22 + 30, 32 + 33, 76 + 64, 54 + 49): the buses really run the two lines in turn, so '
                           'they are one Simutrans line; the other line\'s card says what to delete.',
                           '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it.'],
            groups=groups,
            sections=[dict(id='chg', nav='In the game', place='top', html=ingame), dict(id='tocheck', nav='To check', place='top', html=tocheck),
                      dict(id='net', nav='Network state', place='top', html=network), dict(id='switch', nav='Changing line', html=switching),
                      dict(id='leftout', nav='Left out', html=leftout),
                      dict(**{'from': 'ostrava-bus-vypravenost', 'id': 'pak', 'nav': 'Pak objects'}),
                      dict(**{'from': 'ostrava-bus-vypravenost', 'id': 'fleet', 'nav': 'Vehicle types'})])
json.dump(spec, open(os.path.join(HERE, 'sheets', 'ostrava-bus.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('cards', sum(len(g['cards']) for g in spec['groups']), 'changed', len([c for c in S if S[c].get('chg')]), 'uncovered', unc)
