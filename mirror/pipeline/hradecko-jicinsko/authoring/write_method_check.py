"""Writes method-check-2026-12-22.md: per public line the real trips 12:00-20:00 each way, what is typed, what is left off, the buses (draft of 12 Dec -> now) and the hand decision.
Counts and minutes come from data/derived (schedule.json, trips.json), the draft from _snapshots/hkk-2026-12-22. Rerun after scripts/run.py --audits."""
import collections, json, os, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json'); CF = lib.CONFIG
B = {k: v for k, v in json.load(open(os.path.join(PIPE, '_snapshots', 'hkk-2026-12-22', 'hradecko-jicinsko', 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}
IN = lambda m: 720 <= m < 1200; hm = lambda m: f'{m // 60}:{m % 60:02d}'
R = [dict(L=L, sp=t['sp'], lic=t['lic'], st=[lib.AL(lib.nm(z)) for z in t['stops']], tm=t['times']) for L, tr in T.items() for t in tr]
AB = [('Hradec Králové, Terminál HD', 'Hradec Králové'), ('Nový Bydžov, Terminál HD', 'Nový Bydžov'), (', autobusová stanice', ' bus st.'), (', autobusové nádraží', ' bus st.'), (', železniční stanice', ' rail. st.'), (', náměstí', '')]
def sh(s):
    for a, b in AB: s = s.replace(a, b)
    return s
def offs(ls, st, rt):
    o = []
    for i, z in enumerate(st):
        d = [r['tm'][r['st'].index(z, r['st'].index(st[0]))] - r['tm'][r['st'].index(st[0])] for r in R if r['L'] in ls and st[0] in r['st'] and z in r['st'][r['st'].index(st[0]):]]
        o.append(round(statistics.median(d)) if d else round(rt * i / max(1, len(st) - 1)))
    return o
runs = []
for x in S.values():
    for y in x['sim']:
        prev = None
        for g in y['legs']:
            q = g['real'] if not g['untimed'] else [(m + prev[1]) % y['every'] for m in prev[0]]; prev = (q, g['rt'])
            if g['untimed'] and len(g['stops']) < 3: continue
            o = offs(g['lines'], g['stops'], g['rt'])
            for L in g['lines']:
                for m in q:
                    for d in range(m % y['every'], 1440, y['every']):
                        if 690 <= d < 1230: runs.append(dict(L=L, n=y['name'], st=g['stops'], o=o, d=d))
def order(L):
    ref = max((r for r in R if r['L'] == L), key=lambda r: len(r['st']))['st']; pos = {}
    for i, z in enumerate(ref): pos.setdefault(z, i)
    def f(st):
        p = [pos[z] for z in st if z in pos]; return sum((b > a) - (b < a) for a, b in zip(p, p[1:])) >= 0
    return f
def gap(t, r):
    com = [z for z in t['st'] if z in r['st']]
    if len(com) < 2: return None
    i = r['st'].index(com[0]); later = [z for z in com[1:] if z in r['st'][i + 1:]]
    return None if len(later) < max(1, (len(com) - 1) * .5) else r['d'] + r['o'][i] - t['tm'][t['st'].index(com[0])]
D = {   # the hand decision per line
 '101': 'Hourly :05 both ways, exact. HK → NB 11 real trips, back 9. The fast line runs every 60 (2 buses: 36 + 14 + 48 + 22): the three real fast buses (13:45, 14:45, 15:45) exact, back at :35, half an hour from the hourly line, 15 and 10 minutes from the real 14:50 and 15:25; any minute from :23 to :55 needs the same 2 buses. Real fast buses back only at 5:30 and 6:25. Libeň, Zdechovice and Horní / Nový Přím have no other bus: a two-row line each. 7:05 from Nechanice typed at 15:27 instead of its repeat 15:05, which would need a second bus.',
 '102': '6 / 6 real: every 80 is the nearest interval with six departures; every 90 gives five, every 60 eight and a third bus. HK 13:00 – 14:20 – 15:40 lies half way between the slots of 104 (15:00). Out by Radostov, hospoda and Zvíkov (road of the 16:45), back by Kosice (three of five trips).',
 '103': '6 / 5 real: every 80, 2 buses. Out by Libčany, pošta (four of six real trips), back by the road of the 14:40 (Stará Voda, Chudeřice, Mramorit), which holds every stop of the others.',
 '104': '3 / 3 real. Exact needs 2 buses, every 160 gives the same three departures with 1. HK 15:00 exact.',
 '105': '6 / 4 real on three roads. Every 120 by Tůně (4 real) and every 240 by Nerošov (2 real): each road has its real number of buses from HK. Back round by Řehoty (its afternoon buses) and by Skřivany. The draft had four every-480 lines.',
 '106': '5 / 4 real: every 90 with 1 bus (44 + 2 + 41 + 3). The newest file (to 19 March) is the regular timetable plus one morning trip; it is read.',
 '107': 'To Dvůr Králové 4 / 4 on two lines every 240, 1 bus each, because the real buses come back by two roads: Lanžov, Miřejov (12:40, 14:45) and Vilantice (16:40, 18:40); as one line of four rows it needs 3 buses. 107 + 315: five run-ons 12:00–20:00 (through.tsv), typed as one line every 90: Hořiněves – Habřina has 5 real buses each way and 5 typed.',
 '315': 'All on 107 + 315 (card 107). Out by Lužany as all real buses, back by Lužany as one of four (it would lose its way back otherwise). Černožice, kombinát put on the road Jaroměř – Hořiněves: the 14:39 calls there in the same 6 minutes Semonice – Rožnov, and Černožice has no other stop.',
 '108': '6 / 4 real. One bus on two rounds of 90 minutes, every 180: back by Všestary, railway station and Bříza (road of the 15:40, 45 min) and by Světí, střed (road of the 13:22, 46 min), so both roads keep their buses into HK. The two extra trips out (17:25 → 107, 19:10 to Boháňka) do not come back: timed at the inbound rate.',
 '109': '6 / 5 real, hourly at :35 / :38 from 14:35: every 60 on the real minutes, 2 buses, as every 80 or 90 would need. Back by Krásnice (road of the 4:33), which otherwise had no bus to HK.',
 '110': 'The real bus goes HK – Dobruška – Třebechovice – Jeníkovice – HK; that round every 120 with 2 buses. A plain HK – Dobruška line needs 2 as well and leaves Štěnkov (only on the trips from Jeníkovice) and Mokré (only on the trips that end at Třebechovice) without a bus back.',
 '112': '6 / 6 real: every 80, 2 buses. HK 12:32 …, Jaroměř 18:06 exact, so that the 17:55 of 330 from Zvole (in at 18:04) meets it. Divec: 111 (Rychnovsko) at the turn-off and town line 5; no line of its own. 112 → 330 (15:48) and 330 → 112 (18:06): náchodsko types 330 Zvole, the trips here are slots of 112.',
 '311': '7 / 7 real, hourly: every 60, 3 buses, exact.',
 '150': '5 / 5 real: every 90 gives five, 2 buses instead of 3.',
 '151': 'Hourly, one bus, on two roads: both roads typed as two rounds every 120, so Vysočany needs no line of its own. 1-minute turns at Nový Bydžov: real (16:59 → 17:00). The industrial zone in Zábědov (shift buses 5:25, 5:27, 6:12, 14:11, 14:14) has a line of its own on the real 14:00 and 14:14, which also gives Zábědov its fifth bus back.',
 '152': '2 / 2 real, exact on their own roads, four rows. The real 16:00 ends at Vlkov; the bus goes on to Chlumec with passengers by the road of the 14:00.',
 '154': '3 / 2 real, exact; a third return without a real bus so that the 18:05 can be typed, no bus more. Out by Kněžice, Osek (road of the 15:03; places_check), Slavhostice has 150.',
 '155': 'NB – Hořice 2 (then to Vysoké Veselí only) and NB – Vysoké Veselí: the timetable shows two buses doing both in turn (14:01 → 14:05 → 14:32 → 14:33 → 15:01 → 15:05). One line, two rounds, every 120, 2 buses; apart 3. 1-minute turn at Vysoké Veselí: real.',
 '156': '2 / 2 real, exact, each on its own road, four rows: the 12:22 from Nový Bydžov for its whole length, the 17:20 on from Šaplava to Nový Bydžov, where it starts. 156 Doubravka: the school run 7:19 / 7:29 (school and hospital, no other bus) and the 10:20 by Kouty to Nový Bydžov (Kouty has mornings only; the 14:52 and 17:20 do not pass it), 1 bus; no line at Hořice stands there at that time.',
 '173': '1 / 1 real, exact. Káranice, railway station has 622 (Pardubicko) once more.',
 '370': '4 / 4 real, every 120, exact until 14:25 / 15:25, 3 buses. Čímyšl put on the road between Libuň and Újezd, hlavní silnice: two morning trips call there in the same minutes.',
 '504': '8 / 6 real. One line every 120 with two times at each end: six of the eight and five of the six real minutes, away from 370 (HK :25, Jičín :35 in even hours). 3 buses; the draft needed 5 for two lines, exact needs 6.',
 '530': 'HK :40 (even) to Špindlerův Mlýn and :45 (odd) to Nová Paka, both exact every 120. One bus does both in turn: 132 + 19 + 128 + 26 + 70 + 15 + 67 + 23 = 480, 4 buses; apart 3 + 2. Out: long by Bělá, short by Valdov. Back: long by Valdov (whole trip of the 15:11, with Vrchovina, where the 11:39 and 13:39 call), short by Bělá. 530 Valdov: the real 13:05, 15:50 and 17:30 and the 15:10 back, with the runs between them, 1 bus; the 17:30 (16:40 from Hradec Králové) and the 15:10 go by Bělá on the main line.',
 '610001': '1 / 1 a day. The 480 repeat needs 2 coaches.',
 '503': 'Jičín :45, Libáň :45 hourly, exact: one line every 60 to Dětenice, 2 buses, two rows. Two lines every 120 (every second bus only to Libáň) need 2 buses as well and leave the real 17:45 to Dětenice an hour from a slot. Dětenice 4 / 3 real, 8 typed. Road of the 9:45. Křešice and Psinice: 723.',
 '507': 'Jičín :45 / Lázně Bělohrad :40 hourly, exact, 2 buses, one on each road; back by Dřevěnice on the road of the 12:53, which also calls at Šárovcova Lhota, truhlárna. 507 Pecka: the real round 14:18 / 14:38, exact, every 480, 1 bus. 537 leaves Pecka at 14:55, two minutes after it ends, but the timetable shows no run-on, so they stay apart.',
 '508': '6 / 5 real: every 80 fits one bus (35 + 4 + 38 + 3); every 60 needs 2. Řeheč exact, two rows.',
 '509': '4 / 2 real to Markvartice or Libáň: every 120, 1 bus (61 + 3 + 53 + 3), Jičín :00 odd: the 12:58 within 2 minutes, no trip from Jičín more than 40 away; at :40 even the 15:40 and 17:40 were an hour away. Back by Chyjice (road of the 13:40 from Markvartice), because Chyjice has no other bus to Jičín. Podhradí – Šlikova Ves: 2 / 3 real, every 120 with 1 bus; exact needs 2 for the third.',
 '510': '5 / 4 real: every 90, 1 bus.',
 '511': '4 / 3 real: every 90, 1 bus (28 + 9 + 10 + 11 + 28 + 4), set on the 17:35 that runs on; every 120 needs the same bus and leaves the 12:35 an hour from a slot. 511 → 512 at Mladějov (18:03 → 18:05, one link) is clean on this line: no new line, no bus more; Libošovice, horní has no other bus.',
 '512': '3 / 2 real, exactly every 120: typed so, 1 bus.',
 '513': '6 / 5 real: the bus runs out and back all afternoon to four places, passengers may stay on at each (through.tsv). Two rounds every 120: Kyje and Železnice by the factory stop Soběraz, haly. 1 bus.',
 '514': '3 real loops, exact: Ostroměř 13:00 and 15:00, Hořice 16:55 the other way round. 1 bus, three timed rows and two empty runs Hořice – Ostroměř: over the limit of four rows, but only three are typed with a time.',
 '515': '5 / 4 real: every 90, 2 buses instead of 3.',
 '520': 'The real round 12:34 – 14:22 (Miletín, Úhlejov, Zdobín, back by Borek), every 90 with 1 bus (78 min and 12 of turns); every 120 was exact on the first round but an hour from the 14:52 and the 15:34. The draft had one bus on eight rows.',
 '521': '3 / 2 real, every 120 on the real minutes.',
 '523': '2 / 1 real, exact; the second return has no real bus.',
 '524': '3 / 2 real, exact; the bus turns at Sadová with passengers on (through.tsv).',
 '536': 'Nová Paka – Pecka hourly at :03 (7 real), every second bus on to Dvůr Králové. 536 → 535 at Nová Paka (14:57 → 15:05, twice more in the morning): the real round Ústí 14:35 – Dvůr Králové – Nová Paka – loop 535 – Ústí (14:05 → 14:22) fits 240 minutes, 2 buses, and 535 needs no line of its own. It ran to the railway station only, while 538 + 536 took the 13:43 on to Ústí, six minutes before it: one real bus typed twice. 536 Pecka, every 240, four timed rows and an empty run, 1 bus: from Ústí 13:35 by Štikov as the real trip (14:03 and 18:03 at Nová Paka exact), by Radkyně at 12:03 and 16:03 (the real 16:03). Štikov to Pecka 6 for 6.',
 '535': 'On 536 + 535.',
 '537': '1 round of three short trips, exact, three rows.',
 '538': '538 → 536 at Pecka twice (13:38 → 13:43, 15:38 → 15:43): one line 538 + 536, back to Nová Paka as the real 15:43. 1 bus. The 13:43 on to Ústí is the 14:05 of 536 + 535.',
 '539': '2 loops one way, 3 the other: every 160 gives three each, 1 bus; exact needs 2.',
 '551': '2 / 2 real, exact, each to its own end (school 13:52 / 14:05, railway station 15:54 / 16:12), four rows, 1 bus.',
 '571': 'One loop, exact.',
 '635001': 'Typed by the coverage rule: J. Grafka, U Studénky, U Penny, U Smeťáku, U Kapličky and Masarykovo náměstí have no other line. Every 480 at the four real minutes, on the road of the 6:56 (32 min), so one bus is enough (the 39 min of the Tuesday 9:15 leave 1 min at 7:35). Na Vyhlídce and Na Habeši have a bus on some days only.',
 '635007': 'Hourly at :30 on two rounds, exact.'}
assert set(D) == set(S), set(D) ^ set(S)
nb = lambda X: sum(y['need'] for x in X.values() for y in x['sim']); MOVED = ('585', '723', '735', '853')
O = [f"# Method check, Hradecko · Jičínsko, 22 Dec 2026\n\nTimetable: export of 22 Dec 2026, Tue 12 Jan 2027. Real and typed departures are counted 12:00–20:00.\n\n## Summary\n",
     f"- Simutrans lines {sum(len(x['sim']) for x in B.values())} → {sum(len(x['sim']) for x in S.values())}, rows {sum(len(y['legs']) for x in B.values() for y in x['sim'])} → {sum(len(y['legs']) for x in S.values() for y in x['sim'])}, "
     f"every 480 {sum(y['every'] == 480 for x in B.values() for y in x['sim'])} → {sum(y['every'] == 480 for x in S.values() for y in x['sim'])}, buses {nb(B)} → {nb(S)} (draft without 585, 723, 735 and 853, which are on other pages: {nb({k: v for k, v in B.items() if k not in MOVED})}).",
     '- Form: 4 or more real trips each way: the interval nearest to the real number that is not below it; every 60 only on the real minutes and at no extra bus. Three or fewer: the real minutes; every 160 where the real minutes need a second bus (104).',
     '- Two rounds of one line on one bus where the timetable shows the same bus doing both and it saves a bus: 151, 155, 513, 530, 635007.', '- Recomputation (83 buses): 536 + 535 runs to and from Ústí, 538 + 536 ends at Nová Paka; 536 Pecka also takes the real 13:35 from Ústí, reached by an empty run; Pecka (43), Nová Paka as 535 (5), Třebechovice (90) and Jeníkovice (108) on 110, Miletín (82) and Úhlejov (5) on 520, Kyje (12) and Železnice (74) on 513, Sadová (270, 395, 65) on 524 are timing points on the way, real − 60 (`scripts/05c_timing.py`).', '- Fast buses (owner, 22 Dec; 83 buses): 101 fast every 60 instead of three rounds every 480; the three fast morning buses of 504 are named on its card.', '- Second confirm round (83 buses): 511 + 512 on the minute of its real run-on, 509 twenty minutes later, 507 Pecka added, 156 Doubravka to Nový Bydžov.', '- Confirm round and far_check.py (82 buses): 156 four rows and the 10:20 by Kouty, 503 one line every 60, 511 + 512 and 520 every 90 instead of 120, 530 calls at Vrchovina.', '- Fix round after the review and the rulings of 22:05 (82 buses, 78 before): 101 fast three rounds, 107 on two lines, 108 back by two roads, 112 moved by 2 to 4 minutes, 151 Zábědov, 152, 154 by Osek, 156 with Doubravka, 503 Čejkovice, 514 and 551 exact, 530 Valdov, 536 Pecka, MHD Nová Paka exact.', '',
     '## Lines\n\n| Line | Real there / back | Typed | Buses draft → now | Simutrans lines |\n|---|---|---|---|---|']
for L in sorted(set(S) | {'525'}, key=lambda z: (len(z), z)):
    f = order(L); a = [r for r in R if r['L'] == L and IN(r['tm'][0])]; t = [r for r in runs if r['L'] == L and IN(r['d'])]
    ra, ta = sum(f(r['st']) for r in a), sum(f(r['st']) for r in t); sims = [y for x in S.values() for y in x['sim'] if any(L in g['lines'] for g in y['legs'])]
    O.append(f"| {L} | {ra} / {len(a) - ra} | {ta} / {len(t) - ta} | {sum(y['need'] for y in B[L]['sim']) if L in B else 0} → {sum(y['need'] for y in S[L]['sim']) if L in S else 0} | " + ('; '.join(f"{y['name']} every {y['every']}, {y['need']} b" for y in sims) or 'none (morning only)') + ' |')
O.append('\nThe two directions follow the order of the longest trip of the line; short trips, loops and run-ons count where they start.\n\n## Line by line')
for L in sorted(S, key=lambda z: (len(z), z)):
    O.append(f"\n### {L}\n\n{D[L]}\n")
    for y in S[L]['sim']:
        O.append(f"- **{y['name']}**, every {y['every']}, {y['need']} bus(es): " + '; '.join(f"{sh(g['fr'])} → {sh(g['to'])} " + ('runs on' if g['untimed'] else ' '.join(hm(d) for q in g['real'] for d in range(q, 1440, y['every']) if IN(d)) + f" (typed {', '.join(map(str, g['set']))})") + f", {g['rt']} min" for g in y['legs']) + '.')
    a = sorted((r for r in R if r['L'] == L and IN(r['tm'][0])), key=lambda r: (r['tm'][0])); rs = [r for r in runs if r['L'] == L]; hit, far = [], []
    for t in a:
        c = [abs(x) for r in rs if (x := gap(t, r)) is not None]; (hit if c and min(c) <= 10 else far).append(f"{hm(t['tm'][0])} {sh(t['st'][0])} → {sh(t['st'][-1])}" + (f" ({min(c)} min)" if c and min(c) > 3 else '' if c else ' (none)'))
    if a: O.append(f"- Real trips: {len(a)}; within 10 minutes of a slot {len(hit)}" + (': ' + '; '.join(hit) if hit else '') + ('. Further away: ' + '; '.join(far) if far else '') + '.')
A = lambda n: open(os.path.join(ROOT, n), encoding='utf-8').read()
O.append('\n## Run-ons\n\nEvery link of the page whose second trip leaves 12:00–20:00 is in `through-links.tsv`. Typed between two numbers: 107 + 315 (5 links), 538 + 536 (2), 536 + 535 (1, twice more in the morning), 511 + 512 (1). They add no every-480 line.')
O.append(f"\n## Checks\n\n- `simplify_check.py`: LIMIT 1 (514: three timed rows and two empty ones), SWITCH 4 (the four run-ons). `places_check.py`: every place of this page without a line here is served by a line on another page or is a turn-off; each has its reason in `coverage_exceptions`. `thin_both.py`: no line. `village_check.py` over the four regional pages: no village of this page.\n- `audit-path.txt`: {A('audit-path.txt').strip().splitlines()[-1]}; each is a slot whose real trip takes a side road that another row or line has: 107 + 315 15:33 (Lužany instead of Rodov, Obecní dům), 112 14:06 (the real one by Divec and Slatina), 530 15:10 (Valdov is on the other round), 507 Dřevěnice 15:40 (Lužany is on 507).\n"
         '- `audit-step4.md`: the legs marked EMPTY are the interval lines whose slots lie between the real trips on purpose; each has its entry under To check.\n- `double_check.py`: 102 + 104 at Boharyně, Homyle, kříž (they meet only at that stop and part at once: 102 by Libčany, 104 by Roudnice).\n'
         '- `spacing_check.py` with the other three pages: no pair of this page.\n- `far_check.py` (mended, registers/PLK): 76 rows of this page; each is a trip named on its card or under To check, a side road whose places other lines serve, a bus going home, a ride for which one stays on the bus (520), or the 19:23 of 110 from Dobruška, which here reaches Hradec Králové 70 minutes later.\n- `scripts/oneway_check.py`: what is left is one real bus more on 108 out of Hradec Králové (6 against 5, two of the six do not come back) and single trips by a side road; no village has a bus one way only that really has both.\n- Turns under 2 minutes, all real: 151 Nový Bydžov, 155 Vysoké Veselí, 508 Řeheč, 510 Pařezská Lhota, 513 Kyje, 524 Sadová, 156 Doubravka; 537 Staňkov turns at once.')
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(O) + '\n'); print('written', len('\n'.join(O)))
