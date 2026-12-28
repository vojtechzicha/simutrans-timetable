"""kraj/sheets/bruntalsko.json: the Bruntálsko page (python3 kraj/build.py bruntalsko -> Bruntálsko.html).
Bus cards: ["%bruntalsko", "l-<line>"] (kraj/adapters/bruntalsko.py). Trains: kraj/data/bruntalsko_rail.json when it exists (the trains track writes it, format of
svitavsko_rail.json, drawn as "@bruntalsko_rail" cards), with the long-distance references of the plan; until then the Trains ODIS cards the plan gives to the okres, as they are.
Coach 220 (185220, Fridays and Sundays): ["%coaches", "c-220", {"data": "bruntalsko_coaches"}], written by kraj/karvinsko_coaches.py with its vehicles; it is not in this folder's schedule or
handout, so check_page.py does not read it (kraj/coach_check.py does) and the Operators and Pak128 sections leave its coaches out (Operators says so).
Run after scripts/run.py:  python3 -X utf8 scripts/make_spec.py"""
import importlib.util, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
spec_ = importlib.util.spec_from_file_location('render', os.path.join(HERE, 'render.py')); R = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(R)
srt = lambda L: (len(L), L)
LS = [L for L in R.S if R.S[L]['sim']]              # a line drawn on another card (852 on 851) has no card of its own
town = [L for L in LS if R.C[L]['lics'][0][:3] in ('855', '856')]
coach = [L for L in LS if R.C[L]['lics'][0][:3] == '850']
bus = [L for L in LS if L not in town + coach]
LABEL = {'851': '851 + 852'}
card = lambda L: ['%bruntalsko', f'l-{L}', {'label': LABEL[L]}] if L in LABEL else ['%bruntalsko', f'l-{L}']
PLAN = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'plan.json'), encoding='utf-8'))['S']['bruntalsko']
trains = [[c[0], c[1]] for c in PLAN['cards'] if c[0].startswith('trains-')]
RF = os.path.join(PIPE, 'kraj', 'data', 'bruntalsko_rail.json'); TRAINS_OUT = ('<b>Trains S15 (Krnov – Jindřichov ve Slezsku / Jeseník), S16 (Třemešná ve Slezsku – Osoblaha) and R27 (Ostrava – Krnov – Olomouc):</b> '
              'no train card yet; R61 Ostrava – Krnov is on the Opavsko page.')
if os.path.exists(RF):
    RJ = json.load(open(RF, encoding='utf-8')); TRAINS_OUT = RJ.get('not_modelled_html', '')
    trains = [c for c in trains if c[0].startswith('trains-long')] + [['@bruntalsko_rail', l['id'], {}] for l in RJ.get('lines', []) if not l['id'].endswith('-built')]
THROUGH = ('<b>Buses that run on as another line:</b> with passengers staying on: 833 on as 831 and 902 on as 833 (card of 833), 865 on as 866 (card of 865), and the 832 that leaves Krnov at 10:30 on as 833 and 831 '
           '(typed apart, card of 831). One bus out as one line and back as another: 814 / 815 and 816 / 815 (card of 815), 851 / 852 (card of 851), 865 / 866 (card of 865). Otherwise each Simutrans line keeps '
           'its own buses; in reality they change between lines at the termini all afternoon.')
on = {z for x in R.S.values() for y in x['sim'] for g in y['legs'] if not g['untimed'] for z in g['stops']} | set(R.COV.get('elsewhere', {})); early = {}
for L, tr in R.T.items():
    if L in R.CF['other_page']: continue
    for t in tr:
        for z, m in zip(t['stops'], t['times']):
            z = R.AL(R.nm(z))
            if z not in on: assert not 780 <= m < 1140, z; early.setdefault(z, []).append((m, L))
OB = json.load(open(os.path.join(ROOT, 'data', 'derived', 'other_buses.json'), encoding='utf-8')); OK_ = R.CF['other_kraj']      # the buses of every other licence there
for z in [z for z in early if OB[z]]: del early[z]                                       # another operator's bus stops there in the afternoon
for c, zs in OK_.items():
    for z in zs: assert set(OB[z]) == {c} and z not in on, (z, 'is not served by', c, 'alone', OB[z])
SOLO = lambda c: ' and '.join([OK_[c][0]] + [z.split(', ', 1)[1] if z.split(', ')[0] == OK_[c][0].split(', ')[0] else z for z in OK_[c][1:]])
OLK = ('<b>Buses of Olomoucký kraj with no card here:</b> 921 Olomouc – Rýmařov (licence 890921) and 922 Uničov – Rýmařov (890922) on Olomoucko, 901 Jeseník – Krnov – Ostrava (950901) and 904 Jeseník – Rýmařov – Olomouc (950904) on Šumpersko · Jesenicko; '
       f'in the afternoon only 904 stops at {R.E(SOLO("950904"))}, and only 901 at {R.E(SOLO("950901"))}.')
EARLY = '<b>Stops with no bus between 13:00 and 19:00, so on no line:</b> ' + '; '.join(f'{R.E(z)} ({", ".join(sorted({l for _, l in v}))} at {", ".join(R.hm(m) for m, _ in sorted(v))})' for z, v in sorted(early.items())) + '.'
CF_ = json.load(open(os.path.join(PIPE, 'kraj', 'data', 'bruntalsko_coaches.json'), encoding='utf-8'))['cards']; more = [['%coaches', c, {'data': 'bruntalsko_coaches'}] for c in CF_]      # empty until its records are read (kraj/data/coach_records.txt)
n = sum(y['need'] for x in R.S.values() for y in x['sim']) + sum(x['need'] for x in CF_.values()); m = sum(len(x['sim']) for x in R.S.values()) + len(CF_)
OPS220 = f'<p class="sub">The {CF_["c-220"]["need"]} coaches of <a href="#c-220">220</a> are not counted here; they are on its card.</p>' if CF_ else ''
spec = dict(
    slug='bruntalsko', page_title='Bruntálsko', output='Bruntálsko.html', title='Bruntálsko',
    eyebrow=f'Moravskoslezský kraj · okres Bruntál · buses: timetable of Tuesday 15 Dec 2026, vehicles seen on {R.VH.DAYS} · trains: 11–15 Jan 2027',
    lede=(f'The town buses of Krnov and Bruntál, the regional buses of Krnovsko, Bruntálsko and Rýmařovsko, {"two coaches" if more else "a coach"} and the trains of okres Bruntál: {m} Simutrans bus lines, {n} buses. '
          'Each card lists its stops in the order to build them.'),
    stats=[],
    how=['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7); Leave up to stays automatic. '
         'Offsets count from 01:00 and every terminal is a loop, so each value is the real departure minus 61 (mod the interval); the real time is shown under it, on an every-480 line the real trip in bold.',
         '<b>Two kinds of line.</b> A line with four or more trips each way in the afternoon runs on an interval, its minutes bent to it; the last column gives the real departures of 12:00–20:00. '
         'A line with fewer trips runs every 480 minutes on the real minutes.',
         '<b>Typing the trains.</b> Offset is the real time minus 60 (mod the interval), odd hours first; stations keep the real minute. Leave up to: 30 min on lines every 120 or more, automatic on the others.'],
    groups=[dict(id='town', label='Town', title='Town buses: Krnov and Bruntál', mode='town', cards=[card(L) for L in sorted(town, key=srt)]),
            dict(id='bus', label='Buses', title='Regional buses', mode='bus', cards=[card(L) for L in sorted(bus, key=srt)]),
            dict(id='coach', label='Coaches', title='Coaches', mode='coach', cards=[card(L) for L in sorted(coach, key=srt)] + more, **(dict(sub='220 is on the timetable of Friday 15 Jan 2027.') if more else {})),
            dict(id='rail', label='Trains', title='Trains', mode='rail', cards=trains)],
    sections=[dict(id='checks', nav='To check', place='top', html=R.sec_checks()),
              dict(id='game', nav='In the game', place='top', html='<h2 id="game">In the game: cards changed on 28 Dec 2026</h2><p class="sub">Only for a line you had already built from this page. No line needs another bus.</p><ul class="sub" style="padding-left:20px">'
                   + ''.join(f'<li id="chg-l-{L}"><a href="#l-{L}">{L}</a>: {x}</li>' for L, x in R.CF['changed'].items()) + '</ul>'),
              dict(id='unmodelled', nav='Left out', html=R.sec_leftout([OLK, EARLY, THROUGH, TRAINS_OUT])),
              dict(id='stations', nav='Stations and stops', html=json.load(open(os.path.join(PIPE, 'registers', 'MSK', 'stations.json'), encoding='utf-8'))['bruntalsko']),
              dict(id='depots', nav='Operators', html=R.sec_ops() + OPS220),
              dict(id='pak', nav='Pak128 objects', html=R.sec_pak())])
out = os.path.join(PIPE, 'kraj', 'sheets', 'bruntalsko.json')
json.dump(spec, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(out, {g['id']: len(g['cards']) for g in spec['groups']}, 'trains from', 'bruntalsko_rail.json' if os.path.exists(RF) else 'Trains ODIS')
