"""Writes method-check-2026-12-11.md: the hand-written reading and choice of each line, with the Step 4 figures taken from
data/derived/schedule.json. Rerun after scripts/run.py --audits."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); D = os.path.join(ROOT, 'data', 'derived')
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); C = json.load(open(os.path.join(D, 'line_class.json'), encoding='utf-8'))
B = {b['sim']: b for b in json.load(open(os.path.join(D, 'busy.json'), encoding='utf-8'))}; CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))
hm = lambda t: '%d:%02d' % (t // 60, t % 60)
R = {
'141': 'Moved here from Žďársko (73 % of its stops are in okres Svitavy). Every 120, 14:37 / 16:37 and 12:29 / 16:29 exact, two buses. Krásné only out, as the 14:37 and 16:37 run.',
'036': 'Hourly at :05 at both ends all day (whole day 10 of 12 exact each way); from Svitavy 13:05, 14:05, 15:05, 17:05, none at 16:05. Hourly kept at the real rate; the 16:05 slot is the one empty one and makes the Svitavy leg fail Step 4. The only passing pattern is every 120 (2 buses instead of 4): owner check.',
'800': 'Jevíčko :50 is exact seven times a day (7:50 to 17:50); 14:48, 15:55 and 18:53 drift 2 to 5 min. Svitavy :05 exact ten times. The window holds 15:50 against the real 15:55, 5 min off, so the leg reads EMPTY; :53 would pass but hits one trip exactly instead of six, so the real minute stays (Step 4: exact minutes first). Biskupice obecní úřad, Flintor and Zálesí are served only by the 15:03 / 15:14 (and 7:13 / 7:26): own line every 480, 0-minute turn at Zálesí (lay 0, timetable only, a dead end).',
'801': 'Out of Svitavy clean at :12 from the railway station (14:12, 16:12, 17:12, 18:12). Out of Litomyšl no minute repeats: 13:10, 14:10, 14:35, 15:20, 15:35, 16:20, 17:15, 18:40 (8 in, 6 out 13-19). :20 hits 15:20 and 16:20 (and 4:20, 8:20) exactly; 17:20 is 5 min from the 17:15, so the leg reads EMPTY. :17 or :18 would pass with no exact trip. Hourly both ways, 2 buses; read at the bus station because some trips end there.',
'802': '3 trips each way 13-19, gaps of 85 to 130 min; one bus runs all six (15:39 / 15:43, 16:14 / 16:35, 17:07 / 17:08). Every 120 and 90 miss by 29 min or more. Exact every 480 with three slots, 1 bus. Running time 32 min out and 31 back: the road without the railway station stop, so the 16:35 makes the 17:08 as in reality.',
'803': '13:05, 15:15, 17:35 and back 13:25, 15:35, 17:55: one bus, gaps 130 and 140 min. Every 120 fails at 17:15 in the window (20 min). Exact every 480, three slots.',
'804': '14:45, 17:14 and back 15:44, 18:14 (plus 12:49 back and 19:30 out): one bus. Exact every 480, two slots. Every 144 would also pass, within 8 min, but is no interval that reads well.',
'805': 'Svitavy 15:05, 17:05; Česká Třebová 14:10, 16:20, 18:15. Every 120 at 15:05 / 16:20 passes; 14:10 and 18:15 are 10 and 5 min off. Out by Třebovice (only the 12:05 and 15:05 stop there), so Třebovice is on a line. Path check: the 17:05 goes by Opatovec, which 808 serves.',
'808': '4 out, 5 back 13-19, one bus turning at Dětřichov in 1 min. Hourly to 15:01, then 90 and 120 min gaps. Every 90 passes and gives the real number of trips. Passing check EACH WAY (13:35 / 14:01, 18:05 / 18:31): the same road at other minutes, no branch.',
'809': '14:39, 16:19, 17:42 out; 15:27, 16:47, 18:37 back: two buses. Every 180 at 14:39 / 15:27 stands within 10 min of four of the six with one bus; every 120 needs 2 and is 20 to 40 min off on three. The line takes the Radiměř, obecní úřad road; the Banín stops are on 804.',
'811': 'The busiest two hours (14:10-16:10) hold the Čistá short trips, so the model hour is set to 16:00: Litomyšl 16:00, 17:00, Svitavy 16:20, 17:20, all exact. Vendolí, točna / dolní / kříž u bytovky are served only by the 15:15 and Trstěnice, škola only by the 14:20 and the 14:55, so every second bus takes those roads (the Plzeň 4 form) at no extra bus: hourly needs 3 either way.',
'850': 'Runs with 851 (three buses recorded on both): out as one, back as the other, two lines every 120 with one bus each. Read at Březová; the 13:30, 15:32 and 16:32 of 851 really end there.',
'851': 'On the card of 850.',
'852': '14:45, 15:45, 18:30 out, 15:00, 16:10 back. Every 180 at 15:45 / 16:10 passes and its other slots are 15 to 25 min from real trips.',
'853': '4 out, 2 back 13-19. Bělá prodejna, dolní and Amerika have no other line. Exact every 480 (14:40, 17:30 / 15:50, 12:45) with one bus; every 120 from the 14:40 misses the 16:20 by 20 min.',
'880': 'Hourly :03 / :20, joined with the Borušov loop 882: in :41, loop :48 to :16, out :20, in all four afternoon rounds. Two buses instead of three. Svitavy has no 17:03, so that slot is empty; hourly kept.',
'910': 'Split by road (Step 5). By Rudoltice 4 out and 3 back 13-19, by Luková 2 and 2. Model hour 14:30, inside the busiest two hours (13:20-15:20). At the usual window (15:30-17:30) the Rudoltice line would have no real bus back from Lanškroun at 17:20. Rudoltice at 16:05 / 15:20 and Luková at 15:35 / 14:30, each every 120 with one bus. The 15:35 ends at Anenská Studánka (read there); the 13:35 runs the whole road.',
'814': 'One afternoon trip to Pardubice and two back: every 480 at 14:25 / 17:18, 1 bus (the 15:53 would need a second). The Holice short trips are exact every 480 (13:48, 18:48 / 17:50, 12:45) with one bus.',
'816': '10 out and 9 back 13-19 at no fixed minute. Proseč :35 is exact at 13:35, 16:35, 17:35, 18:35 and 19:35; Litomyšl :50 at 15:50 and 18:50. Both 816 legs read EMPTY because one window slot each is 5 min off (15:35 / 15:40, 16:50 / 16:55); :38 and :53 would pass with no exact trip. Desná: 7 pass it outbound and 3 inbound 13-19, so it is a line of its own, every 120, out by Desná to Poříčí and back by Jiříkov and Václavky (only this line). Its window is the hour it stands for; FEWER is the Proseč buses that also pass Desná. Passing check EACH WAY: the same roads at other minutes.',
'818': 'Hourly :55 / :36, passes. Choceň, kino (17:32, 18:31) would cost a third bus, because the 18:31 leaves before the hourly bus can be there, and six lines of other okresy (903, 926, 940, 943, 615, 222) serve it 13:00-19:00: coverage exception.',
'819': 'Two buses, seen in the minutes: Litomyšl 14:25 and 16:25 come back as 15:25 and 17:20 by Makov, Haberka; 15:20 and 17:20 come back as 16:32 by Vidlatá Seč. Two Simutrans lines every 120, one bus each; all slots in the window exact. The 15:20 goes by Újezdec and the 17:20 by Suchá Lhota; the line takes both (67 min) and still turns in time.',
'901': 'Read from the detour timetable, valid 13 Dec 2026 - 31 May 2027 (it wins over the regular one by the version rule, and 5 months is long). Ústí :28, Litomyšl :41, within 4 min all afternoon. The 17:25 ends at Sloupnice (read there). Vlčkov 13:45 / 14:00 and 15:45 / 16:00 exact every 120, 0-minute turn (lay 0, timetable only, a dead end).',
'921': 'Split by road. By Řídký 3 out of Litomyšl and 1 back 13-19, every 120 at 16:18 / 17:18. By Nová Sídla 3 each way at 135-min gaps: exact every 480 (15:10, 17:25 / 15:55, 19:05), one bus. Horky and Tržek are on the 15:55, Morašice on the 15:10. Passing check EACH WAY: the same roads at other minutes.',
'824': 'Through line with 827 (see Buses that change line): out as 824, back as 827, one bus, every 240. The 14:50 goes by Lubná and Desná and the 16:45 by Krásnoves (only there), so each is its own entry; back 15:45 and 17:45 by Flídr. All four exact.',
'825': ':35 / :03 exact at 13:35, 14:35, 15:35, 14:03, 15:03; model hour 14:20 (its busiest two hours). One bus turns in 60 min.',
'827': 'Through line with 824: out as 827 at 15:45, back as 824 at 14:50, every 120, one bus. The Střítež road (one stop only there) is its own line every 240, Polička 16:35 and Litomyšl 14:45, with the window 14:40-16:40 that holds both.',
'828': 'Model hour 14:10: Polička :10 / :40, Svitavy :20 / :55, all exact. As one line 3 buses, as two lines 4. Three trips each way run on to or from the Svitavy railway station at a repeating minute (13:10, 15:10, 17:10; 14:15, 16:15, 18:15): the Pomezí buses go there, at no extra bus.',
'830': 'One afternoon trip, Hradec Králové 13:25. Every 480 with an untimed return, 1 bus; timing the return at its real 4:40 would need 2.',
'833': 'Every 120, all four afternoon trips exact.',
'834': 'Polička 12:40, 14:40, 16:40 exact every 120; Bohuňov 15:45. One bus as in reality (15:42 / 15:45).',
'835': 'Model hour 13:30 (its busiest two hours). Every 90: 13:23, 14:53, 14:23 exact, one bus. The 16:53 ends at Nedvězí.',
'839': '3 out, 4 back 13-19. Every 120 at 16:45 / 15:40 passes with one bus; hourly fails at Rohozná. The one Bohuňov trip each way is off the pattern, its stops are on 834, 853 and 809.',
'840': 'Polička :35, exact six times 13-20. Back read at Bystré (13:07, 15:14, 16:07, 17:04, 18:04). The line runs to Olešnice every hour; two of five real trips turn at Bystré and one at Trpín. Same 2 buses. The village of Kněževes is only on the 14:44, so the way back goes through it.',
'861': 'Jevíčko :48, Moravská Třebová :35, all window slots exact. Slatina, důl Anna, the dam and Velké Opatovice each have only this line, so every second bus takes each road: two lines every 120, one bus each. Path check: the real 16:48 goes by the dam, the line at that minute by Velké Opatovice.',
'862': '3 out, 1 back 13-19 (19:10 next): no plates exist. Every 240 at the inbound rate, 15:20 / 16:00 exact.',
'864': 'Brněnec 17:00 and Městečko Trnávka 16:15 exact every 120, one bus. Želivsko, Petrůvka and the Chornice station are only on the Jevíčko trips: own line every 480 at 13:35 / 14:47, with its own window. The Jevíčko bus also does the 15:55 through to Jevíčko as 861 from Křenov (M row), and goes back empty.',
'865': 'The busiest two hours are the Stará Roveň shuttles (13:30 / 13:46), whose stops the line serves, so the model hour is 16:00: 17:15 / 16:21 exact every 120.',
'881': 'Moravská Třebová :50, Nová Ves :08; no 17:08 at Nová Ves, so that slot is empty. Hourly with one bus either way.',
'882': 'On the card of 880.',
'883': '14:35, 15:50 out, 13:35, 15:15 back, exact every 480 with one bus. The 15:50 ends at Malíkov (read there). Every 120 misses the 15:50 by 45 min.',
'884': 'The bus alternates: 14:30 to the sanatorium, 15:30 to Zadní Arnoštov. One line every 120 with Jevíčko twice, all exact. 0-minute turn at Zadní Arnoštov (lay 0, timetable only, a dead end).',
'685001': 'One bus runs all three town lines (see Buses that change line): one Simutrans line every 480 with the four afternoon loops 13:10 (1), 13:45 (2), 15:05 (3) and 15:30 (1), all exact.',
'685002': 'On the line of 685001.',
'685003': 'On the line of 685001.',
'685010': 'One bus runs 12:15 - 17:32 almost without a stop. Its sequence is one circuit with four timed entries; 360 min is the shortest interval that holds it besides the odd 288 without the first ring. The stops of the 12:15, 15:25 and 16:30 legs are written out by hand, because the trips pass the bus station on the way.',
'721852': 'Every trip of this version runs Olomouc - Hradec Králové; on 15 Dec 7:35 and 11:40. Every 480, one coach, window 7:00-13:00 because no trip starts in the afternoon.'}
assert set(R) == {k for k in S if k[0] != '_'}
cls = lambda g: (lambda sl, dp, em: 'EMPTY' if sl and len(sl) - len(em) < 0.8 * len(sl) else 'MORE' if len(sl) > len(dp) + 1 else 'FEWER' if len(sl) < len(dp) - 1 else 'ok')(g['window']['slots'], g['window']['deps'], g['window']['empty'])
o = ['# Method check, Svitavsko, 11 Dec 2026 (bus schedule method v4)', '',
 'Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. All 46 licences were read from the version valid from 13 Dec 2026; the trip counts equal `scope.json`. Written by `authoring/write_method_check.py`.', '',
 'A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg\'s real trips 5:00-23:00.', '']
tot = sum(b['buses'] for b in B.values()); legs = [(L, s, g) for L, x in S.items() if L[0] != '_' for s in x['sim'] for g in s['legs'] if not g['untimed']]
fail = [x for x in legs if cls(x[2]) != 'ok']; nos = [x for x in legs if not x[2]['window']['slots']]
o += ['## Summary', '', f"- {len(R)} lines as {len(B)} Simutrans lines, {tot} buses. None is unmodelled.", f"- {len(legs)} timed legs: {len(legs) - len(fail)} pass Step 4, {len(fail)} do not; each is explained under its line.",
 f"- Coverage: {S['_coverage']['served']} stops served 13:00-19:00, {S['_coverage']['here']} on a line; exception: " + ', '.join(S['_coverage']['uncovered']) + '.',
 '- branch_check: one BRANCH flag (851), one "beyond" (816 Desná). path_check: 805, 840, 861 and 910 Luková, one slot each. passing_check: EACH WAY on 808, 816 and 921. All explained under their lines.',
 f"- The longest stop list has {max(sum(len(g['stops']) - 1 for g in s_['legs']) for k, x in S.items() if k[0] != '_' for s_ in x['sim'])} entries (the limit is 255).", '',
 '## Buses and how busy each line is', '', 'Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.', '',
 '| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |', '|---|---|---|---|---|---|']
o += [f"| {b['sim']} | {b['every']} | {b['buses']} | {b['model']:g} | {b['peak']:g} (from {b['peak_from']}) | {b['minutes']} |" for b in B.values()]
o += ['']
o += ['## Buses that change line', '',
 'Every terminus was read: Navaznosti.txt "M" rows, arrivals of one line followed by departures of another, and the balance of arrivals and departures, 13:00-19:00 and over the day. Svitavy, Litomyšl, Moravská Třebová and Polička work as hubs: many lines arrive and leave within 15 minutes, so every pair has a steady wait. There a pair counts only if no other line fits as well.', '',
 '| Lines | Where | Evidence | Modelled |', '|---|---|---|---|',
 '| 824 ⇄ 827 | Litomyšl, Polička | Over the whole day every 824 that arrives at Litomyšl is followed by an 827 (7:35/7:40, 13:40/13:45, 15:40/15:45, 17:25/17:45, 19:45/19:50) and every 824 that leaves follows an 827 (12:22/12:50, 14:47/14:50, 17:22/17:30). Same operator, same two ends. | Yes: 824 + 827 and 827 + 824, 1 bus each; with 827 Střítež 3 buses, as many as apart. |',
 '| MHD Polička 1, 2, 3 | Polička | The 14 trips of the three lines never overlap: 1 even runs its 9:50 loop inside a 50-minute stop of 2 at Penny, and 2 goes on from there. One bus. | Yes: one line, 1 bus; apart 3. |',
 '| 910 → 870 | Lanškroun | Navaznosti M: the 15:05, 16:05 and 18:05 from Svitavy run on to Moravská Třebová at 15:45, 16:45, 18:45. Back only in the morning (870 6:15 / 910 6:20). | No: 870 belongs to Orlickoústecko and has more stops (23-28 against 15), so the through line goes there; a sentence on the card of 910. |',
 '| 913 → 910 | Lanškroun | 13:20/13:20, 14:20/14:20, 15:20/15:20 (five arrivals, three departures). No M row, although 910, 870 and 913 all have M rows for their other through buses; nothing the other way. | No. |',
 '| 818 → 661222 | Choceň | 4 min every hour, but different operators (BusLine Pardubicko and IČO 15040500): a connection. | No. |',
 '| 036 / 828 | Svitavy | Afternoon 036 → 828 at the railway station 15:54/16:15, 17:54/18:15, 18:54/19:15; the other way only 13:46/14:05. 828 alone fits as well (15:46/16:15, 17:46/18:15). 036 brings two buses more than it takes away 13-19: buses going home. | No: not regular. |',
 '| 880 with 882, 881 or 860 | Moravská Třebová | 880 :41 then 860 :45, 881 :47-:50, 882 :48; before 880 :20 come 860 :15 and 882 :16. 882 fits best (its 28-minute loop fills the wait of 880; one line would need 2 buses instead of 3), but 860 fits as well. | No: plates would tell. |',
 '| 801 / 818 | Litomyšl | 801 → 818 at 5 to 7 min seven times a day (13:50/13:55, 14:49/14:54, 16:49/16:55), 818 → 801 at 0 to 10 min (13:10, 14:10, 15:10, 16:10, 17:10). One line would need 3 buses instead of 4. 811, 816 and 901 fit the same minutes. | No: plates would tell. |',
 '| 800 / 880 / 910 (805, 811) | Svitavy | All arrive :54-:58 and leave :03-:05. | No: every pair fits. |',
 '| 827 / 840, 828 / 840, 839 / 827 | Polička | Waits of 10 to 20 min, each line turns on its own as well. | No. |',
 '| 861 / 884 | Jevíčko | 14:25/14:30 and 14:45/14:48 once, 15:28/15:30 one way. | No: one trip. |',
 '| 901 / 907 | Ústí nad Orlicí | 9 to 12 and 4 to 7 min, but the M rows of 907 send its buses on to 904. | No. |', '', '## Line by line', '']
for L, x in S.items():
    if L[0] == '_': continue
    o += [f"### {CF['line_labels'].get(L, L)} {C[L]['name']}", '', R[L], '']
    for s in x['sim']:
        o.append(f"- **{s['name']}**, every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}, window {hm(s['window'][0])}-{hm(s['window'][1])}")
        for g in s['legs']:
            if g['untimed']: o.append(f"  - {g['fr']} → {g['to']}: not timed"); continue
            w = g['window']; sl = ' '.join(hm(t) + ('(-)' if t in w['empty'] else '') for t in w['slots']) or 'no slot'
            o.append(f"  - {g['fr']} → {g['to']}: {cls(g)}; slots {sl}, real {' '.join(hm(t) for t in w['deps']) or 'none'}; exact / within 3 / all {g['stat']['exact']} / {g['stat']['w3']} / {g['stat']['n']}; {g['rt']} min; typed {' '.join(map(str, g['set']))}"
                     + (f". Stands for the real {', '.join(hm(t['d']) for t in g['trips'] if t['dev'] <= 3)}" if not w['slots'] else ''))
    o.append('')
o += ['## Found in the data', '', '- 901 has two versions from 13 Dec: the detour (to 31 May 2027) is used, the regular one is not. On the detour Nedošín, Rybářství and Teroz and Kornice lose 901 but have other lines; Kornice, Končiny has none.',
 '- 721852: nothing in this version runs to Veselí nad Moravou, Zlín or Praha.', '- 680075 Polička - Praha (Fridays and weekends) and 680885 Moravská Třebová - Mohelnice (Sundays) do not run on 15 Dec and are not in the scope.', '',
 '## Not checked', '', '- Whether the export holds every trip: `scope.json` counts come from the same export.', '- Plates: there is no vehicle source yet. The pairs 880 / 882 and 801 / 818 are the two to check first.', '- Guaranteed connections and timed hubs; stands.', '- The sheet page: 04_roster and 06_render were not run.', '']
open(os.path.join(ROOT, 'method-check-2026-12-11.md'), 'w', encoding='utf-8').write('\n'.join(o))
print(len(legs), 'legs,', len(fail), 'fail:', [(L, s['name'], g['fr'], cls(g)) for L, s, g in fail]); print('no slot in the window:', [(s['name'], g['fr']) for L, s, g in nos]); print('buses', tot)
