"""Writes method-check-2026-12-22.md, through-links.tsv and the line table of the design report from data/derived/schedule.json, trips.json and the decisions below.
Run after scripts/run.py:  python3 -X utf8 authoring/write_method_check.py [--table]   (--table prints the report table only)"""
import collections, csv, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); TABLE = '--table' in sys.argv; sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json'); LAB = lib.CONFIG['line_labels']; hm = lambda m: f'{m // 60 % 24}:{m % 60:02d}'
sh = lambda z: z.replace('autobusová stanice', 'a. s.').replace('autobusové nádraží', 'a. n.').replace('železniční stanice', 'ž. st.').replace('Terminál Hlavní nádraží', 'hl. n.')
WHY = {
 '722': 'T-Plzeň 5 / 6 real, Stříbro-Plzeň 7 / 8, Tachov-Stříbro 7 / 6, so every 60 (8 / 8). Out on the road of trip 29 (104 min), back on trip 32 (99 min, with Vochov and Kozolupy, u Jána, which the 13:22-15:22 skip). Plzeň :24: those three take 104 minutes (:08 at Tachov, on at :10), :27 would miss it by a minute; at most 6 minutes from the seven hourly trips, 3 at Stříbro. Every 60 gives Stříbro - Bor 8 of 11 and Bor - Tachov 8 of 10: the peak line adds 2 each way. Its way back stands for Bor 12:55 (trip 49) and Tachov 15:50 (trip 33) and not for Bor 15:38 (trip 45), which leaves 3 minutes before the 15:41. 16:45 moved to 16:52: the bus of the 15:50 needs it. Fast trip 52 (Bor 14:30, 6 of 13 stops): one a day, named. Trip 40 (Stříbro 15:10), named: 3 minutes before the 15:13. Shift trips 9 (5:25), 41 (21:20), 42 (22:15) are the same every 8 hours: a two-row line; 38 (Plzeň 20:30) not typed, 43 (Nová Hospoda 22:15 - Stříbro) named.',
 '723': '7 / 6 real, every 60, all exact from Tachov and Mariánské Lázně. Road through Nahý Újezdec, obec (4 of 7 out, 2 of 6 back) both ways, so the village has a bus each way; the turn-off (0.3 km) is an exception.',
 '731': 'Two roads. Real by Strahov 12:15, (12:40), 14:15, 16:15 out, 13:15, 15:10, 18:20 back; by Cebiv 12:40, 14:35, 15:15, 17:15, 18:20 short, 19:20 out, 14:05, 16:20 back. Each road every 120 with 1 bus: the real rounds 12:15-14:06 and 15:15-17:09 are exactly 2 hours. Cebiv from Stříbro 4 of 6 and Poloučany 0 of 1 without the peak line, so 731 Poloučany (14:35 exact; 18:15 for the 18:20 to Cebiv; back 16:55 and 19:55 halfway between the hourly ones, no real bus). Cebiv out by Horní Kozolupy village (trip 21): the village then has 8 of 5. Back by Čeliv and Poloučany (trip 24), so both have a bus each way. Leaves Stříbro at :15 with 735, as the real ones do (12:15, 14:15, 15:15, 16:15, 17:15).',
 '732': 'Lhota exact. Milíkov has only 7:26 / 7:36: a place of its own, so the same bus runs it at 15:26 / 15:36 (every 480 = 7:26 exact).',
 '733': 'Per pair of ends 3 or fewer: exact. Three roads / ends, 1 bus each. By Kšice the two school rounds to Sviňomazy (13:15, 14:15) run on to Pernarec, so one bus covers all four departures of that road; the return of the second is 35 minutes later than the real 14:35 (named). The real 16:20 (by Kšice to Ostrov) is typed once, on the Budeč bus. Malovice: 2 real out, typed 4 (the road of trip 25 for all three, no extra bus).',
 '734': 'Exact.',
 '735': 'Stříbro - Černošín 7 / 5, Černošín - Planá 4 / 5; 7 needs every 60 (every 80 gives 6). 2 buses. Out on trip 21 by Pytlov, náves (no other way to serve that stop, 3 minutes), back on trip 18 by Týnec and Svahy, from and to Planá railway station (trip 14 for the first 6 minutes). Chodová Planá: 723 gives 8 of 9 / 8 of 8; trips 15, 19, 28, 26 named.',
 '736': 'Bor 1 / 1 exact. The same bus, free from 15:37 to 22:11, runs the 13:20 from Kladruby (trip 16, as 21:20) and the 11:15 from Stříbro by Vrbice and Láz (trip 7, as 19:15), so both villages have a bus each way. 15:40 / 16:00 and the run-on 14:24 on 739 + 736; the 14:40 named (29 and 33 minutes from 14:11 and 15:13).',
 '737': 'Exact; the 24-hour timetable of the line is every 480 within 5 minutes.', '738': '3 / 2 exact; third way back without a real bus. Back on the road of trip 10 (16:50) by Stříbro railway station, 1 minute more.',
 '739': '4 / 3 with the run-on trip. The three other rounds exact with 1 bus; a fourth slot for the 10:42 / 11:45 (arrival at Stříbro 12:21), free. 739 + 736: marked run-on 739/20 - 736/12, and the bus of trip 19 brings it there; no extra bus against a line of its own for the 736 shorts.',
 '740': '3 / 2 (12:12 on order) exact, 1 bus; the 11:52 free.',
 '760': 'Stod 1 / 1 (and the 11:55), Heřmanova Huť 2 / 1; all exact, 1 bus each. One bus for both is not possible: 15:10-18:34 and 16:15-17:00 overlap.',
 '741': 'The real one-bus chain 13:35-15:35 on four rows, 1 bus: every ordinary trip within a minute. The two on-order trips are the ways back at another minute. Olbramov - Černošín (6:13, 6:52) not typed.',
 '761': '2 / 2. Olbramov on order (15:03 / 15:08): costs nothing inside the stand at Černošín; the village has only morning buses otherwise. The 13:36 calls at B4, B12, B6: road of trip 9 for both, so the 16:18 leaves at 16:24.',
 '746': '4 / 3 at uneven minutes. Every 90 with 1 bus (5 / 5); every 120 leaves a real bus an hour from a departure; exact needs 2 buses from the bus station, 3 from the railway station. By Stan out (trip 7, no longer). To and from the railway station (trips 7 and 12), still 1 bus.',
 '742': '3 / 3 (and 11:05 / 11:45). Exact needs 3 buses, because 14:00 and 14:15 cross. One bus with the 14:15 at 14:34 and the 16:35 at 16:53 (19 and 18 minutes). Every 120 would move all three from Bor by 21 minutes. Kurojedy: Málkovice and Malovice have no other bus.',
 '743': 'Two roads that both leave Bor at 12:40, exact. The 16:20 (trip 21: Borovany, Boječnice and Darmyšl) stands on the bus of the Lužná school run, so Boječnice keeps 3 of 3. Darmyšl 5 minutes later than really: out by Prostiboř.',
 '744': 'One-way round, 2 + the 17:50 to Stráž, exact.',
 '745': 'To Rozvadov 5 out (with the 11:55), 4 back. Every 90 (6 / 5) with 1 bus; exact needs 3 by Hošťka, 2 on the straight road. Out on trip 11 (54 minutes, by CPI Park Mlýnec, Mlýnec, Újezd, Hošťka): Hošťka from Bor really 2, Mlýnec and Újezd 3. Checked with the slowest: 15:20 + 54 = 16:14, away 16:17, + 29 = 16:46, away 16:50. check_design reports the evening slot 1:17: the real 10:20 back needs 34 minutes by Mlýnec, the row does not go there. Shift line: Přimda 14:15, 17:10, 18:05 exact, Bor 13:35, 15:40 exact, 17:50 at 17:35 so that the bus is at Přimda for the 18:05.',
 '747': '747 2 / 2 and 763 2 / 2. Apart 2 + 1 buses, together 2, all exact. The run-on 763/6 - 747/10 is marked, 763/4 - 747/8 (13:49 / 13:50) is the same bus by the minutes. From Tachov to 763 people change at Bor.',
 '763': 'On 747.', '748': '1 / 1 exact.', '749': '4 / 4 with the 13:54, which is on 749 + 755. Every 120: 13:10 and 17:10 exact, 15:20 ten minutes earlier.',
 '755': '1 / 1. Marked run-on 749/14 - 755/5: 755 needs an every-480 line of its own anyway, so the join costs nothing. Back to Tachov, u Rybeny, the real end (trip 8, 19 minutes), then empty to the bus station.',
 '750': '8 / 8 with the shorts at Studánka: every 60. Stará Knížecí Huť 1 / 1 exact; back by Mýto (road of trip 12, 7:15) because Mýto has one real bus into Tachov (752, 12:45).',
 '751': '3 / 2, all at :15 and :10 every two hours: every 120 is exact and the plainest form, 1 bus as every 480 would need. Out by Částkov, obec (trip 7), free.',
 '752': '4 / 4, all at the real minutes, 1 bus. Road and time out of trip 17 (28 minutes; trips 13, 11 and 15 have the same stops and take 30): 17:40 is at Zadní Milíře 18:08, away 18:10; the others arrive at :37, :37 and :40 and leave a minute later, as really. With 30 minutes for the 17:40 the bus would miss the 18:10.',
 '753': '5 out to Přimda, 2 back, all typed. Three lines, 3 buses, four rows each, all real minutes exact. Ways back from Přimda without a real bus after 14:09, 17:00 and 17:26: the first by trip 8 (Újezd, Mlýnec, Labuť, 44 minutes: Tachov 14:53, on at 14:55), the last by trip 12 (Újezd, Mchov, 39 minutes), so that these places have a bus to Tachov, really only in the morning.',
 '754': 'The real one-bus day 13:05-18:29 on four rows every 120. Shifts exact at Urbanity Campus (14:06, 18:06) and Halže (13:30). Every 60 plus a Branka line would need 2 buses and send two buses out at 14:06.',
 '757': 'The real minutes are every 240 (7:30, 11:30, 15:30, 19:30 from Tachov).', '764': '1 / 2 exact, 1 bus; ends at the last Czech stop.',
 '756': '5 / 5 on two roads. Every 120 on four rows = the real round 13:10-14:56 with its marked run-on 756/14 - 756/13; 1 bus. Žďár exact; back by Karlín (trip 4), which has no other bus.',
 '758': '3 / 3 exact.', '759': '1 / 1 exact; the way back on order.',
 '495712': '9 / 9. Every 60 with 1 bus over every main stop both ways, the second bus of the real network (13:10, 14:07, 14:45 from Novasport, 15:39) on a line of its own with Novasport, U penzionu, Stadtrodská MŠ and Rotarex. The slowest real run, 16:00 by kasárna, takes 32 minutes; the row does not go by kasárna (23 to 25 minutes).',
 '496711': '7 real rounds at :37 and :42 in turn (and 19:42): every 60 at :40, all within 5 minutes.'}
LINKS = [('490739', 20, '490736', 12, 'Kladruby, Zadní', '14:22', '14:24', 'typed', '739 + 736'), ('490749', 14, '490755', 5, 'Tachov, u Rybeny', '14:09', '14:09', 'typed', '749 + 755'),
 ('490756', 14, '490756', 13, 'Planá, železniční stanice', '14:08', '14:10', 'typed', '756 (one trip in two pieces, to its real far end)'), ('490763', 6, '490747', 10, 'Bor, autobusová stanice', '15:49', '15:50', 'typed', '747 + 763')]
dep = lambda tr: [t for t in sorted(tr, key=lambda t: t['dep']) if 720 <= t['dep'] < 1200]
def count(L):
    o = {}
    for t in dep(T[L]): o.setdefault(t['sp'] % 2, []).append(t)
    return len(o.get(1, [])), len(o.get(0, []))
OUT = {}                                                  # typed departures 12-20 per line number and row direction (odd = the timetable's first direction)
for L, x in S.items():
    for s in x['sim']:
        for g in s['legs']:
            q0 = g['real'] if g.get('real') else [(m + prev[1]) % s['every'] for m in prev[0]] if g['untimed'] and 'numbered' in (g.get('note') or '') else []      # a run-on row leaves when the row before it arrives
            prev = (g.get('real') or q0, g['rt']); n = sum(1 for q in q0 for m in range(q, 1440, s['every']) if 720 <= m < 1200)
            for l in g['lines'][:1]:
                if g['fr'] == g['to']: OUT[l, {'496711': 1, '744': 0}[l]] = n; continue           # one-way rounds
                d = next((t['sp'] % 2 for t in T[l] if [lib.AL(lib.nm(z)) for z in t['stops']][:1] and g['fr'] in (st := [lib.AL(lib.nm(z)) for z in t['stops']]) and g['to'] in st[st.index(g['fr']) + 1:]), None)
                if d is None:
                    st0 = set(g['stops']); d = max(((len(st0 & set(lib.AL(lib.nm(z)) for z in t['stops'])), t['sp'] % 2) for t in T[l] if all(a in (q := [lib.AL(lib.nm(z)) for z in t['stops']]) for a in g['stops'][:2]) and q.index(g['stops'][0]) < q.index(g['stops'][1])), default=(0, 1))[1]
                OUT[l, d] = OUT.get((l, d), 0) + n
def typed(L): return OUT.get((L, 1), 0), OUT.get((L, 0), 0)
def mins(s): return '; '.join(f"{sh(g['fr'])} " + ' '.join(hm(m) for q in [g['real']] for m in sorted(z for r in q for z in range(r, 1440, s['every']) if 720 <= z < 1200)) for g in s['legs'] if g.get('real'))
if TABLE:
    print('| Line | Simutrans line | Every | Minutes 12-20 | Buses | Real out / back | Typed out / back |\n|---|---|---|---|---|---|---|')
    for L in sorted(T):
        x = S.get(L); r, t = count(L), typed(L)
        if not x or not x['sim']: print(f"| {LAB.get(L, L)} | on 747 | | | | {r[0]} / {r[1]} | {t[0]} / {t[1]} |"); continue
        for i, s in enumerate(x['sim']): print(f"| {LAB.get(L, L) if not i else ''} | {s['name']} | {s['every']} | {mins(s)} | {s['need']} | " + (f'{r[0]} / {r[1]} | {t[0]} / {t[1]} |' if not i else ' | |'))
    sys.exit()
o = ['# Tachovsko: method check, 22 Dec 2026', '', 'Timetable of Tue 12 Jan 2027 (CIS JŘ export of 22 Dec 2026, with the changes of 4 January to 751 and 753). Real = trips that leave their first stop 12:00-20:00, first direction / second direction of the timetable; '
     'typed = departures 12:00-20:00 of the rows, run-on rows counted for their own line. All bus termini are loops (typed = real - 61 mod every). On-order trips are marked (order).', '',
     f"Totals: {len(T)} public lines, {sum(len(x['sim']) for x in S.values())} Simutrans lines, {sum(len(s['legs']) for x in S.values() for s in x['sim'])} rows, {sum(s['every'] == 480 for x in S.values() for s in x['sim'])} lines every 480, "
     f"{sum(s['need'] for x in S.values() for s in x['sim'])} buses. The real timetable needs at least 53 buses over the day (trips chained at the same town, no empty runs), at most 38 trips are under way at once (15:40).", '']
ORDER = {('731', 56), ('740', 12), ('741', 7), ('741', 8), ('754', 24), ('759', 8), ('761', 11), ('761', 14)}
for L in sorted(T, key=lambda l: (l in LAB, l)):
    x = S.get(L); r, t = count(L), typed(L); o += [f'## {LAB.get(L, L)}', '']
    for d in (1, 0):
        q = [z for z in dep(T[L]) if z['sp'] % 2 == d]
        if q: o.append(('- real out: ' if d else '- real back: ') + ', '.join(f"{hm(z['dep'])} {sh(lib.nm(z['fr']))} - {sh(lib.nm(z['to']))} {hm(z['arr'])}" + (' (order)' if (L, z['sp']) in ORDER else '') for z in q))
    for s in (x or {}).get('sim', []): o.append(f"- **{s['name']}** every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}: {mins(s)}; running {' / '.join(str(g['rt']) + (' (no time typed)' if g['untimed'] else '') for g in s['legs'])} min")
    o += [f'- real {r[0]} / {r[1]}, typed {t[0]} / {t[1]}', f'- {WHY[L]}', '']
o += ['## Shared roads', '',
 'Mean wait of a passenger who comes between 12:00 and the last real bus.',
 '- Stříbro - Těchlovice - Záchlumí: 731 and 735 both leave at :15, as the real ones do five times of the afternoon (train connection); really 23 minutes, typed 26; back 30 and 20. Both are on their real minutes and stay.',
 '- Bezdružice - Konstantinovy Lázně: 731 :25, 746 every 90, 731 Poloučany :55; really 31, typed 19; the other way 30 and 20.',
 '- Planá - Dolní Jadruž: 723 :34, 756 :15 in odd hours, 757 and the Žďár bus; really 18, typed 18; back 23 and 22.',
 '- Bor - Nová Hospoda: 722 :38, the others at the real minutes; really 20, typed 18. Bor - Přimda: 34 and 28, back 35 and 34. Stříbro - Bor: 30 and 25.',
 '- Stříbro - Kladruby: all at real minutes; really 20, typed 22; back 21 and 20.',
 '- Plzeň - Kozolupy: only 722 (neighbours turn off before or start there); really 26, typed 29; back 43 and 29.',
 '- Bezdružice - Úterý: 731 :58 and 366 of Plzeň-sever 14:18; Úterý - Bezdružice: 731 :15 and 366 13:32.', '- Tachov - Dolní Výšina: 752 at its real minutes, 764 16:03 and 19:03. Tachov - Halže: only 754.', '',
 '## What the shared checks leave', '',
 '- check_design.py: 1-minute turns are all real ones (732, 733 Budeč, 739 + 736, 740, 741, 743, 749, 749 + 755, 750 Stará Knížecí Huť, 752, 753, 753 Třemešné); 5 rows only on the run-on lines 739 + 736, 747 + 763 and 749 + 755.',
 '- settle_check.py --min 2: only Tachov, poliklinika (723 goes into Nahý Újezdec instead; sentence on the card), Tachov, Chodská u mostu 12 of 14 and Stříbro, kino (the town line passes it twice a round). share_check.py: none.', '']
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(o))
with open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['licence1', 'trip1', 'licence2', 'trip2', 'place', 'arrival', 'departure', 'typed or dropped', 'where / why']); w.writerows(LINKS)
print('written; totals line:', o[4])
