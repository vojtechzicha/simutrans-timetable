"""Writes method-check-2026-12-22.md: per line the real trips 12:00-20:00 with the typed departure each one gets, the departures with no real trip, the reason of the choice (R, by hand), the buses, the joins and the flags of the
checks explained. Rerun after scripts/run.py --audits:  python3 -X utf8 authoring/write_method_check.py"""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json')
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60); n_ = lambda z: lib.AL(lib.nm(z)); LB = lambda L: lib.CONFIG['line_labels'].get(L, L)
def ab(s):
    for a, b in (('Klatovy, Terminál-nádraží', 'Klatovy'), ('železniční stanice', 'žst'), ('autobusová stanice', 'AS'), ('rozcestí', 'rozc.'), ('náměstí', 'nám.')): s = s.replace(a, b)
    return s
PAIR = collections.defaultdict(list)
for tr in T.values():
    for t in tr:
        z = [n_(x) for x in t['stops']]
        for a, b, p, q in zip(z, z[1:], t['times'], t['times'][1:]): PAIR[a, b].append(q - p)
RUNS = []
for L, x in S.items():
    for s in x['sim']:
        prev = None
        for i, g in enumerate(s['legs']):
            c = [0]
            for a, b in zip(g['stops'], g['stops'][1:]): d = sorted(PAIR[a, b]) or [1]; c.append(c[-1] + d[len(d) // 2])
            o = [round(v * g['rt'] / c[-1]) for v in c]; q = g['real'] if not g['untimed'] else [(r + prev[1]) % s['every'] for r in prev[0]]
            if not (g['untimed'] and g['lines'] == [L]):
                for r in q:
                    for m in range(r % s['every'], 1330, s['every']):
                        if m >= 600: RUNS.append((L, s['name'], i, m, g, o))
            prev = (q, g['rt'])
def best(t, L):
    st = [n_(z) for z in t['stops']]; B = None
    for (l, nme, i, m, g, o) in RUNS:
        if l != L and not (' + ' in nme and L in nme): continue
        R = g['stops']; k = 0; hit = []
        for z, tm in zip(st, t['times']):
            if z in R[k:]: k = R.index(z, k); hit.append((k, tm)); k += 1
        if len(hit) < max(2, .5 * len(st)): continue
        j, tm = hit[0]; d = m + o[j] - tm; key = (abs(d) - 8 * len(hit) / len(st), nme, i, m)
        if B is None or key < B[0]: B = (key, d, nme, i, m, st[-1] in R, g)
    return B
R = {
'424': 'Real 8 out and 6 back between Plzeň and Klatovy, 4 more from Bory and 5 more to Plzeň at Přeštice. Klatovy: every 60 for 8 / 6. 5 to 6 a day call at Horní Lukavice and Nezdice, so the hourly line has two roads in turn (four rows every 120, 3 buses, as many as two rows every 60): the direct one of the 14:05 / 15:46 and the one by Horní Lukavice (trips 31, 28) and Nezdice (trips 29, 26). Přeštice – Bory: 4 / 4 left over, every 120, 1 bus. '
       'Fast buses: the short trips take the same 14 to 17 minutes as the long ones between Bory and Přeštice, so there is no fast bus of its own. No every-480 line.',
'851': '2 / 1: exact. The 15:26 costs no bus; its way back has no real bus.',
'852': '4 / 3, one real bus, on three roads (short by Chlumská, long by Křenice, straight by Malechov). One line of two rows cannot hold them (47 minutes by Křenice against a turn at 14:26 / 14:28). Two lines with 2 buses: the four trips of the long and the straight road on four rows, all real, one from Klatovy; the short road on two rows. Every 120 with 1 bus would put the real 13:24 an hour off. File 5224 (road closed).',
'853': '3 / 2 from Klatovy: every 120 (Klatovy :15 is the real 15:15), 1 bus, no real trip more than 10 minutes away. The midday round Švihov – Biřkov is a second bus in reality too: on 853 + 858. File 1956.',
'858': '853 + 858: the Švihov bus of the afternoon, 853 12:42 / 13:03 and 858 15:05, four rows, all real, 1 bus instead of 2. No mark in the timetable; the bus stands at Švihov between them. Kamýk has nothing else.', '854': '3 / 2: exact, all to Bezděkov (3 minutes further than Koryta).',
'855': '2 / 2 after 12:00 and the 11:45, which costs no bus. The way out by Buková and Slavíkovice (real 17:05) for all three: 2 minutes more, and Slavíkovice has no other bus on this page.',
'857': 'One round, exact. Vícenice has nothing else.', '943': 'One school round, exact.',
'940': '3 / 2 and the run-on of 944: exact out. Malinec has one bus out and one early in the morning in: all three run there, 11 minutes later back at Měčín at 13:26.',
'941': '2 / 2 of Žinkovy and the 13:40 from Měčín: three rows with the real stand at Měčín, u školy, 1 bus, all real. Out by the village of Nedaničky (one real bus a day, 5:50, 300 m from its turning): 1 minute more, so the turn at Žinkovy is 2 minutes later.', '942': '3 / 3: exact. Out by Hoštice as two of the three; the first one back is 10 minutes later for it.',
'944': '3 / 2: exact, 1 bus (see Joins).', '945': '2 / 1: exact.',
'960': '7 / 7: every 60, :02 / :20 as the real 15:02, 16:02, 15:20 and 16:20; 2 buses as really. The way to Nýrsko by Rozvojová zóna (3 real of 7) and the railway station: without it Rozvojová zóna had 6 for 8.',
'961': '5 to 6 / 5, hourly from 12:35 to 16:53 with 2 real buses: every 60 on the real minutes :35 / :58, 2 buses. With 960 (:02 / :20) 25 to 35 minutes apart in both directions.',
'967': '3 / 2: exact.', '962': '3 / 3, above Zelená Lhota 4 / 3. Exact needs 2 buses, because two buses cross at 17:00; every 120 to Alžbětín (48 + 53 minutes) needs 1 and is at most 29 minutes off.',
'963': '2 / 2 on two roads out: four rows, exact.', '964': '3 rounds: exact, from the railway station (the real 15:08), so that Pod Mezí has its 9 buses.',
'965': 'Hodousice 1 / 1, Hadrava 1 / 1: four rows, exact. The four short trips inside Nýrsko are listed.', '966': '2 / 2 on two roads out: four rows, exact.',
'921': 'Klatovy – Plánice 7 / 6: every 60. Horažďovice 3 / 3 of them: every second bus, so two lines every 120 with 2 + 1 buses, as many as really. The short one out by Pečetín (one real bus a day out), the long one back by Ústaleč and Břežany (trip 25).',
'951': '3 / 2 and 921 on the same road beyond Zavlekov. Exact needs 3 buses, every 160 (1 bus) leaves the 15:08 and the 16:08 50 minutes off. Every 120 with 1 bus: Klatovy :37 in even hours (57 minutes, trip 4), between the buses of 921 (:32 in odd hours), Horažďovice :38 in odd hours on the straight road (54 minutes, trip 9), turns 4 and 5. The real trips are 25 to 41 minutes from a departure. The real 14:12 takes 67 minutes with its stands at Vídeňská and Nalžovské Hory; the round has no room for it, the card says so.',
'931': 'Těchonice 4 / 3, with real ends Horažďovice and Nalžovské Hory: 931 is one bus on four rows, all real; 931 Těchonice the other two rounds. 2 buses as really. File 5413.',
'932': '3 / 3: exact, 2 buses as really. One road by Neprochovy, which has one real bus.', '933': '4 / 4 between 13:30 and 18:00, about hourly with 1 bus: every 60, at most 10 minutes off, 1 bus.',
'934': 'Kotouň / Oselce 4 / 3: exact. Factory round 4 out (13:18, 14:23, 15:18, 17:18): the 14:23 and the 15:18 run on as 934 back to Horažďovice (marked), so they are one round; the 16:15 to Slatina costs no bus. The 11:18, the 12:05 from Oselce and the 13:18 are on 950 + 934.',
'950': '950 + 934: one real bus from 11:18 to 14:31, with the marked run-on at Slatina: 934 to Oselce and back (11:18, 12:05), 934 to Chanovice (13:18), 950 to Pole and back, on as 934. Six rows, all real, 1 bus; from and to Horažďovice předměstí as the real ones, only the last trip really ends at the railway station (6 minutes more). 950 to Kasejovice 1 / 0: a way back with no real bus.',
'935': 'Three real buses, three lines: the whole road (16:10 / 17:04), Plánice – Pačejov (12:03, 14:15, 17:10 / 12:54, 15:09), Horažďovice – Pačejov-nádraží (13:50, 14:50 / 14:15). All real minutes. Back by Strážovice, which had 3 for 5 with 932 alone.',
'936': '5 / 4, about hourly with 1 bus: every 60 at the real minute (Horažďovice, railway station :15), 1 bus, all but the 14:35 at most 11 minutes off. From Horažďovice předměstí (3 real), because that station lost the 934 trips otherwise.',
'937': '1 / 1: exact.', '938': '3 / 2: exact.', '939': '4 / 4, hourly with 1 bus: every 60 on the real minutes (Rabí :00, Hradešice :40), at most 7 minutes off.', '952': '5 / 5, hourly with 2 real buses: every 60 on the real minutes :45 / :47, 2 buses.',
'956': 'Both licences (380956 and 430956): 5 / 6. Every 80 (6), 1 bus, all by Mečichov.', '922': '6 / 5, with the short trips 6 / 6 at Kolinec: every 60, as the real buses from 14:13 on, 3 buses as really. Two roads between Hrádek and Sušice in turn (four rows every 120). Sušice in even hours by Tedražice, so that it does not leave with 947 at 13:00.',
'946': 'Two short pairs with one real bus: four rows, exact.', '947': '3 / 2: exact.', '948': '3 / 2: exact, by the village of Čepice (two of three real buses).',
'970': '6 / 4, Sušice 1 / 1: every 60 to Petrovice at the real minutes :10 / :08 (the short line leaves Klatovy at :04: the real 13:55 takes 63 minutes with the detour by Chotěšov, about 60 without it, and one bus must still turn at Trsice by :08), every second bus on to Sušice, 2 + 1 buses as really. Chotěšov is on the line to Sušice, which has the time for it; it has 4 buses for 2, up to 54 minutes from the real ones. The hourly line to Petrovice (2) and one pair to Sušice (1) need 3 too, with one line every 480.',
'968': '3 / 2, two of them only from and to the Běšiny railway station: every 120, 1 bus, all from and to Klatovy. Klatovy :00: at the real :55 the bus would pass Čachrov 13 minutes before the real 17:40, at :00 nobody is more than 9 minutes off.', '969': 'Trains at Běšiny: 3 / 3 exact, the Viteň round (17:26) as a fourth pair without a bus more. The 12:02 from Klatovy and the Divišovice pair are one line of four rows; 430969/23 runs only on order and is the way back of a typed trip. The empty way back to Klatovy goes by Radinovy, which has one bus a day (6:54).',
'911': '12 / 11: every 40 (12), 1 bus, at most 15 minutes off.', '971': '3 / 2: exact. Out on the road of the 17:27 (Přestanice), and on from Hory Matky Boží to Velhartice as the 15:27.',
'972': 'Hartmanice 4 / 3 with 973 back at 16:21, Kundratice 1 / 1, Železná Ruda on 973 + 972: every trip at its real minute. 972 (three each way) and 972 Kundratice hold only real trips; 972 + 973 is the 15:45 out and the 16:21 of 973 back (no mark; arrival 16:19), one line of two rows instead of two empty ways.', '973': '973 + 972: the 14:15 runs on at Hartmanice as the 14:40 of 972 (marked) to Železná Ruda; back 15:38, out 16:54, both real, and a way back with no real bus. Five rows, 1 bus.',
'974': '4 / 3: exact, 2 buses as really. One bus out goes by Svojše (one real bus out a day), so four rows; the order is that of the two real buses.', '975': 'Four out (12:35, 15:35, 17:40, 19:40), the Stachy part 2 / 2: 975 Stachy is three rows with a stand at Kašperské Hory, 975 the rest. The 14:18 with the change of 4 January.',
'976': '3 / 2: every 120 (Sušice :50, Strašín :34, the real 13:34), 1 bus, at most 5 minutes off.', '977': 'Three real buses, three lines: Žihobce 3 / 3, Nezdice – Pohorsko 2 / 1, Kašperské Hory on four rows. All real minutes.', '978': 'Two short pairs, one bus: four rows, exact.',
'822': '8 / 6 at Chudenice – Klatovy, 6 / 7 at Koloveč – Staňkov: every 60, by Slatina (4 / 4) and by Poleň (4 / 2) in turn, 2 + 1 buses, really 4. Klatovy :35 is real. By Slatina to Staňkov with 1 bus (55 + 58 minutes, turns 4 and 3), back from Staňkov at :34 in odd hours (real 13:56, 17:26). By Poleň to and from Holýšov (4 for 3 / 3), 2 buses (84 minutes each way), back from Holýšov at :09 in even hours: Chudenice then has buses to Klatovy at :51 and :01, about every hour, mean wait 30 minutes (really 48); at :10 in odd hours the two would leave 9 minutes apart (51). The 16:04 is 5 off, the 13:44 25, the 15:10 an hour (To check). The row by Slatina out of Klatovy calls in the village of Hlohovčice (real 16:35, 400 m from its turning), 1 minute. File 861.',
'201': 'The ski bus, eight pieces of one bus: every 120 over the whole road, 1 bus; the 15:00 and the 16:00 are real. No other line counts on it: 962 and 972 carry the villages.',
'436001': '8 / 8: every 60, real. All on to Městské lázně: 8 for 3 (line 2 has 3 more there), no bus more.', '436002': '14 / 14: every 30, real, 2 buses.',
'856': 'One round at 7:10. Its stops are on other lines.',
}
A = [s for x in S.values() for s in x['sim']]
out = ['# Method check, Klatovsko, 22 Dec 2026', '', 'Timetable: CIS JŘ export of 22 Dec 2026, Tuesday 12 Jan 2027, with the change of 4 January to 975/12. Real trips: every trip that leaves its first stop 12:00-20:00. "Typed" is the departure nearest to the trip on the road they share '
 '(minutes later +, earlier -). Nothing was designed for this page before.', '',
 f"Totals: {len(S)} public lines, {len(A)} Simutrans lines ({sum(s['every'] == 480 for s in A)} every 480), {sum(len(s['legs']) for s in A)} rows, {sum(len(g['real']) for s in A for g in s['legs'])} typed values, {sum(s['need'] for s in A)} buses. "
 'The real afternoon needs 95 buses with every line on its own and 66 with all regional buses shared.', '']
W = out.append
for L in T:
    W(f'## {LB(L)}'); W(''); W(R[L]); W('')
    if L not in S: W('Not typed.'); W(''); continue
    for s in S[L]['sim']:
        W(f"- **{s['name']}** every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(f"{ab(g['fr'])} " + ('' if g['untimed'] else ' '.join(hm(m) for m in range(720, 1200) if m % s['every'] in g['real'])) + f" → {ab(g['to'])} ({g['rt']} min; {next((l.get('src') for c in [lib.CONFIG['lines'][L]['sim']] for z in c if z['name'] == s['name'] for l in [z['legs'][i]]), '') or 'empty'})" for i, g in enumerate(s['legs'])))
    W(''); used = set(); W('| Real trip | Typed |'); W('|---|---|')
    for t in sorted((t for t in T[L] if 720 <= t['dep'] < 1200), key=lambda t: t['dep']):
        b = best(t, L)
        if b: used.add((b[2], b[3], b[4]))
        W(f"| {t['sp']}: {hm(t['dep'])} {ab(n_(t['fr']))} → {ab(n_(t['to']))} {hm(t['arr'])} | " + (f"{b[2]} {hm(b[4])} from {ab(b[6]['fr'])}, {b[1]:+d}" + ('' if b[5] else ', ends on the way') if b and abs(b[1]) <= 60 else 'left out') + ' |')
    free = [f"{nme} {ab(g['fr'])} {hm(m)}" for l, nme, i, m, g, o in RUNS if l == L and 720 <= m < 1200 and (nme, i, m) not in used and not g['untimed']]
    W('')
    if free: W('Departures no real trip of the line is nearest to: ' + ', '.join(free) + '.'); W('')
W('## Joins'); W('')
W('`through-links.tsv`: 7 marked run-ons whose second trip leaves 12:00-20:00. Typed: 934/15 + 20 and 934/19 + 22 (one round, 934 Chanovice), 950/4 + 934/18 (950 + 934), 973/3 + 972/22 (973 + 972). Dropped: 944/8 + 940/8, 434/21 + 424/40, 435/22 + 424/30; each has the same sentence on both cards. Plzeň-jih drops the two of 424 too, so the 14:10 and the 19:25 are departures of 424 here.'); W('')
W('Changes of number without a mark, typed on one line because it saves a bus or an empty way: 853 → 858 at Švihov (853 + 858), 972 → 973 at Hartmanice 16:19 / 16:21 (972 + 973). Kept apart: 966 → 962 at Zelená Lhota 16:13 / 16:14 (962 every 120 passes at 16:45), 853 → 851 at Švihov 13:20 / 13:35, 851 → 858 at Švihov 14:44 / 15:05, 935 → 932 at Plánice 13:57 / 14:15.'); W('')
W('''## Checks

- `authoring/check_design.py`: no line over four rows, every value typed (real - 61) mod every, (real - 60) at the two stops on the way where the bus waits (941 Měčín, u školy; 975 Stachy Kašperské Hory); every stop pair is one of a real trip, but for two spurs of 300 to 400 m (822 Hlohovčice, 941 Nedaničky); every line runs six days with its buses and the slowest real running time (12:00-18:00) near each departure without leaving one empty, but for the 14:12 of 951 (67 minutes instead of 57); no real trip on two Simutrans lines. TURN lists 25 turns of 1 minute (0 at MHD Klatovy 1 and 2): 23 are turns of the real bus (it comes in one minute before it leaves, same stop), the two of 941 at Měčín, u školy are a stop on the way.
- `registers/PLK/settle_check.py --min 2` (reads a part of a village as a place of its own) with all five regional pages: no row of this page. Gaps it found and that are closed: Pačejov, Strážovice (935 back that way), Nýrsko, Pod Mezí (964 from the railway station), Janovice, Rozvojová zóna (960).
- Mean waits per village, direction and big place, real against typed (own script, with Domažlicko and Plzeň-jih), 2,044 pairs: shorter than really on 1,805, longer by more than 3 minutes on 37. Those are Poleň and its parts out of Klatovy (60 → 67, every 120 for four uneven buses), Soběšice, Bukovník and Dražovice from Sušice (4 real buses with the 11:40, 3 typed) and Nýrsko, Pod Mezí (58 → 68, 9 buses for 9).
- `registers/PLK/far_check.py`: 201/7, 201/9 (ski bus), 424/31 (Hradčany 18:29), 822/22 (14:35 by Poleň), 822/29 (15:10 from Holýšov by Poleň), 921/31 and 921/34, 922/21 (16:00 by Odolenov), 934/23, 935/24 (Bližanovy), 936/11 and 936/8 (Strážovice), 939/8, 941/10, 944/8 (join dropped), 948/9 and 948/16 (by Rabí), 951/6 (Sobětice) and 951/7 (Bukovák), 970/12 and 970/16 (Chotěšov), 972/39 and 972/16, 977/14 and 977/9 (these four leave before 12:00): each has its sentence on the card or under To check. `audit/share_check.py`: nothing of this page.
- `places_check`: no settlement of this page without a typed stop (Hlohovčice and Nedaničky got theirs, see 822 and 941); the stops listed belong to places with another typed stop, among them the crossroads of Týnec and Újezdec (exceptions).
- `fast_check`: nothing of this page. 424 Bory – Přeštice: see 424. `village_check`: no village of this page thin. `double_check`: 970 with 911 inside Sušice only, four times. `spacing_check`: 921 with 936 from Horažďovice předměstí to the railway station (:09 / :10, really 17:11 / 17:15), left. By hand: 921 / 951 / 931 at Horažďovice, 960 / 961 at Klatovy and Janovice, 970 / 971 / 972 at Sušice and Trsice, 974 / 975 at Kašperské Hory, 922 / 951 / 945 at Klatovy, 822 / 853 at Dolany, the rounds of 934 at Horažďovice.
- `oneway_check`: what is left are single trips and town stretches: Horažďovice, u ÚNZ and Klatovy, Plánická sídliště (other lines), Bukovník – Soběšice and Žihobce (the 11:40 of 977), Petrovice, Jiřičná – Hartmanice (the 11:40 of 972).
- `simplify_check`: LIMIT 0; SWITCH 950 + 934 and 973 + 972 (marked run-ons), 853 + 858 and 972 + 973 (above). `thin_both`: Městské lázně on line 2 (line 1 runs there every hour), 952 at the Týnec crossroads.
- `audit-step4`: the interval rows fail by design (bent minutes); the exact rows pass, except where a departure without a real bus stands. `audit-branch`, `audit-path`: the ends and roads named on the cards (934 Chanovice, restaurace; 948 Rabí; 922 Odolenov; 424 Plánická).''')
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(out), 'lines; without a reason:', [L for L in T if L not in R])
