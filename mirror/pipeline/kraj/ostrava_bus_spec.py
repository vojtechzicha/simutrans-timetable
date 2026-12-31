"""sheets/ostrava-bus.json: the per-kraj page "Ostrava: buses" (DPO city buses and coach 000273) on the 15 Dec 2026 timetable.
    python3 -I kraj/ostrava_stops.py && python3 -I kraj/ostrava_bus_spec.py && python3 kraj/build.py ostrava-bus && python3 kraj/ostrava_bus_check.py
Cards: %ostrava-bus (adapters/ostrava-bus.py). Sections: In the game (what to type, against the save of 22 Dec 2026), To check, Network
state, the regional lines at Hranečník and sad Boženy Němcové (their pages), Buses that change line, Not on this page (with the stop
coverage check), and the published sheet's object and vehicle-type tables cut to DPO."""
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

# ---- one note per card where the buses change line (everyone gets off, so each line stays its own), and what a reader of the card must know
turn = lambda at, a, b_, w='', often='often': f'At {at} buses that come in as {a} {often} leave as {b_}{w}; everyone gets off there, so {a} and {b_} are separate lines, as in the game.'
pool = lambda at, a, b_, w: (f'At {at} buses that come in as {a} often leave as {b_} about {w} min later. Joined, 32 and 33 would need 3 buses instead of 4, but as one line of eight timed entries, '
                            'so they stay separate, as in the game.')
notes = {
    'l21': [turn('Hranečník', 21, 81, ' about 15 min later')], 'l81': [turn('Hranečník', 81, 21, ' about 18 min later')],
    'l22': [turn('Hranečník', 22, 30, ' about 12 min later')], 'l30': [turn('Hranečník', 30, 22, ' about 12 min later')],
    'l32': [pool('Křižíkova', 32, 33, 12)], 'l33': [pool('Křižíkova', 33, 32, 16)],
    'l64': [turn('Svinov, mosty', 64, 76)], 'l76': [turn('Svinov, mosty', 76, 64)],
    'l49': [turn('sad Boženy Němcové', 49, 54, ' from Vozovna trolejbusů a minute later')], 'l54': [turn('sad Boženy Němcové', 54, 49, ' from Vozovna trolejbusů', 'sometimes')],
    'l68': [turn('Šilheřovice, Paseky', 68, 52)], 'l52': [turn('Šilheřovice, Paseky', 52, 68, '', 'sometimes')],
    'l41': ['At Výškovice, Klášterského everyone gets off and the bus goes to Hrabůvka, Poliklinika empty. The real buses make that run as 27, which has its own buses here.'],
    'l27': ['27C, Hrabová, statek → Proskovice: typed for :38, the real trips leave at :35. The bus from Proskovice comes in at :35, so :38 gives it time to turn; '
            'leaving at :35 would take a third bus.'],
    'l83': ['From 4 January 2027 83 runs only on Monday (13:32 and 19:09 from Dubina, 15:40 and 21:00 from Mošnov) and Saturday (9:04 and 9:19, 10:55 and 11:25). It stays every 120, as in the game.'],
}
groups = [dict(id='bus', label='Buses', title='City buses (DPO)', mode='bus', cards=[['%ostrava-bus', i, ({'notes': notes[i]} if i in notes else {})] for i in ids]),
          dict(id='coach', label='Coach', title='Coach', mode='coach', cards=[['%ostrava-bus', 'l273', {}]])]

# ---- In the game: one entry per card with something to type
typed = [(c, s) for c, s in sorted(S.items(), key=lambda kv: int(kv[0][1:])) if s.get('chg')]
chg = ''.join(f'<li id="chg-{c}"><a href="#{c}"><b>{E(c[1:])}</b></a><ul>' + ''.join(f'<li><b>{E(a)}:</b> {E(b)}</li>' for a, b in s['chg']) + '</ul></li>' for c, s in typed)
new = [c for c, s in typed if s['kind'] in ('values', 'need', 'stops', 'build')]
ingame = (f'<h2 id="chg">In the game: what to type ({len(typed)} lines)</h2><p class="sub">Compared with the save of 22 Dec 2026. '
          f'{", ".join(c[1:] for c in new if c != "l62")} change with the timetable of 13 Dec; line 62 is missing in the game; the others have a wrong value, a wrong stop or a bus too few. '
          f'Offsets are the ones in the game: an All off entry a minute before the departure entry. Every line not named here can stay as it is; small differences are under To check.</p>'
          f'<ul class="sub" style="padding-left:20px">{chg}</ul>')

# ---- To check
gm = [('26', 'the card runs every 30 with 2 buses, the game every 20 with 3. The timetable has 2 to 3 trips an hour, so both are close.'),
      ('34', '34A: the bus turns at Křižíkova in 1 min (in at :00, out at :01). To give it 2 min, leave Hlučín, Bobrovníky a minute earlier: Offset 16 → 15. The buses stay the same.'),
      ('35', 'from Hrabová, průmyslová zóna jih the game leaves at :10, :30, :50, the timetable\'s own minutes. There 35 passes Hrabůvka, Benzina 6 min after a 39; the card, 3 min later, keeps the two 9 to 11 min apart.'),
      ('44', '44C from Svinov, Dubí: the game leaves at :46, the timetable at :45. The card has :42, spaced from the other branches.'),
      ('49', 'at Poruba, Opavská the buses turn in 1 min (49A in at :44, out at :45; 49B in at :54, out at :55). To give them 2 min, leave the other end a minute earlier: Vozovna trolejbusů 17 and 18 → 16 and 17; '
             'Michálkovice 9 and 10 → 8 and 9, 49 and 50 → 48 and 49, 29 and 30 → 28 and 29. The buses stay the same.')]
ap = [('26', 'Dubina and Proskovice every 30: the trips are 10 to 50 min apart.'),
      ('27', '27C from Hrabová, statek at :38: the trips leave at :35.'),
      ('28', 'after 16:04 the trips to Václavovice leave at 16:19, 16:42 and 17:22, the game\'s at 16:24, 16:44 and 17:24.'),
      ('29', 'every 60 both ways, up to 3 min off.'),
      ('34', '34B from Hlučín, autobusové nádraží at :18, :38, :58: the trips leave at 14:10, 14:40, 15:10, 15:40, 16:00, 16:30.'),
      ('38', 'every 30 both ways, up to 9 min off. The slower option: every 40, Hranečník :24, Bartovice :25, as it runs 13:00–17:00, with 2 buses.'),
      ('39', '39B from Paskov, Folvark at :50: the trips leave at 14:08, 14:38, 15:28 and 16:28.'),
      ('45', 'from Hobbymarket every 20 at :02 is exact from 15:02 to 16:22; before that the trips are irregular (13:26, 13:49, 14:04, 14:16, 14:26, 14:46).'),
      ('52', 'from Šilheřovice, Paseky every 30, up to 10 min off (13:35, 14:05, 14:35, 14:55, 15:15).'),
      ('56', 'each branch runs every hour (56A twice an hour), the trips are irregular: from Hlučín, autobusové nádraží 13:49, 14:49, 15:29, 15:59, from Darkovičky 13:00, 15:00, 15:40, '
             'from sídliště OKD 14:04, 14:24, 17:02.'),
      ('57', '57 garáže every 480 at 14:08: the evening trip leaves at 22:13, the game\'s at 22:08. The 12:59 back from Hulváky is not in the game; the same bus could run it (Hulváky every 480, Offset 238).'),
      ('59', 'each branch every 60; the trips are up to 5 min off from Vítkovice (13:03, 14:13, 15:03, 16:13) and irregular from Svinov (13:45, 14:05, 15:45, 16:45).'),
      ('64', 'every 60 both ways, up to 10 min off (from Svinov 13:15, 14:15, 15:15, 16:25).'),
      ('67', 'every 60 both ways, up to 15 and 10 min off (13:16, 13:56, 14:46 and 13:26, 14:06, 15:26).'),
      ('68', '68A from Šilheřovice, Ricka: three trips every 80 min, the real ones irregular (13:48, 14:33, 15:23, 15:33, 16:13). 68B from Šilheřovice, Paseky every 80, at 14:05 and 15:25: the trips leave at 13:48, 14:08 and 16:38, '
             'up to 17 min off.'),
      ('78', 'from Hrabová every 20 is exact until 15:43; then the trips leave at 16:13 and 17:13.'),
      ('79', 'every 120; the trips leave Svinov at 13:00 and 17:40 and Dubí at 13:06 and 17:46.'),
      ('83', 'every 120, with two real trips each way on Monday and on Saturday and none on other days. The other way: every 480 with the 13:32 from Dubina (Offset 271) and the 15:40 from Mošnov (Offset 399).'),
      ('58', 'from 4 January the buses leave Plesná at :06, :26 and :46 and Martinov at :16, :36 and :56, one or two minutes earlier than the game. Left as built.'),
      ('96', 'every 60 both ways, up to 5 min off.')]
li = lambda xs: '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li><b><a href="#l{L}">{L}</a>:</b> {E(t)}</li>' for L, t in xs) + '</ul>'
# stops where no trip of that direction calls, and the small differences: two tables
NT = ST['keep']['notrip']; J = {}
for x in NT: J.setdefault((x['line'], x['card'], x['to']), []).append(x['stop'])
opened = {y['line'] for s_ in S.values() for y in s_.get('chk', []) if y['field'] == 'stops' and y['old']}
nt = ''.join(f"<tr><td class='mono'>{ln}</td><td><a href=\"#l{re.match(r'[0-9]+', lab).group(0)}\">{lab}</a></td><td>{E(', '.join(st))}</td><td>{E(to)}</td><td>{'on the list above' if ln in opened else ''}</td></tr>"
             for (ln, lab, to), st in J.items())
small = [('800026', 'the third bus is 7754, which is also on 81', 'two buses, 7187 and 7253'), ('800034 (34B)', 'one bus has no number', '7203'), ('800050', 'bus 7254, which is also on 24', '7524'),
         ('800061', 'bus 7141, which is also on 59A', '7196'), ('800099', 'bus 3505', '5305'),
         ('800033', 'Přívoz, Oderská Offset 13; Oderská comes before Čistička odpadních vod on the way in', 'Offset 12; Oderská is the end'),
         ('800044P (44B)', 'Svinov, PZ Dubí, a Terminal stop, Offset 3, Also at 23', 'real :04 and :24'), ('800052', 'Křižíkova Offset 5', 'Offset 6'), ('800096', 'Korýtko departure Offset 5', 'real :06'),
         ('800022', 'no timetable at most Miloše Sýkory', 'Offset 27; the bus turns at once'), ('800028', 'no timetable at Václavovice, točna', 'Offsets 6 and 25; the bus turns at once'),
         ('800097', 'no timetable at Petřvald, pošta', 'Offset 1; the bus turns at once'), ('800099', 'no timetable at Městská nemocnice', 'Offset 2; the bus turns at once')]
sm = ''.join(f"<tr><td class='mono'>{E(a)}</td><td>{E(b_)}</td><td>{E(c)}</td></tr>" for a, b_, c in small)
tocheck = ('<h2 id="tocheck">To check</h2><p class="sub">The game differs from the card, and both work. Nothing to type unless you want the other values:</p>' + li(gm)
           + '<p class="sub">Stops in the game where no trip of that direction calls. Take them out when you open the line:</p>'
           + f'<div class="tw"><table class="tlist"><thead><tr><th>Game line</th><th>Card</th><th>Stop</th><th>Towards</th><th></th></tr></thead><tbody>{nt}</tbody></table></div>'
           + '<p class="sub">Small differences, nothing to type:</p>'
           + f'<div class="tw"><table class="tlist"><thead><tr><th>Game line</th><th>In the game</th><th>On the card</th></tr></thead><tbody>{sm}</tbody></table></div>'
           + '<p class="sub">Rows with an even pattern where the real timetable is irregular:</p>' + li(ap)
           + '<p class="sub"><b><a href="#l273">000273</a>:</b> the timetable in force closes Mladá Boleslav, Hradec Králové and Pardubice until 14 Dec 2026 and gives no new times for them; the card uses the minutes from before the closure.</p>')

# ---- Network state on 15 Dec
net = [('Na Karolině (21, 25, 81, 92)', 'from 25 May 2026 until further notice 21 and 81 run via Škrobálkova, Vratimovská, Lihovarská and Šenovská, 25 and 92 via Frýdecká. The cards and the game have it.'),
       ('Klimkovice, centrum (59, 64, 76)', 'still served at Klimkovice, výkupní závod on Lidická street until further notice. The timetable, the cards and the game keep Klimkovice, centrum; the minutes are the same.'),
       ('Polanka, Hraničky (46, 59)', 'from 13 Dec at new stops on 1. května street for good. Same name, same minutes: move the stop if you like.'),
       ('Vítkovice, Hobbymarket and PZ Rudná (45, 62)', 'from 13 Dec the old PZ Rudná is called Hobbymarket, and a new PZ Rudná is about 300 m to the north.'),
       ('Most Mládeže (45)', 'from 1 Oct 2026 until further notice the stop towards Městský stadion is 160 m further on.'),
       ('Náměstí Republiky (50, 99)', 'from 13 Dec 50 calls there towards Porážková again (one stop with Ostrava střed in the game, so nothing changes), and 99 runs towards Hladnov via Náměstí Republiky, Karolina, Elektra and Stodolní.'),
       ('Vrablovec bridge (67)', 'open again since 20 Nov 2026.')]
network = '<h2 id="net">Network state, 15 Dec 2026</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li><b>{E(a)}:</b> {E(b)}</li>' for a, b in net) + '</ul>'

# ---- the regional lines at the two hubs: on their own pages
PG = {'karvinsko': ('karvinsko-orlovsko-havirovsko', 'Karvinsko · Orlovsko · Havířovsko'), 'fm': ('frydecko-tesinsko', 'Frýdecko · Těšínsko'),
      'op': ('opavsko-hlucinsko', 'Opavsko · Hlučínsko'), 'nj': ('novojicinsko', 'Novojičínsko')}
lk = lambda k: f'<a href="/sheet/{PG[k][0]}">{PG[k][1]}</a>'
at = lambda q: ', '.join(f'<a href="#l{L}">{L}</a>' for L in sorted((L for L, tr in TR.items() if f'l{L}' in ids and any(780 <= t['dep'] < 1140 and any(q in x for x in t['stops']) for t in tr)), key=int))
hubs = (f'<h2 id="hubs">Regional lines at Hranečník and sad Boženy Němcové</h2><p class="sub">Their cards are on the pages of their regions.</p><ul class="sub" style="padding-left:20px">'
        f'<li><b>Hranečník:</b> 440, 441, 442, 531, 534, 535 on {lk("karvinsko")}; 383, 387 on {lk("fm")}. City buses here: {at("Hranečník")}.</li>'
        f'<li><b>Sad Boženy Němcové and Muglinovská:</b> 281, 282, 283, 290, 292 on {lk("op")}; 543, 553 on {lk("karvinsko")}; 331 on {lk("nj")}. City buses at sad Boženy Němcové: {at("Přívoz,sad B.Němcové")}.</li></ul>')

# ---- Buses that change line
at_ = lambda x: 'sad Boženy Němcové' if x == 'Sad B.Němcové' else nm('Ostrava,' + x) if ',' in x else x
sw = ''.join(f"<tr><td>{E(r['a'])} → {E(r['b'])}</td><td>{E(at_(r['at']))}</td><td class='n'>{r['handed']} of {r['arrivals']}</td></tr>"
             for r in SW if r['share'] >= .5)
switching = ('<h2 id="switch">Buses that change line</h2><p class="sub">Afternoon arrivals whose bus went on as the other line on Tue 20 Oct 2026. Everyone gets off at these turns, so the lines stay '
             'separate, as in the game. 32 and 33 would need a bus less as one line, but of eight timed entries. The rest of the pool at Křižíkova and Hlučín (34, 52, 56, 67, 68) changes without a pattern.</p>'
             f'<div class="tw"><table class="tlist"><thead><tr><th>Lines</th><th>At</th><th class="n">Buses going on</th></tr></thead><tbody>{sw}</tbody></table></div>')

# ---- Not on this page: lines with no afternoon trip, the coverage check
lo = []
for L in sorted(CL, key=int):
    x = CL[L]
    if x['cls'] == 'peak': continue
    what = {'morning': 'no trip 13:00–19:00', 'night': 'night only', 'none': 'no trip on a workday'}[x['cls']]
    lo.append(f'<b>{L}</b> ({E(nm(x["name"]))}): {what}' + (f', {x["trips"]} trip{"s" if x["trips"] > 1 else ""} {x["first"]}' + (f'–{x["last"]}' if x["last"] != x["first"] else '') if x['trips'] else '') + '.')
srv = collections.defaultdict(set); trips_at = collections.defaultdict(list)
DEP = set(C['depot_stops']) | {'Poruba, vozovna', 'Poruba, garáže', 'Hranečník, garáže'}
for L, tr in TR.items():
    for t in tr:
        ns = [nm(s) for s in t['stops']]
        if ns[0] in DEP or ns[-1] in DEP or not any(780 <= m < 1140 for m in t['times']): continue
        for n_, m in zip(ns, t['times']):
            if 780 <= m < 1140: srv[n_].add(L); trips_at[n_].append(f'{L} {hm(t["dep"])} {ns[0]} → {ns[-1]}')
on = {z for v in STOPS.values() for x in v for g in x['legs'] for z in g['stops']}
unc = sorted(n_ for n_ in srv if n_ not in on)
lo.append(f'<b>Stop coverage:</b> DPO buses serve {len(srv)} stops 13:00–19:00 (garage trips left out); {len(srv) - len(unc)} are on a line of this page. '
          + ('The rest have single trips only: ' + '; '.join(f'{E(n_)} ({E(", ".join(trips_at[n_][:3]))})' for n_ in unc) + '.' if unc else ''))
leftout = '<h2 id="leftout">Not on this page</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in lo) + '</ul>'

# ---- the published sheet's object and type tables, DPO only, with the buses added on 15 Dec
def h2(i): a = SRC.index(f'<h2 id="{i}"'); m = re.search(r'<h2\b', SRC[a + 5:]); return SRC[a:a + 5 + m.start()]
FL = json.load(open(os.path.join(OB, 'data', 'derived', 'fleet.json'), encoding='utf-8'))
add = [v for s in S.values() for v in s.get('designed', {})]
bump = lambda tr, k: re.sub(r"(<td class='n'>)(\d+)(</td></tr>)$", lambda m: m.group(1) + str(int(m.group(2)) + k) + m.group(3), tr)
pak = h2('pak'); body = ''
for tr in re.findall(r'<tr>[\s\S]*?</tr>', pak[pak.index('<tbody>'):]):
    if 'VZ-ODIS-' in tr: continue
    ty = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<td>([\s\S]*?)</td>', tr).group(1)))
    k = sum(FL[v]['full'] == ty for v in add)
    if k: tr = re.sub(r"real: (\d+)×", lambda m: f'real: {int(m.group(1)) + k}×', bump(tr, k), count=1)
    body += tr
pak = pak[:pak.index('<tbody>') + 7] + body + pak[pak.index('</tbody>'):]
pak = re.sub(r'nearest: real paint advertising wrap is shown in blue-yellow', 'buses in advertising paint are shown in blue-yellow', pak).replace('× advertising wrap', '× advertising paint')
pak = re.sub(r'<p class="sub">[\s\S]*?</p>', '<p class="sub">Each real type and its object in VZ-DPOstrava-bus. The cards show only the last part of the name. Length in car units (16 = one tile). '
             'The electric Urbino 12 IV is a battery bus and needs no wire. The Rošero-P First CNG uses the same object as the electric one.</p>', pak, count=1)
fleet = h2('fleet')
for ty, cat in (('Solaris Urbino 12 III', 'Solaris Urbino 12 III'), ('Solaris Urbino 12 IV electric', 'Solaris Urbino 12 IV electric'), ('Rošero-P First FCLLI Electric', 'Rošero-P First FCLEI CNG / FCLLI Electric')):
    k = sum(FL[v]['full'] == ty for v in add); m = re.search(rf"<tr><td><b>{re.escape(cat)}</b>[\s\S]*?</tr>", fleet)
    fleet = fleet.replace(m.group(0), bump(m.group(0), k), 1)
fleet = fleet.replace('Seats and standing places as DPO’s live feed reports them. Length classes: 12 m, 18 m (articulated), and midi or smaller.', 'Buses of each garage, with seats and standing places.')

nsim = sum(len(v) for k, v in STOPS.items() if k != 'l273')
nbus = sum(int(re.search(rf'id="{i}">[\s\S]*?<div class="cnt"><b>(\d+)</b>', SRC).group(1)) for i in ids) + len(add)
spec = dict(slug='ostrava-bus', page_title='Ostrava: buses', output='Ostrava buses.html', title='Ostrava: buses',
            eyebrow='Moravskoslezský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
            lede='The city buses of Ostrava (DPO) in the afternoon peak, and the coach 000273. Timetable of Tuesday 15 Dec 2026; buses as they ran on Wednesday 30 Sep 2026. '
                 'Each card lists its stops in the order to build them.',
            stats=[[str(nsim), 'Simutrans lines (DPO)'], [str(nbus), 'DPO buses']],
            how=['<b>Typing the values.</b> Offsets count from 01:00. Every terminus is a loop, so each value is 1 min early, with the real minute under it; 41\'s Poliklinika entries keep the '
                 'timetable minute. Leave up to stays automatic.',
                 '<b>Buses:</b> “course” is DPO\'s number for a bus\'s working day on 30 Sep 2026. “Chosen” marks a bus that was not seen on the line that day.',
                 '<b>Line badges:</b> pale = not built, full = built, orange frame = something to type (see In the game).'],
            groups=groups,
            sections=[dict(id='chg', nav='In the game', place='top', html=ingame), dict(id='tocheck', nav='To check', place='top', html=tocheck),
                      dict(id='net', nav='Network state', place='top', html=network), dict(id='hubs', nav='Hranečník, sad B. Němcové', html=hubs), dict(id='switch', nav='Changing line', html=switching),
                      dict(id='leftout', nav='Not here', html=leftout), dict(id='stations', nav='Stations and stops', html=json.load(open(os.path.join(PIPE, 'registers', 'MSK', 'stations.json'), encoding='utf-8'))['ostrava-bus']), dict(id='pak', nav='Pak objects', html=pak), dict(id='fleet', nav='Vehicle types', html=fleet)])
json.dump(spec, open(os.path.join(HERE, 'sheets', 'ostrava-bus.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('cards', sum(len(g['cards']) for g in spec['groups']), '| to type', [c for c, _ in typed], '| Simutrans lines', nsim, '| buses', nbus, '| uncovered', unc)
