"""method-check-2026-12-28.md: per line the real trips 12:00-20:00 each way, what is typed near each (minutes later +, earlier -), what is left off, buses, the hand decisions (WHY). Run after scripts/run.py. REPORT=<file> also writes the table of the report."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
T = lib.load('trips.json'); S = lib.load('schedule.json'); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
R = {L: [([lib.AL(lib.nm(x)) for x in t['stops']], t['times'], t['sp'], t['lic']) for t in tr] for L, tr in T.items()}
WHY = {
'115': '5 each way to Rychnov beside the Hodkovice bus. The real minutes are on the clock (:00 / :30 out, :15 / :45 back): every 60 at :00 / :43, 1 bus, as the exact form. :43 and not :45, because the 13:45 takes 15 minutes; not :15, because the Hodkovice bus leaves Rychnov at 15:15. Every 80 or 90 moves more trips by 30 minutes. Hodkovice is a shift bus with its own end (ELP): exact.',
'150': 'Shift bus, 5:23 / 13:23 / 21:23 and 6:13 / 14:13 / 22:13: exact. The extra pair 6:58 / 7:15 is a morning bus. Not joined with 115 Hodkovice: they overlap (14:12 - 14:31).',
'151': '6 each way at uneven minutes: every 80 gives exactly 6. 12:20 has the smallest distances (25, 25, 0, 0, 20, 25). At 15:00 and 19:00 it leaves with 115; they share four stops.',
'341': 'Hourly :36 / :33 with two buses of 120 minutes, which really take the two roads between Frýdštejn and Jenišovice in turn: two lines every 120. Third bus: 13:03 to Frýdštejn, 13:32 back, 14:03 to Jablonec, 15:06 back, four rows of real trips. The 14:03 goes by Marjánka and the 13:33 by Voděrady (really the other way round), so that both roads have a bus within 30 minutes of every real one; otherwise Sestroňovice and Marjánka had 60 minutes at 13:52. Left off: 15:03 to Frýdštejn (14:33 and 15:33).',
'342': '3 each way every two hours: an interval with one value keeps all within 5 minutes with 1 bus. Round with the running times of 15:50 and 14:50 (54 + 55); the 13:45 takes 59 (5 of them standing at Vranové) and the 12:55 58, with these the bus still turns in 1 minute or more. The 15:05 Vranové - Dalešice is 45 minutes or more from a departure: a line of its own, 1 bus, back empty.',
'152': '2 each way, 120 minutes apart: every 120, all exact, 1 bus. An every-480 line would need the same bus.',
'141': '22 out and 21 back (at Fügnerova and at the Jablonec bus station), 17 of them by Jablonecké Paseky out. The clock is :05 / :35 at Fügnerova by Jablonecké Paseky all day and :20 / :50 beside it 13:20 - 17:10: every 30 and every 60 between them, 24 each way. Every 20 for all loses the minutes; the second line every 80 would need 1 bus instead of 2, but runs into the first one every four hours. Slowest run 50 minutes: still 4 buses. Road of trips 43 and 40, which call at Nad Lukášovem and Koruna in the same time.',
'740': 'Shift buses every eight hours, two with different roads: exact. The 14:20 is 2 minutes at Tanvald longer, to the Terminál (trip 2).', '750': 'Shift bus every eight hours: exact.',
'741': '6 out, 4 back. Every two hours at :00 - :05 / :13: every 120, 1 bus, all the way to Desná, odbočka at no bus more (the 14:00 really goes there). 12:58 / 14:04 and 14:08 by Rýnovice are shift buses: exact. The way back of the 14:08 is the real 4:58 from Tanvald (12:58 eight hours later), so there is no empty run. The 19:29 is 33 minutes from the 20:02.',
'742': '7 out, 6 back and one from Tanvald to Harrachov. Hourly :34 from the railway station: Tanvald and Harrachov every 120 in turn. Four real buses leave Harrachov (12:10, 14:10, 16:15, 18:10), two go there. Horní Ves towards Tanvald has one real bus (AN 18:50): so the Harrachov buses are two lines every 240, one by each road; one line every 120 would leave Horní Ves without a bus that way. Bílý mlýn towards Tanvald 6 typed for 6 real. 4 buses; one line of four rows (Harrachov and Tanvald in turn) would need 3, but is no plain line.',
'744': '3 each way, one real bus. Two rows with three times each: 16:40 -> 16:30, so that the bus turns for the 17:10, which stands for the 17:05 from Jiřetín (17:26 there). Josefův Důl has buses only at 9:52 and 11:52: its own line, every place is served.',
'745': '3 out (one turns at Český Šumburk), 2 back. The bus of the 15:20 and the 17:15 comes back as 747/38 and 747/40 (15:59 - 16:00, 17:54 - 17:55, also 11:14 - 11:15): one line, no empty run. No mark in the timetable, the turn is 1 minute three times a day. The 13:40 goes on round by Desná (Český Šumburk to Tanvald 34 minutes instead of 13). 14:15 the other way: Desná - Pustiny has no other bus that way, 1 bus, back empty.',
'746': '12 rounds at uneven minutes: every 40 gives 12 with 1 bus; 12:18 hits five of them to the minute, the farthest is 20 minutes away. 746/27 - 747/13 dropped: both run on intervals.',
'747': 'Hourly :58 out (5), back :02 / :16 (4). Two real buses, two typed: all to Vysoké, because the round fits (54 + 49). Vysoké every second hour with ZD in between also needs 2 buses, but loses the 14:03 and the 15:02 by an hour. 747/38 and 40 from Desná, odbočka are typed on 745.',
'748': '4 out, 4 back, 60 to 67 minutes apart: hourly at :40 / :05, all but the 17:49 within 7 minutes, 1 bus as in the exact form. The 13:58 to Desná, odbočka: 747 and 741 serve the stops from Desná, centrum on.',
'841': '7 each way and a short pair Pěnčín - Železný Brod. Every 60 at :15 / :05, 2 buses. All by Bzí, kostel (really 2 of 8 out, 4 of 8 back): no bus more, and no village part thinner one way. Slowest run back 49 minutes (14:05): the bus still turns in 21.',
'842': '6 each way: every 60 with 2 buses, every 80 needs 2 as well. Back at :37 and not :32: the bus comes in at :35. Back by Líšný (trip 16): LIGLASS has its only afternoon bus there; 5 minutes more by Líšný and 4 by Pěnčín, Dřevěnka (really the 12:05, 13:15 and 14:32), no bus more; the other way, 1 bus more, is under To check.',
'851': '5 out and 6 back without the glassworks bus: every 80 (6), 2 buses, really 3. 12:30 / 12:20 have the smallest distances (3, 5, 20, 0, 15 out). Na Hutích sklárna: a shift bus (in 6:09, out 14:42), exact, in eight-hour steps 14:09 and 14:42. Horská Kamenice and Malá Horka have no other bus: the round 13:53 (trips 36 + 33, marked as one bus) and 15:50, every 120, 1 bus.',
'852': '4 out and 4 back beside the Zbytky bus: every 60 at :30 / :05, all within 10 minutes, 1 bus. Zbytky: exact, its only afternoon bus.',
'853': '6 out, 5 back, 4 of each at Vlastiboř. Hourly at :40 with 1 bus, and the round to Vlastiboř fits into the hour, so all go there. Changed after the review: with all out by dolní ves and all back by Klapanda, dolní ves had no bus towards Tanvald (really 14:05) and Klapanda none from Tanvald (really 13:59). Every 120 on four rows gives both places both ways at the same minutes: 12:40 - 13:09 / 13:11 - 13:35 / 13:40 - 14:05 / 14:11 - 14:34 / 14:40. Roads of trips 35, 22, 23 and 6; slower only the 6:46 in the morning (29 instead of 23, the bus is then in at :40). Left off: the 14:03 round by Loužnice and Zásada (851 at 14:09 and 14:13).',
'943': '7 each way, every hour to the minute.',
'535101': '16 each way every 30. The real bus runs Janov - Rychnov - Bedřichov - Rychnov - Janov: 5 buses on four rows with one value each. Two lines of two rows need 6 with the same minutes, or 5 with Bedřichov half an hour off. Bedřichov 8 each way for 7.',
'535126': '5 each way: every 90 gives 5 or 6, three of five to the minute, and always meets 101. Every 60 (8) hits as many.',
'535103': '103 every 60 (8 each way), 102 every 60 (8 out, 6 back). 103 comes to ELP at :26, 102 leaves at :31, comes back at :56, and 103 leaves at :01, every hour from 13:01 to 18:31: one line of four rows with 2 buses, apart 3. No mark in the timetable. All to Horní Proseč: 2 buses either way. The 19:31 is a second bus. Jindřichov (7:08 / 7:18) has only morning buses: its own line, at the real minutes, the turn is 0 minutes as really (7:18 in and out).',
'535102': 'On card 103.',
'535104': '16 each way every 30, three real buses. The four real ends pair as typed: Rýnovice - Horní Maxov - Lukášov - Lučany, škola - Rýnovice, 180 minutes, one value a row. Two lines of two rows need 4 buses and swap the western ends. Lukášov 8 for 10: the 15:02 and 15:59 from there and the 14:26 and 15:26 from Lučany have no departure, each within 33 minutes of another 104. With 141 Lukášov, Cihelná has 32 buses towards Jablonec, really 32; the coordinator keeps the form. Named, and under To check with 2 buses more. Horní Maxov 8 for 6.',
'535105': '9 out and 10 back at Horní Proseč in 13:18 - 17:59, every 30 to the minute. Every 60 leaves U Tenisu with 16 for 18; every 40 and 45 need the same 2 buses and lose the minutes and the gap to 101: every 30. Turn of 0 minutes at Horní Proseč as really (arrives and leaves at :14 / :44).',
'535107': '16 each way every 30. The timetable marks every trip at Želivského: 107 of :20 runs on as 116, 107 of :50 as 106, both come back and run on as 107 (28 of the 38 links in through-links.tsv). Two lines, 4 buses; apart the real minutes need 3 + 2 + 2.',
'535106': 'On card 107.', '535116': 'On card 107. The early round to Jindřichov (6:08 / 6:18) is an hour before the one typed on 103.',
'535108': '8 each way: every 60 gives 8 with 1 bus. The real 30-minute clock 13:04 - 16:53 would fit the same bus; named under To check.',
'535109': 'Shift bus, 3 trips: exact, two rows with two times; the 14:43 leaves in the minute the 14:26 comes in, as really. The fourth is the real 5:27 (13:24 with the piece Jablonecké Paseky, nádraží - Jeronýmova).',
'535110': '4 in and 5 out, hourly at :39 / :23 but the short pair 14:53 / 15:11: every 60, 1 bus.',
'535112': '5 rounds and the 13:09 from the bus station: every 60 (8), 1 bus. Road of trip 25 with Slévárna, :13, so that it leaves the bus station at the real :39. The 13:09 from the bus station (12:39 and 13:39) is named.',
'535113': '9 out, 8 back; the 17:30 goes home to Rychnov. Marked as running straight on at Kokonín. Changed after the review: every 60 gave 8 for 9, and four stops have no other line. Every 40 from 12:15 gives 12 with the same 1 bus, all within 10 minutes but the 15:15 (20).',
}
CHECKS = """## Through links

`through-links.tsv`: 38 links whose second trip leaves 12:00-20:00. 37 typed: 851 + 851 (one trip in two pieces), 107 with 106 and 116 at Želivského (28), 113 at Kokonín (8). 1 dropped: 746 + 747. The same 38 as in registers/LBK/through.tsv since that also reads the notes of type p in the town files ("pokračuje jako linka č. ...").
Without a mark in the timetable: 745 + 747 (turn of 1 minute, three times a day, no empty run) and 103 + 102 (5 minutes at ELP every hour, 2 buses instead of 3, four rows, only real minutes).

## Trips on order

No trip of the page runs only when ordered by phone. Single stops do: Desná, Souš from Tanvald (747, its only buses that way in the afternoon), Kunratice, Nad Lukášovem and Lukášov, Koruna towards Liberec (141, always), Smržovka, dolní nádraží (744); these are named on the cards. Not named, because the place has other buses: Rádlo, odbočka back (115), Bzí, kostel from Jablonec (841), Desná, porcelánka at 17:37 and porcelánka and otočka at 17:49 (748), Horská Kamenice and Malá Horka at 15:50 (851), Jiřetín on the way to Josefův Důl (744).

## Checks (after the review; with Liberec, Liberecko, Semilsko and Českolipsko as they stood then, and Hradecko - Jičínsko, Trutnovsko)

- `settle_check --min 2`: rows of 104 (Lukášov 10 -> 8, Lukášov - Horní Maxov 3 -> 0) and Lukášov - Jablonecké Paseky with 141 (27 -> 24), named on card 104. The check splits Jablonec, Rychnov and Lučany by the spellings of the timetable (n.Nisou, n.N., nad Nisou), so the page was counted once more by hand with one name per stop, for every stop and direction to 111 big stops: short by one single trip each are 103 (19:31), 113 (17:30, only on to Rychnov), 141 (17 -> 16 by Jablonecké Paseky), 746 (the round of 11:58 in the window), 341 (15:03 to Frýdštejn), 748 (13:58 to Desná, odbočka), 853 (14:03 round) and 102 by the school; each is named on its card.
- `far_check` (45 minutes): 853 14:03 at Radčice, Loužnice and Zásada, named and under To check. With 25 minutes: nothing over 30.
- `places_check`: no settlement on no line. Six stops with morning buses only or one bus (Harrachov, škola; Jízdárna; Příchovice, Tesařov; two stations in Smržovka; the school in Jablonec).
- `fast_check`: none. 150 is a shift bus and typed.
- `spacing_check`: nothing to move. By hand (mean wait 12:00-20:00 with the real buses of Semilsko and Liberecko on both sides, every pair of stops with four real buses or more): longest gain 4 minutes (104 at Lukášov, 741 at Lučany), 7 at Sestroňovice; the town lines meet at the bus station at :00, :15, :30 and :45 as really.
- `double_check`: 141 with 102 at ELP three times (:30 and :31, really so), 107 with 112 at Rýnovice, samoobsluha (112 at the minutes of its 14:13 trip, apart from Mšeno, U Jelena on), 741 Rýnovice with 109 once (14:18 and 14:10, two real buses).
- `village_check`: none thin. `thin_both`: only 104 Belgická - křižovatka (Lukášov). `simplify_check`: LIMIT 0; SWITCH 745 + 747, 103 + 102, both 107 lines.
- `oneway_check`: rounds (746, 851 Horská Kamenice, 744) and single trips named on the cards; Liberec, Babylon, where 141 calls only on the way back (really also at 17:57, 18:27 and 19:02 out), is a stop of the town buses.
- `path_check`: 341 14:03 and 742 14:34 run the other road of their line, named on the cards. `branch_check`: 851 (15:50 ends at Jirkov), 104 (the ends in turn). `passing_check` EACH WAY: 108, 113, 851, 151, 141, all intervals whose minutes differ, under To check or on the card. Its ONE WAY rows of 107, 106 and 116 are none: it does not read a row that runs straight on without a time of its own.
- Step 4: 45 of 103 timed rows have a departure without a real bus within 3 minutes or fewer departures than real trips in the two hours of the model: intervals of this page run on where the real buses stop or change their minutes; each is named on the card or under To check.
- Buses were followed round every line with the slowest real running time 11:00-20:30 on the same road: no line needs one more, shortest turns 0 where the real bus does so (105, 103 Jindřichov, 109), 1 (103 + 102, 852 Zbytky, 342 with its two slowest trips) and 2 minutes.
"""
def off(ls, st, rt):
    o = []
    for i, z in enumerate(st):
        d = sorted(tm[s.index(z, s.index(st[0]))] - tm[s.index(st[0])] for l in ls for s, tm, _, _ in R[l] if st[0] in s and z in s[s.index(st[0]):]); o.append(d[len(d) // 2] if d else round(rt * i / max(1, len(st) - 1)))
    return o
TY = []
for L, x in S.items():
    if L[0] == '_': continue
    for y in x['sim']:
        q = []
        for k, g in enumerate(y['legs']):
            q = [(m + y['legs'][k - 1]['rt']) % y['every'] for m in (q or y['legs'][k - 1]['real'])] if g['untimed'] else g['real']
            if g['untimed'] and g['note'].startswith('empty'): continue
            o = off(g['lines'], g['stops'], g['rt'])
            for m0 in q:
                for m in range(m0 % y['every'], 1440, y['every']): TY.append((y['name'], k, g['stops'], [m + v for v in o], g['lines']))
def near(st, tm, L):
    c = []
    for n, k, s, t, ls in [q for q in TY if L in q[4] and st[0] in q[2] and st[-1] in q[2][q[2].index(st[0]) + 1:]] or TY:
        for ia0, a in enumerate(st[:max(1, len(st) // 3)]):
            if a in s:
                ia = s.index(a); far = [z for z in st[ia0 + 1:] if z in s[ia + 1:]]
                if far: c.append((far[-1] != st[-1], -st.index(far[-1]), abs(t[ia] - tm[ia0]), t[ia] - tm[ia0], n, far[-1]))
                break
    if not c: return 'no typed bus on this road'
    g = [x for x in c if not x[0]]; b = min(g, key=lambda x: x[2]) if g else None; h = min([x for x in c if x[1] <= -len(st) // 2] or c, key=lambda x: x[2])
    if b and b[2] <= h[2] + 15: return f'{b[4]}, {b[3]:+d}'
    return f'{h[4]}, {h[3]:+d}, as far as {h[5]}'
IN = lambda m: 720 <= m < 1200; X = [(L, x) for L, x in S.items() if L[0] != '_']; Y = [y for L, x in X for y in x['sim']]
out = ['# Method check, Jablonecko, 28 Dec 2026, after the review', '', 'Timetable: CIS JŘ export of 25 Dec 2026, service day Tue 12 Jan 2027; town lines from the files of the works at the bus terminal (registers/LBK/2026-12-28/works_2027.md, part 1): the same trips and minutes as the regular files, checked trip by trip, only without Kamenná and Mírové náměstí. '
 'Real trips: every trip that leaves its first stop 12:00-20:00. Typed: the departures in the same eight hours. The last column is the typed departure nearest to the trip on the road they share (minutes later +, earlier -).', '',
 '## Totals', '', f'{sum(1 for L, x in X if x["sim"])} public lines with a line of their own and 3 on another card (102, 106, 116), {len(Y)} Simutrans lines, {sum(len(y["legs"]) for y in Y)} rows, {sum(len(g["real"]) for y in Y for g in y["legs"] if not g["untimed"])} typed times, {sum(y["every"] == 480 for y in Y)} lines every 480, {sum(y["need"] for y in Y)} buses. '
 'The real trips of 12:00-20:00 need 63 buses when every bus may take any trip that starts in the town where it stands; 53 trips are on the road at once at 14:21. Counted group by group (each family of lines with its own buses) they need 69.', '', '## Line by line', '']
for L, x in X:
    out += [f'### {lib.CONFIG.get("line_labels", {}).get(L, L)}', '', WHY[L], '']; A = [t for t in sorted(R[L], key=lambda t: t[1][0]) if IN(t[1][0])]
    for y in x['sim']:
        r = []
        for g in y['legs']:
            if g['untimed']: r.append(f"{g['fr']} {'empty' if g['note'].startswith('empty') else 'straight on'} to {g['to']}, {g['rt']} min"); continue
            r.append(f"{g['fr']} {' '.join(hm(m) for m in range(720, 1200) if m % y['every'] in g['real'])} → {g['to']} ({g['rt']} min)")
        out.append(f"**{y['name']}** every {y['every']}, {y['need']} bus{'es' if y['need'] > 1 else ''}: " + '; '.join(r) + '.  ')
    odd = sum(t[2] % 2 for t in A)
    out += ['', f'Real trips: {odd} with an odd number, {len(A) - odd} with an even one (the two directions).', '', '| Real trip | Typed |', '|---|---|']
    for st, tm, sp, lc in A: out.append(f'| {hm(tm[0])} {st[0]} → {st[-1]} {hm(tm[-1])} ({sp}) | {near(st, tm, L)} |')
    out.append('')
out += [CHECKS]
open(os.path.join(ROOT, 'method-check-2026-12-28.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('method check written', len(out), 'lines')
REP = os.environ.get('REPORT')
if REP:
    rows = []
    for L, x in X:
        A = [t for t in R[L] if IN(t[1][0])]; o = sum(t[2] % 2 for t in A)
        if not x['sim']: rows.append(f"| {lib.CONFIG['line_labels'].get(L, L)} | | on the card of {'103' if L == '535102' else '107'} | | {o} / {len(A) - o} | |")
        for i, y in enumerate(x['sim']):
            f = [g for g in y['legs'] if not g['untimed']]; n = [sum(1 for m in range(720, 1200) if m % y['every'] in g['real']) for g in f]
            mins = ' / '.join((f"{g['fr'].replace('Jablonec nad Nisou, ', '')} " + (' '.join(':%02d' % (m % 60) for m in g['real']) if y['every'] in (30, 60) else ' '.join(hm(m) for m in range(720, 1200) if m % y['every'] in g['real']))) for g in f)
            rows.append(f"| {y['name']} | {y['every']} | {mins} | {y['need']} | {f'{o} / {len(A) - o}' if i == 0 else ''} | {' / '.join(map(str, n))} |")
    open(REP, 'w', encoding='utf-8').write('\n'.join(rows))
