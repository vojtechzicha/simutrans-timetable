"""Writes sheets/ostrava-koleje.json, the per-kraj page "Ostrava: trams, trolleybuses":  python3 -I kraj/ostrava_koleje_spec.py
Run kraj/ostrava_koleje.py first (stops and circuits), then python3 -I kraj/build.py ostrava-koleje and kraj/ostrava_koleje_check.py.
Every card is drawn by adapters/ostrava-koleje.py (spec slug "%ostrava-koleje")."""
import html, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
E = lambda s: html.escape(str(s), quote=False)
ST = json.load(open(os.path.join(HERE, 'data', 'ostrava_koleje_stops.json'), encoding='utf-8'))
CI = json.load(open(os.path.join(HERE, 'data', 'ostrava_koleje_circuits.json'), encoding='utf-8'))
DIFF = json.load(open(os.path.join(HERE, 'data', 'ostrava_koleje_stopdiff.json'), encoding='utf-8'))   # old Stops boxes against the new lists
PIPE = os.path.dirname(HERE)
def needs(name):
    st = json.load(open(os.path.join(PIPE, name, 'states', '2026-12-15.json'), encoding='utf-8'))
    return {L: sum(x['need'] for x in v) for L, v in json.load(open(os.path.join(PIPE, name, st['derived'], 'roster.json'), encoding='utf-8'))['branches'].items()}
TR, TB = 'ostrava-tram-vypravenost', 'ostrava-trolleybus-vypravenost'
A = '%ostrava-koleje'

def entries(cid):
    """typed stop entries of a circuit in order: [(n, stop, leg index)]; the index of each leg's first stop"""
    out = []; first = []
    legs = ST[cid]
    for i, g in enumerate(legs):
        first.append(len(out) + 1)
        for z in g['stops'][:-1]: out.append((len(out) + 1, z, i))
    return out, first
def circ_change(cid, keep, drop, park):
    C = CI[cid]; ent, first = entries(cid); R = C['rows']
    k_in = R.index(next(r for r in R if r['line'] == drop))            # first leg of the dropped line = the new timed entry
    k_back = (k_in + 2) % 4                                              # the kept line's leg after the dropped line's round
    r_in, r_far, r_back = R[k_in], R[k_in + 1], R[k_back]
    a, z = first[k_in], first[k_back] - 1
    move = [n for L in C['lines'] if L == drop for n in [x[1][0] for x in C['cars'][L]] if n not in park]
    pk = f'; park {", ".join(map(str, park))}' if park else ''
    items = (
            f'<li>In game line {keep}, before its entry {E(r_in["fr"])} (the one that leaves for {E(R[k_back]["to"])}), insert stops {a}–{z} of the card’s list: '
            f'a new {E(r_in["fr"])} entry, Departure every {r_in["every"]}, Offset {r_in["set"][0]} (real :{r_in["real"][0]:02d}), then {drop}’s road to {E(r_far["fr"])} '
            f'(every {r_far["every"]}, Offset {r_far["set"][0]}, as in game line {drop}) and back as far as {E(ent[z - 1][1])}.</li>'
            f'<li>The old {E(r_back["fr"])} entry of game line {keep} stays every {r_back["every"]}, Offset {r_back["set"][0]}; {E(R[0]["fr"] if R[0]["line"] == keep else R[2]["fr"])} stays as it is.</li>'
            f'<li>Trolleybuses: move {", ".join(map(str, move))} from game line {drop} to {keep}{pk}. Delete game line {drop}.</li>'
            f'<li>Trolleybuses needed: {C["apart"][keep]} + {C["apart"][drop]} → {C["need"]} on the one line.</li>')
    return (f'<li id="chg-{cid}"><a href="#{cid}"><b>{E(" + ".join(C["lines"]))}</b></a>: game lines {keep} and {drop} become one line, game line {keep}.<ul>{items}</ul></li>',
            f'<ul><li>Game lines {keep} and {drop} become one line, game line {keep}.</li>{items}</ul>')

sp = dict(
    page_title='Ostrava: trams, trolleybuses', output='Ostrava trams and trolleybuses.html', title='Ostrava: trams, trolleybuses', slug='ostrava-koleje',
    eyebrow='Moravskoslezský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
    lede='The trams and trolleybuses of Ostrava (DPO) in the afternoon peak. Timetable of Tuesday 15 Dec 2026; trams as chosen for Friday 25 Sep 2026 '
         '(no record of that day), trolleybuses as seen on Tuesday 29 Sep 2026. Each card lists its stops in the order to build them.',
    stats=None,
    stops=None,
    how=['<b>Typing the values.</b> Offsets count from 01:00. Every Ostrava tram and trolleybus terminus is a loop, so each value is 1 min early, with the real '
         'minute under it. Leave up to stays automatic. Lines with two ends (4, 7, 8, 17, 101, 107) are two Simutrans lines each, A and B.',
         '<b>Battery:</b> the trolleybus branches marked battery take only trolleybuses with a traction battery. <b>Dashed:</b> designed, not seen that day. '
         '<b>Dimmed:</b> not needed.',
         '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it.'],
    groups=[
        dict(id='tram', label='Trams', title='Trams', mode='tram', cards=[[A, 'l' + L, {'src': TR}] for L in ('1', '2', '3', '4', '5', '7', '8', '10', '11', '12', '13', '15', '17')]),
        dict(id='trol', label='Trolleybuses', title='Trolleybuses', mode='trolley', cards=[
            [A, 'l101', {'src': TB}], [A, 'l102', {'src': TB}],
            [A, 'l103-105', {'circuit': 1, 'game_line': '103', 'park': []}],
            [A, 'l104', {'src': TB}], [A, 'l106', {'src': TB}], [A, 'l107', {'src': TB}],
            [A, 'l108-109', {'circuit': 1, 'game_line': '108', 'park': []}]]),
    ])
NOTE = {
    'l5': ['At Poruba, Vřesinská a 5 comes in at :22 and :52 and an 8 leaves 4 min later (the next 5 leaves after 18 min). In the deployment records '
           '(2025–2026, older timetables) course 501 of 5 goes over to 8 on most weekdays, and 8 trams go over to 5. 5 runs every 30, 8 every 20 on '
           'each branch, so 5 and 8 stay two lines (To check).'],
    'l8': ['At Poruba, Vřesinská some trams go over between 8 and 5 (see 5; To check).'],
    'l7': ['At Poruba, Vřesinská a 7 arrives :10 :30 :50 and a 17 leaves 4 min later, a 17 arrives :16 :36 :56 and a 7 leaves 3 min later. In the deployment '
           'records (2025–2026, older timetables) about one tram a day goes over each way (course 706 to 17 on 48 of 183 weekdays; one of 752, 756, 760 to 7 '
           'on 84 of 174), and on 28 Sep (a holiday) every 7 and 17 turned on its own line. So 7 and 17 stay two lines (To check).'],
    'l17': ['At Poruba, Vřesinská a 17 arrives :16 :36 :56 and a 7 leaves 3 min later, a 7 arrives :10 :30 :50 and a 17 leaves 4 min later. In the deployment '
            'records (2025–2026, older timetables) about one tram a day goes over each way (one of 752, 756, 760 to 7 on 84 of 174 weekdays; course 706 to 17 '
            'on 48 of 183), and on 28 Sep (a holiday) every 17 and 7 turned on its own line. So 17 and 7 stay two lines (To check).'],
    'l11': ['11’s trams come from 13 at Zábřeh: the 13s that arrive there at 13:22 and 13:42 leave 5 min later as 11’s first trips, and 11’s last trams '
            '(in at 16:42, 17:02, 17:22) leave 5 min later as 13 to Moravská Ostrava, Plynárny (the depot). The start and end of 11’s service, not modelled.'],
    'l13': ['At Zábřeh the 13s that arrive at 13:22 and 13:42 go on as 11, and 11’s last trams go back as 13 to Moravská Ostrava, Plynárny at 16:47, 17:07 '
            'and 17:27 (see 11). The start and end of 11’s service, not modelled.'],
    'l101': ['At Hlavní nádraží some trolleybuses change between 101 and 106: on 29 Sep six did between 16:56 and 18:13, mostly 106 → 101, against six '
             'that turned on their own line, and after 18:30 the 106s went on as 101. No fixed pattern: each line turns there on its own in 3 min, and '
             'the changes come at the end of the peak and lead into depot runs (3754 to the depot at 17:24) and evening duties. The lines stay apart. '
             'From 16:42 the 107 trolleybuses that reach Hranečník go back as 101 or to the depot (see 107).'],
    'l106': ['At Hlavní nádraží some trolleybuses change between 106 and 101: on 29 Sep six did between 16:56 and 18:13, mostly 106 → 101, against six '
             'that turned on their own line, and after 18:30 the 106s went on as 101. No fixed pattern: each line turns there on its own in 3 min, and '
             'the changes come at the end of the peak and lead into depot runs and evening duties. The lines stay apart.'],
    'l107': ['No 107 starts at Hranečník for Fifejdy between 16:33 and 18:19 (the trips from Bartovice pass it). The trolleybuses that reach Hranečník as '
             '107 at 16:42, 17:02 and 17:22 go back as 101 or to the depot (seen on 29 Sep): the end of the peak, not modelled.'],
}
for g in sp['groups']:
    for c in g['cards']:
        if c[1] in NOTE: c[2]['notes'] = NOTE[c[1]]
C8, C3 = CI['l108-109'], CI['l103-105']
for c in sp['groups'][1]['cards']:
    if c[1] == 'l108-109':
        c[2]['notes'] = ['108 and 109 are one line in the game, as the real trolleybuses run them: a trolleybus comes to Hulváky as 108 and leaves 7 min later '
                         'as 109 to Důl Heřmanice, and comes back to Hulváky as 109 and leaves 7 min later as 108. Each line’s own next departure there is 17 min '
                         'away. On 29 Sep, in the afternoon peak (16:36–18:05), every 108 or 109 that turned at Hulváky changed line, eight times. Hulváky is '
                         'timed both ways, like a terminus. The 102 also turns at Hulváky, on its own.',
                         f'{C8["need"]} trolleybuses, as many as ran 108 and 109 on 29 Sep: the real ones stand at Hlavní nádraží until the second departure '
                         f'after they come in (3743 16:32 → 16:58, 3721 16:53 → 17:19, 3717 17:13 → 17:38), so the round is {C8["cycle"]} min. With the '
                         f'shortest turn there (6 min) the line needs {C8["need_min"]}.']
    if c[1] == 'l103-105':
        c[2]['notes'] = ['103 and 105 are one line in the game, as the real trolleybuses run them until 17:30: a trolleybus comes to Koblov as 103 and leaves 5 min '
                         'later as 105 to Karolina U lávky, and comes back to Koblov as 105 and leaves 6 min later as 103. Each line’s own next departure there is '
                         '15–16 min away. On 29 Sep every trolleybus that turned at Koblov until 17:30 changed line: 3713 (out at 16:51) and 3724 (17:18) came as '
                         '103 and left as 105, 3714 (16:41), 3726 (17:03) and 3725 (17:27) came as 105 and left as 103. After that they turned on their own. '
                         'Koblov is timed both ways, like a terminus.',
                         f'{C3["need"]} trolleybuses, as many as ran 103 and 105 on 29 Sep: the real ones stand at Karolina U lávky until the second departure '
                         f'after they come in (3725 16:30 → 16:54, 3712 16:47 → 17:14), so the round is {C3["cycle"]} min. With the shortest turn there '
                         f'(6 min) the line needs {C3["need_min"]}.']

# a built card whose stop list differs from the old card's Stops box (what the owner built from): its change list
STOPCHG = {}
for d in DIFF:
    a, z = d['at'], d['at'] + len(d['new']) - 1
    swap = d['same_set'] and len(d['new']) == 2 and d['new'] == d['old'][::-1]
    STOPCHG.setdefault(d['card'], []).append(
        f'<li>Simutrans line {E(d["sim"])}, towards {E(d["to"])}: stops {a}–{z} are {" , then ".join(E(x) for x in d["new"])}; the old card had '
        + (f'them the other way round. Swap them.' if swap else f'{" · ".join(E(x) for x in d["old"])} there. Type them as on this card.') + '</li>')
for g in sp['groups']:
    for c in g['cards']:
        if c[1] in STOPCHG: c[2]['chg'] = '<ul>' + ''.join(STOPCHG[c[1]]) + '</ul>'
CH = {'l108-109': circ_change('l108-109', '108', '109', [3749]), 'l103-105': circ_change('l103-105', '103', '105', [3912])}
for c in sp['groups'][1]['cards']:
    if c[1] in CH: c[2]['chg'] = CH[c[1]][1]
chg = ('<h2 id="chg">In the game: changes for 15 Dec 2026</h2><p class="sub">The timetable of 13 Dec changes no typed value and no tram or trolleybus. '
       'Two pairs of trolleybus lines become one line each, because the real trolleybuses change line at the shared end. Their old cards (103, 105, 108, 109) '
       'are replaced by the cards 103 + 105 and 108 + 109, which take the place of 103 and 108; the marks of 105 and 109 go. No trolleybus is parked. '
       'One stop order is put right (107).</p><ul class="sub" style="padding-left:20px">'
       + CH['l108-109'][0] + CH['l103-105'][0]
       + ''.join(f'<li id="chg-{c}"><a href="#{c}"><b>{c[1:]}</b></a>: stop order.<ul>{"".join(v)}</ul></li>' for c, v in STOPCHG.items()) + '</ul>')
NT, NB = needs('ostrava'), needs('ostrava-trolleybus')
IN = {L for c in CI.values() for L in c['lines']}
sp['stats'] = [[str(sum(NT.values())), 'trams needed'], [str(sum(v for L, v in NB.items() if L not in IN) + sum(c['need'] for c in CI.values())), 'trolleybuses needed']]
sp['sections'] = [
    dict(id='chg', nav='In the game', place='top', html=chg),
    dict(id='tocheck', nav='To check', place='top', html=
         '<h2 id="tocheck">To check</h2><ul class="sub" style="padding-left:20px">'
         '<li><b>7 and 17</b> at Poruba, Vřesinská: the timetable fits trams that come as 7 and leave as 17 (3–4 min) better than their own turns (9 and 18 min), '
         'but in the records only about one tram a day goes over each way, and on 28 Sep (a holiday) each turned on its own. No weekday afternoon tram was seen '
         'live. If a weekday shows the trams switching, 7 + 17 to Vřesinská become one line (as 108 + 109).</li>'
         '<li><b>1 and 2</b> share their trams through the day; at the peak each turns at Hlavní nádraží on its own in 3 min (a swap takes 8). Kept apart until '
         'a weekday afternoon shows the trams switching.</li>'
         '<li><b>12 and 15</b> at Dubina: the deployment records (2025–2026, older timetables) log nearly every 12 tram going over to 15 and every 15 to 12, but '
         'the peak timetable has no switching shape (a 12 comes in at :x5, the next 15 leaves 4 min later and the next 12 after 5; a 15 comes in at :x2, the '
         'next 15 leaves after 7 and the next 12 after 8), and on 28 Sep (a holiday) each turned on its own. Kept apart until a weekday afternoon shows the '
         'trams switching.</li>'
         '<li><b>5 and 8</b> at Poruba, Vřesinská: a 5 that comes in leaves 4 min later as an 8 in the timetable’s shape, and the records log course 501 of 5 '
         'going over to 8 on most weekdays and 8 trams going over to 5. But 5 runs every 30 and 8 every 20 on each branch, so one line would need a joint '
         'pattern every 60. Kept apart until a weekday afternoon shows the trams switching.</li></ul>'),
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
    dict({'from': TB, 'id': 'battery', 'nav': 'Battery sections', 'new_id': 'battery'}),
    dict({'from': TR, 'id': 'depots', 'nav': 'Depots: trams', 'new_id': 'dep-tram'}),
    dict({'from': TB, 'id': 'depots', 'nav': 'Depot: trolleybuses', 'new_id': 'dep-trol'}),
    dict({'from': TR, 'id': 'pak', 'nav': 'Pak objects: trams', 'new_id': 'pak-tram'}),
    dict({'from': TB, 'id': 'pak', 'nav': 'Pak objects: trolleybuses', 'new_id': 'pak-trol'}),
    dict({'from': TR, 'id': 'fleet', 'nav': 'Vehicle types: trams', 'new_id': 'fleet-tram'}),
    dict({'from': TB, 'id': 'fleet', 'nav': 'Vehicle types: trolleybuses', 'new_id': 'fleet-trol'}),
]
sp.pop('stops')
json.dump(sp, open(os.path.join(HERE, 'sheets', 'ostrava-koleje.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote sheets/ostrava-koleje.json')
