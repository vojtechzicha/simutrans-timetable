"""Writes method-check-2026-12-22.md from config.json, trips.json, schedule.json and the draft's snapshot: per public line the real trips 12:00-20:00 each way, what is typed, what is left
off, buses draft -> now, and why the form was chosen (WHY, by hand). Run by scripts/run.py --audits."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path[:0] = [os.path.join(ROOT, 'scripts'), os.path.join(PIPE, 'odis-regional-hko', 'scripts')]
import lib, compare as CMP
T = lib.load('trips.json'); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); LINES = CF['lines']; COUNT = lib.load('count_stretches.json'); C = lib.load('line_class.json'); DS = lib.load('day_specific.json')
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; COV = lib.load('schedule.json')['_coverage']
A = {k: v for k, v in json.load(open(os.path.join(PIPE, '_snapshots', 'olk-2026-12-22', 'olomoucko', 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}
WHY = {
 '302': 'Interval. 11 out and 9 back on the main road, 5 each way on the fast road: every 40 is the plainest interval with at least 11, every 90 the one with at least 5. The fast road out is that of the 15:55, which calls at Křelov.',
 '303': 'Interval, the nearest to 6 out; one bus makes it. 4 come back.', '304': 'Interval, every 80 on the same 2 buses that every 90 needs: 6 each way for 5, so that with 309 the road Litovel – Luká has the real number. To Červenka, the real end of one trip each way, because the 2 buses reach it anyway; back by Haňovice, ZD as the 13:10 from Hvozd.',
 '305': 'Exact, 2 each way.', '306': 'Exact, three rows: Kadeřín there and back, then the round by Podolí, which only this line serves.', '307': 'Exact. Nové Zámky 3 rounds; the other bus runs the 12:20 and 14:45 and in its free time the round by Chudobín and Haňovice (13:55, once more at 15:23).',
 '308': 'Exact, 2 each way.', '309': 'Exact, the two real buses apart.', '310': 'Exact, four rows: the two real rounds of one bus, the second back as 308 (310 14:27 to Střeň 14:48, 308 on at 14:50).', '312': 'Exact, four rows: the real runs of its one bus.', '313': 'Interval, the nearest to 4; the round to Hnojice apart (exact).',
 '321': 'Interval, the nearest to 7 (short trips to Břevenec counted). From UNEX, the real end of 3 trips out and 2 back; no bus more.', '323': 'Interval to Úsov, the nearest to 4; Medlov exact, 3 each way. Back from Úsov by Zadní Újezd.',
 '325': 'Interval, the nearest to 6. From UNEX, no bus more. Back with the stop Nová Dědina, rozcestí, as the 15:10 from Libina.', '326': 'Three ends: Újezd (interval, out by UNEX as the 16:05), Paseka horní konec from UNEX (exact, 3), the round by Brníčko (exact, 2).', '327': 'Exact, 1 each way.', '335': 'Interval, the nearest to 10; the industrial zone is the real end of 3 out and 4 back. 335 Dětřichov exact, four rows with one bus: the 14:05 out and the 14:30 back by Pňovice are real 310 trips, the 16:28 is a 335. Renoty and Dětřichov have no other bus from Uničov.',
 '336': 'Interval, the nearest to 5 one way.', '922': 'Exact. Without it the villages on the road have one bus to Uničov (Bruntálsko types the 12:30) where two run.',
 '328': 'Exact, 3 each way, to Hraničné Petrovice.', '329': 'Interval, as ruled: every two hours, 4 each way for 4 and 4 between Šternberk and Štěpánov. The short 17:25 from Stádlo to Šternberk is left off.', '330': 'Exact, 2 each way.', '331': 'Interval, the nearest to 4.', '332': 'Exact, 4 rows: four rounds of one bus on two roads past Řídeč, two each. An interval would need a line for each end, 2 buses.',
 '333': 'Exact, 3 each way; the two halves that meet at Domašov are one line. The evening shuttle Město Libavá – Domašov apart (exact).', '334': 'Exact, 3 to Město Libavá; four rows, one bus as in reality.', '921': 'Exact, to Rýmařov on the road of the 13:00. 921 Chabičov because Hlásnice and Chabičov would keep half their buses without it.',
 '923': 'Exact. 923 Moravský Beroun is the bus of licence 890923: without it Horní Loděnice, Nové Dvorce and the road Šternberk – Olomouc are thinner than reality. Three rounds with its one bus: the 11:35 fills the gap Šternberk – Olomouc between 12:00 and 13:44.',
 '340': 'Interval, the nearest to 10.', '341': 'Interval, the nearest to 5–6 to Pohořany. Jívová exact, four rows, the real day of its one bus.', '342': 'Exact, 1 each way.', '343': 'Interval to MORA; Domov důchodců exact, 2 each way; the round by Bukovany exact, 2.',
 '344': 'Interval, the nearest to 4 back; both ways by Mrsklesy, which has no other bus towards Velký Újezd.', '345': 'Interval, the nearest to 6 on this road; with 344 and 345 Hranice 12 each way at Velký Újezd, the real number. 345 Hranice takes in Doloplazy (as the real 12:30 out and 17:50 back) and Výkleky (as the 16:20 and 14:35): one bus has 60 minutes to spare for it.', '346': 'Interval; with the through line 8 each way for 8 and 7. Out by Nelešovice, the road of the 11:56: its only buses from Olomouc.', '347': 'Interval, plus exact 3 each way by the other road: Svésedlice needs it towards Olomouc and Přáslavice, back on the road of the 12:50.',
 '348': 'Exact. The bus of the round to MORA runs the 342 round 14:30 / 14:40 while it waits there; the bus of the Grygov round the 14:35 to Čechovice.', '350': 'Interval, one bus as in reality.', '351': 'Interval, the nearest to 4.', '364': 'Intervals per end; 364 + 346 is the through join (evidence below).', '370': 'Interval to Slatinice, the nearest to 10; Sigma exact, 2 each way.',
 '371': 'Interval, the nearest to 6 out. Only 1 comes back; typed at the outbound rate because the villages have no other bus of this line and one bus makes it.', '372': 'Exact, its three real trips.', '373': 'Exact, one trip a day each way.', '374': 'Interval over the whole road; Senice – Loučka exact, 3; by Cholina 2, the 12:45 and the 14:30.',
 '375': 'Exact, 3 each way.', '377': 'Interval, the nearest to 4 out.', '378': 'Exact.', '392': 'Interval, the nearest to 5 and to 4.', '411': 'Interval, the nearest to 6, from Tržnice: 3 of 6 real trips start there and 4 of 6 end there. To the bus station it would need 2 buses.', '500': 'Interval with the exact Kojetín trip: 9 each way together.',
 '332001': 'Exact.', '940831': 'Exact: one trip each way a day.', '721308': 'Exact: all 12 trips of the day are slots, none is added.'}
PARKED = {     # designed, then left out: the values, should a coach turn up
 '000015': ' If it is ever wanted, every 480: Plzeň, CAN 12:30 (209) → Olomouc, autobusové nádraží, 380 minutes; empty to Brno, 60 minutes; Brno, ÚAN Zvonařka 4:25 (204) → Plzeň, CAN, 275 minutes; 2 coaches. Read on Tue 5 Jan 2027: until 31 Dec 2026 it runs only on Mondays out and Wednesdays back.',
 '000277': ' If it is ever wanted, every 480: Karlovy Vary, terminál 8:30 (449) → Olomouc, autobusové nádraží, 530 minutes; back 0:50 (469), 455 minutes; 3 coaches. At the real 0:55 it would arrive at Karlovy Vary as the next one leaves and need 4.'}
X = CMP.compare(LINES, T); out = []; W = out.append
nl = lambda D: sum(len(x['sim']) for x in D.values()); nb = lambda D: sum(s['need'] for x in D.values() for s in x['sim']); nr = lambda D: sum(1 for x in D.values() for s in x['sim'] for g in s['legs'] if not g['untimed'])
W('# Olomoucko: method check, 22 Dec 2026\n'); W(f"Timetable of Tue 15 Dec 2026. {len(C)} public lines; Simutrans lines {nl(A)} → {nl(S)}, timed rows {nr(A)} → {nr(S)}, buses {nb(A)} → {nb(S)} (draft → now).\n")
W('Per stretch: departures at the first stop towards the second, 12:00–20:00, all rows of the public line together. "Off" = real trips more than 20 minutes from a slot of their line.\n')
W('## Through joins\n')
W('- **364 + 346** at Olomouc, hlavní nádraží. Trips of one line end where trips of the other start, 0 to 6 minutes later, one to one, the same operator, with paired trip numbers (402/502, 404/504, 406/506, 412/512, 428/528; 501/401, 505/405, 509/409, 515/415, 519/419, 523/423). '
  '12:00–20:00: 13:38 → 13:39, 15:12 → 15:13, 17:35 → 17:35 from 346 to 364; 13:24 → 13:26, 14:58 → 15:00, 17:34 → 17:40 from 364 to 346. The records of autumn 2026 have 14 of the 18 buses of 364 on 346 too.')
W('- **343 Bukovany**: 343 to Přáslavice, rozcestí 12:59 and 13:56, on as 347 at 13:00 and 13:57 (one operator, 1 minute, both times).')
W('- One a day in the afternoon, so typed apart: 307 → 302 (13:25), 308 → 310 (14:22 / 14:27), 349 → 345 (15:00 / 15:05), 374 → 378 (12:37), 303 → 306 (14:03 / 14:05), 301 → 304 (14:13), 500 → 501 (16:15).')
W('- **310 back as 308** (one card row, one bus): 310 reaches Střeň at 14:48, 308 leaves it at 14:50 for Náklo, is back at Střeň at 15:05 and goes on to Litovel at 15:06. Typed as the second round of 310.')
W('- **335 Dětřichov with 310**: the 14:05 out and the 14:30 back (310) are one real round, the 16:28 back is a 335; one bus, each row under its real number.')
W('- **348 with a 342 round**: the bus of 348 waits at MORA from 13:50 to 14:54; the 342 round to Domov důchodců (14:30, 14:40) fits in and saves a bus.')
W('- Across the border, named on the cards and typed apart: 346 → 510 at Tršice (12:45, 14:05) and 345 → 518 at Lipník (16:00, 18:10).\n')
for L in sorted(T, key=lambda l: (len(l), l)):
    W(f"## {L} {C[L]['name']}"); W(f"Licences {', '.join(C[L]['lics'])}. Draft: " + ('; '.join(f"{s['name']} every {s['every']}, {sum(not g['untimed'] for g in s['legs'])} rows, {s['need']}" for s in A.get(L, {}).get('sim', [])) or 'no line of its own') + '.')
    if L not in LINES: W(f"Left out: {CF['unmodelled'][L]}{PARKED.get(L, '')}\n"); continue
    W('Now: ' + '; '.join(f"{s['name']} every {s['every']}, {sum(not g['untimed'] for g in s['legs'])} rows, {s['need']} {'bus' if s['need'] == 1 else 'buses'}" for s in S[L]['sim']) + f". {WHY[L]}")
    for a, b in COUNT.get(L, []):
        r1, q1 = CMP.stretch(LINES, T, L, a, b); r2, q2 = CMP.stretch(LINES, T, L, b, a)
        W(f"- {a} → {b}: real {len(r1)} ({' '.join(map(hm, r1))}), typed {len(q1)} ({' '.join(map(hm, q1))}); back: real {len(r2)} ({' '.join(map(hm, r2))}), typed {len(q2)} ({' '.join(map(hm, q2))})")
    far = [x for x in X[L]['trips'] if x['d'] is None or abs(x['d']) > 20]
    W('- Off: ' + ('; '.join(f"{x['t']['S'][0]} {hm(x['t']['times'][0])} → {x['t']['S'][-1]}" + (' (no row)' if x['d'] is None else f" ({x['d']:+d})") for x in far) if far else 'none') + '\n')
W('## Left out of the reading\n'); W('- Trips that run on fewer than four workdays: ' + ', '.join(f"{x['lic']}/{x['sp']} {x['dep'] // 60}:{x['dep'] % 60:02d}" if isinstance(x['dep'], int) else str(x) for x in DS) + '.')
W('- 721308: its 22 other trips are on the Brno buses page.'); W('- Even weeks only, but counted in the day (15 Dec is in an odd week): 303/27, 303/34, 328/21, 328/24, 331/53, 331/54, 333/33, 333/34. All leave after 20:55, so no count or row changes.\n'); W('## Coverage\n'); W(f"{COV['served']} stops served 13:00–19:00, {COV['here']} on this page's lines, {len(COV['elsewhere'])} on the Bruntálsko page, {len(COV['uncovered'])} on none:")
for s, v in COV['uncovered'].items(): W(f"- {s} ({', '.join(v['lines'])}): {v['why']}")
ST = lib.load('settle.json'); assert not ST['open'], 'settle_check rows without a reason: run scripts/07_settle.py'
SR = {}; exec(open(os.path.join(ROOT, 'authoring', 'settle_reasons.py'), encoding='utf-8').read(), SR)
W('\n## Count per part-village and direction\n')
W(f"`settle_check.py` over the five pages of the kraj, empty runs left out: {ST['short']} counts short, {ST['other']} of them of other pages alone. The {ST['short'] - ST['other']} of this page were counted again like with like, real trips and typed departures that start 12:00–20:00 (`scripts/07_settle.py`). {ST['early_rows']} are short by trips that left before 12:00, {ST['named_rows']} by single trips on a road of their own, {ST['town_rows']} by calls counted twice (a count can have two causes). None is open.\n")
W('**Trips that left before 12:00 and pass later.** On an interval line the slot they stand for lies before 12:00 too; where no bus of this page is typed within an hour, the trip is simply not typed.')
for l, (h, v, g) in sorted(ST['early'].items(), key=lambda x: (x[1][0], x[0])): W(f"- {h} {l}: {', '.join(v)}" + (' (at some of them no bus of this page within an hour)' if g > 60 else f' (a bus within {g} minutes)') + '.')
W('\n**Calls counted twice in a town**, in the plain number of calls: trips that never leave the town, and runs the timetable cuts in two at a stop, where the rows run through.')
for z, (a, b) in ST['town'].items(): W(f"- {z}: " + '; '.join(([f"inside the town {', '.join(a)}"] if a else []) + ([f"cut in two after {', '.join(b)}"] if b else [])))
W('\n**Single trips by a road of their own:**')
for l, (h, v) in ST['named'].items(): W(f"- {l} ({h}; {', '.join(v)}): {SR['WHY'][l]}.")
W('\n## Audit flags\n')
for l in ('- Step 4 (`audit-step4.md`): EMPTY on the interval rows. A plain interval has slots with no real bus within 3 minutes by design; the rule for these cards is the count and the nearest interval. FEWER on eight rows: the second card of a line, whose other departures are on its main card.',
          '- Passing check (`audit-passing.txt`): the same trips read stop by stop; the counts per stretch above answer it. 331: its trips inside Šternberk run beside 31 typed departures each way of all lines between the bus station and Dvorská (29 and 36 real).',
          '- Path check (`audit-path.txt`): slots whose real trip takes a variant of the road. 302 by Řepčín, 326 Paseka by Šumperská, 343 by Přáslavice, 345 by Výkleky and by Doloplazy (345 Hranice runs both), 347 by Kocourovec (347 Svésedlice runs it) and by Velká Bystřice, radnice, 364 + 346 by Březce, 370 Sigma by Fibichova, 374 Cholina by Nové Dvory, 375 by Dvořákova.',
          '- `thin_both.py`: 302 hlavní nádraží – tržnice is a variant inside Olomouc. 346 Pekárny – bus station: some real trips start and end at the bus station, here all at hlavní nádraží, the real end of the others. 411 turns at Tržnice, the real end of most of its trips. 344 Přáslavice, Bistro – Kocourovec: 344 runs by Mrsklesy, 345 and 347 have this road. 370 Neptun – Sigma: 2 each way for 4 out and 5 back; 371, 411 and 439 call at Sigma too.',
          '- `village_check.py`: Domašov nad Bystřicí and Střeň count one bus twice where the timetable splits its run into two trips there.',
          '- `06_check.py`: the page\'s own check, every real trip against the rows and every pair of villages in both directions.'): W(l)
txt = '\n'.join(out) + '\n'; P = os.path.join(ROOT, 'method-check-2026-12-22.md'); open(P, 'w', encoding='utf-8').write(txt)
miss = [L for L in LINES if L not in WHY]; assert not miss, miss; print('method check:', len(txt), 'characters')
