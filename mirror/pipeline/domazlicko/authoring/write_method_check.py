"""method-check-2026-12-22.md: per line the real trips 12:00-20:00 each way, what is typed near each (minutes later +, earlier -), what is left off, buses, the hand decisions (WHY). Run after scripts/run.py."""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
T = lib.load('trips.json'); S = lib.load('schedule.json'); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
R = {L: [([lib.AL(lib.nm(x)) for x in t['stops']], t['times'], t['sp'], t['lic']) for t in tr] for L, tr in T.items()}
WHY = {
'621': 'Shorts counted in, the road Horšovský Týn - Stod has 8 real departures each way (621, one 631), Plzeň - Stod 8 out and 6 in: every 60. Real minutes :00 at Domažlice; Plzeň :30 instead of :35 / :40 gives a round of 180 minutes, 3 buses (4 with the real minutes). The 13:55 and the 15:12 are second buses beside 14:00 and 15:00. Real buses: 4 for the long runs and 2 for the short ones.',
'631': 'Domažlice - Horšovský Týn 8 out, 7 back. :30 out is real for five trips, :15 back for four; halfway between the 621s (HT :13 / :43 towards Holýšov side, :42 / :15 towards Domažlice). The pair with 648 links twice in the afternoon: typed as one line at its own minutes. It makes 13:30 double at Poděbradova (one real 13:30); moving the hourly line would cost its five exact minutes. The 19:15 to Holýšov: 621 typed 19:13 at Horšovský Týn, the real bus 19:28.',
'648': '2 out (14:20 Tasnovice, 15:15 Hašov), 3 back (14:38, 15:30 Hašov, 16:38). The 16:38 bus comes as 642/19 (16:15): switching, not marked; the third way out is typed as 648 at 16:18. Hašov - Tasnovice 3 minutes more for the 15:15.',
'642': '4 out + 1 to Tasnovice, 3 back. Exact needs two lines (Babice, Hostouň) and 2 buses, every 90 one bus, every departure within 28 minutes. Offsets tried: 12:40 has the smallest distance (5, 5, 20, 15 out; 2, 28, 20, 12 back). Turn of 1 minute at Babice is the real one (13:32 - 13:33, 16:10 - 16:11, 18:12 - 18:13).',
'643': '4 out, 3 back. Every 120 keeps 5 of 7 trips to the minute with 1 bus; exact 2 buses; every 90 has all within 30 minutes but gives 5 or 6 departures for 4 and 3 and loses four exact minutes.',
'640': '3 each way, exactly every two hours: an interval with one value instead of three. Back through Mašovice (trip 8), so that the village keeps its bus to Poběžovice.',
'644': 'Two roads with stops of their own, two trips each way on each: two lines at the real minutes, 2 buses as really. 14:30 typed 14:35: the way out by Mířkov, Chřebřany takes 43 minutes (trip 9).',
'645': '5 out, 3 back. Changed after the review: the four rounds every 180 had every second one the other way and left Semněvice (4 real, 2 typed) and Mezholezy, Buková (3, 2) thin from Horšovský Týn. Now all real trips, 2 buses: the rounds by Semněvice first with four times each way, the round the other way (645/20 out, 645/13 back) as a line of its own. Road of the rounds: trip 14 to Jivjany (it calls at Podražnice and Věvrov), trip 20 Jivjany - Velký Malahov (6 minutes; trips 8 and 14 stand there, 9 and 15 minutes for the same way), trip 8 on to Ostromeč: 49 minutes, as trip 8 takes for the shorter road. The review proposed the 58 minutes of trip 14 (14:01, 17:36, Ostromeč 13:45, 15:01); with 49 the 12:45, 13:52, 16:20 and the 13:35, 14:51 stay exact and only the 17:17 moves, to 17:27. Turn at Ostromeč 1 minute, really 13:34 - 13:35 and 14:50 - 14:51; at Velký Malahov 15:48 - 15:49.',
'646': '4 out, 3 back, and the 11:53 from Staňkov, which serves Puclice 12:02 to Doubrava 12:09. No plain interval has more than half of them within 30 minutes but every 60 (twice the real number): exact, 1 bus. The 11:25 brings the bus for the 11:53, the 16:01 brings it back; neither has a real bus. 16:50 typed 16:53: two minutes to turn on the road by Malý Malahov.',
'647': '4 out, 3 back, all one real bus: 4 rows with two times each run its day in order. Only the 17:00 waits for the bus (17:15). Road of row 3: trip 13, its middle from trip 17, so that Blížejov, railway station has a bus.',
'842': '3 out, 2 back (3 with the 19:05). 2 real buses. The way back joins 842/14 to Milavče and 861/24 from there: Božkovy has a bus only on 861/24 (12:40) and 842/10 in the morning; 5 minutes more, no bus. The 14:42 from Staňkov is the 13:25 after a stand of 34 minutes.',
'576': 'Krchleby 4 each way besides the Merklín bus: every 120, all within 32 minutes, 1 bus. Merklín 1 each way: exact. The Merklín bus also calls at Krchleby (5 and 5 there, as really).',
'821': 'Domažlice - Kdyně 14 each way (of them 4 to and 6 from Klatovy; 2 and 1 by Zahořany, u obchodu). The real clock is :03 / :33 from 14:33 on: Klatovy every 60 at :03, Kdyně every 60 at :33. Every 80 or 90 to Klatovy also needs 2 buses. Klatovy at :00 (real :02): the slowest real run takes 61 minutes (13:33, 14:33). Zahořany, u obchodu has no other line, and Zahořany - Kdyně no other bus: every 240 at 13:53 / 14:25. In all 18 for 14, 4 buses; the real trips need 5.',
'833': '11 out of Domažlice to Mrákov, 5 of them round by Tlumačov, 3 turn at Mrákov, 2 (3 with the change at Mrákov 12:25) to Všeruby. 8 + 3 = 11 typed. :38 is real for four trips. The three short buses are typed as rounds. Mrákov, Smolov to Domažlice: 5 real, 3 typed straight and 8 round by Tlumačov.',
'832': '5 out, 4 back on the hour :05 / :30: every 60 keeps 8 of 9 to the minute, 1 bus. Exact also 1 bus with five values a row. Back by Nevolice (trip 12), its only bus towards Domažlice.',
'831': '5 each way, 60 to 75 minutes apart: every 90 (5) with 1 bus, exact 2. 12:45 gives 10, 5, 30, 30, 15. Folmava before celnice on the way back from trip 20 (evening, 5 minutes), as two real buses start at Folmava.',
'861': '4 out, 4 back + Hradiště 12:40. Every 90, 1 bus; exact 2. 13:35 gives 23, 5, 10, 25 out, 14:10 gives 10, 18, 11, 23 back. All back by Příkřice and Zahořany (trip 10): Příkřice, Husmánkův Mlýn and Radonice, ovčín have no other bus. 10 minutes from 842 at 13:25 and 18:15 on the first road to Radonice; no offset within 25 minutes of the real buses does better.',
'862': '3 out with the 11:45 (Němčice 12:09), 2 back. This line has the two buses out by Zahořany (trips 5 and 7) and the 15:50 back; the 13:10 back and the 16:45 out by Nový Dvůr are on 873 + 862. All five real buses at their minutes, the village stop Nový Dvůr keeps its one bus from Domažlice (16:58). One departure without a real bus, Koloveč 12:35, brings the bus of the 11:45 back for the 14:35 (12:35 and not 12:32: trip 5 reaches Koloveč, škola at 12:32).',
'863': '5 out, 4 back at :12 / :29 - :30: every 60 keeps all minutes out, 1 bus (every 90 also 1). One round over Hříchovice and Oprechtice (trip 3 out, trip 2 back). The 12:12 to Hradiště: named.',
'864': '3 each way, exact.', '873': '1 each way, exact, joined with 862/8 and 862/9 to one line of four rows, only real trips: 873/3 Koloveč, škola 12:40 - Černíkov 12:54, 873/4 12:55 - Koloveč 13:08, 862/8 13:10 - Domažlice 13:52, 862/9 16:45 by Nový Dvůr - Koloveč 17:24. No mark in the timetable; the turns fit to the minute (13:08 - 13:10, and on some days 862/7 15:20 - 873/5 15:20, 873/6 15:48 - 862/10 15:50). With every real trip typed 862 and 873 need 2 buses this way and 3 apart. The trips 5 and 6 run on 6 of 10 workdays: left out by the reader.',
'834': '4 out, 3 back, one real bus: 4 rows with two times each. 14:30 instead of 14:41, so that the bus is back for the next way out at 15:27 (15:13).',
'835': '3 each way with the 13:11 from Celnice, exact but 15:25 -> 15:32: 1 bus instead of 2.', '836': '2 out, 2 back, one departure a row; the 13:00 from Všeruby in full (trip 6). The bus comes there with the 15:55, which goes on from Hyršov by Pomezí as trip 5 does in the morning (9 minutes, the time of 835/14; trip 5 stands on the way): four rows, where an empty way would have been a fifth.', '837': '2 rounds, exact.',
'871': '2 out, 1 back; the second bus really goes back as 872: apart both need 1 bus, joined too, so they stay apart.', '872': '3 out, 2 back. To Černíkov always: 1 bus either way.',
'874': '3 out, 2 back, 2 real buses, 2 typed: trips 15, 14 and 11 on one line, one departure a row, only the 15:35 back from Orlovice without a real bus; trips 9 and 12 (Štefle) on a line of their own, as no other line goes to Štefle from Kdyně within 45 minutes. Trips 7 and 10 (Fridays 13:00, 13:22) are the same buses as 15 and 14 from Monday to Thursday.',
'634': '6 each way to Díly and one to Újezd. DV :36 is within 7 minutes of all six. Every 80 from the station needs 2 buses too, so every 60. :40 from Díly: 0, 27, 2, 10, 10, 20.',
'641': '5 to Pec, 4 from Pec, about hourly: every 60, seven of nine within 10 minutes, 1 bus; exact also 1 bus with five values a row, every 90 also 1 but up to 40 minutes off. At Trhanov from Pec :49, 634 to Domažlice :57; 634 from Domažlice :02, to Pec :07.',
'639': '4 from Klenčí, 3 back, one real bus: exact, so that the 15:15 keeps its minute (every 120 left it 50 minutes from a bus). 12:28 after 1 minute at Nemanice, as the real bus. 18:31 has no real bus. The confirm round proposed 12:29 for a turn of 2 minutes; the real minute is 12:28.',
'633': 'Domažlice - Poběžovice 6 out, 4 back, Draženov 9 and 7. The real minutes are :35 out and :45 - :52 back: every 60, by turns on the two roads as the real 13:35 - 16:50. 2 buses. The shuttles to Otov and Draženov (13:55, 14:05, 14:15, 14:34, 15:10, 15:22, 18:45, 19:03): named or counted in; Draženov 8 and 8.',
'635': '2 each way. The first way out comes as 633/14 with the passengers: typed (see through-links.tsv). 16:10 from Hostouň: on order only, left out.',
'636': '2 each way, exact.', '637': '4 each way: every 120, 12:52 / 13:08 exact, the others 14 to 36 minutes. Every 90 would be nearer (23) with five each way.',
'638': 'School rounds, exact. 14:19 on order: the way back of the 14:11. Ohnišťovice and Sedlec have no other bus.',
'632': 'Two pairs of ends, one real bus: 4 rows with two times each; Hostouň gets a second round (17:40 / 18:02) for the balance.',
'405611': 'Hospital 8 out, 6 back. Every 60, 1 bus, the long round always. :10 is real for 14:10, 15:10, 18:10. Road out: trip 15 by Dvořákova to the station, on by trip 23 (26 minutes); back trip 34 (28). Trip 19 took 31 and trip 32 30, over U Hřbitova or U Zimního stadionu and Dvořákova.',
}
CHECKS = """## Checks (23 Dec, with Tachovsko, Klatovsko, Plzeň-jih and Plzeň-sever)

- `registers/PLK/settle_check.py --min 2`: one row, Božkovy from Koloveč 2 -> 0 (the turn-off on the straight road of 861; the village has the three buses of 842). With `--min 1` the rows of this page are: Tisová (834 14:41), Hradiště from Zahořany (863 12:12), Holýšov - Stod and Ohučov (second buses of 621). Each is named on its card.
- `registers/PLK/far_check.py` (45 minutes): 15 trips. 633 12:35 and 16:50 from Poběžovice, 17:32 from Domažlice (the other of the two roads), school round 13:55 / 14:15 to Otov; 634 13:13 (straight by Draženov); 635 16:10 (on order); 643 13:05; 645 17:17 between Ostromeč and Jivjany (the round goes the other way there); 833 17:08 from Mrákov at Smolov; 834 14:41 at Tisová; 861 14:28 and 19:47 at the turn-off of Božkovy, 12:40 from Hradiště; 863 12:12 beyond Hříchovice. Each is named on its card.
- `registers/PLK/places_check.py`: no settlement and no stop of this page on no line.
- `audit/share_check.py`: no place of this page.
- `fast_check`: two single trips (861 19:47 from Koloveč, MHD 15:10), named; no fast line on this page.
- `spacing_check`: 821 with 863 on the last stops into Domažlice, wait 11 minutes, really 12; nothing with a neighbour. By hand (mean wait 12:00-20:00 for every pair of stops with three real buses or more), longer than really by 6 minutes or more: Mrákov, ZŠ and Smolov straight to Domažlice (833, +14 to 26), Hostouň - Mutěnín (+31, the 16:10 on order), Milavče - Radonice, rozcestí (+9, 842), Havlovice - Kozinova (+7, one 634 goes by the hospital), Kdyně - Tisová (+7, 834), the turn-offs of Mašovice and Božkovy (the buses call in the village) and pieces of the town line.
- `double_check`: 831 and MHD 611 at the railway station three times (12:45, 15:45, 18:45), different roads after Poděbradova.
- `village_check`, `thin_both`: none thin (MHD: Hanův park, a stop of the short rounds). `simplify_check`: LIMIT 0, SWITCH only 631 + 648, 633 + 635 and 873 + 862.
- `oneway_check`: the rounds of 611, 645, 833, 861 and 863 are read as one-way; the direct ways that go round are named on the cards.
- Turns: at least 2 minutes with the running time of the typed road, 1 minute where the real bus does so (642 Babice, 645 Ostromeč and Velký Malahov, 636 and 635 Rybník, 638, 639, 873, 874 Štefle).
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
        for k, g in enumerate(y['legs']):
            if g['untimed']: continue
            o = off(g['lines'], g['stops'], g['rt'])
            for m0 in g['real']:
                for m in range(m0 % y['every'], 1440, y['every']): TY.append((y['name'], k, g['stops'], [m + v for v in o]))
def near(st, tm):
    c = []
    for n, k, s, t in TY:
        for ia0, a in enumerate(st[:max(1, len(st) // 3)]):
            if a in s:
                ia = s.index(a); far = [z for z in st[ia0 + 1:] if z in s[ia + 1:]]
                if far: c.append((far[-1] != st[-1], -st.index(far[-1]), abs(t[ia] - tm[ia0]), t[ia] - tm[ia0], n, far[-1]))
                break
    if not c: return 'no typed bus on this road'
    g = [x for x in c if not x[0]]; b = min(g, key=lambda x: x[2]) if g else None; h = min([x for x in c if x[1] <= -len(st) // 2] or c, key=lambda x: x[2])
    if b and b[2] <= h[2] + 15: return f'{b[4]}, {b[3]:+d}'
    return f'{h[4]}, {h[3]:+d}, as far as {h[5]}'
IN = lambda m: 720 <= m < 1200; out = ['# Method check, Domažlicko, 22 Dec 2026, after the review of 23 Dec', '', 'Timetable: CIS JŘ export of 22 Dec 2026, service day Tue 12 Jan 2027. Real trips: every trip that leaves its first stop 12:00-20:00. Typed: the departures in the same eight hours. '
 'The last column is the typed departure nearest to the trip on the road they share (minutes later +, earlier -).', '',
 'Rule used where four or more run one way and three or fewer the other (639 is exact by the coordinator\'s ruling): an interval if at most one trip is farther than 30 minutes from it, or if the real minutes need more buses; else the real minutes. '
 'Where the real buses keep an hourly clock (621, 631, 634, 641, 821, 832, 833, 863, MHD) the line runs every 60 at those minutes, also with a few departures more than really, as long as no bus is added.', '']
n = sum(len(x['sim']) for L, x in S.items() if L[0] != '_'); b = sum(y['need'] for L, x in S.items() if L[0] != '_' for y in x['sim']); rw = sum(len(y['legs']) for L, x in S.items() if L[0] != '_' for y in x['sim'])
e4 = [y for L, x in S.items() if L[0] != '_' for y in x['sim'] if y['every'] == 480]; vals = sum(len(g['real']) for L, x in S.items() if L[0] != '_' for y in x['sim'] for g in y['legs'])
out += ['## Totals', '', f'{len([L for L in S if L[0] != "_"])} public lines, {n} Simutrans lines, {rw} rows, {vals} typed times, {len(e4)} lines every 480, {b} buses. The real trips of 12:00-20:00 need 44 buses when every bus may take any trip that starts in the village where it stands (no empty runs between villages); 37 trips are on the road at once at 15:17.', '', '## Line by line', '']
SUM = []
for L, x in S.items():
    if L[0] == '_': continue
    lab = lib.CONFIG.get('line_labels', {}).get(L, L); out += [f'### {lab}', '', WHY[L], '']
    A = [t for t in sorted(R[L], key=lambda t: t[1][0]) if IN(t[1][0])]
    for y in x['sim']:
        r = []
        for g in y['legs']:
            if g['untimed']: r.append(f"{g['fr']} empty to {g['to']}, {g['rt']} min"); continue
            r.append(f"{g['fr']} {' '.join(hm(m) for m in range(720, 1200) if m % y['every'] in g['real'])} → {g['to']} ({g['rt']} min)")
        out.append(f"**{y['name']}** every {y['every']}, {y['need']} bus{'es' if y['need'] > 1 else ''}: " + '; '.join(r) + '.  ')
    odd = sum(t[2] % 2 for t in A); f = [g for y in x['sim'] for g in y['legs'] if not g['untimed']]
    out += ['', f'Real trips: {odd} with an odd number, {len(A) - odd} with an even one (the two directions).', '', '| Real trip | Typed |', '|---|---|']
    for st, tm, sp, lc in A: out.append(f'| {hm(tm[0])} {st[0]} → {st[-1]} {hm(tm[-1])} ({sp}) | {near(st, tm)} |')
    out.append('')
out += ['## Through links', '', 'See `through-links.tsv`: 4 links leave 12:00-20:00; 3 typed (631 + 648 both ways, 633 + 635), 1 dropped (633 + 611). Without a mark in the timetable: 873 + 862, joined as the coordinator ruled (1 bus fewer, four rows, only real trips).', '']
out += [CHECKS]
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('method check written', len(out), 'lines')
REP = os.environ.get('REPORT')
if REP:
    rows = []
    for L, x in S.items():
        if L[0] == '_': continue
        A = [t for t in R[L] if IN(t[1][0])]; o = sum(t[2] % 2 for t in A)
        for i, y in enumerate(x['sim']):
            f = [g for g in y['legs'] if not g['untimed']]; n = [sum(1 for m in range(720, 1200) if m % y['every'] in g['real']) for g in f]
            mins = ' / '.join((f"{g['fr']} " + (' '.join(':%02d' % (m % 60) for m in g['real']) if y['every'] == 60 else ' '.join(hm(m) for m in range(720, 1200) if m % y['every'] in g['real']))) for g in f)
            rows.append(f"| {y['name']} | {y['every']} | {mins} | {y['need']} | {f'{o} / {len(A) - o}' if i == 0 else ''} | {' / '.join(map(str, n))} |")
    open(REP, 'w', encoding='utf-8').write('\n'.join(rows))
