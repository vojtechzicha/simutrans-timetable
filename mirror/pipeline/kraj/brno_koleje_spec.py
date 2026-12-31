"""Writes sheets/brno-koleje.json, the per-kraj page "Brno: trams, trolleybuses" (output "Brno trams and trolleybuses.html").

python3 -I kraj/brno_koleje_spec.py && cd kraj && python3 build.py brno-koleje && python3 check.py brno-koleje && python3 -I brno_koleje_check.py

Cards: the 11 tram cards of "Brno trams — from 29 Sep" and the 13 trolleybus cards of "Brno trolleybuses", drawn by adapters/brno-koleje.py
from the two pipelines' states of 15 Dec 2026 (../brno/states/2026-12-15.json, ../brno-trolleybus/states/2026-12-15.json; run
../brno/scripts/gtfs_workday.py and both new_state_2026_12_15.py first, then 03/04/05 of each new state, then brno_koleje_stops.py).
Every card keeps its source card id (data-src = the source sheet), so the built marks follow. The plan's 27 lines (cr-plan structure.json
sheets["brno-koleje"]) are all on a card or under Left out; the check proves it."""
import html, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
TRAM, TROL = 'brno-tram-fleet-from-29-sep', 'brno-trolleybus-peak-fleet'
TS = os.path.join('brno', 'data', 'derived', '2026-12-15', 'Brno trams 15 Dec.html')
BS = os.path.join('brno-trolleybus', 'data', 'derived', '2026-12-15', 'Brno trolleybuses 15 Dec.html')
load = lambda *p: json.load(open(os.path.join(PIPE, *p), encoding='utf-8'))
ST = load('brno', 'states', '2026-12-15.json'); SB = load('brno-trolleybus', 'states', '2026-12-15.json')
FT = load('brno', 'data', 'derived', '2026-12-15', 'fleet.json'); FB = load('brno-trolleybus', 'data', 'derived', '2026-12-15', 'fleet.json')
n_tram = sum(1 for l in FT['lines'].values() for u in l if not u.get('spare'))
n_trol = sum(1 for l in FB['lines'].values() for u in l if not u.get('spare') and not u.get('bus'))
N = json.load(open(os.path.join(PIPE, 'brno-trolleybus', 'scripts', 'new_state_2026_12_15_counts.json'), encoding='utf-8'))
n_bus = sum(1 for l in FB['lines'].values() for u in l if not u.get('spare') and u.get('bus'))
ul = lambda items: '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

NOTES = {
    'line-4': ['Until 23 Dec 2026 line 4 runs via Nové sady and Šilingrovo náměstí instead of Česká, Náměstí Svobody and Zelný trh '
               '(Christmas markets). The card keeps the regular route, which comes back on 24 Dec; the departures at the termini are the same.'],
    'line-9': ['Until 23 Dec 2026 line 9 runs via Malinovského náměstí instead of Česká, Náměstí Svobody and Zelný trh, leaves Juliánov '
               '2 min later and Čertova rokle 1 min later (Christmas markets). The card keeps the regular timetable, which comes back on 24 Dec.'],
    'line-6': ['Once in the afternoon a tram comes in as 8 from Nemocnice Bohunice (18:14) and goes on as 6 from Osová (18:16) to Královo Pole, '
               'nádraží (a through trip of the IDS JMK timetable of 28 Sep; the trips are the same now); not modelled (one trip a day).'],
    'line-8': ['Once in the afternoon a tram goes on from 8 to 6 at Osová (18:14 → 18:16; a through trip of the IDS JMK timetable of 28 Sep, '
               'the trips are the same now); not modelled (one trip a day).'],
    'line-7': ['Jugoslávská is two platforms of one name in a row (Z8 then Z1 one way, Z2 then Z7 the other); the list names it once.'],
    'line-10': ['The trams arrive at Vozovna Komín and leave from Komín, smyčka, the next stop on the loop: both are in the stop list. '
                'From 13:18 to 14:38 five trips run Technologický park – Konečného náměstí – Novolíšeňská as 10 (before the peak): not modelled, '
                'their stops are on 12, 4 and 8.'],
    'line-25-26': ['25 and 37 share trolleybuses only on runs to and from the Husovice garage (14:11, 17:20, 17:40, 17:53): not modelled.',
                   'Štefánikova čtvrť is several platforms of one name (Z3, Z5, Z4); where a trip calls at Z3 and then Z5, the list names it once.'],
    'line-32': ['Slovanské náměstí is two platforms of one name in a row (Z3 then Z4); the list names it once.'],
}
def tram_cards():
    sims = {}
    for s in ST['sline_order']:
        l = next(x for x in ST['simutrans_lines'] if x['id'] == s)['entries'][0][0]; sims.setdefault(l, []).append(s)
    return [['%brno-koleje', f'line-{l}', {'src': TRAM, 'state': TS, 'sims': sims[l], **({'notes': NOTES[f'line-{l}']} if f'line-{l}' in NOTES else {})}]
            for l in ST['line_order']]
def trol_cards():
    """one card per source card (a second Simutrans line on a card would be listed in `home`: {line id: card line id})"""
    out = []; home = {}
    for sl in SB['simutrans_lines']:
        if sl['id'] in home: continue
        cid = 'line-' + sl['id'].replace('+', '-')
        sims = [sl['id']] + [k for k, v in home.items() if v == sl['id']]
        extra = [['line-' + k, k] for k in sims[1:]]
        out.append(['%brno-koleje', cid, {'src': TROL, 'state': BS, 'sims': sims, **({'also': extra} if extra else {}),
                                         **({'notes': NOTES[cid]} if cid in NOTES else {})}])
    return out

def h2(rel, hid, new_id, title=None):
    import re
    h = open(os.path.join(PIPE, rel), encoding='utf-8').read()
    m = re.search(rf'<h2 id="{hid}">', h); e = re.search(r'<h2\b|<script|</main>', h[m.end():])
    s = h[m.start():m.end() + (e.start() if e else len(h))]
    s = re.sub(r'<h2 id="[^"]*">([\s\S]*?)</h2>', lambda x: f'<h2 id="{new_id}">{title or x.group(1)}</h2>', s, count=1)
    return s.replace('<article class="card depot"', '<article class="depot card"')     # depot lists are not line cards (check.py, tools/lines.mjs)

def _shift():
    """{card id: the 01:00 item} of the tram cards whose game line still counts its offsets from midnight (tram_count.py, owner 19 Dec 2026)"""
    import importlib, sys
    sys.path.insert(0, HERE); A = importlib.import_module('adapters.brno-koleje')
    out = {}
    for _, cid, opt in tram_cards():
        sh = A.count_shift(opt['state'], opt['sims'])
        if sh: out[cid] = sh
    return out
SHIFT = _shift()
CHG = ('<h2 id="chg">In the game: changes for 15 Dec 2026</h2>'
       '<p class="sub">Trams (all 11 lines built): the timetable from 13 Dec 2026 has the same afternoon trips on every line, so every tram card '
       'is the card you built, with its stops now listed. '
       + (f'{" and ".join(c.split("-")[1] for c in SHIFT)}: offsets to the 01:00 count, as on the card (your game, checked on 19 Dec 2026, '
          'counts them from midnight). The other tram lines: <b>nothing to type</b>. ' if SHIFT else '<b>Nothing to type.</b> ')
       + 'Trolleybuses: none built yet; build them from the cards.</p>'
       + ('<ul class="chg">' + ''.join(f'<li id="chg-{c}"><a href="#{c}"><b>{c.split("-")[1]}</b></a><ul><li>{html.escape(t)}</li></ul></li>' for c, t in SHIFT.items()) + '</ul>' if SHIFT else ''))
NET = ('<h2 id="network">Timetable</h2>' + ul([
    'Weekday timetable from 13 Dec 2026, read from the IDS JMK timetable of 18 Dec (workday trips; the national timetable has DPMB’s lines '
    'only to 12 Dec). Vehicles as DPMB ran them in the '
    'afternoon of Fri 25 Sep 2026, the latest records.',
    'Trams: the same afternoon trips as from 29 Sep on all 11 lines. Lines 4 and 9 are diverted until 23 Dec (Christmas markets); the cards '
    'keep the regular route.',
    'Trolleybus 30 is back on its route via Lísky and Podveská (diverted via Branka, Vozovna Komín and Hlavní 1 Sep – 12 Dec), '
    'leaving Černého 2 min later. 25 and 27 stop at Mutěnická towards Jírova (not on the September sheet). Every other trolleybus line '
    'runs as before.',
    'Trolleybuses are sized from the typed minutes with at least 2 min at each terminus (the game’s minimum turn), except where the vehicle '
    'blocks show the same trolleybus going on (30S at Sadová).',
    'The one-way 33 trips Hlavní nádraží → Slatina, sídliště 14:54–17:55 (:14, :34, :54) are run by bus: on the Brno buses page (33). '
    'The 14:34 is a one-way trolleybus trip, off the pattern.']))
THRU = ('<h2 id="through">Vehicles that run on as another line</h2>' + ul([
    f'<b>25 + 26</b> (Štefánikova čtvrť, Kamenný vrch, Nemocnice Bohunice): one line, {N["n2526"]} trolleybuses. Passengers change (no through '
    f'trips), but apart 25 ends at Štefánikova čtvrť with nothing back and 26 sends 6 an hour out and 3 back: with the empty runs that needs '
    f'{N["a25"]} + {N["a26"]} = {N["a2526"]} ({N["a2526r"]} at the timetable’s turns, against {N["n2526r"]} joined).',
    f'<b>35 + 38 + 39</b> (Barvičova, Komenského náměstí): one line, {N["n353839"]} trolleybuses; apart {N["a35"]}.',
    '<b>8 → 6</b> at Osová, 18:14 → 18:16, and <b>35 → 37</b> at Mendlovo náměstí, 17:38 → 17:41: once a day each, not modelled. '
    '<b>25 ⇄ 37</b> (Mendlovo náměstí 14:33, Pisárky 17:40 and 18:03): runs out of and back to the Husovice garage, not modelled.',
    '<b>30S at Sadová</b>: the same trolleybus runs Černého – Sadová – Černého (every afternoon round in the vehicle blocks of 28 Sep); sized '
    'at that same-minute turn.',
    'No other tram or trolleybus leaves a terminus as another line in the afternoon: no through trip in the IDS JMK timetable of 28 Sep '
    '(the same trips as now; tram 1 → 3 runs through only at weekends) and no car on two lines in the afternoon records of 25 Sep.']))
LEFT = ('<h2 id="leftout">Left out</h2>' + ul([
    '<b>Retro tram (line 0)</b> Česká – Hlavní nádraží – Náměstí Svobody – Česká: Christmas special, 27 Nov – 23 Dec 2026 only.',
    '<b>52</b> Kohoutovice, hájenka – Mendlovo náměstí: one trolleybus trip a day (7:14).',
    '<b>Short workings</b> outside the peak: 2 to Ústřední hřbitov (from 16:41), 7 to Zemědělská (off-peak form of 7), 10 Technologický park – '
    'Novolíšeňská (13:18–14:38); see the cards.',
    '<b>Garage runs</b>, never modelled: their only stops (Vozovna Medlánky; Jundrovský most, Optátova, Jundrov, hřiště, Veslařská, Pod Jurankou '
    'to the Komín garage; Hlavní) have no other trip.']))
CHECK = ('<h2 id="tocheck">To check</h2>' + ul([
    '<b>Same-minute turns.</b> Where no vehicle block shows the same trolleybus going on, the cards give a 2-min turn (the game’s minimum) and '
    f'size so: 25 + 26 {N["n2526"]} ({N["n2526r"]} at the timetable’s 0–1 min turns at Nemocnice Bohunice and Pálavské náměstí), 31 {N["n31"]} '
    f'with the CNG bus 7010 ({N["n31r"]} trolleybuses at Šlapanice, Kalvodova’s 1-min turn). At the timetable’s turns 35 + 38 + 39 would tie, '
    f'{N["n353839r"]} against {N["a35r"]} apart, and go apart. 30S is the exception: it is sized at its same-minute turn at Sadová because '
    'the vehicle blocks of 28 Sep (on the then diverted route) ran every afternoon round through Sadová as one trolleybus; at a 2-min turn '
    'it would need 6.',
    f'<b>34</b> is typed every 10 on its busiest two hours (14:38–16:37), approximate: Česká 15:08 and Vychodilova 14:50, 15:20 and 16:20 '
    f'have no trip, three slots are 2 min before the real trip; {N["n34"]} trolleybuses. The slower option is its exact 4-an-hour pattern '
    '(every 30 at :00 and :18 from Česká, :00 and :12 from Vychodilova, 16:18–18:00): 3 trolleybuses.']))
HOW = ['<b>Typing the values.</b> Scheduling tab of the departure entry, calendar on. Offsets count from 01:00. Loops and turns around a block '
       'are set 1 min early, with the real minute under each value; the tram stubs Mifkova and Nemocnice Bohunice keep the real minute. Line 12 '
       'runs every 14, so its values are (real − 61) mod 14. Leave up to stays automatic. Depot runs are not modelled.',
       '<b>Battery:</b> 21 and 30 run part of the way on battery (see Battery sections). <b>Not needed:</b> vehicles beyond the need, folded at the '
       'end of each card.',
       '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it.']

spec = {
    'page_title': 'Brno: trams, trolleybuses', 'output': 'Brno trams and trolleybuses.html', 'title': 'Brno: trams, trolleybuses',
    'slug': 'brno-koleje',
    'eyebrow': 'Jihomoravský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
    'lede': ('The trams and trolleybuses of Brno (DPMB) in the afternoon peak. Timetable of Tuesday 15 Dec 2026; vehicles as logged on Friday '
             '25 Sep 2026, the latest records. Each card lists its stops in the order to build them.'),
    'stats': [[str(len(ST['line_order'])), 'tram lines'], [str(n_tram), 'trams'], [str(len(SB['simutrans_lines'])), 'trolleybus Simutrans lines'],
              [str(n_trol), 'trolleybuses' + (f' + {n_bus} bus' if n_bus else '')]],
    'how': HOW,
    'groups': [
        {'id': 'tram', 'label': 'Trams', 'title': 'Trams', 'mode': 'tram', 'cards': tram_cards()},
        {'id': 'trol', 'label': 'Trolleybuses', 'title': 'Trolleybuses', 'mode': 'trolley', 'cards': trol_cards(),
         'join': [{'id': 'line-30', 'label': '30', 'cards': [['line-30K', '30 Klarisky'], ['line-30S', '30 Sadová']], 'alias': {'33B': '33'}},      # one card per real line (owner, 31 Dec 2026)
                  {'id': 'line-37', 'label': '37', 'cards': [['line-37N', '37 Nemocnice Bohunice'], ['line-37J', '37 Jírovcova']]}]},
    ],
    'sections': [
        {'id': 'chg', 'nav': 'In the game', 'place': 'top', 'html': CHG},
        {'id': 'tocheck', 'nav': 'To check', 'place': 'top', 'html': CHECK},
        {'id': 'network', 'nav': 'Timetable', 'place': 'top', 'html': NET},
        {'id': 'through', 'nav': 'Run on as another line', 'html': THRU},
        {'id': 'leftout', 'nav': 'Left out', 'html': LEFT},
        {'id': 'battery', 'nav': 'Battery sections', 'html': h2(BS, 'battery', 'battery')},
        {'id': 'pak-tram', 'nav': 'Pak objects: trams', 'html': h2(TS, 'pak', 'pak-tram', 'Pak128 objects: trams')},
        {'id': 'pak-trol', 'nav': 'Pak objects: trolleybuses', 'html': h2(BS, 'pak', 'pak-trol', 'Pak128 objects: trolleybuses')},
        {'id': 'dep-tram', 'nav': 'Depots: trams', 'html': h2(TS, 'depots', 'dep-tram', 'Depots: trams')},
        {'id': 'dep-trol', 'nav': 'Depots: trolleybuses', 'html': h2(BS, 'depots', 'dep-trol', 'Depots: trolleybuses')},
        {'id': 'nc-tram', 'nav': 'Not counted: trams', 'html': h2(TS, 'excluded', 'nc-tram', 'Not counted: trams')},
        {'id': 'nc-trol', 'nav': 'Not counted: trolleybuses', 'html': h2(BS, 'excluded', 'nc-trol', 'Not counted: trolleybuses')},
    ],
}
json.dump(spec, open(os.path.join(HERE, 'sheets', 'brno-koleje.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sheets/brno-koleje.json:', {g['id']: len(g['cards']) for g in spec['groups']}, 'trams', n_tram, 'trolleybuses', n_trol)
