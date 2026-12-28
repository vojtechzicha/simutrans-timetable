"""The long-distance coaches of the Plzeňský pages -> data/plzen-city_coaches.json, data/klatovsko_coaches.json, data/plzensko-sever_coaches.json {cards: {card id: card}, left, point},
in the form of data/karvinsko_coaches.json (adapters/coaches.py draws them), and registers/PLK/2026-12-22/coaches_pages.json {page: {coaches, left}}, the entries for registers/PLK/pages.json.
python3 -I kraj/plk_coaches.py   (28 Dec 2026; reader, rules and card of karvinsko_coaches.py, see NEW there). Labels are whole licences, as on the Královéhradecké pages.
Own here:
- Diversion timetables (JDF Linky, field 6 = 1) win over the regular ones of the same first day: RegioJet's of 15 Dec 2026 - 30 May 2027 leave out Praha, Hlavní nádraží. For 000195 the shared reader would take the regular one.
- mono(): the shared one turns a run round when its times then go back less often. With two Czech stops and midnight between them (Praha 23:00 - Plzeň 0:20) that is wrong; order() proves on the whole trips that the timetable's own order holds here.
- 440080 runs on Thursday 28 Jan 2027 instead of Friday 29 Jan (half-term holiday): counted as that Friday, or its four weeks would differ.
- 144531 has 9 coaches each way on a Tuesday, so an interval line: interval(), the same card as K.cards() makes. Its two real coaches go round in 3 hours each; the slots are their minutes.
- 000241 (ASK) has Brno as its last Czech stop, like 000063 and 000329 on Brno: buses: it stood on no page, so it is on plzen-city (28 Dec 2026); --without-000241 leaves it out, if Brno: buses should take it.
- The vehicle register can't be read now, so every coach is a chosen one and data/coach_records.txt has no line of these licences."""
import csv, datetime as dt, io, json, os, re, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, HERE)
import karvinsko_coaches as K
E, hm, mn = K.E, K.hm, K.mn
_nice = K.nice
def nice(s): return re.sub(r'(rozcestí) \d\.\d$', r'\1', _nice(s.replace('sídl.', 'sídliště ').replace('rozc.0', 'rozc. 0').replace('rozc.1', 'rozc. 1').replace('n.Teplou', 'nad Teplou')))          # names as on Klatovsko: "Dobršín, rozcestí", without the timetable's distance
K.nice = nice
def mono(raw):
    """times of a run of stops in the timetable's order, running on past midnight"""
    seq = []; off = 0; last = None
    for s, a, dpt in raw:
        if last is not None and a + off < last: off += 1440
        ta = a + off; td = dpt + off
        if td < ta: td += 1440; off += 1440
        seq.append((s, ta, td)); last = td
    return seq
K.mono = mono
def order(lic):
    """no trip of the licence, with its stops abroad, reads better the other way round"""
    back = lambda r: sum(1 for x, y in zip(r, r[1:]) if y[1] < x[2])
    for _, t in K.czech_trips(lic, K.LINE[lic], K.JSTART): assert back(t['raw']) <= 1 and back(t['raw']) < back(t['raw'][::-1]), (lic, t['sp'], back(t['raw']))
NOHLN = 'Until 30 May 2027 it skips Praha, Hlavní nádraží on the way in.'
PAGES = {
    'plzen-city': [
        dict(lic='144531', label='144531', a='Plzeň', z='Praha', every=180, A=['7:30', '8:30'], Z=['8:55', '9:55'], op='FlixBus', route='Praha – Plzeň', whole=True, interval=True,
             real={'A': ['5:25', '7:30', '8:30', '10:30', '11:30', '13:30', '14:30', '16:40', '17:50'], 'Z': ['6:55', '8:55', '9:55', '11:55', '12:55', '15:05', '15:55', '18:05', '19:25']},
             lead='every 3 hours with two departures each way, at the minutes most of the real coaches keep.', days='9 real coaches a day each way (10 on Fridays, 8 on Saturdays)',
             tail='Simplified: the 5:25, 16:40 and 17:50 from Plzeň leave at 5:30, 16:30 and 17:30, the 15:05, 18:05 and 19:25 from Praha at 14:55, 17:55 and 18:55.'),
        dict(lic='000010', label='000010', a='Plzeň', z='Praha', A=['5:00'], Z=['18:00'], op='RegioJet', route='Praha – Plzeň – Luxembourg – Brussel – London',
             tail=NOHLN + ' At Plzeň it only takes passengers on towards London and lets them off on the way back, so nobody rides it between Praha and Plzeň.'),
        dict(lic='000050', label='000050', a='Plzeň', z='Praha', A=['3:15'], Z=['21:00'], op='NOBLESS LINE', route='Praha – Plzeň – Bregenz – Zürich – Bern',
             tail='The timetable does not allow rides inside Czechia, so really nobody rides it between Praha and Plzeň.'),
        dict(lic='000095', label='000095', a='Plzeň', z='Praha', A=['5:05'], Z=['23:00'], op='RegioJet', route='Praha – Plzeň – München – Zürich – Lyon', tail=NOHLN),
        dict(lic='000195', label='000195', a='Plzeň', z='Praha', A=['5:00'], Z=['23:00'], op='RegioJet', route='Praha – Plzeň – Stuttgart – Strasbourg – Paris', tail=NOHLN),
        dict(lic='000431', label='000431', a='Plzeň', z='Praha', A=['6:05'], Z=['22:00'], op='FlixBus', route='Praha – Plzeň – Strasbourg'),
        dict(lic='000540', label='000540', a='Plzeň', z='Praha', A=['3:25'], Z=['23:00'], op='RegioJet', route='Praha – Plzeň – Frankfurt am Main – Düsseldorf – Amsterdam', tail=NOHLN),
        dict(lic='000217', label='000217', a='Plzeň', z='Uherské Hradiště', A=['17:30'], Z=['1:05'], op='A-EXPRESS', route='Plzeň – Praha – Brno – Uherské Hradiště – Prešov – Snina')],
    'klatovsko': [
        dict(lic='143440', label='143440', a='Sušice', z='Praha', A=['5:30', '10:00', '15:03'], Z=['12:00', '16:00', '19:00'], op='Autobusy VKJ', route='Praha – Strakonice – Horažďovice – Sušice', whole=True,
             days='Mondays to Thursdays; more on Fridays (6 from Sušice, 8 from Praha), Saturdays (4 and 4) and Sundays (8 and 5)',
             known={'A': {**{i: ['10:00', '15:03', '5:30'] for i in range(4)}, 4: ['10:00', '12:00', '15:03', '16:30', '5:30', '8:00'], 5: ['13:00', '16:00', '5:30', '8:00'], 6: ['11:00', '12:30', '14:00', '15:30', '16:30', '17:30', '18:30', '8:00']},
                    'Z': {**{i: ['12:00', '16:00', '19:00'] for i in range(4)}, 4: ['12:00', '14:00', '15:30', '16:00', '17:00', '18:00', '19:00', '9:20'], 5: ['11:00', '16:00', '19:00', '8:30'], 6: ['11:00', '14:00', '15:30', '17:00', '19:00']}})],
    'plzensko-sever': [
        dict(lic='421305', label='421305', a='Karlovy Vary', z='Plzeň', A=['12:50'], Z=['14:30'], op='Daniel Sládek', route='Karlovy Vary – Toužim – Plzeň', whole=True, days='Fridays, and Sundays at other times',
             known={'A': {4: ['12:50'], 6: ['18:30']}, 'Z': {4: ['14:30'], 6: ['20:00']}}, tail='On Sundays it leaves Karlovy Vary at 18:30 and Plzeň at 20:00, and goes back over Bečov nad Teplou.'),
        dict(lic='440080', label='440080', a='Plzeň', z='Karlovy Vary', A=['13:25'], Z=['15:35'], op='Autobusy VKJ', route='Plzeň – Toužim – Bečov nad Teplou – Karlovy Vary', whole=True, days='Fridays and Sundays',
             known={'A': {4: ['13:25'], 6: ['13:45']}, 'Z': {4: ['15:35'], 6: ['15:35']}}, tail='On Sundays it starts at Plzeň, CAN at 13:45.')],
}
SETRA2 = dict(type='Setra S 531 DT', len='14 m', paint='RegioJet yellow', pak='VZ-RegioJet-Setra_S531DT-zluta'); IRIZAR = dict(type='Irizar i8 15M', len='15 m', paint='RegioJet yellow', pak='VZ-RegioJet-Irizar_i8-zluta')
FLIX = dict(type='Mercedes-Benz Tourismo RHD M/2', len='13 m', paint='FlixBus green', pak='VZ-FlixBus-Tourismo_RHD_M2-flixbuszelena'); TOURISMO = dict(type='Mercedes-Benz Tourismo 15 RHD', len='12.1 m', paint='white', pak='VZ-DPPraha-Tourismo_15_RHD-bila')
SETRA = dict(type='Setra S 415 H', len='12 m', paint='white', pak='VZ-IREDO-Setra_S_415_H-bila'); EVADYS = dict(type='Iveco Evadys 12M', len='12 m', paint='white', pak='VZ-IREDO-Evadys_12M-bila')
FLEET = {      # licence -> the chosen coach of each place, in turn, and why
    '144531': ([FLIX], 'the usual green FlixBus coach'), '000241': ([FLIX], 'the usual green FlixBus coach'), '000431': ([FLIX], 'the usual green FlixBus coach'), '000010': ([SETRA2], 'a RegioJet double-decker'), '000095': ([SETRA2], 'a RegioJet double-decker'),
    '000540': ([SETRA2], 'a RegioJet double-decker'), '000195': ([IRIZAR], 'a usual RegioJet coach'), '143440': ([SETRA, TOURISMO], 'a plain white coach of a make the carrier has'), '440080': ([TOURISMO], 'a plain white coach of a make the carrier has'),
    '421305': ([EVADYS], 'a plain white coach'), '000217': ([TOURISMO], 'a plain white coach'), '000050': ([TOURISMO], 'a plain white coach')}
S517 = dict(type='Setra S 517 HD', len='13.9 m', paint='white', pak='VZ-IREDO-Setra_S_517_HD-bila')          # drawn by Art on 28 Dec 2026
S431 = dict(type='Setra S 431 DT', len='14 m', paint='black, NOBLESS LINE', pak='VZ-Praha-Setra_S531DT-vinovametaliza', near=True)          # not drawn; the S 531 DT is its successor, the dark one of the two paints
REAL = {'000050': [('N0B LESS3', '17 Sep 2026', S431)], '000217': [('9AV 6490', '22 Jun 2026', S517), ('1AF C691', '26 Aug 2025', S517)]}          # licence -> [(plate, last record, coach)]: the coaches recorded on the line; they come before the chosen ones
K.PICK2.update({l: (v[0], why) for l, (v, why) in FLEET.items()})
ASK = dict(lic='000241', label='000241', a='Plzeň', z='Brno', A=['6:45'], Z=['14:40'], op='FlixBus', route='Plzeň – Praha – Brno – Trenčín – Košice')          # its last Czech stop is Brno, as of 000063 and 000329 on Brno: buses; on plzen-city since 28 Dec 2026
if '--without-000241' not in sys.argv: PAGES['plzen-city'].append(ASK)
UNKNOWN = 'it is not known yet whether it still runs'
ROUTE = {      # the coaches named under Left out: the Czech ends and the last stop abroad
    '000007': 'Plzeň – Praha – Ostrava – Záporoží', '000014': 'Plzeň – Praha – Brno – Botoșani', '000029': 'Plzeň – Praha – Ostrava – Lvov – Horodenka', '000030': 'Plzeň – Praha – Ostrava – Truskavec', '000064': 'Plzeň – Praha – Ostrava – Iršava',
    '000107': 'Plzeň – Praha – Ostrava – Charkov', '000108': 'Cheb – Karlovy Vary – Plzeň – Praha – Liberec – Kyjev – Sumy', '000124': 'Plzeň – Praha – Ostrava – Cherson', '000134': 'Plzeň – Praha – Brno – Rachiv', '000208': 'Plzeň – Praha – Ostrava – Cherson',
    '000215': 'Plzeň – Praha – Lvov – Kyjev', '000217': 'Plzeň – Praha – Brno – Uherské Hradiště – Snina', '000220': 'Plzeň – Praha – Ostrava – Dnipro', '000327': 'Plzeň – Praha – Liberec – Charkov', '000328': 'Plzeň – Praha – Hradec Králové – Ostrava – Cherson',
    '000331': 'Karlovy Vary – Plzeň – Praha – Olomouc – Lvov – Zoločiv', '000359': 'Karlovy Vary – Cheb – Tachov – Plzeň – Praha – Ostrava – Zolotonoša', '000369': 'Plzeň – Praha – Brno – Černovcy', '000380': 'Plzeň – Praha – Hradec Králové – Kolomyja',
    '000389': 'Plzeň – Praha – Hradec Králové – Brno – Dubove', '000459': 'Plzeň – Praha – Olomouc – Vinnycja', '000473': 'Karlovy Vary – Plzeň – Praha – Olomouc – Kyjev', '000489': 'Plzeň – Praha – Brno – Rachiv', '000507': 'Plzeň – Praha – Brno – Rachiv',
    '000226': 'Plzeň – Paris', '000483': 'Praha – Plzeň – München', '000077': 'Cheb – Tachov – Plzeň – Praha – Ostrava – Charkov', '000121': 'Cheb – Karlovy Vary – Plzeň – Praha – Ostrava – Černovcy', '000247': 'Plzeň – Praha – Ostrava – Kamjanec-Podilskyj',
    '000063': 'Plzeň – Praha – Brno – Rachiv', '000329': 'Plzeň – Praha – Brno – Chișinău', '000009': 'Plzeň – Praha – Ostrava – Černovcy', '000074': 'Cheb – Tachov – Plzeň – Praha – Ostrava – Kyjev', '000305': 'Plzeň – Praha – Ostrava – Nadvirna', '000513': 'Cheb – Tachov – Plzeň – Praha – Ostrava – Čerkasy',
    '000222': 'Domažlice – Klatovy – Plzeň – Praha – Ostrava – Stryj', '000347': 'Kdyně – Domažlice – Tachov – Plzeň – Praha – Ostrava – Kremenčuk', '000415': 'Klatovy – Plzeň – Praha – Ostrava – Poltava', '000047': 'Charkov – Brno – Praha – Plzeň – Frankfurt am Main'}
nm = lambda *ls: [f'{l} {ROUTE[l]}' for l in ls]; STILL = 'it is not known yet whether these still run: '
EAST = ['000007', '000014', '000029', '000030', '000064', '000107', '000108', '000124', '000208', '000215', '000327', '000328', '000331', '000359', '000369', '000473', '000489', '000507']
def last(l): d = K.day_of(K.LAST[l]); assert K.gone(l), l; return d.strftime('%B %Y')          # data/coach_records.txt
GONE = ['000077', '000121', '000247', '000380']; NEVER = ['000134', '000220', '000389', '000459']
LEFT = {      # page -> [(heading, text)]
    'plzen-city': [
        ('Coaches to Ukraine and Romania', STILL + ', '.join(nm(*EAST)) + '.'),
        ('Coaches to western Europe', nm('000226')[0] + ' stops in Czechia only at Plzeň, so there is nothing to type. ' + nm('000483')[0] + ' is new from 1 February 2027.'),
        ('Coach 000022', 'Praha – Plzeň – München – Milano runs only when ordered.'),
        ('Coaches that no longer seem to run', ', '.join(f'{n} {"was last seen in" if i == 0 else "in"} {last(l)}' for i, (l, n) in enumerate(zip(GONE, nm(*GONE)))) + '. Nobody has recorded a coach on ' + K.andlist(nm(*NEVER)) + '.'),
        ('On other pages', 'the coaches ' + K.andlist(nm('000063', '000329')) + ' on Brno: buses; ' + K.andlist(nm('000009', '000074', '000305', '000513')) + ' on Karvinsko · Orlovsko · Havířovsko.')],
    'domazlicko': [('Coaches to Ukraine', STILL + ', '.join(nm('000222', '000347')) + '.')],
    'klatovsko': [
        ('Coach 000415', ROUTE['000415'] + ': ' + UNKNOWN + '.'),
        ('Coach 143103', 'Praha – Blatná – Sušice – Modrava – Kvilda runs only at weekends, in winter only on Sundays.'),
        ('Coach 143449', 'Praha – Strakonice – Vimperk – Modrava reaches Modrava on Saturdays only; on Fridays and Sundays it runs to Prachatice.')],
    'tachovsko': [('Coach 000047', ROUTE['000047'] + ': ' + UNKNOWN + '.')],
    'plzensko-sever': [],
}
WHY = {'plzen-city': {**{l: UNKNOWN for l in EAST}, '000226': 'it stops in Czechia only at Plzeň', '000483': 'it is new from 1 February 2027', **{l: 'not seen since ' + K.LAST[l] for l in GONE}, **{l: 'nobody has recorded a coach on it' for l in NEVER}}, 'klatovsko': {'000415': UNKNOWN}}
def li(b_, text): return f'<li><b>{E(b_)}:</b> {E(text)}</li>'
def diversions(lics):
    """a diversion timetable that holds over all the days read replaces the others in K.VER"""
    for l in lics:
        div = []
        for v in K.VER[l]:
            i = zipfile.ZipFile(io.BytesIO(K.ZIPS[K.NEWX].read(v[2]))); f = next(x for x in i.namelist() if x.lower() == 'linky.txt')
            if any(r[0] == l and r[5] == '1' for r in K.rows(i.read(f)) if r) and v[0] <= K.JSTART[0] and v[1] >= K.JSTART[-1]: div.append(v)
        if not div: continue
        d = max(div, key=lambda v: v[0]); later = [v for v in K.VER[l] if v[0] > d[0] and v[0] <= K.JSTART[-1]]; assert not later, (l, later)
        K.VER[l] = [d]; print(l, 'diversion timetable', d[2], d[0], '-', d[1])
def move(lic, src, dst):
    """the runs of day src counted on day dst (a holiday on the usual day)"""
    R = K.czech_trips(lic, K.LINE[lic], K.JSTART); assert any(d == src for d, _ in R) and not any(d == dst for d, _ in R), lic
    assert src not in {d for d, _ in R if d.weekday() == src.weekday() and d != src}; K._TR[lic] = [(dst if d == src else d, t) for d, t in R]
def interval(c):
    """a card of K.cards() for an interval line: the slots repeat, real = every departure of the Tuesday read; two stops lists, one road, one running time"""
    lic, P = c['lic'], c['every']; ends = {'A': (c['a'], c['z']), 'Z': (c['z'], c['a'])}; day = K.PREF[0]; assert day.weekday() == 1; r = {}
    CT = [(d, [(nice(s), a, dp) for s, a, dp in mono(K.cz_of(t, K.LINE[lic]))], t['ops']) for d, t in K.czech_trips(lic, K.LINE[lic], K.JSTART)]
    for k in 'AZ':
        mine = [(d, x) for d, x, _ in CT if x[0][0].startswith(ends[k][0]) and x[-1][0].startswith(ends[k][1]) and d in K.JAN]; on = sorted({tuple(x) for d, x in mine if d == day}, key=lambda x: x[0][2])
        assert [hm(x[0][2]) for x in on] == c['real'][k], (lic, k, [hm(x[0][2]) for x in on]); assert len({tuple(s for s, _, _ in x) for _, x in mine}) == 1 == len({x[-1][1] - x[0][2] for _, x in mine}), (lic, k, 'two roads or running times')
        assert all({d.weekday() for d, _ in mine if (d - K.JAN[0]).days // 7 == w} == set(range(7)) for w in range(4)); assert all(t in c['real'][k] for t in c[k])
        r[k] = dict(fr=on[0][0][0], to=on[0][-1][0], stops=[s for s, _, _ in on[0]], run=on[0][-1][1] - on[0][0][2])
    a, z = r['A'], r['Z']; need, waits = K.fleet(P, [mn(x) % P for x in c['A']], [mn(x) % P for x in c['Z']], a['run'], z['run'], K.LAY); typed = {k: sorted((mn(m) - 61) % P for m in c[k]) for k in 'AZ'}; rows = ''
    for k in 'AZ':
        slots = sorted((o + 61 + q * P) % 1440 for o in typed[k] for q in range(1440 // P)); lost = len(c['real'][k]); win = lambda ts: sum(720 <= t < 1200 for t in ts); assert win(slots) >= win(map(mn, c['real'][k])), (lic, k, 'thinner than reality')
        print('  ', lic, r[k]['fr'], 'typed 12:00-20:00', win(slots), 'real', win(map(mn, c['real'][k])), '| at their minute', sum(mn(t) in slots for t in c['real'][k]), 'of', lost)
        cell = lambda o: f'<span class="sv">{o}</span><small class="real">{" · ".join(hm(t) for t in sorted((o + 61 + q * P) % 1440 for q in range(1440 // P)))}</small>'
        rows += (f'<tr><td>{E(r[k]["fr"])} <span class="arr">→ {E(r[k]["to"])}</span></td><td class="n sv">{P}</td><td class="n">{cell(typed[k][0])}</td><td>{" ".join(cell(o) for o in typed[k][1:]) or "–"}</td><td class="fit">{E("real on a Tuesday: " + K.andlist(c["real"][k]) + "; " + str(r[k]["run"]) + " min")}</td></tr>')
    seq = a['stops'][:-1] + z['stops'][:-1]; na = len(a['stops']) - 1; one = set(a['stops']) ^ set(z['stops']); lis = ''.join(f'<li>{"<b>" + E(s) + "</b>" if i in (0, na) else E(s)}{" <small>(only this way)</small>" if s in one else ""}</li>' for i, s in enumerate(seq))
    body = (f'<p class="lnote"><b>1 Simutrans line:</b> {E(c["lead"])} {E(c["days"])}. {E(c["route"])}. {E(c["tail"])}</p><div class="sched"><h4>Simutrans line {E(c["label"])} · every {P} min · {need} coach{"es" if need > 1 else ""}</h4><div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="need">Waits at the ends: {E(a["fr"])} {", ".join(map(str, waits["A"]))} min; {E(a["to"])} {", ".join(map(str, waits["Z"]))} min.</p><div class="stops"><h5>Stops to build, in order ({len(seq)}) · bold = timed</h5><ol>{lis}</ol><p>Then {E(a["fr"])} again, stop 1.</p></div></div>')
    v, why = FLEET[lic]; op = K.OPS[lic][0]
    return dict(lic=lic, label=c['label'], title=f'{a["fr"]} – {a["to"]}', sub=f'{op} · licence {lic} · {c["route"]}', need=need, body=body, every=P, lay=K.LAY, days=c['days'], ends=[a['fr'], a['to']], deps=[c['A'], c['Z']], real=[c['real'][k] for k in 'AZ'], typed=[typed['A'], typed['Z']],
                rt=[a['run'], z['run']], waits=waits, stops=[a['stops'], z['stops']], vehicles=[dict(num=f'{c["label"]} coach {i + 1}', type=v[0]['type'], len=v[0]['len'], paint=v[0]['paint'], operator=c['op'], garage='', src='chosen', pak=v[0]['pak'], near=False, why=f'chosen: {why}') for i in range(need)], spare=[],
                export=K.NEWX, day=[day.isoformat()] * 2, week=[list(range(7))] * 2, operators=K.OPS[lic][1], running=sorted({o for *_, q in CT for o in q}), interval=True)
def finish(x):
    """the carrier's name as on the other pages, and the chosen coaches in turn"""
    x['sub'] = x['sub'].replace('STUDENT AGENCY k.s. ·', 'STUDENT AGENCY (RegioJet) ·').replace('Autobusy VKJ s. r. o. ·', 'Autobusy VKJ ·').replace('Autodoprava Daniel Sládek s.r.o. ·', 'Autodoprava Daniel Sládek ·').replace('FlixBus CZ s.r.o. ·', 'FlixBus ·').replace('FlixBus DACH GmbH ·', 'FlixBus ·')
    for i, v in enumerate(x['vehicles']): b_ = FLEET[x['lic']][0]; v.update({k: b_[i % len(b_)][k] for k in ('type', 'len', 'paint', 'pak')})
    for v, (plate, last_, b_) in zip(x['vehicles'], REAL.get(x['lic'], [])): v.update(num=plate, src='seen', why=f'recorded on {x["label"]}, last on {last_}', near=b_.get('near', False), **{k: b_[k] for k in ('type', 'len', 'paint', 'pak')})
if __name__ == '__main__':
    L = [c['lic'] for p in PAGES.values() for c in p]; assert len(L) == len(set(L)); K.load(set(L), K.NEWX); diversions(L); out = {}
    for l in L: K.newline(l); assert l not in K.LAST or l in ('000217', '000050'), (l, 'has a record now: use it')
    for l in L: order(l)
    move('440080', dt.date(2027, 1, 28), dt.date(2027, 1, 29))
    for name, cs in PAGES.items():
        for c in cs: c['new'] = True
        C = {}
        for c in cs: C.update({'c-' + c['label']: interval(c)} if c.get('interval') else K.cards([c]))
        for x in C.values(): finish(x)
        lf = {l: (ROUTE[l], why) for l, why in WHY.get(name, {}).items()}; K.write(name + '_coaches', C, lf, {}); K.show(C); out[name] = C
    js = {p: dict(coaches=[[cid, p + '_coaches'] for cid in out.get(p, {})], left=[li(*x) for x in LEFT[p]]) for p in ('plzen-city', 'plzensko-sever', 'klatovsko', 'domazlicko', 'tachovsko')}
    json.dump(js, open(os.path.join(PIPE, 'registers', 'PLK', '2026-12-22', 'coaches_pages.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(sum(len(C) for C in out.values()), 'cards,', sum(x['need'] for C in out.values() for x in C.values()), 'coaches')
