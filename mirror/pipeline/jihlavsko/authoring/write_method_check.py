"""Writes method-check-2026-12-22.md from config.json, trips.json, schedule.json and the draft's snapshot: per public line the real trips 12:00-20:00 each way, what is typed, what is left off, buses
draft -> now, and why the form was chosen (WHY, by hand). Run by scripts/run.py --audits."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path[:0] = [os.path.join(ROOT, 'scripts'), os.path.join(PIPE, 'odis-regional-hko', 'scripts')]
import lib, compare as CMP
T = lib.load('trips.json'); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); LINES = CF['lines']; COUNT = lib.load('count_stretches.json'); C = lib.load('line_class.json')
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; COV = lib.load('schedule.json')['_coverage']
A = {k: v for k, v in json.load(open(os.path.join(PIPE, '_snapshots', 'vys-2026-12-22', 'jihlavsko', 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}
OLDKEY = {'182': ['182', '842182'], '100': ['100', '769100'], '931': ['931', '766931'], '263': ['263']}
WHY = {
 '260': 'Interval, hourly as in reality. 255 → 260 (13:30 / 13:35) dropped: one link, and the 13:35 is a departure of the hourly line.',
 '263': 'Through join, two links (12:03 / 12:05 and 15:03 / 15:10), four rows, one bus. Mysletín is a timing point on the way in both directions (real − 60). The way back is the real 14:02 of 259 (no mark in the timetable), plus one departure without a real bus.',
 '195': 'Exact: without the two trips of 193 + 195 (Havlíčkobrodsko) 4 out and 3 back remain. An interval would double the 15:34 or miss an hour. To Petrovice with all four, because the bus stands at Štoky for just that time.',
 '181': 'Interval, 3 buses as in reality. A side line for the 14:11 and 14:31 would only add minutes: Filipovské Chaloupky has 180.',
 '182': 'Interval of four hours for ZDAR (842182), 2 each way, at most 5 minutes off; the round Polná – Jihlava (764182) exact. One public number, two licences, one card. Turn of 1 minute at Jihlava (15:24 / 15:25) as in the timetable.',
 '183': 'Exact, one bus, two rows: the round in each direction. An own round instead of a chain 183 → 184.',
 '184': 'Exact, 3 each way with one bus. The way back by the road of the 6:25 as far as Ždírec and of the 13:20 from there, so Střítež has buses both ways. No bus turns at Heroltice.',
 '186': 'Interval, because Janovice has 4 buses out; the three trips to Kyjov are on it.', '201': 'Interval: every two hours has the real minutes, 4 for 3, 16:58 at 16:53.',
 '202': 'Interval. The real trips stand on one minute an hour both ways, 6 out and 5 back; every 80 needs 2 buses too and bends every minute (coordinator: stays every hour). Back by Jersín and Věžnice as three of the four trips.',
 '261': 'Interval, the nearest to 6 and 5: every 80, 2 buses. The 13:10 from both ends kept.', '262': 'Interval, hourly minutes, 6 out and 5 back; every 80 needs 2 buses too (coordinator: stays every hour). Jiřín both ways: 5 of 6 out and 3 of 5 back call there.',
 '330': 'Interval, plus the exact shift pair to BOSCH Pávov, and one bus for Volevčice that also runs three of the short trips Jihlava – Třešť, all on the real minutes. 330 → 933 (16:50 / 16:55) dropped: one link, and the 16:02 is a departure of the hourly line.',
 '311': 'Interval circuit, four rows with one value each, 3 buses; as two lines there and back the two roads need 4.',
 '331': 'Two intervals of 120 that make an hour together, one bus each. Out by Spělov as the 12:05 and 16:05, back by Spělov as the 15:05 from Batelov: Spělov 4 out for 3, Dolní Cerekev 4 for 4. "Nový Svět" and "Nový Svět, č.15" are two stops of one place, so counts of "Nový Svět, č.15" alone mean nothing. 331 → 332 (13:16 / 13:17) dropped.',
 '332': 'Exact, 1 each way.', '333': 'Interval circuit of four rows every 180, one bus: a bus every 90 minutes, 5 for 5 and 5 for 4. Round with the slowest real times 150 to 156 of 180 minutes. Every 160 (6 and 6) would leave 2 of 160 minutes to spare. Offsets: the smallest distance to the real trips of each road.', '336': 'Interval: 4 each way at 90 to 95 minutes.',
 '337': 'Interval, the nearest to 4 out and 3 back; one bus reaches Radonín too.', '338': 'Interval, the nearest to 5 and 4: every 90, one bus.', '342': 'Exact. Two loops from one stop, one bus instead of two, two rows: a switching pair that saves a bus.', '343': 'With 342.',
 '350': 'Interval on the real minutes, plus the exact fifth bus, which is the only one through Ořechov.', '402': 'Interval, the nearest to 6 each way between Telč and Stonařov: every 80, 2 buses. On the real 13:30 from Jihlava and 13:40 from Telč; it runs close to 400 between Jihlava and Stonařov, as the real buses do.',
 '403': 'Exact, 3 from Jihlava and 2 from Nová Říše, plus the evening pair to Dlouhá Brtnice; a fourth departure costs no bus.', '409': 'Exact, 3 each way, one bus.',
 '410': 'Interval, the nearest to 5 and 4: every 80, 2 buses, 5 to 10 minutes to turn at Jihlava with the slowest real trip. Offsets chosen with 412 (13:25, 14:55 …), not to leave Jihlava together: 13:15, 14:35, 15:55 …. 410 + 337: a switching pair that saves a bus, four rows, every trip real.',
 '412': 'Interval circuit of four rows every 180, one bus: every 90 minutes, 5 for 5 out and 5 for 4 back, three real minutes out kept. Two rows back, because Svatoslav has only the one road and Komárovice towards Jihlava only the other.',
 '413': 'Interval, the nearest to 4 each way.', '420': 'Interval. To BOSCH Pávov over the whole road, because the three buses reach it anyway; so the four real shift trips keep their end. The 14:08 is the one fast trip (45 for 57 minutes).',
 '400': 'Two intervals of 120 that make an hour together: the villages Rančířov, Vílanec and Suchá have 3 real buses out and 4 back towards Moravské Budějovice. The shift trips to BOSCH Pávov are all in the hours of the Suchá line.',
 '931': 'Exact, two lines: the road by Hostětice has its own departure towards Studená.', '932': 'Exact, four rows, one bus as in reality.', '933': 'Exact, four rows, one bus.', '934': 'Exact, 2 each way.',
 '911': 'Interval: every two hours has all six real minutes, 4 for 3, one bus. Turn of 1 minute at Telč as in the timetable.',
 '470': 'Interval circuit with four rows, 3 buses: out always by Otín (5 real, 8 typed), back by turns, so Jeclov keeps its direct buses from Měřín. Shift pair every four hours. 470 + 471: through join, three links (14:25 / 14:27, 16:25 / 16:27, 14:28 / 14:40), every two hours; Kamenice, náměstí is a timing point on the way back. The row out takes the road of the 15:43, by Nové Domky and Jeclov.',
 '472': '472 + 471: through join, two links (13:27 / 13:30, 15:27 / 15:30), every two hours; with 470 + 471 it carries all trips of 471. The way back as the marked morning run 471 → 472 (Třebíč 6:05, Kamenice, škola 7:04 / 7:10).',
 '100': 'Interval. The second line every 120 instead of every 60: 2 buses instead of 4, 12 departures each way for 14 and 11. 100 rychlík (licence 769100): 6 from Brno, 4 from Jihlava; from Brno 2 minutes early, 3 buses instead of 4.'}
X = CMP.compare(LINES, T); out = []; W = out.append
nl = lambda D: sum(len(x['sim']) for x in D.values()); nb = lambda D: sum(s['need'] for x in D.values() for s in x['sim']); nr = lambda D: sum(1 for x in D.values() for s in x['sim'] for g in s['legs'] if not g['untimed'])
W('# Jihlavsko: method check, 22 Dec 2026, after the review of 23 Dec\n'); W(f"Timetable of Tue 12 Jan 2027. {len(LINES)} public lines; Simutrans lines {nl(A)} → {nl(S)}, timed rows {nr(A)} → {nr(S)}, buses {nb(A)} → {nb(S)} (draft → this design); {sum(1 for x in S.values() for s in x['sim'] if s['every'] == 480)} Simutrans lines every 480.\n")
W('Per stretch: departures at the first stop towards the second, 12:00–20:00, all rows of the public line together. "Off" = real trips more than 20 minutes from a departure of their line.\n')
W('**Interval or exact.** 4 or more each way: the nearest interval that gives at least the real number. Every 60 stays where the busier direction has 6 or more real trips on one minute of the hour. 3 or fewer: the real minutes, or every 120 / 240 where that keeps them within 5 minutes.\n')
W('**Versions.** 764181: 3070 (the same trips as 6352, more complete holiday calendar). 764182: 5904, where the evening trip 152 runs at weekends like its partner 151; 3095 has it on workdays. 844201: 178 (the same trips as 919, with the connection notes). 764261: 5828, the closure at Hlávkov until 30 April 2027. 764330: 3620, the newest of three with the same trips.\n')
W('**Joins.** See `through-links.tsv`.\n')
for L in sorted(LINES, key=lambda l: (len(l), l)):
    W(f"## {L} {C[L]['name']}"); W(f"Licences {', '.join(C[L]['lics'])}. Draft: " + ('; '.join(f"{s['name']} every {s['every']}, {sum(not g['untimed'] for g in s['legs'])} rows, {s['need']}" for k in OLDKEY.get(L, [L]) for s in A.get(k, {}).get('sim', [])) or 'no line of its own') + '.')
    W('This design: ' + ('; '.join(f"{s['name']} every {s['every']}, {sum(not g['untimed'] for g in s['legs'])} rows, {s['need']} {'bus' if s['need'] == 1 else 'buses'}" for s in S[L]['sim']) or 'no line of its own') + f". {WHY[L]}")
    for a, b in COUNT.get(L, []):
        r1, q1 = CMP.stretch(LINES, T, L, a, b); r2, q2 = CMP.stretch(LINES, T, L, b, a)
        W(f"- {a} → {b}: real {len(r1)} ({' '.join(map(hm, r1))}), typed {len(q1)} ({' '.join(map(hm, q1))}); back: real {len(r2)} ({' '.join(map(hm, r2))}), typed {len(q2)} ({' '.join(map(hm, q2))})")
    far = [x for x in X[L]['trips'] if x['d'] is None or abs(x['d']) > 20]
    W('- Off: ' + ('; '.join(f"{x['t']['S'][0]} {hm(x['t']['times'][0])} → {x['t']['S'][-1]}" + (' (no row)' if x['d'] is None else f" ({x['d']:+d})") for x in far) if far else 'none') + '\n')
W('## Left out of the reading\n'); W('- No trip was left out as day-specific.'); W('- 760999 Jihlava – České Budějovice and 841201 Měřín – Zhoř – Polná have no timetable on 12 January 2027. No village depends on them: 841201 is run by ČSAD as 844201 (201).\n')
W('## Coverage\n'); W(f"{COV['served']} stops served 13:00–19:00, {COV['here']} on this page's lines, {len(COV['uncovered'])} on none:")
for s, v in COV['uncovered'].items():
    assert v['why'], s; W(f"- {s} ({', '.join(v['lines'])}): {v['why']}")
W('\n`places_check.py` over the seven pages: no settlement of this page without a typed line. Single stops with a bus only in the morning: Dačice, Komenského; Mrákotín, Dobrá Voda, obec; Studená, Horní Bolíkov and škola.\n')
FL = os.path.join(ROOT, 'authoring', 'flags.md')
if os.path.exists(FL): W(open(FL, encoding='utf-8').read())
txt = '\n'.join(out) + '\n'; P = os.path.join(ROOT, 'method-check-2026-12-22.md'); open(P, 'w', encoding='utf-8').write(txt)
miss = [L for L in LINES if L not in WHY]; assert not miss, miss; print('method check:', len(txt), 'characters')
