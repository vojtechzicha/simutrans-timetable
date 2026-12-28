"""Writes method-check-2026-12-28.md, through-links.tsv and the line table of the design report from data/derived/schedule.json, trips.json and the decisions below.
Run after scripts/run.py:  python3 -X utf8 authoring/write_method_check.py [--table]   (--table prints the report table only)"""
import csv, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); TABLE = '--table' in sys.argv; sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json'); LAB = lib.CONFIG['line_labels']; hm = lambda m: f'{m // 60 % 24}:{m % 60:02d}'
sh = lambda z: z.replace('autobusová stanice', 'a. s.').replace('autobusové nádraží', 'a. n.').replace('aut.nádraží', 'a. n.').replace('železniční stanice', 'ž. st.').replace('Kynšperk nad Ohří', 'Kynšperk').replace('Horní Slavkov', 'H. Slavkov').replace('Sokolov, sídliště Michal', 'Michal')
WHY = {
 '201': '4 out / 2 back. The minutes of three real buses out and both back are every two hours within 8 minutes (the 15:30 from Rotava, sídliště = 15:20 from the bus station), so every 120 with 1 bus, not every 480 with four slots and 2 buses. The 15:15 from město (School run) is 20 minutes from 203 there.',
 '203': '3 / 4. Every 120 and the exact form both need 1 bus; the interval has 2 values for 8 and moves no bus by more than 15 minutes; 15:30 / 16:17 exact. Přebuz turn 2 minutes (real 16:15 - 16:17).',
 '204': 'Six real rounds, one bus really runs them all. Three rows of two departures in the order the bus takes them: exact, 1 bus. Two lines (one for each direction) would need 2.',
 '205': 'Exact. 14:00 starts at město (trip 5), so 5 minutes empty there.',
 '206': '3 out / 6 back: outstation at Kraslice (6 in, 3 out). Every 90 (5 / 5) with 2 buses; three slots each way exact need 3. Two roads between Rotava and Jindřichovice: parlament (really 2 out, 3 back) and Šindelová - Smrčina (1 out, 3 back). From Sokolov both lines go by Šindelová (typed 5, real 3), else the 15:30 to Šindelová and Smrčina would be 90 minutes from a bus; parlament, a stop 2 minutes from the bus station of Rotava, has its buses to Kraslice on 202 (Karlovarsko types two of 12:00-20:00 that way, 14:55 and 18:55; really five: 12:14, 12:44, 18:24 of 206 and 13:45, 14:54 of 202). Horní Nivy and Háj only on the 14:00 (trip 6). Round 14:23 - 15:28 - 15:30 - 16:35 and 12:53 - 13:53 - 14:00 - 15:11.',
 '302': '3 / 2 exact. The two buses pass each other (14:15 - 15:06 and 15:05 - 15:50). With two slots each way 1 bus would do, but Lesík and Bernov, which have no other line, would fall from 3 to 2 out of Nejdek. The way back 13:50 lies between 203 13:30 and 201 14:13.',
 '207': '8 / 8 (without the Kolová trips), really every 30 minutes 14:15-15:45. Every 60 = 8 / 8; one bus cannot (30 + 30 minutes). :45 at Sokolov: 14:45 and 15:45 exact, 5 minutes after 210 (:40) twice and 10 before 208 (:55) twice in the afternoon. 110 (17:40 in, 18:22 out) is typed on Chebsko. Kolová exact (13:15 / 13:24 turn at Zlatá, obec really). Chotíkov and Liboc have a bus only 7:20 / 7:30: on the free time of the same bus.',
 '208': '5 / 4, ends Bukovany, Horní Pochlovice, Kynšperk. Every 90 with 1 bus (40 + 42 + 2 x 4 minutes); exact with all five out 2 buses, without the 16:10 from Horní Pochlovice, with it 3. Back by Dasnice (trip 10), so that the village keeps a bus to Sokolov (1 real). With 210 every 45 minutes to Bukovany and Chlum: typed 6 + 5, real 5 + 4.',
 '209': '12 out / 8 back at Habartov. Every 60 to Habartov needs 1 bus but leaves Lítov out; every 60 to Lítov needs 2 buses, as every 40 does (60 of 80 minutes): so every 40, 12 / 12. Kynšperk: 13:30 / 14:40 and the 14:30 from Sokolov (14:50 at Habartov), which would leave Svatava, Habartov and Lítov without a bus to Kaceřov and Kynšperk in the afternoon but for the 13:30: 2 buses. The second way back is the real 8:40 (Kynšperk 16:40).',
 '210': 'Real pairs: Sokolov - Habartov by Chlum 2 out, by Dukla 3 back, Chlum 1 / 1, Bukovany 1 out. One line every 90 (40 + 25 minutes, 1 bus) with 208 between; the exact lines need 2 buses for three times each way and 1 more for Chlum (14:50 / 15:15). The 14:50 from Habartov: Bukovany 14:56, 208 passes at 15:03. Tisová shifts exact, turn 0 at 15:20 as in the timetable.',
 '211': '4 / 4 between Sokolov and Krajková. Every 90 with 1 bus: back 13:05 -7, 14:25 0, 15:45 0, 17:30 -5; out 15:10 0, 18:30 20, 17:10 30. Turn 0 at Studenec is the real one (15:45). The second bus: 13:30 (trip 11) and 14:05 (trip 18) exact, then the two short trips Habartov 14:15 and sklárna 14:35 at 14:27 and 14:10 / 14:45. Without it Květná and Anenská Ves would lose their bus from Sokolov. The 14:35 from sklárna is 25 minutes early, the 14:45 to Sokolov has no real bus; the exact pair 14:15 / 14:35 on its own line is 1 bus more (To check). 13:30 and 13:40 leave Sokolov 10 minutes apart on two roads (Habartov, Josefov).',
 '212': '212 6 / 4, 215 2 / 5. By ends: 212 Chodov 4 / 0, Vřesová 2 / 4; 215 Chodov 1 / 2, Vřesová 0 / 2, Loket 1 / 1. The surplus of the one is the lack of the other: the real buses go out as 212 and come back as 215 (13:35 - 14:00, 14:15 - 15:06, 15:15 - 15:39, 16:15 - 16:48, 16:55 - 17:35). One switching line, two timed rows, 1 bus; two lines of their own would run four empty-handed buses each way. Kombinát :15 for the shift (14:15 exact), S :15 odd (15:15 exact). Shifts exact with 2 buses; 16:15 brings the bus for 18:20 (the real one comes from the 17:05 to Chodov).',
 '213': '1 / 1 exact.',
 '214': '5 / 6 (the 17:15 and the 17:25 are one bus). Every 80 with 2 buses: 12:30, 13:50 exact, 16:35 -5, kombinát 18:20 -10. Out on trip 29 to Chodov, trip 21 on to velkolom Jiří (by SKF), and the piece keramzitka - Nová Chodovská - Stará Chodovská of trip 27: 60 minutes. Back from kombinát by velkolom Jiří: trips 30 and 16, trip 14 of 212 for keramzitka - velkolom, and trip 24 (the real 14:15 from there, typed 14:21): 56 minutes, so that velkolom Jiří and Vintířov keep their bus to Nové Sedlo and Sokolov. Round 12:30 - 13:30 - 14:10 - 15:06 - 15:10. To Chodov only, 1 bus every 90, would lose Vintířov, velkolom and kombinát (4 real trips).',
 '215': 'On 212. 18:10: Loket - Nové Loučky - Chodov has no other bus after 16:49, so 217 got a fourth round (Loket 18:24) with its two buses. 19:15 / 19:30 Loket: 304 19:15, 218 from Loket 19:24. 15:10 kombinát: 212 15:05, 217 Chodov 15:18.',
 '216': 'Per branch 12-20: Vřesová 8 / 8, Vintířov 10 / 8, Nová Role 6 / 6. Two hourly lines with 1 bus each. To Vintířov 8 typed for 10, with 212, 214 and 217 on the road 18 for 15. 14:15 and 14:20 from Chodov leave within 5 minutes really. The 13:15 Nová Role - Vřesová and the 14:10 Vřesová - Nová Role are cut at Chodov: named, 307 runs through.',
 '217': '3 / 3 exact with 2 buses; a fourth round costs nothing and stands for 215 18:10.',
 '316': '3 / 1 exact, 1 bus; returns 16:45 (no real bus) and 11:35.',
 '218': '8 / 7 and 221 HS - Bečov 6 / 5. At Horní Slavkov nine real buses of 12-20 change over within a minute (15:17, 15:44, 16:57, 17:53 out; 14:05, 15:50, 16:03, 17:48, 18:14 in); six of them are one bus by their numbers, three each way (works_2027.md, part 1), four of the six marked. One through line every 60, two timed rows, 2 buses: Sokolov :45 (13:45, 14:45, 15:45 exact), Horní Slavkov :05 (13:05, 14:05, 15:05, 16:04), Bečov :45 (13:45). Round 45 + 33 + 17 = 35, 45 + 20 + 37 = 42. Far end Bečov: 6 / 5 real trips go there, 2 / 1 on to Nová Ves. Half an hour from 304 at Sokolov and at Loket. Nadlesí has one afternoon bus (trip 83) and two in the morning; Loket, sídliště only morning buses of 215, on the wait of the same bus.',
 '219': '4 / 5 and the 17:10 to Loket (17:30 and 17:45 are one bus). The real spacing is 60 to 70 minutes; every 60 on :50 (14:50 both ends, 13:50), 2 buses; the exact form needs 3; every 90 moves the real buses by up to 37 minutes. Out on trip 103, which calls at Loket, předměstí (2 real trips), the same 40 minutes as trip 19; back by Loučky (trip 16, 45 minutes), 3 of 5 real ones. MHD Karlovy Vary 22 runs with it between Jenišov and the centre.',
 '221': 'Háje and Nová Ves exact, 1 bus each (one bus for both would need 8 rows). Ležnice 4 / 4: every 90, at most 20 minutes; the exact form also 1 bus, 8 values.',
 '304': '6 / 7, of them 2 / 2 fast (6 stops of 17, 30 minutes). Every 60, 2 buses. Fast 13:00, 14:30 / 16:30, 18:45: no interval holds them, 100 is the fast line. Sokolov :15 and Karlovy Vary :25 lie half an hour from 218 + 221 and from 219. The trips to Františkovy Lázně run on 27 Oct 2027 only.',
 '220': '2 / 3: every 160 on two rows, 1 bus as the exact form, no real bus more than 5 minutes away (RULINGS 8). Round 14:15 - 14:45 (14:50 slowest) - 14:55 - 15:25 - 16:55.',
 '485001': '13 a direction, one-way round of 31 to 45 minutes. Every 30 (16) with 2 buses, as two lines every 60 with 1 bus and one row each: :05 on the road of trip 81 (zbrojnice and pošta both ways, 45 minutes), :35 on the road of trip 67 (straight in, back by Vítězná II and pošta, 32 minutes). From Vítězná II to Dolní Rychnov and Březová really 4 (13:11, 13:52, 17:43, 19:57), typed 8; back from the terminal by poliklinika and BS really 9, typed 8, together 16 for 13. The 14:40 (in by Citice, u mostu and Vítězná II) is named.',
 '485002': '7 / 7: every 60, Sokolov :30 five times exact, 1 bus.',
 '485003': 'Závodu míru - terminal 28 / 27. Every 20 (24) and two branches every 120 in the gaps (4 + 4) = 32. Branches: Tisová 4 / 4, kláštera 4 / 4. Offsets: at the terminal the branches pass 9 to 11 minutes from the main line, both ways. Out by Hlavno (trip 87), 7 minutes more, no bus more: Hlavno 2 out really.',
 '485004': 'Exact, one row, 1 bus.',
 '485005': '5 is 1 / 1 (shifts at Tisová), the 12:10 / 12:35 of 3 to Hlavno fits before it: one bus, all real minutes; Hlavno has no other bus into Sokolov.',
 '485006': 'On 33.',
 '485007': '2 / 3. The third bus out of the terminal (16:25) is 30 minutes from the 16:55 of the same line.',
 '485033': '33 only out (7), 6 a round (7) from the stop where 33 ends: arrivals 13:42, 14:12, 14:54, 15:47, 16:24 and departures 13:45, 14:20, 15:00, 15:50, 16:30. One bus, every 60, for 2 buses on two lines.'}
LINKS = [('480218', 85, '480221', 85, 'Horní Slavkov, sídliště', '16:57', '16:58', 'typed', '218 + 221'), ('480218', 95, '480221', 95, 'Horní Slavkov, sídliště', '17:53', '17:54', 'typed', '218 + 221 as far as Bečov; Nová Ves on 221 Nová Ves at 17:54'),
 ('480218', 205, '480221', 205, 'Horní Slavkov, sídliště', '15:17', '15:18', 'typed', '218 + 221'), ('480221', 202, '480218', 202, 'Horní Slavkov, sídliště', '16:03', '16:04', 'typed', '218 + 221 (no mark, the same number)'),
 ('480221', 94, '480218', 98, 'Horní Slavkov, sídliště', '17:48', '17:49', 'typed', '218 + 221 (no mark)'), ('480221', 208, '480218', 104, 'Horní Slavkov, sídliště', '18:14', '18:15', 'typed', '218 + 221')]
dep = lambda tr: [t for t in sorted(tr, key=lambda t: t['dep']) if 720 <= t['dep'] < 1200]
def count(L):
    d = [t['sp'] % 2 for t in dep(T[L])]; return d.count(1), d.count(0)
OUT = {}                                                  # typed departures 12-20 per line number and direction (odd = the timetable's first direction): the direction of the real trip the row's road comes from
for L, x in S.items():
    for s in x['sim']:
        prev = None
        for g in s['legs']:
            q = g['real'] if g.get('real') else [(m + prev[1]) % s['every'] for m in prev[0]] if prev else []; prev = (q, g['rt'])
            if g['untimed'] and 'numbered' not in (g.get('note') or ''): continue
            l, sp = g['src'].split(' + ')[0].split('/'); k = (l, int(sp) % 2); OUT[k] = OUT.get(k, 0) + sum(1 for r in q for m in range(r % s['every'], 1440, s['every']) if 720 <= m < 1200)
def typed(L): return OUT.get((L, 1), 0), OUT.get((L, 0), 0)
def mins(s): return '; '.join(f"{sh(g['fr'])} " + ' '.join(hm(m) for m in sorted(z for r in g['real'] for z in range(r % s['every'], 1440, s['every']) if 720 <= z < 1200)) for g in s['legs'] if g.get('real'))
if TABLE:
    print('| Line | Simutrans line | Every | Minutes 12-20 | Buses | Real out / back | Typed out / back |\n|---|---|---|---|---|---|---|')
    for L in sorted(T, key=lambda l: (l in LAB, l)):
        x = S.get(L); r, t = count(L), typed(L)
        if not x or not x['sim']: print(f"| {LAB.get(L, L)} | on {dict([('215', '212'), ('485006', 'MHD Sokolov 33')])[L]} | | | | {r[0]} / {r[1]} | {t[0]} / {t[1]} |"); continue
        for i, s in enumerate(x['sim']): print(f"| {LAB.get(L, L) if not i else ''} | {s['name']} | {s['every']} | {mins(s)} | {s['need']} | " + (f'{r[0]} / {r[1]} | {t[0]} / {t[1]} |' if not i else ' | |'))
    sys.exit()
A = [s for x in S.values() for s in x['sim']]
o = ['# Sokolovsko: method check, 28 Dec 2026', '', 'Timetable of Tue 12 Jan 2027 (CIS JŘ export of 25 Dec 2026). Real = trips that leave their first stop 12:00-20:00, first direction / second direction of the timetable; '
     'typed = departures 12:00-20:00 of the rows, run-on rows counted for their own line. All bus termini are loops (typed = real - 61 mod every); no timing point on the way.', '',
     f"Totals: {len(T)} public lines, {len(A)} Simutrans lines, {sum(len(s['legs']) for s in A)} rows, {sum(s['every'] == 480 for s in A)} lines every 480, {sum(s['need'] for s in A)} buses "
     f"({sum(s['need'] for s in A if 'MHD' not in s['name'])} regional, {sum(s['need'] for s in A if 'MHD' in s['name'])} town). The real regional trips of 12:00-20:00 need at least 36 buses when buses may run empty for 20 minutes or more between two trips, 45 without empty runs; the town lines 10 and 17.", '']
for L in sorted(T, key=lambda l: (l in LAB, l)):
    x = S.get(L); r, t = count(L), typed(L); o += [f'## {LAB.get(L, L)}', '']
    for d in (1, 0):
        q = [z for z in dep(T[L]) if z['sp'] % 2 == d]
        if q: o.append(('- real out: ' if d else '- real back: ') + ', '.join(f"{hm(z['dep'])} {sh(lib.AL(lib.nm(z['fr'])))} - {sh(lib.AL(lib.nm(z['to'])))} {hm(z['arr'])}" for z in q))
    for s in (x or {}).get('sim', []): o.append(f"- **{s['name']}** every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}: {mins(s)}; running {' / '.join(str(g['rt']) + (' (no time typed)' if g['untimed'] else '') for g in s['legs'])} min; road of {', '.join(g['src'] or 'empty' for g in s['legs'])}")
    o += [f'- real {r[0]} / {r[1]}, typed {t[0]} / {t[1]}', f'- {WHY[L]}', '']
o += ['## Shared roads', '',
 '- Sokolov - Loket: 218 + 221 :45, 304 :15; Loket - Sokolov 218 :26, 304 :51, 215 :52 in even hours (4 times with 304; the mean wait is 29 minutes, really 39; both keep their minutes: 215 is the shift bus of 14:15).',
 '- Loket - Karlovy Vary: 219 :05, 304 :38; Karlovy Vary - Loket 219 :50, 304 :25.',
 '- Horní Slavkov - Loket: 218 :05, 219 :50, 217 at its real minutes; Loket - Horní Slavkov 218 1:00, 219 1:18.',
 '- Sokolov - Bukovany - Chlum: 208 and 210 every 45 minutes. Sokolov - Citice: 207 :45 between them.',
 '- Kraslice - Rotava: 201 :13 in even, 203 :30 in odd hours, 206 12:53, 14:23, 15:53, 17:23, 18:53, 302 12:58, 13:50, 16:50, and 202 + 222 of Karlovarsko 12:35, 13:15, 16:35, 17:15.',
 '- Sokolov, terminal - sídliště Michal: 3 every 20, the branches 9 to 11 minutes from it.', '',
 '## What the shared checks leave', '',
 '- check_design.py: turns of 0 or 1 minute at 204 (15:38 - 15:39), 207 Kolová (13:23 - 13:24), 210 Tisová (15:20) and 211 Studenec (15:45): all four in the timetable.',
 '- settle_check.py --min 2 with karlovarsko, chebsko and karlovy-vary: no row of this page. --min 1: single direct rides (209 14:30 Svatava - Kynšperk, 215 18:10 Staré Sedlo - Nové Sedlo and Chodov, 214 14:50 to Tatrovice, 485002 Lomnice - Michal, 485001 14:40 by Citice, 218 15:45 Sokolov - Nadlesí) and 206 from Sokolov 6 to 5 (outstation).',
 '- far_check.py: 205 (a loop: Krásná and Zátiší are passed twice), 206 11:45 (before the afternoon), 215 15:10 and 18:10 at Loučky, rozcestí (a turn-off; the village is on 316 and 219), Hrušková 15:44 (53 minutes, To check), Stará ovčárna 14:20 (line 4 turns at Závodu míru, 2 minutes away).',
 '- places_check.py: only stops with morning buses in served places (Horní Slavkov, věznice and Cheza; Dolní Rychnov, VISHAY).',
 '- fast_check.py: 304 13:00, 14:30 / 16:30, 18:45, named. spacing_check.py: 212 + 215 with 304 (above). double_check.py: none. village_check.py: none thin. simplify_check.py: LIMIT 0; number changes only on 218 + 221 (through), 212 + 215 and 33 + 6 (switching, each saves a bus) and on three one-bus lines of four rows (207 Kolová + 208 Chotíkov, 218 Nadlesí + 215, 5 + 3 Hlavno).', '']
o = [z.replace(' (School run)', '') for z in o]
open(os.path.join(ROOT, 'method-check-2026-12-28.md'), 'w', encoding='utf-8').write('\n'.join(o))
with open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['licence1', 'trip1', 'licence2', 'trip2', 'place', 'arrival', 'departure', 'typed or dropped', 'where / why']); w.writerows(LINKS)
print('written; totals line:', o[4])
