"""The long-distance coaches of the Jihočeský kraj -> data/jihocesky_coaches.json {cards: {card id: card}} (adapters/coaches.py draws them) and registers/JHC/coaches_pages.json {page: {coaches, left}}, which registers/JHC/pages.py takes.
python3 -I kraj/jhc_coaches.py   (from pipeline/, 29 Dec 2026; export of 25 Dec, Tuesday 12 Jan 2027; reader of karvinsko_coaches.py as in kvk_coaches.py)
Every way of a card is a real trip, named by its number: road, running time and minute come from it. A way may begin with a piece of another real trip (322008 has no trip from České Budějovice nor from the airport: those pieces are 320927's).
332004 comes in at Brno, Dolní nádraží and leaves from ÚAN Zvonařka: the coach goes on there empty (turn: 5 min).
320920 does not leave České Budějovice on Tuesdays: read on Wednesday 13 Jan.
Which coach drives (registers/_coordinate/register-pages/READ.md, 29 Dec 2026): SEEN has the plates recorded on the line, newest first; their types are not read yet, so they stand with a stand-in object ("type not known"). A coach line whose records nobody has read keeps a chosen white coach.
Nobody ever recorded 133420, 330803 and 000457; 320926 not since Dec 2024, 000296 not since Jul 2025: left out."""
import datetime as dt, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, HERE); os.chdir(PIPE); A_, sys.argv = sys.argv, sys.argv[:1]
import kvk_coaches as V
sys.argv = A_; K, P = V.K, V.P; E, hm, mn = K.E, K.hm, K.mn; D = dt.date(2027, 1, 12); LAY = 10
FIX = {'Jarošov n.Než., rozcestí': 'Jarošov nad Nežárkou, rozcestí', 'Kamenice n.Lipou, autobusové nádraží': 'Kamenice nad Lipou, autobusové nádraží', 'Planá n.Luž., náměstí': 'Planá nad Lužnicí, náměstí', 
       'Studená, ul.1.máje autobusová stanice': 'Studená, ulice 1. máje, autobusová stanice', 'Tábor, sídliště Nad Lužnicí E 55': 'Tábor, sídliště Nad Lužnicí E55', 'Třebíč, u autobusové nádraží': 'Třebíč, u autobusového nádraží', 'Veselí n.Luž., autobusová stanice': 'Veselí nad Lužnicí, autobusová stanice',
       'Újezdec, rozcestíKonopiště 1.0': 'Újezdec, rozcestí Konopiště', 'Újezdec': 'Újezdec [PT]', 'Strunkovice n.Blan., Prachatická': 'Strunkovice nad Blanicí, Prachatická', 'Strunkovice n.Blan., Žíchovec': 'Strunkovice nad Blanicí, Žíchovec', 'Těšovice, ObÚ': 'Těšovice, obecní úřad', 'Olšany': 'Olšany [JI]', 'Markvartice': 'Markvartice [TR]'}          # as on the bus pages
nice = lambda s: FIX.get(P.nice(s), P.nice(s))
CB, KN, PR = 'České Budějovice, autobusové nádraží', 'Praha, Na Knížecí', 'Praha, Roztyly'
WHITE = [dict(type='Mercedes-Benz Tourismo 15 RHD', len='12.1 m', paint='white', pak='VZ-DPPraha-Tourismo_15_RHD-bila'), dict(type='Setra S 415 H', len='12 m', paint='white', pak='VZ-IREDO-Setra_S_415_H-bila')]
YELLOW = P.SETRA2; MAKE = 'a plain white coach of a make the carrier has'; PLAIN = 'a plain white coach'
SEEN = {'133440': ['1AP F520|24 Dec 2026', '1AM P295|22 Dec 2026', '1AM P266|22 Dec 2026', '1BJ 9265|29 Nov 2026', '1AM M559|21 Nov 2026', '1BL 6390|18 Nov 2026', '1BJ 9294|14 Nov 2026', '1BJ 9278|10 Nov 2026'],
        '320927': ['1CI 4977|11 Oct 2026', '5C7 5252|15 Sep 2026', '1CH 0947|28 Aug 2026', '1CA 8101|31 Jul 2026'], '322008': ['1CH 7207|15 Dec 2026'], '372002': ['1CB 6662|29 May 2026']}
I8 = P.IRIZAR; SERIES = {'1BJ': (dict(I8), 'Irizar i8 15M'), '1BL': (dict(I8), '')}          # five RegioJet coaches 1BJ 92xx and 93xx and 1BL 9803 are Irizar i8 on Brno: buses
WD5 = 'Mondays to Fridays'; EV = 'every day'; ONE = 'every 8 hours at the real minutes, so one departure in three is a real one.'
CARDS = [      # A / Z: the pieces of each way (licence, trip, from, to), the last one the trip itself; say: the real departures of a Tuesday, proved below
    dict(page='krumlovsko', lic='133440', every=60, op='RegioJet', A=[('133440', 25)], Z=[('133440', 26)], route='Praha – Písek – České Budějovice – Český Krumlov', coach=[YELLOW], why='a RegioJet double-decker',
         note='every hour on the hour, as the real coaches from 6:00 to 19:00 from Praha and from 5:00 to 19:00 from Český Krumlov, every day. Really none leaves at 13:00 from Praha nor at 9:00 and 11:00 from Český Krumlov.'),
    dict(page='ceskobudejovicko', lic='320927', every=480, op='UNITED BUSES', A=[('320927', 401)], Z=[('320927', 102, PR, CB)], days=WD5, n=2, fit=['real on a Tuesday: 5:35 and 15:00', 'real on a Tuesday: 9:00 and 13:05'], route='České Budějovice – Třeboň – Jindřichův Hradec – Pelhřimov – Humpolec – Praha',
         tail='The real 5:35 from České Budějovice runs on to the airport and Tuchoměřice, Outlet, and the 13:05 starts there at 12:00; 322008 runs to the airport. Timetable valid until 7 March 2027.', coach=WHITE, why=PLAIN),
    dict(page='ceskobudejovicko', lic='322008', every=480, op='UNITED BUSES', A=[('320927', 101, CB, 'Jindřichův Hradec, Pravdova'), ('322008', 101)], Z=[('320927', 102, 'Praha, Letiště Václava Havla', PR), ('322008', 106)], days=WD5, n=1, route='České Budějovice – Jindřichův Hradec – Tábor – Praha – airport', fit=['real on a Tuesday: 6:30 from Jindřichův Hradec', 'real on a Tuesday: 14:20 from Praha, Roztyly'],
         tail='The real morning coach starts at Jindřichův Hradec at 6:30, the afternoon one at Praha, Roztyly at 14:20; here they come from České Budějovice and from the airport. A short pair Praha 10:00 – Tábor and back at 11:20 is left out. Timetable valid until 7 March 2027.', coach=WHITE, why=PLAIN),
    dict(page='ceskobudejovicko', lic='322006', every=480, op='Dinarica', A=[('322006', 1)], Z=[('322006', 2)], days=EV, n=1, route='České Budějovice – Jindřichův Hradec – Telč – Třebíč – Brno', tail='On Fridays, from March also on Thursdays and Sundays, there is a second pair.', coach=WHITE, why=PLAIN),
    dict(page='ceskobudejovicko', lic='320928', every=480, op='UNITED BUSES', A=[('320928', 213)], Z=[('320928', 212)], days=EV, n=1, route='České Budějovice – Jindřichův Hradec – Telč – Třebíč – Brno', tail='Timetable valid until 7 March 2027.', coach=WHITE[::-1], why=PLAIN),
    dict(page='ceskobudejovicko', lic='322007', every=480, op='UNITED BUSES', A=[('322007', 103)], Z=[('322007', 104)], days=EV, n=1, route='České Budějovice – Tábor – Pelhřimov – Jihlava – Brno', tail='Timetable valid until 7 March 2027.', coach=WHITE, why=PLAIN),
    dict(page='ceskobudejovicko', lic='332004', every=480, op='RETROBUS Line', A=[('332004', 3)], Z=[('332004', 4)], turn=5, days=WD5, n=1, route='Kaplice – České Budějovice – Jindřichův Hradec – Telč – Třebíč – Brno', tail='The real coach to Brno ends at Dolní nádraží, 260 min; from there it goes on empty to ÚAN Zvonařka, where the way back starts.', coach=WHITE[::-1], why=PLAIN),
    dict(page='ceskobudejovicko', lic='320920', every=480, op='UNITED BUSES', day=dt.date(2027, 1, 13), A=[('320920', 103)], Z=[('320920', 104)], days='Mondays, Wednesdays, Thursdays and Fridays', n=1, route='České Budějovice – Jindřichův Hradec – Telč – Třebíč – Brno', fit=['real on a Wednesday: 9:10', 'real on a Wednesday: 14:45'], tail='On Tuesdays only the coach from Brno runs. On Fridays there are more; on Sundays four from České Budějovice and one from Brno.', coach=WHITE[::-1], why=PLAIN),
    dict(page='jindrichohradecko', lic='322004', every=480, op='AUTO-BEY', A=[('322004', 301)], Z=[('322004', 302)], days=WD5, n=1, route='Jindřichův Hradec – Pelhřimov – Humpolec – Praha', coach=WHITE, why=PLAIN),
    dict(page='prachaticko', lic='143441', every=480, op='Autobusy VKJ', A=[('143441', 4)], Z=[('143441', 11)], days=WD5, n=1, route='Prachatice – Strakonice – Praha', coach=WHITE[::-1], why=MAKE),
    dict(page='prachaticko', lic='370702', every=480, op='PROUD BUS', A=[('370702', 1)], Z=[('370702', 4)], days=WD5, n=1, route='Stachy – Vimperk – Strakonice – Praha', coach=WHITE[::-1], why=MAKE),
    dict(page='prachaticko', lic='372002', every=480, op='PROUD BUS', A=[('372002', 3)], Z=[('372002', 4)], days=WD5, n=2, route='Prachatice – Strakonice – Praha', tail='To Praha it runs by Vlachovo Březí, back by Čkyně and Vimperk, as the real 15:00; the 8:30 from Praha really runs by Vlachovo Březí too.', coach=WHITE, why=MAKE),
    dict(page='prachaticko', lic='370708', every=480, op='Brisen Transport', day=dt.date(2027, 1, 11), A=[('370708', 11)], Z=[('370708', 8)], days='Mondays, Thursdays and Fridays', n=1, route='Volary – Prachatice – Vodňany – Písek – Praha', fit=['real on a Monday: 6:10 and 16:23', 'real on a Monday: 12:50'], tail='On the other days but Tuesday it runs at other times; on Saturdays and Sundays and on Fridays at 16:05 from Praha it runs from or to Volary.', coach=WHITE[::-1], why=PLAIN),
    dict(page='prachaticko', lic='372005', every=480, op='PROUD BUS', A=[('372005', 1)], Z=[('372005', 2)], lay=5, days=WD5, n=1, route='Vimperk – Strakonice – Praha', coach=WHITE, why=MAKE),
]
NO = 'nobody has recorded a coach on '; UNK = 'it is not known yet whether it still runs'
SOME = 'Lines that run only on some days'
LEFT = {
    'krumlovsko': [(SOME, '320190 České Budějovice – Lipno nad Vltavou on Saturdays, 330811 Lipno nad Vltavou – České Budějovice – Praha on Fridays, 340395 Třeboň – Kaplice – Lipno nad Vltavou on Saturdays.'), ('Coaches nobody has recorded', 'the FlixBus 133420 Praha – České Budějovice – Český Krumlov, 330803 Dolní Vltavice – Český Krumlov – Praha – Bedřichov and 000457 Český Krumlov – Stebnyk are in the timetable, but no coach of them is on record.'),
                   ('Coach 000039', 'Český Krumlov – Praha – Lvov – Charkov is in the timetable; whether it runs is not known.'), ('Coaches on other pages', '000435 Český Krumlov – Zlín is on Zlínsko, 332004 Kaplice – Brno on Českobudějovicko.')],
    'ceskobudejovicko': [(SOME, '320190 České Budějovice – Lipno nad Vltavou and 320695 České Budějovice – Prachatice – Zadov on Saturdays.'), ('Coaches that no longer seem to run', '320926 České Budějovice – Brno – Olomouc was last seen in December 2024, 000296 České Budějovice – Černovcy in July 2025.'), ('Coaches on other pages', '133440 Praha – České Budějovice – Český Krumlov is on Českokrumlovsko, 322004 Jindřichův Hradec – Praha on Jindřichohradecko, 332001 České Budějovice – Olomouc on Olomoucko, 350430 České Budějovice – Pelhřimov on Pelhřimovsko, 610001 on Hradecko · Jičínsko, 000435 Český Krumlov – Zlín on Zlínsko.')],
    'jindrichohradecko': [(SOME, '340384 Třeboň – Nové Hrady and 340395 Třeboň – Kaplice – Lipno nad Vltavou on Saturdays, the coach 790801 Slavonice – Dačice – Praha on Saturdays and Sundays, the coach 760701 Dačice – Telč – Brno on Fridays and Sundays.'), ('Coaches on other pages', 'those from České Budějovice through Jindřichův Hradec to Praha (320927, 322008) and Brno (320920, 320928, 322006, 332004) are on Českobudějovicko, 332001 České Budějovice – Olomouc on Olomoucko, 350430 to Pelhřimov on Pelhřimovsko, 610001 on Hradecko · Jičínsko, 000435 Český Krumlov – Zlín on Zlínsko.')],
    'prachaticko': [(SOME, '320695 České Budějovice – Prachatice – Zadov and 390280 Tábor – Vimperk – Kvilda on Saturdays, 360901 Písek – Vimperk – Zadov on Wednesdays, Fridays and Saturdays, the coaches 372004 Strážný – Prachatice – Praha on Sundays and 372009 Kvilda – Vimperk – Praha on Saturdays and Sundays.')],
    'taborsko': [(SOME, '320139 Hartmanice – Veselí nad Lužnicí and 390280 Tábor – Písek – Kvilda on Saturdays, the coach 380900 Strakonice – Tábor – Brno on Fridays and Sundays.'), ('Coaches on other pages', '322008 České Budějovice – Tábor – Praha and 322007 České Budějovice – Tábor – Brno are on Českobudějovicko, 332001 České Budějovice – Olomouc on Olomoucko.')],
    'pisecko': [(SOME, '360901 Písek – Strakonice – Zadov on Wednesdays, Fridays and Saturdays, 390280 Tábor – Písek – Kvilda on Saturdays, the coach 380900 Strakonice – Písek – Brno on Fridays and Sundays.'), ('Coaches on other pages', '133440 Praha – Písek – Český Krumlov is on Českokrumlovsko, 370708 Prachatice – Písek – Praha on Prachaticko.')],
    'strakonicko': [(SOME, '360901 Písek – Strakonice – Zadov on Wednesdays, Fridays and Saturdays, 390280 Tábor – Strakonice – Kvilda on Saturdays, the coach 380900 Strakonice – Tábor – Brno on Fridays and Sundays.'), ('Coaches on other pages', 'to Praha 143441, 370702, 372002 and 372005 are on Prachaticko, 143440 Sušice – Strakonice – Praha on Klatovsko; 370708 through Vodňany is on Prachaticko too.')],
}
def trip(lic, sp, D=D):
    q = [[(nice(s), a, dp) for s, a, dp in P.mono(K.cz_of(t, K.LINE[lic]))] for d, t in K.czech_trips(lic, K.LINE[lic], K.JSTART) if d == D and int(t['sp']) == sp]; assert len(q) == 1, (lic, sp, len(q)); return q[0]
def way(pieces, D=D):
    """[(stop, minute)] of a way: the trip itself at its real minutes, a piece before it moved so that it comes in when the trip leaves"""
    main = trip(*pieces[-1][:2], D)
    if len(pieces[-1]) == 4: q = [x[0] for x in main]; main = main[q.index(pieces[-1][2]):q.index(pieces[-1][3]) + 1]
    out = [(s, d) for s, a, d in main[:-1]] + [(main[-1][0], main[-1][1])]
    for lic, sp, fr, to in pieces[-2::-1] if len(pieces) > 1 else []:
        t = trip(lic, sp); i, j = [s for s, *_ in t].index(fr), [s for s, *_ in t].index(to); assert to == out[0][0]; sh = out[0][1] - t[j][1]; out = [(s, d + sh) for s, a, d in t[i:j]] + out
    return out
def make(c):
    c['label'] = c['lic']; e = c['every']; D = c.get('day', globals()['D']); w = {k: way(c[k], D) for k in 'AZ'}; a, z = w['A'], w['Z']; a.extend([(z[0][0], a[-1][1] + c['turn'])] if c.get('turn') else []); assert (a[0][0], a[-1][0]) == (z[-1][0], z[0][0]), (c['lic'], a[0], a[-1], z[0], z[-1]); run = {k: w[k][-1][1] - w[k][0][1] for k in 'AZ'}
    T = [[(nice(s), x, d) for s, x, d in P.mono(K.cz_of(t, K.LINE[c['lic']]))] for d_, t in K.czech_trips(c['lic'], K.LINE[c['lic']], K.JSTART) if d_ == D]
    n, waits = K.fleet(e, [a[0][1] % e], [z[0][1] % e], run['A'], run['Z'], c.get('lay', LAY)); rows = ''; typed = {}
    for k in 'AZ':
        o = (w[k][0][1] - 61) % e; typed[k] = o; slots = sorted((o + 61 + q * e) % 1440 for q in range(1440 // e)); town, far = w[k][0][0].split(',')[0], w[k][-1][0].split(',')[0]
        real = sorted(x[0][2] for x in T if (x[0][0].startswith('Praha') == (town == 'Praha') and 'Praha' in (town, far)) or (x[0][0].split(',')[0] == town)); c.setdefault('real', {})[k] = [hm(m) for m in real]; win = lambda ts: sum(720 <= t < 1200 for t in ts)
        print('  ', c['lic'], w[k][0][0], '>', w[k][-1][0], 'typed 12-20', win(slots), [hm(t) for t in slots][:8], 'real', win(real), [hm(t) for t in real], 'run', run[k])
        small = f'<small class="real">{" · ".join(map(hm, slots))}</small>' if e > 60 else f'<small class="real">:{(o + 61) % 60:02d} every hour</small>'
        rows += (f'<tr><td>{E(w[k][0][0])} <span class="arr">→ {E(w[k][-1][0])}</span></td><td class="n sv">{e}</td><td class="n"><span class="sv">{o}</span>{small}</td><td>–</td><td class="fit">{E((c["fit"]["AZ".index(k)] if c.get("fit") else "real on a Tuesday: " + K.andlist(c["real"][k])) + "; " + str(run[k]) + " min")}</td></tr>')
    A, Z = [s for s, _ in a], [s for s, _ in z]; seq = A[:-1] + Z[:-1]; one = set(A) ^ set(Z); lis = ''.join(f'<li>{"<b>" + E(s) + "</b>" if i in (0, len(A) - 1) else E(s)}{" <small>(only this way)</small>" if s in one else ""}</li>' for i, s in enumerate(seq)); pl = f'{n} coach{"es" if n > 1 else ""}'
    note = c.get('note') or f'{ONE} {c["n"]} real coach{"es" if c["n"] > 1 else ""} a day each way, {c["days"]}.' + (' ' + c['tail'] if c.get('tail') else '')
    body = (f'<p class="lnote"><b>1 Simutrans line:</b> {E(note)}</p><div class="sched"><h4>Simutrans line {c["label"]} · every {e} min · {pl}</h4><div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="need">Waits at the ends: {E(A[0])} {", ".join(map(str, waits["A"]))} min; {E(A[-1])} {", ".join(map(str, waits["Z"]))} min.</p><div class="stops"><h5>Stops to build, in order ({len(seq)}) · bold = timed</h5><ol>{lis}</ol><p>Then {E(A[0])} again, stop 1.</p></div></div>')
    ve = []
    for x in SEEN.get(c['lic'], [])[:n]:
        plate, last = x.split('|'); b_ = c['coach'][len(ve) % len(c['coach'])]; sr = SERIES.get(plate[:3]) if c['op'] == 'RegioJet' else None; b_ = sr[0] if sr else b_; known = bool(sr and sr[1])
        ve.append(dict(num=plate, type=b_['type'] if known else 'type not known', len=b_['len'] if known else '', paint=b_['paint'] if known else 'stand-in', operator=c['op'], garage='', src='seen', pak=b_['pak'], near=not known, why=f'recorded on this line, last on {last}' + ('; type taken from the number series' if known else '')))
    for i in range(len(ve), n): b_ = c['coach'][i % len(c['coach'])]; ve.append(dict(num=f'{c["label"]} coach {i + 1}', type=b_['type'], len=b_['len'], paint=b_['paint'], operator=c['op'], garage='', src='chosen', pak=b_['pak'], near=False, why='chosen: ' + c['why']))
    print('     ', c['page'], pl, 'waits', waits, [v['num'] for v in ve]); return dict(lic=c['lic'], label=c['label'], title=f'{A[0]} – {A[-1]}', sub=f'{c["op"]} · licence {c["lic"]} · {c["route"]}', need=n, body=body, every=e, lay=c.get('lay', LAY), typed=[typed['A'], typed['Z']], rt=[run['A'], run['Z']], waits=waits, stops=[A, Z], vehicles=ve, spare=SEEN.get(c['lic'], [])[n:], export=V.X, day=[D.isoformat()] * 2, real=[c['real']['A'], c['real']['Z']])
if __name__ == '__main__':
    L = {q[0] for c in CARDS for k in 'AZ' for q in c[k]}
    for l in L: K.VER.pop(l, None)
    K.load(L, V.X)
    for l in L: K.newline(l)
    C = {'c-' + c['lic']: make(c) for c in CARDS}; pl = [v['num'] for x in C.values() for v in x['vehicles']]; assert len(pl) == len(set(pl)); os.chdir(HERE); K.write('jihocesky_coaches', C, {}, {}); li = lambda b_, x: f'<li><b>{E(b_)}:</b> {E(x)}</li>'
    json.dump({p: dict(coaches=[['c-' + c['lic'], 'jihocesky_coaches'] for c in CARDS if c['page'] == p], left=[li(*x) for x in LEFT.get(p, [])]) for p in sorted({c['page'] for c in CARDS} | set(LEFT))}, open(os.path.join(PIPE, 'registers', 'JHC', 'coaches_pages.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    N = json.load(open('/private/tmp/claude-501/s/568985299710/scratchpad/jhc/names_known.json')) if '--names' in sys.argv else None
    if N: print('names no page has:', sorted({s for x in C.values() for q in x['stops'] for s in q} - set(N)))
    print(len(C), 'cards,', sum(x['need'] for x in C.values()), 'coaches')
