"""method-check-2026-12-22.md: per public line the real trips of 12:00-20:00, what is typed, what is left off and why, buses draft -> now. Numbers from data/derived (run scripts/run.py first),
the draft from _snapshots/olk-2026-12-22; the reasons are written here. Also data/derived/method_table.json (the table of the report)."""
import collections, json, os, re, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json'); D = lib.load('compare.json'); CV = lib.load('schedule.json')['_coverage']
A = {k: v for k, v in json.load(open(os.path.join(PIPE, '_snapshots', 'olk-2026-12-22', 'prerovsko', 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}
hm = lambda m: f'{m // 60}:{m % 60:02d}'; IN = lambda m: 720 <= m < 1200
FOLD = {'925101': ['925111'], '926002': ['926005'], '926003': ['926013', '926007'], '926004': ['926007'], '926008': ['926007'], '519': ['520'], '520': ['519'], '536': ['535'], '535': ['536']}
WHY = {
 '925101': 'Two ends past the hospital, each every 60: Kozlovice 6 / 6 real from and to Předmostí, the gate 7 / 9, and half an hour apart on the common road. One of them every 30 with a branch would give Kozlovice twice the real number. The Kozlovice row leaves 2 minutes early (:32 for :34), which gives the bus its turn in Předmostí; the real one has 0 minutes. A joint line of 1 and 8 (the real buses change between them at the gate and in Předmostí about seven times an afternoon) was tried on paper: with 2 buses the 1 and the 8 leave within 9 minutes of each other every hour, spread out it needs 3; so they stay apart and the card of 8 names the change.',
 '925108': 'Three real trips out and four back, but the gate has 14 real departures with line 1 (10 + 4): every 80 (6) with the 8 of 101 nemocnice gives 14; every 120 would give 12. The same one bus.',
 '925102': 'Real 15 / 16 at Vinary, 18 / 17 with line 12, which has a card of its own: two lines every 60, half an hour apart at Vinary, one bus each (16 / 16, with 112 20 / 20). The table above counts 17 towards Vinary, because one bus is still on the road at 12:00. Strojírny, the end of four real trips each way, then has 8. The other bus leaves the bus station at :08: the real ones leave at :05 four times, and 112 leaves there for Vinary between :14 and :19 every second hour.',
 '925112': 'Real 3 / 2 between 17:55 and 20:00, an evening line, and the only one that joins Lověšice and Újezdec with Předmostí and Vinary. Every 120 with one bus lies on the real 17:55, 18:53 and 19:53; the three real minutes with the 18:55 and 19:48 typed every 480 would need two buses for a line that runs two hours a day.',
 '925103': 'Real 10 / 10: every 80 twice, 40 minutes apart, gives 12 / 12 at Lověšice and 6 / 6 at Henčlov (real 5 / 5), 2 buses. Every 40 to the bus station would do with one bus, but Henčlov needs its own.',
 '925104': 'Real 14 / 15, every 30 on the real minutes; Kopaniny leaves 2 minutes later (:02 for :00), as the real bus turns there in 0 minutes. The way back takes the road of the 16:00, which has one stop more (Kopaniny, ZTŠ) and the same 20 minutes.',
 '925105': 'Real 23 loops and 3 from Dluhonice: every 15 on the real minutes, 3 buses. 115 out, 105 back: line 15 only runs to Dluhonice and line 5 only from there, one bus each time (12:22 -> 12:27, 14:22 -> 14:27, 18:52 -> 18:57, the same operator, nobody else there), so one line of two rows, exact.',
 '925106': 'Real 6 / 6, every 30 between 13:00 and 15:51: every 80 is the plain interval that gives six each way. Every 30 on the real minutes (16 / 16, the same bus) is under To check. The way back is the road by Palackého of two of the six real trips, because Kopaniny – Palackého needs the six more than the road by the bridges, where 514 and 516 run.',
 '925107': 'Real 5 / 6, but Čekyně and Žeravice, sídliště have 14 and 8 buses towards Přerov with 510 and two trips of 513: every 60 gives them, with the same bus as every 80, and it lies within 10 minutes of nearly all real minutes.',
 '926001': 'Real 8 / 7, every 60 on the real minutes, one bus.',
 '926002': 'Real 5 / 6 between Lhotka, the bus station and Zbrašov with the three trips of line 5, which are this bus on its way back (Lhotka 14:40, 16:00, 18:34, 0 minutes): every 80 gives 6 / 6. The trip to Valšovice is left to 539.',
 '926003': 'Real 5 / 5 to Slavíč. Every 90 would be enough there, but Schäfer has 9 real departures and 7 arrivals over all town lines (timetable from 1 January 2027); every 60 to Schäfer gives them with the same bus, so line 7 needs none.',
 '926004': 'Real 4 / 5 between the bus station and the home, with 7 and the 13:40 of 8 about 8 / 7; from 16:30 the real bus is hourly at :30. An hour apart at the home and the bus station, one bus, as before; now it turns at Schäfer and Studentská in turn, because Schäfer – Nová ulice has 4 / 4 real buses (13:18, 14:07, 14:25, 14:45; 13:07, 13:51, 14:41, 16:02) and Studentská 2 / 2. Four rows, every 120, each on the road of a real trip: Schäfer – home by Struhlovsko (the 14:25), home – Studentská straight (the 11:47), Studentská – home (the 12:15), home – Schäfer by Struhlovsko (the 12:47); 108 of 120 minutes, turns of 2 to 5. Schäfer leaves a minute before the real 14:25, so that the bus is 3 minutes ahead of 535 to Nejdek at the bus station, as in reality. Struhlovsko then has 12 buses from Nová ulice for the real 10, and 16 towards the bus station for 10. The bus to the CTP gates: one real trip out (13:18 as 4, on as 3 at 13:33 in the same minute) and one back, a shift trip; a line of its own on the real minutes. The number changes on the way because the real one does; apart it would need an empty run for each.',
 '926008': 'Real 2 / 2 and the 13:40 to the home, and four trips of line 7 that join the home with Hřbitovní, Komenského and the hospital: every 120 (4 / 4) stands for both, within 3 minutes of the four real ones, the same bus as on the exact minutes.',
 '403': 'Real 4 / 4 the whole way, and one more bus a direction on parts of it: Prostějov – Kralice, hřbitov – Biskupice (the 16:10, on to Tovačov) and Luková – Přerov (511 at 15:34). Every 90 (5 / 5) with 2 buses; the slowest real times (65 and 70 minutes) fit with 20 minutes to spare. The 16:10 has no slot of its own: one trip, and each of its stops has another bus. Biskupice, hřbitov, Klopotovice, Ivaň, rozcestí and Tovačov, Prostějovská are on 404, 404 Biskupice and 405 (Prostějovsko); the one real bus back on that road is a 405 (16:08 from Tovačov).',
 '501': 'Real 6 out, 9 back at Kojetín, 7 back at Troubky. Every 60 needs the same 2 buses as every 80 and gives Troubky its seven. Towards Tovačov Kojetín and Oplocany have one bus more in reality (9), as three trips (14:00, 15:25, 18:36) end there and only six come back: both ways are typed at one rate, and the ninth is left off. Přerov :21 and Kojetín :24, 4 minutes before the closest fit: at :25 the bus left Tovačov for Annín in the same minute as 405 Bedihošť (Prostějovsko) at 12:48, 15:48 and 18:48, where the real ones are 40 minutes apart or more.',
 '502': 'Real 6 / 5: every 80 gives 6 / 6, one bus. Every 60 would need two.',
 '503': 'Real 6 / 6, and 7 / 7 at Šišma, Bezuchov and Oprostovice with the school round of 523: every 60 needs the same 2 buses as every 80 and gives them.',
 '510': 'Real 6 / 6 at Penčičky and one more each way of 513 in the evening: every 60 (8), one bus; every 80 would leave Penčice with six for seven.',
 '511': 'Real 6 / 6 on the road by Dluhonice and Císařov: a bus every 80 minutes to Brodek, one bus, with time for the slowest real trip (the 14:45, 42 minutes) and at least 6 minutes from the buses to Krčmaň. Every second one goes by Předmostí, hřbitov (the road of the 13:50, 37 minutes to Brodek): four rows every 160, the same bus. So Předmostí – Dluhonice has 2 or 3 buses for the real 2 (13:50 of 511, 19:18 of evening line 11). Majetín and Krčmaň 3 / 3: exact, one bus; the two trips out by Luková keep that road. The 15:28 from Brodek by Luková and Předmostí is left off: a second bus leaves Brodek, škola in the same minute, and Luková and Rokytnice have a fifth bus of 403.',
 '512': 'Real 3 / 3 from 11:50 to 17:55: exact.',
 '513': 'Real 6 / 7 at Nelešovice: every 80 lies 3 minutes from the real buses on average, one bus. Every 60 would need two. Both ways by Předmostí, hřbitov, where three real buses back and one out call. The seventh (Lipňany 12:15) is the school round Lipňany – Žeravice.',
 '514': 'Real 3 / 5: every 90 gives 5 / 5, one bus; every 120 would give four back.',
 '515': 'Real 6 / 5 at Buk, five each way to Velký Újezd, two of them on to Kozlov. Grymov has 7 / 6 with 518: every 90 to Velký Újezd and the two Kozlov trips exact give 7 / 7, 2 buses, the same as all trips exact, which leaves Grymov with 5 / 5. Kozlov back by Svrčov, which has only this bus.',
 '516': 'Real 7 / 6: every 60 (8) and every 80 (6) both need 2 buses.',
 '518': 'Real 5 / 4: every 90, one bus.',
 '522': 'Real 4 / 3 the whole way, 4 / 4 at Hlinsko, 5 / 5 between Lhota and Týn and one more with 944, 7 / 6 in Týn. Every 120 the whole way with one bus, and a short line Lipník – Týn – Lhota every 80 with another: 10 / 10 at Týn, 4 / 4 at Hlinsko, where 944 has 6 / 6. One line every 80 by the turning loop would need the same 2 buses and leave Týn with six.',
 '523': 'Real 3 / 3: exact, all to Prusinky. The school round to Oprostovice lies on 503.',
 '941': 'Real 9 / 8, 7 / 7 to Bystřice. Every 60 (8) with 943 and 943 Turovice gives 14 / 14 between Přerov and Dřevohostice against 14 / 12 real. Every 40 would need the same 2 buses and give 12.',
 '942': 'Real 4 / 5 with the round by Říkovice: every 120 (4 / 4) and that round, two buses. The minutes are chosen with the Zlínský half (Přerov on the even hours, every 120): from Přerov ours leaves 28 minutes after theirs, from Kostelec 31 minutes after. A passenger between Přerov and Kostelec waits 34 minutes on average, 38 in reality. The price: the real 17:05 and 19:05 from Karlovice are 45 minutes from a slot. At :05 ours ran ten minutes before the bus from Holešov, and Přestavlky – Horní Moštěnice waited 49 minutes instead of 35 (real 42). Říkovice has one bus a day (13:28, back 14:05 the short way): a line of its own, two rows, exact.',
 '943': 'Real 5 / 4 between Dřevohostice and Všechovice, counting the 11:40 from Přerov and the 19:00 from Dřevohostice, whose way back is after 20:00 (20:30 from Všechovice): a bus every two hours (4 / 4), one bus. Out the real buses take two roads: the 11:40 and the 13:40 call at Beňov, Prusy, the 14:50 and the 16:05 do not. So four rows every 240 with the same bus: out in turn as the 13:40 (63 minutes, by Podolí and Prusy) and as the 14:50 (58 minutes). With the slowest real way back (55 minutes) twice, 2 minutes are left at every turn; the road of the 16:05 (60 minutes, by the village green of Nahošovice) would be a minute too long. Every 90 would need two buses. Turovice 1 / 1 and the round to Dřevohostice 12:05 / 12:55: 2 / 2, exact, one bus, both ways by Podolí and the green of Nahošovice.',
 '940': 'Vlkoš 6 / 6, 8 / 8 at Bochoř with the whole line: every 90 (6 / 6 here, as 12:00 and 19:30 are slots). The whole line 2 / 2: exact. Kojetín – Stříbrnice 4 / 4 besides: every 120. The school shuttle Kojetín – Chropyně 2 / 2: exact.',
 '517': 'Real 4 / 3: every 120 (4 / 4), one bus.',
 '519': "Lipník – Dolní Újezd has 5 real buses here (3 of 519, 2 of 520) besides the two rings of 520, and 4 back: every 60 (8) lies within 10 minutes of all but one of them, with the same bus as every 90 (5), which would be 16 minutes off on average; it is under To check. Slavkov 3 / 3: exact. The draft's joint lines 519 + 520 and 517 + 520 are gone: the bus stations are hubs where any bus can be the next one, and the joint lines strung together leftovers.",
 '520': 'Two rings: three real buses straight back by Loučka, two on by Bohuslávky and Dolní Újezd. Three or fewer on each, so exact, every 480, one bus each; Podhoří and Jezernice keep their buses to Dolní Újezd. The three trips that only join Lipník and Dolní Újezd are on 519.',
 '521': 'Real 1 / 1: exact. Not folded: it is the only bus typed from Podhoří towards Jezernice.',
 '524': 'Real 1 / 1: exact; stadion Míru, Bratrská, u kláštera and sídliště Zahradní have no other bus.',
 '944': 'Real 6 / 6 at Horní Nětčice and Soběchleby (short and long trips together): every 80, 2 buses. Bystřice gets 6 / 6 for 3 / 3: the same buses reach it.',
 '531': 'Real 4 / 4, 90 to 95 minutes apart from 13:30 to 16:35: every 90 (5 / 5), one bus, 8 minutes off on average; every 120 (4 / 4, the same bus) would be 23 minutes off and is under To check.',
 '532': 'Real 4 / 4: every 90 (5 / 5), one bus, 11 minutes off on average; every 120 (the same bus) would be 22 minutes off and is under To check. Radíkov :22 leaves time for the slowest real trip out (35 minutes).',
 '533': 'Boškov 5 / 4 with the short trips from Potštát, Kyžlířov 5 / 2, Luboměř pod Strážnou 3 / 2: every 120 to each end, one bus each. From Luboměř back by Potštát, the road of the real 5:28, because the villages have no other bus to the town. The slowest real times fit: 40 minutes to Boškov; to Luboměř the 12:35 takes 63, but 12 of them are a stand at Potštát, so 51 of running, 3 minutes before the slot at :12.',
 '534': 'Real 5 / 4, but Střítež has 7 buses from Hranice with two trips of 928, which run past the village here: every 60 (8), as every 80 gives six. Seven of the nine real trips are on :50 and :20, one bus.',
 '535': 'The day has 21 trips in this time, eleven of them short ones around Hustopeče, Milotice and Bělotín. Hranice – Vysoká 3 / 3 and short trips, Nejdek 4 / 3: every 120 each. Poruba has 7 real calls: 536 calls there on the way out and this line on the way back (Vysoká – Poruba as the real 16:20, Poruba – Hustopeče as the 14:25), 4 / 4, no bus more. Trips 19, 22, 39 and 40 run only in even weeks and are not counted.',
 '536': 'Real 4 / 4 from and to Hranice: every 120 by the longest real road (the 17:05 out, the 18:05 back) serves Hluzov 4 / 4 (real 3 / 3) and Poruba on the way out, one bus, 108 minutes of running in 120. The school bus Skalička – Milotice (13:20, 14:15) is a line of its own: with it Černotín has its five each way.',
 '537': 'Real 4 / 3 with Hranice; at Rouské six towards Všechovice, counting the 11:50 from Hranice and a school trip of 5 minutes, and four back: every 80 (6 / 6) to Provodovice, one bus, on the real 15:15, 15:55 and 17:15. Every 120 would give Rouské four.',
 '538': 'Real 4 / 5: every 90, one bus.',
 '539': 'Real 6 / 6, and 6 / 7 at Valšovice with the one trip of town line 2: together every 60 (8), as every 80 gives six; 2 buses either way. Two real trips go by Býškovice, DESTA (15:55, back 12:55): one of the two lines runs that road, so Soběchleby and Býškovice keep their direct bus. All real buses but one are within 10 minutes of a slot.',
 '928': 'Real 7 / 6 in Partutovice, 5 / 4 to Spálov: together every 60, 2 buses, one line by each of the two real roads (Luboměř pod Strážnou has two real buses out of this line). Every 80 with one bus would give six.',
 '929': 'Only the trips of licence 920929. Hranice – Odry 1 / 1 and Odry – Polom 3 / 2, exact; the two trips to Polom that start in Bělotín start in Odry, so that both rows have three. Two buses.',
 '949': 'Real 6 / 4 at Skalička: every 90, one bus.',
 '950': 'Real 4 / 3 from and to Hranice, 4 / 3 at Bystřice: every 120, one bus.',
 '920930': 'Přerov – Opava 1 / 1 and Přerov – Hranice 2 / 2: exact. The Hranice line has a third round (11:00 and 12:20), because the real 12:20 from Hranice is the 10:50 from Opava, a second departure there; it needs no bus more. Two real buses can do it all if one runs on in Přerov from the short to the long trip (15:05, 15:25); typed apart the two lines need three.'}
RS = [  # settle_check: line that is short, settlement, "to|from hub", reason
 ('943', r'', r'', 'The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back'),
 ('950', r'', r'to Býškovice|from Všechovice', 'One trip from Hranice goes by Všechovice (12:40); the others come straight from Opatovice'),
 ('941', r'Nahošovice', r'', 'Two buses leave Přerov at 13:40 and 13:45, here one'),
 ('940', r'Kojetín|Křenovice|Stříbrnice', r'', 'The 11:55 from Kojetín, still on the road at 12:00'),
 ('942', r'', r'', 'Two of the four buses to Holešov (771942, Zlínský kraj) go by Količín; Kroměřížsko types them on the road of the other two'),
 ('351', r'', r'', '351 (Olomoucko): the 11:50 from Olomouc, still on the road at 12:00'),
 ('345', r'', r'', '345 (Olomoucko): the 11:50 from Hranice, still on the road at 12:00'),
 ('346', r'Nelešovice', r'', 'Two trips of 346 go by Nelešovice (12:05 and 15:00 from Olomouc); Olomoucko types the line on its other road'),
 ('346', r'', r'', '346 (Olomoucko): nine real buses, eight typed with 364 + 346'),
 ('403', r'Hrdibořice|Vrahovice', r'', 'Only the 16:10 of 403 goes from there to Tovačov: one trip, no slot of its own'),
 ('403', r'', r'Vrahovice', 'Only the 16:10 of 403 comes from there: one trip, no slot of its own'),
 ('403', r'', r'', 'The 16:10 of 403 has no slot of its own; 404, 404 Biskupice and 405 (Prostějovsko) go the same way to Tovačov'),
 ('932', r'', r'', 'One trip of 932 (Prostějovsko) goes by Ivaň to Tovačov (there at 16:40); it has no slot on that page'),
 ('500', r'', r'', '500 (Olomoucko): ten real buses, nine typed'),
 ('412', r'', r'', 'Only the counting: 412 (Prostějovsko, every 80) calls at both Vrahovice stops, and then at Prostějov, Trpínky, so the tool does not count its slots'),
 ('348', r'', r'', '348 (Olomoucko): three real buses, two typed'),
 ('920930', r'Oldřichov', r'', 'The 10:50 from Opava is the only trip that calls there'),
 ('920930', r'Bělotín', r'', 'The 10:50 from Opava is in Bělotín at 12:00, just over the edge; its ride from Hranice on is typed'),
 ('501', r'', r'', 'Three buses end in Tovačov one way only (14:00, 15:25, 18:36): nine out, six back'),
 ('512', r'', r'', 'The 11:10 from Olomouc, still on the road at 12:00'),
 ('511', r'Majetín|Krčmaň', r'', 'The 11:30 from Přerov, still on the road at 12:00'),
 ('513', r'Lipňany', r'', 'The last bus back starts there (19:15)'),
 ('513', r'', r'to Tršice', 'The last bus out goes on to Tršice (18:45)'),
 ('513', r'', r'from Tršice', 'The last bus back comes from Lipňany by Tršice (19:15)'),
 ('510', r'', r'', 'The last bus goes on to Lipňany (18:40)'),
 ('515', r'Kozlov', r'', 'The 11:35 from Přerov, still on the road at 12:00'),
 ('515', r'Radvanice', r'from Přerov', 'One trip goes only to Buk, by Radvanice (14:35)'),
 ('515', r'Radvanice', r'', 'One trip comes back by Radvanice (16:05)'),
 ('515', r'Sobíšky|Zábeštní Lhota', r'', 'One trip goes on from there to Velký Újezd (18:40)'),
 ('518', r'', r'(to Lipník|from Prosenice)', 'One trip goes by Grymov, Prosenice and Osek (13:45)'),
 ('518', r'', r'(from Lipník|to Prosenice)', 'One trip goes by Osek, Prosenice and Grymov (14:50)'),
 ('519', r'', r'', 'The 12:05 serves Dolní Újezd and Slavkov on one trip'),
 ('520', r'Trnávka', r'', 'Three trips of 520 go by Trnávka (14:12, 14:18, 16:33); 519 has their slots, by Loučka, and 345 (Olomoucko) stops at Trnávka all afternoon'),
 ('520', r'', r'', 'One trip runs the ring the other way round (15:30 from Dolní Újezd)'),
 ('522', r'', r'', 'The 11:30 from Přerov, still on the road at 12:00'),
 ('532', r'', r'', 'One trip goes straight by Velká (14:18)'),
 ('539', r'', r'', 'One trip goes by Opatovice (14:45)'),
 ('503', r'Podolí', r'to Soběchleby', 'One trip goes out by Podolí (17:15)'),
 ('503', r'Podolí', r'from Soběchleby', 'One trip comes back by Podolí (16:00)'),
 ('503', r'', r'', 'One trip comes back by Sušice and Radslavice (18:15)'),
 ('944', r'', r'to Soběchleby', 'One trip goes out by Týn (14:10)'),
 ('944', r'', r'from Soběchleby', 'One trip comes back by Týn (15:02)'),
 ('926002', r'Schäfer', r'', 'One trip of line 2 starts at Schäfer (15:06); line 3 runs from there to the bus station every hour'),
 ('926013', r'', r'', 'One trip, the 13:28 from Slavíč as line 13, comes back by the hospital and Nová ulice; line 3 has its slot, by pošta'),
 ('250', r'', r'', '250 (Kroměřížsko) has fewer slots there than real buses; our 942 does not run there'),
 ('926002', r'', r'', 'One trip starts at Valšovice (13:06)'),
 ('925111', r'', r'', 'Evening line 11 has one trip each way before 20:00 (19:18 and 19:35); the stops are on 101, 104, 105, 510 and 511'),
]
CALLS = {'Hustopeče n.Bečvou': 'four of them are five-minute rides between the square and Poruba or Vysoká (12:10, 12:50, 12:55, 16:55)', 'Ivaň': 'the 16:10 of 403', 'Jezernice': 'the 15:30 from Dolní Újezd, the other way round, and the 11:50 of 345 from Hranice; a slot of 930 at 12:00 counts one more',
         'Kojetín - Kovalovice': 'the 11:55 from Kojetín', 'Kokory': 'the 11:50 of 351 from Olomouc', 'Krčmaň': 'the 11:50 of 351 from Olomouc', 'Majetín': 'the 11:50 of 351 from Olomouc and the 11:30 of 511 from Přerov',
         'Nelešovice': 'two trips of 346 (Olomoucko) and the school round of 513, Lipňany 12:15 – Žeravice', 'Radkova Lhota': 'the 19:00, whose way back is after 20:00', 'Radkova Lhota - Lhotsko': 'the 19:00, whose way back is after 20:00', 'Radkovy': 'the 19:00, whose way back is after 20:00'}
FAM = {'364': '346', '925115': '925105', '721308': '308'}
def settle():
    import subprocess
    t = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(PIPE, 'registers', 'PLK', 'settle_check.py'), '--min', '1', 'olomoucko', 'prostejovsko', 'prerovsko', 'sumpersko-jesenicko', 'zabrezsko', 'kromerizsko'], capture_output=True, text=True, cwd=PIPE).stdout
    open(os.path.join(ROOT, 'audit-settle.txt'), 'w', encoding='utf-8').write(t)
    TT = lib.load('trips.json'); mine = {f"{L}/{x['sp']}" for L, tr in TT.items() for x in tr}; names = {s['name']: L for L in S for s in S[L]['sim']}
    g = collections.OrderedDict(); none = []; n = 0; calls = []
    for l in t.splitlines():
        c = re.match(r'  (.+?): (\d+) -> (\d+)$', l)
        if c and c[1] in CALLS: calls.append(f'{c[1]} {c[2]} → {c[3]}: {CALLS[c[1]]}')
        m = re.match(r'(.+?) (to|from) (.+?): (\d+) -> (\d+) \| real (.*?) \| typed (.*)', l)
        if not m: continue
        z, d, h, a, b, r, y = m.groups(); lab = re.findall(r'\d+:\d\d ((\S+)/\d+)', r)
        if not any(x in mine for x, _ in lab): continue
        n += 1; R = collections.Counter(FAM.get(q, q) for _, q in lab); Y = collections.Counter()
        for q in re.findall(r'\d+:\d\d ((?:(?!\d+:\d\d).)+)', y.strip()): q = names.get(q.strip()) or q.split()[0]; Y[FAM.get(q, q)] += 1
        why = []
        for q in R:
            if R[q] <= Y[q]: continue
            w = next((w for L, zr, hr, w in RS if L == q and re.search(zr, z) and re.search(hr, f'{d} {h}')), None)
            if w is None: none.append(f'{q} {R[q]}/{Y[q]}: {l[:200]}')
            elif w not in why: why.append(w)
        if not why: none.append(l[:200])
        g.setdefault((z, tuple(why)), []).append(f'{d} {h} {a} → {b}')
    SETTLE.update(rows=n, none=none)
    return ['Fewer calls than in reality, both directions together: ' + '; '.join(calls) + '.', ''] + [f"- {z}: {'; '.join(v)}. {'. '.join(w)}." for (z, w), v in g.items()]
SETTLE = {}
def legs(L, src):
    o = []
    for M in [L] + FOLD.get(L, []):
        for y in src.get(M, {}).get('sim', []):
            prev = None
            for g in y['legs']:
                q = g.get('real') or []
                if g.get('untimed'):
                    if prev is None or len(g['stops']) <= 2: prev = None; continue
                    q = [(m + prev[1]) % y['every'] for m in prev[0]]
                o.append((y['every'], g['stops'], g['rt'], q, g['lines'])); prev = (q, g['rt'])
    return o
R = {L: [([lib.AL(lib.nm(z)) for z in t['stops']], t['times']) for t in tr] for L, tr in T.items()}
def off(st, i, ls, rt):
    d = [tm[s.index(st[i], s.index(st[0]))] - tm[s.index(st[0])] for l in ls for s, tm in R.get(l, []) if st[0] in s and st[i] in s[s.index(st[0]):]]
    return round(statistics.median(d)) if d else round(rt * i / max(1, len(st) - 1))
def busiest(L):
    trs = [t for M in [L] + FOLD.get(L, []) for t in R.get(M, [])]; own = R[L]; G = legs(L, S)
    rc = lambda a, b, X: sum(1 for s, tm in X if a in s and b in s[s.index(a) + 1:] and IN(tm[s.index(a)]))
    tc = lambda a, b: sum(1 for P, st, rt, q, ls in G if a in st and b in st[st.index(a) + 1:] for m in q for d in range((m + off(st, st.index(a), ls, rt)) % P, 1440, P) if IN(d))
    pairs = {(a, b) for s, tm in own for a, b, m in zip(s, s[1:], tm) if IN(m) and a != b}; best = None
    for a, b in sorted(pairs):
        ab, ba = rc(a, b, own), rc(b, a, own)
        if best is None or (min(ab, ba), ab + ba) > best[0]: best = ((min(ab, ba), ab + ba), a, b)
    if best is None: return None
    a, b = best[1:]; x = rc(a, b, trs), rc(b, a, trs); t = tc(a, b), tc(b, a)
    return dict(a=a, b=b, own=(rc(a, b, own), rc(b, a, own)), real=x, typed=t)
nm = lambda s: s.split(', ')[-1] if s.split(', ')[0] in ('Přerov', 'Hranice', 'Lipník nad Bečvou') else s.replace(', autobusová stanice', '')
def slots(P, q): return ' '.join(hm(d) for r in q for d in ([r] if P == 480 and IN(r) else [r + 480 * k for k in range(3) if IN(r + 480 * k)] if P == 480 else range(r, 1440, P)) if IN(d)) or ' '.join(hm(r) for r in q)
n0, n1 = sum(len(x['sim']) for x in A.values()), sum(len(x['sim']) for x in S.values()); r0, r1 = (sum(len(s['legs']) for x in X.values() for s in x['sim']) for X in (A, S)); b0, b1 = (sum(s['need'] for x in X.values() for s in x['sim']) for X in (A, S))
ev = lambda X: collections.Counter(s['every'] for x in X.values() for s in x['sim'])
W = ['# Method check, Přerovsko, 22 Dec 2026', '', 'Timetable of Tue 15 Dec 2026 (JDF export of 11 Dec 2026). The draft of 12 Dec followed single buses through their afternoon; every line is redesigned as plain lines by the rules of 22 Dec 2026, two rows each, four where the real buses use two roads or two ends '
     '(BRIEF.md of the kraj). Real trips are those of 12:00–20:00.', '', '## Summary', '',
     f'- 59 public lines, {len(S)} with a card, {len(lib.CONFIG["unmodelled"])} left out with a reason. Simutrans lines {n0} → {n1}, rows {r0} → {r1}, buses {b0} → {b1}.',
     '- Intervals: ' + ', '.join(f'every {k}: {ev(A).get(k, 0)} → {ev(S).get(k, 0)}' for k in sorted(set(ev(A)) | set(ev(S)))) + '.',
     '- simplify_check: LIMIT 0 (before 9), two lines change number (115 + 105 Dluhonice, MHD Hranice 4 + 3 CTP); STOPS: only the ones with a reason, and two stops spelled better. thin_both: three artefacts, below. village_check: no thin village. settle_check with the four other sheets of the kraj and Kroměřížsko: every row with a trip of this page has a reason, below.',
     '- Bus counts follow a bus round the typed slots with the running time of a real trip and at least 2 minutes at every turn. scripts/slow_check.py holds the slowest real trip against the next slot; the few that would miss it are named below.',
     f'- Coverage: {CV["served"]} afternoon stops, {CV["here"]} on a typed line, {len(CV["uncovered"])} with a reason (config.json).', '',
     '## How the form was chosen', '',
     '- 4 or more real trips each way on the road, short ones counted in: the plain interval nearest to the real number and not below it, held against every village of the road in both directions, with '
     'all lines of the page together. Where a village needs the shorter one, the entry below names it (501, 503, 107, 108, 403, 510, 515, 534, 537, 539, MHD Hranice 3).',
     '- 519, 531 and 532 are one step denser than the count, because the real buses keep that rhythm and the bus is the same; the longer interval is under To check. 106 follows the count, with every 30 under To check.',
     '- 3 or fewer, school and shift trips: the real minutes, every 480. Exceptions, where the short trips or a folded line bring the road to 4 or more, or the exact form cannot be balanced: 108, 514, 517, 522, 535, 536, 943, 950, MHD Hranice 8.',
     '- `scripts/oneway_check.py` holds every pair of neighbouring stops against the real trips in each direction on its own; what it still lists is below.', '',
     '## Reader', '', '- 535 trips 19, 22, 39, 40 and 537 trips 16, 21 run only in even weeks (time code 6); 15 Dec 2026 is in an odd week (51). The shared reader dropped the code and counted them; the local 02_timetable.py leaves them out. '
     'That code 5 means odd and 6 even weeks: the export cancels trips with code 5 on 31 Dec 2025 (week 1) and 31 Dec 2026 (week 53), and trips with code 6 on 31 Dec 2027 (week 52).',
     '- MHD Hranice: the regular versions are read, not the detour with the same dates. 940: the detour version in Kojetín, valid to 30 June 2027.', '',
     '## Busiest stretch of every line', '', 'Real and typed departures 12:00–20:00 there and back. Lines folded into the card are counted with it (111, 5, 13, 6, 7; 519 and 520; 535 and 536).', '',
     '| Line | Simutrans lines | Stretch | Real | Typed | Buses draft → now |', '|---|---|---|---|---|---|']
TAB = []
for L in S:
    z = busiest(L); a = sum(s['need'] for s in A.get(L, {}).get('sim', [])); b = sum(s['need'] for s in S[L]['sim'])
    if not S[L]['sim'] or z is None: continue
    TAB.append(dict(L=L, sims=[(s['name'], s['every'], s['need'], [(g['fr'], g['to'], [hm(r) for r in g['real']], g['set'], g['rt']) for g in s['legs']]) for s in S[L]['sim']], z=z, before=a, now=b))
    W.append(f"| {L} | " + ', '.join(f"{s['name']} e{s['every']}" for s in S[L]['sim']) + f" | {nm(z['a'])} – {nm(z['b'])} | {z['real'][0]} / {z['real'][1]} | {z['typed'][0]} / {z['typed'][1]} | {a} → {b} |")
json.dump(TAB, open(lib.dpath('method_table.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
W += ['', '## What the checks still list', '',
 '- thin_both 520 (Dolní Újezd ⇄ Lipník): the trips of 520 there are on 519, every hour. 535 (Poruba ⇄ the crossroads): 536 calls at Poruba and goes straight to the square. 928 (Střítež, the crossroads ⇄ the school): a detour of two trips into the village, which 534 serves every hour.',
 '- oneway_check, two or more buses short in one direction: Hranice, Nová ulice (16 and 17 of 19: the trips of line 7); also under To check; Komenského → Hřbitovní (6 of 8, line 7; MHD Hranice 8 joins '
 'both with the home more often than in reality); Osecká-škola → Lipník bus station (5 of 7: a one-stop school trip and a 520); sokolovna → most Míru in Přerov (0 of 4: 106 takes the road by Palackého of its other real trips). '
 'The rest are pairs of stops only a variant joins, where each stop has its bus: Trnávka (345); Čechův kříž; Milotice – Teplice direct; Střítež – Olšovec; Šišma – Pavlovice, hřbitov.',
 '- slow_check: 501 out (the real 14:30, 63 minutes, reaches Kojetín in the minute of the next slot), 515 (the 14:50 out and the 16:05 back; the 63 minutes are the Kozlov bus with its stand), 943 (listed on the row of the 14:50 only; the 13:40 of 63 minutes has a row of its own), 949 (45 out and 50 back: a round of 90 in 90, a second bus would be needed), 522 (62 minutes are the road by the turning loop, which 522 Lhota runs), 102 strojírny (the 14:15 back goes by Lipnická and stands 6 minutes at the bus station), 533 Luboměř (the 12:35 stands 12 minutes at Potštát; without it 3 minutes are left). One real trip each; the others fit. '
 'MHD Hranice 4 (26 by Struhlovsko), 512, 940 Chropyně and 930 Hranice are listed for a trip of another road or row, with more than an hour to spare.',
 '- double_check: five slots in eight hours, in Přerov against 104 and the quarter-hourly 105, in Hranice MHD Hranice 1 with 539 Býškovice at 15:23 and 19:23. spacing_check with Olomoucko, Prostějovsko, Zábřežsko, Kroměřížsko, Valašsko, Novojičínsko and Opavsko (their files of the evening of 22 Dec): no pair to move. '
 'Against the final Kroměřížsko lines of 940, 941, 942 and 950 no slot of ours leaves within 2 minutes of theirs on a common road.',
 '- path_check: 106 14:12 and 518 14:50 are slots whose real trip takes another road, as the cards say; the real 17:10 of 522 also calls at the turning loop in Týn, which 522 Lhota serves here. branch_check: 511 (the Krčmaň trips pass Císařov), 522 Lhota (longer trips pass Týn), 533 Luboměř (the 14:35 goes on to Boškov).',
 '- step4 and passing_check count exact hits, so they flag the interval rows as a matter of course: bent minutes are the form chosen here. audit-typed.txt gives for each row how many real trips lie within 3, 10 and 20 minutes.',
 '- audit-typed.txt, minutes on the every-480 rows with no real trip in the same minute: 523 (the bus starts at Prusinky, 5 minutes before the cemetery), 943 Turovice (the round 12:05 / 12:55 turns at Dřevohostice), 519 Slavkov (starts at konečná, 5 minutes before osada; back 2 minutes later for the turn), '
 '940 Chropyně (14:23 for 14:22 to the square), 536 Skalička (the way back runs 4 minutes past Ústí), 929 Polom and 930 Hranice (above).', '',
 '## Settlements and directions (settle_check)', '', 'registers/PLK/settle_check.py --min 1 over olomoucko, prostejovsko, prerovsko, sumpersko-jesenicko, zabrezsko and kromerizsko (all rows in audit-settle.txt): every settlement, hub and direction with fewer typed than real buses in which a trip of this page is counted, with the reason. Where a neighbour only adds to the count, the neighbour is named.', ''] + settle() + ['',
 '## One bus over two lines', '',
 '- Kept: 15 → 5 at Dluhonice (three times an afternoon, 5 minutes, nobody else there); 4 → 3 to the CTP gates (one shift trip whose second half has no other town bus). 2 → 5 at Lhotka is one line now, line 2.',
 '- Not joined: 1 ⇄ 8 (see 925101); 517 → 520 and 520 → 517 at Lipník (14:00 → 14:05, 15:55 → 15:57, 14:25 → 14:50; a bus station where 345, 518 and 522 arrive too); 102 → 112 (the evening form of the same buses).',
 '- Across pages, named on the card here in one sentence and typed nowhere extra: 346 → 510 at Tršice (12:45 → 12:45, 14:05 → 14:05, both ARRIVA), 345 → 518 at Lipník (16:00 → 16:00, 18:10 → 18:10, both ARRIVA), 500 → 501 at Tovačov (16:15 → 16:15, both VOJTILA).', '',
 '## Line by line', '']
for L in S:
    r = D['real'][L]
    W += [f'### {L}', '', WHY.get(L, 'On the card of 105.' if L == '925115' else ''), '']
    if A.get(L, {}).get('sim'): W.append('- Draft: ' + ', '.join(f"{s['name']} (every {s['every']}, {len(s['legs'])} rows, {s['need']} b)" for s in A[L]['sim']) + '.')
    for s in S[L]['sim']:
        W.append(f"- **{s['name']}**, every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(f"{nm(g['fr'])} → {nm(g['to'])} " + ('untimed' if g['untimed'] else f"{slots(s['every'], g['real'])} ({g['rt']} min, typed {' '.join(map(str, g['set']))})") for g in s['legs']) + '.')
    if r:
        d = [t for t in r if t['off'] is not None]; f = [t for t in r if t['off'] is None or abs(t['off']) > 10]
        W.append(f"- Real trips 12:00–20:00: {len(r)}; within 3 minutes of a slot {sum(abs(t['off']) <= 3 for t in d)}, within 10 {sum(abs(t['off']) <= 10 for t in d)}" + ('; further: ' + '; '.join(f"{hm(t['dep'])} {nm(t['fr'])} → {nm(t['to'])}" + (f" ({abs(t['off'])} min)" if t['off'] is not None else ' (no slot)') for t in f) if f else '') + f". Typed each on its own minutes, with at least 2 minutes to turn, they would need {D['exact'][L]} bus{'es' if D['exact'][L] != 1 else ''}.")
    W.append('')
W += ['## Left out', ''] + [f'- {k}: {v}' for k, v in lib.CONFIG['unmodelled'].items()] + ['', '## Stops with a reason', ''] + [f'- {k}: {v}' for k, v in lib.CONFIG['coverage_exceptions'].items()]
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(W) + '\n')
miss = [L for L in S if S[L]['sim'] and L not in WHY]; print('method check:', len(W), 'lines;', 'reasons missing:', miss, '; settlement rows', SETTLE['rows'], 'without a reason', len(SETTLE['none'])); print('\n'.join(SETTLE['none']))
for t in TAB: print(t['L'], t['z']['a'], '-', t['z']['b'], t['z']['own'], t['z']['real'], t['z']['typed'], t['before'], t['now'])
