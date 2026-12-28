"""Writes through-links.tsv and method-check-2026-12-28.md: per line the real trips 12:00-20:00 each way with the nearest typed bus (minutes later +, earlier -), what is typed, what is left off, buses, the hand decisions (WHY).
Run after scripts/run.py:  python3 -X utf8 authoring/write_method_check.py"""
import collections, csv, importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]
sp = importlib.util.spec_from_file_location('compare', os.path.join(HERE, 'compare.py')); K = importlib.util.module_from_spec(sp); sp.loader.exec_module(K)
T, S, hm, lib = K.T, K.S, K.hm, K.lib; CFG = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); COV = lib.load('schedule.json')['_coverage']
# ---- the run-ons (registers/LBK/through.tsv, "přímý vůz")
DEC = {('670311', 11): 'typed: 311; the same number there and back, the bus goes on from Vesecko to Bukovina and turns there',
 ('670358', 5): 'typed: 358 + 553', ('670358', 7): 'typed: 358 + 553', ('670553', 8): 'typed: 358 + 553 from Lomnice 14:46; the piece from Košov is on 553 Košov, change at Lomnice',
 ('670541', 12): 'dropped: one link; a join takes one of two rounds from 541 and one of three from 505 onto a new every-480 line; no bus saved. Both trips typed, change at Semily, Terminál 16:29 / 16:35',
 ('670541', 10): 'typed: 541 + 543, six rows, the same bus as 543 alone; 541 keeps a line with its two other rounds',
 ('670543', 13): 'typed: 541 + 543, one row Semily - Svojek', ('670543', 15): 'typed: 541 + 543, the turn at Svojek',
 ('670861', 13): 'dropped: one link; 861 is an every-60 line, a join needs a new every-480 line beside it and 1 bus more; 864/14 is named on cards 861 and 864',
 ('670945', 5): 'typed: 945 + 942, one row by Horní Dušnice',
 ('670951', 25): 'dropped: one link; 951 every 60 and 953 every 120 are interval lines, a join needs a new every-480 line. Both trips typed, change at Vysoké 15:46',
 ('670952', 24): 'dropped: one link; 951 and 952 are every-60 lines. The bus of the 16:18 goes on to Rokytnice as 952',
 ('670963', 16): 'typed: 963 + 966, every 120', ('670964', 7): 'typed: 964 Studenec, one row by Horka',
 ('670966', 20): 'dropped: one link; 966 (963 + 966) and 960 are every-120 lines. Both trips typed, change at Jilemnice 18:39 / 18:47',
 ('670968', 9): 'typed: 968, one row by Svojek', ('670968', 11): 'typed: 968, one row by Svojek', ('670968', 15): 'typed: 968, one row by Svojek'}
R = list(csv.reader(open(os.path.join(PIPE, 'registers', 'LBK', 'through.tsv'), encoding='utf-8'), delimiter='\t')); H = R[0]; own = {l for x in json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))['lines'] for l in x['lic']}
led = [['licence1', 'trip1', 'licence2', 'trip2', 'place', 'arrival', 'departure', 'decision']]
for r in (dict(zip(H, x)) for x in R[1:]):
    if r['second_leaves_12_20'] == 'yes' and {r['licence1'], r['licence2']} & own: led.append([r['licence1'], r['trip1'], r['licence2'], r['trip2'], r['place'], r['arr1'], r['dep2'], DEC.pop((r['licence1'], int(r['trip1'])))])
assert not DEC, DEC
csv.writer(open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8', newline=''), delimiter='\t', lineterminator='\n').writerows(led)
WHY = {
'301': '4 out, 3 back: exact, 1 bus. Every 90 also has 1 bus but moves the 15:32 and the 15:58 by 30 minutes.',
'302': 'Hourly in reality, one ring row.', '310': '4 rounds on :20 - :23: every 60 on the real minute, 1 bus like the exact form. With 550 2 minutes apart Terminál - nemocnice, as the real two; not moved.',
'311': 'Marked run-on of the same number at Vesecko (14:00 - 14:01). A row Vesecko there and back would have one time where the others have two or three: a bus passes every row once a round, so all rounds go to Bukovina. Way back by Malý Rohozec (trip 14), else the district has no bus towards the town.',
'350': '3 out, 2 back to Jičín: exact (ruling 3; corrected after the review of 28 Dec, before: every 120). 2 buses: 11:02 - 12:16 / 12:25 - 13:40 / 13:53 - 15:20 / 16:37 - 17:52 / 19:02 and 12:00 - 13:23 / 14:40 - 15:55 / 20:00. The third time back must lie between 12:20 and 12:28: the real 4:30 (= 12:30) needs a third bus. Out the road of trip 19 (its Paceřice, Rovensko); back trip 24 to Turnov and trip 22 on. 12:00 / 12:02, 19:02 / 19:02 and Turnov 15:33 / 15:32, 17:30 / 17:32 with 550, whose hours these really are. 350 Rovensko: the real bus turns in 1 minute at 18:00 after a trip of 25 minutes; with the 27 of the 13:47 it would miss it, so 18:04; back to Na Lukách as the real ones.',
'550': '6 each way Lomnice - Turnov, 5 / 5 on to Liberec, on one clock: every 60, 3 buses; exact on two lines 5 buses. Průmyslová zóna (Ohrazenice) in both rows after the review: real 13:23 and 14:35, typed :22 and :37; 2 minutes on the road, taken from the stand at Terminál (trip 18 stands there) and from the 7 minutes at Liberec. Without Fügnerova, which only trip 14 passes. Shift bus Vesecko 13:42 / 14:20 exact (also 5:42, 22:20): its end has no other line but 311 at another stop; the 12:46 and the 14:32 are so typed twice.',
'546': '1 out, 2 back. The second way out is the real 10:26 repeated.', '358': 'Three links of 12:00-20:00, all three rounds joined, 4 rows, 2 buses. No times at Rovensko.',
'553': 'Košov, Hoření Lomnice and Karlov have only 553. Exact with the real 1-minute turn (review). With 555 on one line it would save a bus, but the round of 555 would stand three times in the stop list (5 rows).', '555': '3 rounds, exact.', '353': '1 / 1, exact; 0 minutes at Křenovy in reality, 2 here.',
'542': 'One real bus, no two trips alike: four rows of one time each, all real, 1 bus. Two plain lines need 2 buses and leave Semínova Lhota one bus of two. The far check lists 13:20 at Žernov: an artefact, the row passes Rovensko twice.',
'355': '6 / 6: every 60, 2 buses, as with exact. The real 14:22 needs 21 minutes to Malá Strana, 41 with Mokrý and Ploukonice: Vyskeř at :05 (review; :02 was a minute short). Back by the two places as well (road of 364/6 and of 355/11 the other way, 39 minutes): 38 minutes left at Na Lukách.',
'364': '5 out, 4 back with Hubálov: every 90 + Hubálov exact, 2 buses; all exact 3. With 365 and 717 10 departures for 10 to Svijany.', '365': '2 / 3, exact, 1 bus with 18 to 54 minutes at the ends.',
'501': 'Two roads. Tuhaň 7 / 7 every 60. Pohoří 3 out, 4 back, with the short ones Lomnice - Jičín 5 / 4: exact 2 buses with ten values, every 60 on the same minutes also 2: hourly (ruling 1). Lomnice - Jičín 18 for 12.', '502': '0 out, 2 back, exact. Together with 501 at Jičín 12:32 and 18:32, where really only 502 runs; at Lomnice it fills the two hours without 966.',
'543': '541/7 + 541/10 + 543/13 + 15 + 16 (marked at Luční, Libštát, Svojek), then 543/27; 543/6 (12:12) closes the round: one real bus, 6 rows of one time, 1 bus, as many as 543 alone. Typed as a through bus after the review; Luční 14:50 so that Terminál keeps 14:55.', '505': 'Two pairs of ends, 1 bus each, 2 real buses. Trip 4 by Příkrý and trip 17 by Podolí on the straight roads.',
'541': '3 / 3, the first round on 541 + 543. The other two exact, 1 bus with 1 minute at Loktuše in reality; here 2, so 15:35 -> 15:32.', '861': '5 / 5: every 60 with 1 bus on the real :35 / :00, exact 2 buses.', '530': 'Shift line, every 480 in reality (4:49, 12:49, 20:49 / 6:08, 14:08, 22:08).',
'862': '4 / 4 (3 / 2 from and to Turnov): exact, 2 buses; every 120 needs 2 as well and moves trips by up to 55 minutes. Prosíčka and Vrát: trip 1 at 5:09, on order; a line of its own is 1 bus more.', '864': '4 / 3 + 1: every 120, 1 bus, within 5 / 15 minutes; exact 2 buses.',
'951': '5 - 6 each way on :35: hourly, 2 buses, as with exact.', '952': '7 / 6 Vysoké - Semily, 5 / 6 beyond: hourly on :38 / :18, 3 buses; every 80 has 6 and loses the minutes.',
'953': 'Tanvald - Vysoké 7 / 4, Vysoké - Jilemnice 5 / 5 on one clock: hourly, 3 buses. Stanový (3 stops, on order, 1 / 1 in the afternoon) by every second bus: 4 rows every 120, the same 3 buses. Sklenařice from Tanvald 4 for 5 on 953; 747 every 60 (Jablonecko) runs there too.',
'960': 'Semily - Jilemnice 7 / 7, Liberec - Semily 5 / 4 (at Liberec 5 arrivals), Vrchlabí 2 / 2. Odd and even hours are two real patterns. Every 120 with 4 out is thinner than reality, so both hours are typed; the even hours go to Vrchlabí, the real end: 6 buses, 5 without Vrchlabí.',
'900': '4 / 4 to Rokytnice, 3 / 5 to Jablonec: two lines every 120 on the real minutes, 6 buses. Out by Turnov (trip 13): the direct ride Tanvald - Turnov (2 real) stays, no bus more.', '940': '1 / 1; the way back is the real 5:40.',
'941': '4 / 3, exactly every 120. The real minutes need 3 buses (0 and -1 minutes at Rokytnice); :59 and :54 need 2.', '942': '945 and 942 are one bus in reality to the minute (15:59 - 16:00 at the railway station): apart 2 buses with an empty way each, joined 1 and none.', '945': 'On 942.',
'944': '2 / 2, one by Jablonec and one straight each way: all by Jablonec, one road, 1 bus.', '946': '3 rounds each way round, one bus: exact; every 120 moves the 17:23 by 20 minutes.', '947': '4 / 4 regular: Martinice exactly every 120, 1 bus; the 14:20 / 15:30 is an hour from it: 1 bus of its own. Ski season trips 3, 6, 7, 10, 45, 46 named only (the scope counts 12 trips without them, the reader 18).',
'949': '949 3 / 3, 948 3 rounds; apart 2 + 1 buses, together 2 (no mark): 3 rows every 120.', '948': 'On 949.', '963': 'Link 963/16 - 966/15 (and 963/4 - 966/5 in the morning). Every 120 on real minutes: 2 buses for 963 + 966 together, 2 + 1 apart. The connection at Jilemnice (:15 / :18) stays.', '966': 'The hours between: 2 out, 1 back, exact.',
'965': 'Shift bus and school bus. 965 + 963: 963/14 (Škoda Auto 14:12), then 965/7 and 8, one bus, 4 rows; apart 2 buses.', '964': 'All eight real trips exact with the two real buses; the marked run-on at Horka is one row.', '968': '5 rounds, one real bus, three of them marked at Svojek: two ring rows every 120, 1 bus.'}
rows = [s for x in S.values() for s in x['sim']]
out = ['# Method check, Semilsko, 28 Dec 2026', '', 'Timetable: export of 25 Dec 2026, Tue 12 Jan 2027 (the regular one for 900, 941, 942, 944, 945, 951, 952; 505 as during the closure). Real trips = leaving their first stop 12:00-20:00. A minute off = the nearest typed bus of the same number on the same road (plus: later).', '',
       f"Totals: {len(S)} cards, {len(T)} public lines; {len(rows)} Simutrans lines; {sum(len(s['legs']) for s in rows)} rows; {sum(s['every'] == 480 for s in rows)} every 480; {sum(s['need'] for s in rows)} buses. Really 55 trips are on the road at once at most, and the trips of the whole day chained by town need 76 buses.", '']
for L in T:
    x = S.get(L); sims = x['sim'] if x else []; g = collections.OrderedDict()
    for par in (1, 0):
        for t in sorted((t for t in T[L] if t['sp'] % 2 == par and 720 <= t['dep'] < 1200), key=lambda t: t['dep']):
            b = K.near(L, t); g.setdefault((lib.nm(t['fr']), lib.nm(t['to'])), []).append(hm(t['dep']) + (f" ({b[0]:+d})" if b and b[0] else '' if b else ' (none)'))
    out += [f"## {L}  ({sum(s['need'] for s in sims)} bus{'' if sum(s['need'] for s in sims) == 1 else 'es'})", '', 'Real: ' + ('; '.join(f'{a} → {b} {", ".join(v)}' for (a, b), v in g.items()) or 'nothing in the afternoon'), '']
    for s in sims:
        P = s['every']; out.append(f"- **{s['name']}**, every {P}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(f"{q['fr']} → {q['to']} " + ('runs on, no time' if q['untimed'] else ' '.join(hm(m) for m in sorted(m for r in q['real'] for m in range(r, 1440, P) if 720 <= m < 1200)) + f" (typed {', '.join(map(str, q['set']))})") + f", {q['rt']} min" for q in s['legs']))
    out += ['', WHY.get(L) or CFG['unmodelled'].get(L, ''), '']
out += ['## Run-ons, 12:00-20:00', ''] + [f'- {r[0][3:]}/{r[1]} → {r[2][3:]}/{r[3]}, {r[4]} {r[5]} / {r[6]}: {r[7]}' for r in led[1:]] + ['', '## Coverage', '', f"{COV['served']} afternoon stops, {COV['here']} on this page's lines; exception: {', '.join(COV['uncovered'])}.", '']
open(os.path.join(ROOT, 'method-check-2026-12-28.md'), 'w', encoding='utf-8').write('\n'.join(out))
print(out[4]); print('run-ons:', collections.Counter(r[7].split(':')[0] for r in led[1:]))
