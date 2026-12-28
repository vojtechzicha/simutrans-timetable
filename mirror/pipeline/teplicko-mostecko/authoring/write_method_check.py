"""method-check-2026-12-22.md: per public line the real trips 12:00-20:00 each way, what is typed each way, buses, what is off and why, and the hand decision.  python3 -X utf8 authoring/write_method_check.py   after run.py and measure.py.
--table prints the table for the report. A direction is the parity of the trip numbers of the export (odd = away, even = back)."""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); TAB = '--table' in sys.argv
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
T = lib.load('trips.json'); S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; M = lib.load('measure.json'); C = lib.CONFIG; lab = lambda L: C['line_labels'].get(L, L); hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
R = {L: [([lib.AL(lib.nm(x)) for x in t['stops']], t['times'], t['sp']) for t in tr] for L, tr in T.items()}; IN = lambda m: 720 <= m < 1200
def parity(L, g):
    v = collections.Counter()
    for st, tm, sp in R[L]:
        i = [st.index(x) for x in g['stops'] if x in st]
        if len(i) > 1: v[sp % 2] += sum(b > a for a, b in zip(i, i[1:])) - sum(b < a for a, b in zip(i, i[1:]))
    return v.most_common(1)[0][0] if v else 1
typed = collections.defaultdict(lambda: [0, 0]); by = collections.defaultdict(list)
for K, x in S.items():
    for y in x['sim']:
        for g in y['legs']:
            for L in g['lines']:
                if y not in by[L]: by[L].append(y)
                if not g['untimed']: typed[L][1 - parity(L, g)] += sum(IN(t) for r in g['real'] for t in range(r, 1440, y['every']))
def clocks(P, r): return ' '.join(':%02d' % v for v in sorted({v % 60 for a in r for v in range(a, a + 60, P)})) if 60 % P == 0 else ' '.join(hm(t) for t in range(720, 1200) if t % P in r)
def sh(s): p = s.split(', '); return p[0] if len(p) == 1 or p[-1] in ('autobusové nádraží', 'náměstí', 'autobusová stanice') and p[0] not in ('Klášterec nad Ohří',) else p[-1] if len(p) > 1 else s
D = {  # the hand decision of every line
 '480': 'Read at the main station: :15 out, :40 back. Every 60 on the real minutes: Krušnohorská :00 (17:00, 18:00, 19:00; the 13:57 to 15:57 leave 3 minutes earlier and are at the station at the same :15), Chlumec :00 (13:00, 14:00). Both rows by the zones I and III, as these trips run. 2 buses, also with the slowest real trips.',
 '481': 'The real bus alternates: even hours by Sezemice and Lelov to Bořislav, odd hours straight to Žim. Two lines every 120, one bus each. The way back from Bořislav leaves 15 minutes earlier and goes by Malhostice (one real bus, 13:27, and no other line there): it is at the main station on the real :10.',
 '482': 'Every 60 on the real minutes. Extended to Přítkov (1 minute), where three real buses each way start or end; no bus more. From Přítkov no real bus calls at Proboštov; the row does, because five real ones start there.',
 '483': 'Exact. On the card of 490, whose buses run it between two rounds.',
 '484': 'The real buses go in turn to Fojtovice and to Husitská, hourly together. One line of four rows every 120, 3 buses, as the real ones turn at Duchcov (:24 to :29); two lines apart need 4. All rows by the industrial zones I and III, as the trips of 13:00-14:30 and 17:30-18:30 do (zone III would have 8 buses a direction for 12 without it). The two school loops at Osek are the only buses of Dolní Háj and Háj, obecní úřad: 484 Osek.',
 '485': 'Peak 13:19-17:20 every 30, else every 60: the pattern stands for the peak (busiest two hours), every 30 on the real minutes. By the count over eight hours every 40 would do (12 for 12 and 11), but it has 6 departures each way 13:00-17:00 for 8 real ones and breaks the quarter-hour rhythm of the Košťany road with 492. To Soběchleby with every bus: 5 minutes, no bus more, one line instead of two. '
        'One Simutrans line with 486, four rows, 9 buses instead of 5 + 5: the real bus comes in as 485 at Národní dům at :02/:32 and leaves as 486 at :05/:35, and in as 486 at :15/:45, out as 485 at :19/:49 (21 and 19 such turns recorded on 23 December). Here they meet one stop further on, at sídliště, where 486 ended before: 485 in :03/:33, 486 out :05/:35; 486 in :16/:46, 485 out :18/:48. For these turns of 2 minutes 485 from Osek runs 1 minute and 486 2 minutes after the real minute (Národní dům :20/:50 and :07/:37); both rows to Osek stand on it.',
 '486': 'As 485, on its card. Osek, sídliště with every bus (1 to 2 minutes, no bus more).',
 '488': 'Exact, 3 buses. Chlumec - Ústí is on this page.',
 '490': 'Each round is two trips of the same number that meet at Modlany in the same minute (:07 and :47): typed through to the real far end, two rows. One Simutrans line with 483, four rows, 3 buses instead of 3 + 1: 490 in at Benešovo náměstí :31, 483 out :32; 483 in :23, 490 out :24, all afternoon, and the recorded buses of 23 December do it (9 and 9 turns). Every minute as in the timetable.',
 '491': 'As 485: every 30. One Simutrans line with 492, four rows, 7 buses instead of 4 + 4: at Dubí, lázně 491 in :17/:47 and 492 out :19/:49 (really in the same minute, :17/:47; 2 minutes later on its whole road for a turn of 2 minutes); 492 in :04/:34, 491 out :06/:36 (18 and 18 recorded turns). At the peak the real buses turn at Duchcov, hospital; the hourly ones outside it go on to Osek (2 out, 4 back 12:00-20:00). On Duchcov - Osek all lines together type 24 each way for 20 and 19 real.',
 '492': 'As 485: every 30, on the card of 491. The ends at Hrob (after 18:00) are on 485 and 524.',
 '493': 'Three trips to and three from Moldava: exact, every 480, 1 bus, as one real bus runs them. Moldava 13:01 and 18:01 for 13:00 and 17:58 (a turn of 2 minutes). The 19:58 to Mikulov has no slot (20:13 to Moldava). Every 160 had no bus near the 12:13 and the 17:58.',
 '494': 'Four trips each way on one minute of the hour: every 60 with the one real bus, exact (every 120 leaves the same bus idle for an hour and drops two real minutes). It turns at Krušnohorská in 1 minute: in at :57, out at :58 four hours running, and no other bus of the line is there.',
 '101': 'Exact.', '102': 'Exact. All off at Olympia and an empty run to Srbická, as in the timetable (arrival only at Olympia, departure only at Srbická).', '103': 'Exact.', '104': 'Exact; before 13:30 the real ones turn at the hospital.',
 '105': 'Switching with 107 at Řetenice, Tolstého: 107 in :07/:37, 105 out :10/:40; 105 in :22/:52, 107 out :27/:57, all day. Four rows, one value each, 5 trolleybuses instead of 3 + 3.',
 '107': 'On the card of 105.', '108': 'Exact.',
 '106': 'Nová Ves - Anger every 30 on the real minutes, 4 trolleybuses (16 a direction for 14). Kladruby - Přítkov on a line of its own every 120, 1 trolleybus (4 for 2), a quarter of an hour beside the first line: on its real minutes (Kladruby 12:34, Přítkov 13:41) it would leave Nová Ves together with the :37 to Anger. 5 for 4 real ones. '
        'Before, every other trolleybus ran to Přítkov and Maršovská - Anger had 8 a direction for 14.',
 '109': 'Five out, four back: every 90 (5 to 6) with 1 bus, four of nine trips exact. Every 60 is exact but needs 2 buses for 8.',
 '110': 'Exact.',
 '501': 'Six each way: every 60. By itself 3 buses on the real minutes (Bílina :23, Litvínov :45) and 2 with Bílina 5 minutes later and Litvínov 7 minutes earlier; with 524 on one line 5 and 4. Ledvice, úpravna uhlí with every bus (3 minutes): 9 real calls of 501, 503 and 504 there. On the card of 524, whose buses run it between two rounds. The two trips to and from Chempark (4:36 from Duchcov, kino, back 5:40) are not typed: nothing runs there 12:00-20:00, and trams 1, 3 and 4 stop there.',
 '503': 'Teplice - Bílina every 60 with the 2 real buses. Ledvice, kino with every bus. Only-service trips: Úpoř (13:00, 13:27) and the glassworks Velvěty (5:02, 14:14) put together on one bus, every 480, instead of two lines.',
 '504': 'Every 60 on the real minutes, 3 buses. Back by Mnichov and Charvatce (on call): the real 14:27 and 15:27 do.',
 '506': 'Kostomlaty - Bílina hourly, exact. South of Bílina two roads: out by Hrobčice or by PP II škola and Kučlín, back by Tvrdín or by Žichov. One line every 120 for each combination, 1 bus each; every village keeps its direction.',
 '508': 'Four trips each way about an hour apart: every 60 with the one real bus, turns of 2 minutes (really 0 and 1); every real trip within 8 minutes. Every 90 on real departures: up to 30 minutes off.',
 '502': 'Exact, four rows, the real bus: Želénky and back, then Kostomlaty and back. As two rows both would have to run to Kostomlaty, 13:26 instead of 13:11 back. The 13:49 Kostomlaty - Velvěty, závod (it brings the bus for the shift bus of 503 at 14:14) has no slot: 482 runs the road at 14:03 to Úpořiny.',
 '586001': 'Exact; Nové sady with every bus in the time the bus stands at the station. There and back, no ring.',
 '587281': 'Read together with 282 and 283 at sídliště ZCH: 14 loops 12:20-19:41. 281 every 60 at :07 and 283 every 60 at :37 make 16. One way round, everyone can stay on.',
 '587283': 'The four trips to and from VMG I and Chudeřice are within 8 minutes of every second slot; every 60 gives the half hour with 281. The way by kino and výkup (three stops, one real bus of 282 and one of 283) in every round: no bus more.',
 '521': 'Five each way: every 60 with the 2 real buses; every 90 needs 2 too and is up to 40 minutes off.', '523': 'Exact.',
 '524': 'Exact. One Simutrans line with 501, four rows, 4 buses instead of 3 + 2: 501 in at Litvínov :18 (really :10), 524 out :20; 524 in :35, 501 out :38 (really :41 to :47); 8 and 8 recorded turns. Záluží: one trip there at 4:39 and one from there at 5:14, not typed (as on 501).',
 '525': 'Every 60 on the real minutes, all to Braňany: 1 bus either way.',
 '529': 'Every 240 holds eight of the day\'s twelve trips on their minutes; the exact form needs five values and 2 buses. The 16:30 from Triangle is on 543, whose 17:07 the same real bus runs.',
 '543': 'Every 480 with two values a row, the same one bus: Most 13:07 (the real 5:07) and 17:10 (really 17:07, for a turn of 2 minutes), Triangle 16:30 (a trip of 529) and 18:10. The real 6:10 is on 529 (6:12). Every 240 left Triangle at 14:10 beside 529 at 14:12 and had no bus near the 16:30.', '544': 'Exact.',
 '545': 'Two halves until 11 April (version 6621). Hourly at Most; the ends in turn Bečov and Odolice, as the real 13:34, 14:34 from Počerady and 14:32, 15:37 back. Zlatníky, Havraň (on 545, both ways; one real bus each way passes there from 12:00 to 20:00, one more at 19:34) and Koporeč (from Odolice) put into the rows.',
 '157710': 'Six out, four back: every 60 on the real minutes with the 4 real coaches (every 80: 3 coaches, up to 40 minutes off).', '570930': 'Exact. In no scope of the plan; added here.', '570923': 'Two trips each way 12:00-20:00 on two roads: exact, two lines, 2 coaches as in reality.',
 '580916': 'Exact but for the 16:55 from Praha, a fourth coach.', '000481': 'Once a day each way, its part in Czechia, exact.'}
out = []; rows = []
tot = collections.Counter()
for L in sorted(T, key=lambda L: (len(L) > 3, L)):
    r = [sum(IN(t['dep']) for t in T[L] if t['sp'] % 2 == p) for p in (1, 0)]
    if L not in S: continue
    ty = typed[L]; ms = [t for t in M[L]['trips']]; off = [t for t in ms if t['dev'] is not None and t['dev'] > 5]; no = [t for t in ms if t['dev'] is None]
    one = L in ('587281', '587283')
    for y in S[L]['sim']:
        tot['sim'] += 1; tot['buses'] += y['need']; tot['rows'] += len(y['legs']); tot['val'] += sum(len(g['set']) for g in y['legs'] if not g['untimed']); tot['480'] += y['every'] == 480
        rows.append((lab(L), y['name'], y['every'], ' / '.join(f"{sh(g['fr'])} {clocks(y['every'], g['real'])}" for g in y['legs'] if not g['untimed']), y['need'], f'{r[0]}' + ('' if one else f' / {r[1]}'), f'{ty[0] + (ty[1] if one else 0)}' + ('' if one else f' / {ty[1]}')))
    out += [f'## {lab(L)}  ({", ".join(C_["lics"]) if (C_ := lib.load("line_class.json")[L]) else ""})', '',
            f'Real 12:00–20:00: {r[0]} away, {r[1]} back. Typed: {ty[0]} away, {ty[1]} back.', '']
    out += [f"- **{y['name']}**, every {y['every']}, {y['need']} bus{'es' if y['need'] > 1 else ''}: " + '; '.join((f"{g['fr']} → {g['to']} {clocks(y['every'], g['real'])} ({g['rt']} min" + (f", as {lab(g['lines'][0])}" if g['lines'][0] != L else '') + ')') if not g['untimed'] else f"empty {g['fr']} → {g['to']} ({g['rt']} min)" for g in y['legs']) for y in S[L]['sim']]
    out += ['', 'Decision: ' + D[L]]
    if off: out.append('More than 5 minutes from a typed bus: ' + ', '.join(f"{hm(t['dep'])} {sh(t['fr'])} – {sh(t['to'])} ({t['dev']})" for t in off) + '.')
    if no: out.append('On no typed row of the line over its whole road: ' + ', '.join(f"{hm(t['dep'])} {sh(t['fr'])} – {sh(t['to'])}" for t in no) + '.')
    out.append('')
S_ = set(S) | {'107'}; assert set(D) == S_, set(D) ^ S_
head = ['# Teplicko · Mostecko: method check', '', f"Timetable of Tuesday 12 January 2027 (export of 22 December 2026). {len(S)} public lines on {tot['sim']} Simutrans lines, {tot['rows']} rows, {tot['val']} typed values, {tot['buses']} buses, trolleybuses and coaches, {tot['480']} lines every 480.",
        '"Away" and "back" are the two directions of the export (odd and even trip numbers). Versions read where two are valid: 001521 7071, 000481 5474, 572545 6621 (diversion to 11 April 2027), 580916 819. A stop on call is not counted as service (504: Mnichov, Charvatce, Bělušice, obecní úřad; 503 trip 122: Křemýž to mlýn).',
        'The road Osek - Duchcov - Teplice - Krupka / Dubí: real minutes at the main station to the west 485 and 491 :28 and :58, 486 and 492 :13 and :43, 484 and 488 :52; to Trnovany 486 and 492 :11 and :41, 485 and 491 :26 and :56, 484 and 488 :02, 480 :15, 483 :34, 494 :30, 490 :55. The typed lines keep them but for 1 to 2 minutes, which the joined lines need for turns of 2 minutes: 492 to the west :15 and :45, 486 to Trnovany :13 and :43, 485 to Trnovany :27 and :57. No line of the page was moved to space it from another.',
        'Switching pairs, one Simutrans line of four rows each because that saves a bus: 485 + 486 (9 for 10), 491 + 492 (7 for 8), 490 + 483 (3 for 4), 524 + 501 (4 for 5), MHD Teplice 105 + 107 (5 for 6). Everyone gets off at the shared end. The first four are also in through-links.tsv.',
        'No licence of this page names a run-on (Navaznosti and Caskody read in every version).', '']
if not TAB: open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(head + out)); print(dict(tot), len(S))
else:
    print('| Line | Simutrans line | Every | Minutes at the ends | Buses | Real 12–20 | Typed 12–20 |\n|---|---|---|---|---|---|---|'); prev = None
    for a in rows: print('| ' + ' | '.join([a[0] if a[0] != prev else '', a[1], str(a[2]), a[3], str(a[4]), a[5] if a[0] != prev else '', a[6] if a[0] != prev else '']) + ' |'); prev = a[0]
