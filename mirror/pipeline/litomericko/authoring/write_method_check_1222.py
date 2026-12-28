"""Writes method-check-2026-12-22.md: totals, the choices made by hand, and per public line the real trips 12:00-20:00 each way with their distance to the nearest typed slot.
python3 -X utf8 authoring/write_method_check_1222.py   (after scripts/run.py --audits)"""
import collections, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived'); ld = lambda f: json.load(open(os.path.join(D, f), encoding='utf-8'))
S, R, T = ld('schedule.json'), ld('reading.json'), ld('trips.json'); COV = S.pop('_coverage'); lab = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))['line_labels']
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); G = collections.defaultdict(list)
for x in S.values():
    for s in x['sim']:
        prev = None
        for g in s['legs']:
            q, rt = g['real'], g['rt']
            if g['untimed']:
                if len(g['stops']) == 2: prev = None; continue          # an empty run
                q = [(m + prev[1]) % s['every'] for m in prev[0]]
            prev = (q, rt)
            for L in g['lines']: G[L].append((s, g, q))
TR = {L: [dict(S=r['stops'], t=t['times'], sp=t['sp']) for r, t in zip(R[L]['rows'], T[L])] for L in T}
def off(L, a, b):
    d = sorted(r['t'][len(r['S']) - 1 - r['S'][::-1].index(b)] - r['t'][r['S'].index(a)] for r in TR[L] if a in r['S'] and b in r['S'] and r['S'].index(a) < len(r['S']) - 1 - r['S'][::-1].index(b))
    return d[len(d) // 2] if d else None
def near(L, r):
    best = None
    for s, g, q in G[L]:
        st = g['stops']; com = [x for x in r['S'] if x in st]
        if len(com) < 2 or st.index(com[0]) >= len(st) - 1 - st[::-1].index(com[-1]): continue
        a = com[0]; o = 0 if a == st[0] else off(L, st[0], a)
        if o is None: o = round(g['rt'] * st.index(a) / (len(st) - 1))
        for m in q:
            P = s['every']; d = ((m + o - r['t'][r['S'].index(a)]) + P // 2) % P - P // 2; k = (abs(d), r['S'][-1] not in st)
            if best is None or k < best[0]: best = (k, d)
    return best and best[1]
A = [s for x in S.values() for s in x['sim']]
o = ['# Method check, Litoměřicko, 22 – 23 Dec 2026', '',
 'Timetable: CIS JŘ bus export of 22 Dec 2026, design day Tue 12 Jan 2027. All 46 lines of `scope.json` are read but 650 (552650 + 553650), which is typed whole on Kladensko; the trip counts equal the scope. Added: 100423, PID line 423 Praha, Prosek – Mšené-lázně '
 '(one trip each way on school days), which stood in no scope and on no page. The lines are set in `authoring/set_lines.py`, the general part in `authoring/set_config.py`.', '',
 '## 1. Totals', '',
 f'{len(A)} Simutrans lines, {sum(not g["untimed"] for s in A for g in s["legs"])} timed rows, {sum(len(g["real"]) for s in A for g in s["legs"])} typed departures (Offset + Also at), {sum(s["need"] for s in A)} buses, '
 f'{sum(s["every"] == 480 for s in A)} every-480 lines ({", ".join(s["name"] for s in A if s["every"] == 480)}), two rows at most on any of them. There was no draft. '
 'The real trips of 11:30 – 20:30, chained at the same stop or within one town, need 72 buses (every line but 650 and 423).', '',
 '## 2. Choices', '',
 '- **Versions:** 552682, 552683 and 552686 have two on the design day: the regular one (inner zips 1204, 6369, 7737, to 11 Dec 2027) is typed, the diversion (7371, 3483, 33, to 28 Feb 2027) is not. They differ in one stop towards the centre of Roudnice: Dobrovského instead of Bezděkov škola on 682 and 683, '
 'no stop on 686; every other stop has the same minute (compared stop by stop). 552620, 552650 and 553650 carry the diversion mark for the whole year and have no regular version beside them. 552620 of this year goes to Hlinná by Mentaurov and Lbín; the version of 14 Dec 2025 went straight.',
 '- **097** is the bus part of U6, all year. JR2027: trains Radejčín – Teplice leave at 12:32, 14:32, 16:32, 18:32 and arrive at 13:22, 15:22, 17:22, 19:22; the bus arrives at :28 and leaves at :27.',
 '- **Form:** an interval where a line has 4 or more real trips a direction 12:00 – 20:00; else the real departures every 480. The network is a clock-face one, so an interval of 60 or 120 with the real minutes was kept where 80 or 90 would be nearer in number and needs as many buses '
 '(626 and 629 with 5 out and 4 back, 632, 652, 681, MHD Lovosice with 6 and 5, MHD Roudnice with 5 and 6). Not the plainest interval: 628 every 80 (the real buses leave 60 to 75 minutes apart; 120 has four departures as really, but the 14:24, 15:34 and 16:34 are then 25 to 45 minutes off), B and D every 45.',
 '- **Three trips or fewer, on an interval all the same:** 622 (every 240 is exact), 625 and 633 (three out, four back, two-hourly), 663 Dobkovičky (four out by Sutom, three back), 680 (2 + 4 short trips in four pieces; one line of two rows every 120 instead of three every 480), 631 with the short 636 (the real 120 minutes apart), 385 (four back in the afternoon, the ways to Praha in the morning).',
 '- **Two roads in turn:** 660 (by Skršín, by Bělušice) and 685 (by Kostelec, by Břežany) are one circuit of four rows every 120, because the bus that comes by one road goes back by the other: 3 buses instead of 4 as two lines each. 660 follows the real 12:05, 13:05, 12:26 and 17:29, which also stop at Sulejovice, Čížkovice and Jenčice and take no longer than the straight ones. 623 (by Myštice, by Těchobuzice) is two lines of two rows: 2 buses either way. 637 goes out by Radovesice and by Slatina in turn (the real 14:33 and 17:43, and 15:33) and comes back by Rochov, Doksany and Hrdly and by Brňany in turn (the real 14:46, and 13:38 and 16:58), one line of four rows every 240 with 1 bus. '
 '682 every hour, every second one to Dubá: two lines of 2 buses; one circuit of four rows needs 4 too, 682 every 60 with an every-480 Dubá line 5.',
 '- **Switching pairs** (everyone changes): 624 + 629 (Litoměřice :08 / :11 and :44 / :47): 2 buses instead of 3, four rows. 636 + 631 (Liběšice 14:00 / 14:03 and 16:00 / 16:03): 1 bus instead of 2, four rows and an empty run Lovečkovice – Úštěk. '
 'Tried and left apart: 625 + 633 at Hněvice (4 buses either way), 625 + 634 (3 either way), 625 + 634 + 633 (4 instead of 5, but six rows), 662 + 666 (eight rows).',
 '- **Run-ons:** `through-links.tsv`. 652, the through line 652 + 689 + 687 and 689 need 1 bus each. Without the through line: 652 every 60 (1 bus) and 689 every 120 (1 bus), one bus fewer, but no through ride Lovosice – Roudnice and none of the extra trips of 687 (Mšené 13:23, Roudnice 14:18).',
 '- **Turns under 2 minutes, as in the timetable:** 621 at Velké Žernoseky (:28 / :29), 629 at Kamýk (:27 / :28), 636 at Polepy (13:46 / 13:47), 639 at Hněvice (:41 / :42), 685 at Libochovice (:27 / :28), 706 at Semeč (14:33 / 14:34). Real turns of 0 minutes were not copied: 662 at Medvědice 12:57, 663 at Dobkovičky 13:06, 628 at Libochovany 13:48.',
 '- **Stop lists joined from two or more real trips:** MHD Lovosice (závod 2 of 14:09), MHD Štětí :42 (Stračí of 13:42 – 13:51 – 13:58 and the end of the 15:42), 623 (Staňkovice, mlýn, on call), 637 back by Rochov (Slatina of the 8:29, Rochov of the 6:40; the row by Brňany is the 16:58), 652 (Průmyslová of 14:33 and 12:55), 661 back (Dřemčice of 14:44, the rest of 13:44), '
 '680 (its four pieces), 683 out (Předonín of 13:31 in the road of 15:36), 689 back (16:28 to Libochovice and 15:34 on). Every neighbouring pair of stops on every row is run by a real bus in that direction, and no running time is below the sum of the shortest real ones.',
 '- **On call** (`registers/ULK/2026-12-22/ondemand.tsv`): 630 is on call all afternoon; Lukov has no other bus, so it has a line, every 240. Sutom, Dobrčice, Staňkovice mlýn, Kocourov (back), Evaň Horka (back), Prosmyky (back) lie on the road or a minute or two from it. Lomy and Strachaly are a detour of 4 minutes on 633; '
 'towards Úštěk the 14:48 and the 16:48 serve them without a call, towards Hněvice only on call: every bus goes there both ways, which keeps the real minutes.', '',
 '## 3. Spacing over the border and on rings, by hand', '',
 '- **Litoměřice – Terezín:** from Litoměřice 661 :02, 413 :15 (Mělnicko), 623 :43, 650 :54 (Kladensko), 683 :34 and 637 every second hour :33. 637 and 683 leave a minute apart every two hours, as the real ones do (13:31 / 13:33, 15:33 / 15:36). To Litoměřice: 650 :05, 623 :12, 683 :22, 637 every second hour :29, 413 :46, 661 :51.',
 '- **Litoměřice – Lovosice:** 661 :02 by Terezín, 651 :31 by Mlékojedy; back 651 :09, 661 :21. On the real minutes.',
 '- **Litoměřice, Pokratice:** B is there at 16 and D at 12 minutes after the bus station, D leaves 20 minutes after B, so a passenger to Pokratice has a bus every 16 or 29 minutes; A leaves the bus station at :25 and C at :00.',
 '- **Roudnice, hospital – Podlusky:** 680 :29 (every second hour), 681 :39, 685 :49, 682 :57 from the bus station; 680 first left at :39 with 681 every second hour and was moved by 10 minutes. 467 (built) passes the bus station about :52 towards Mělník, 617 leaves the railway station at :21.',
 '- **Velemín – Lovosice:** from Velemín 663 :37, 097 every second hour :38 (both on the real minutes) and 663 Dobkovičky in the other hours :00; it first left at Dobkovičky :19 and came in at Lovosice a minute before the Milešov bus.',
 '- **Lovosice – Třebenice:** 660, 664 and 665 leave together at :05, 661 half an hour later, as really; they stay.', '',
 '## 4. Line by line', '',
 'Real trips leaving 12:00 – 20:00; behind a departure the minutes to the nearest slot of the line in its direction (+ typed later, – typed earlier), nothing = exact. Rings are listed as one direction.', '',
 '| Line | Simutrans lines | buses | real out / back | typed out / back | real departures out | back |', '|---|---|---|---|---|---|---|']
def odd(sp): return int(sp) % 2 == 1
for L in sorted(T, key=lambda k: (len(k), k)):
    rows = [r for r in TR[L] if 720 <= r['t'][0] < 1200]; f = lambda z: ' '.join(hm(r['t'][0]) + ('' if (d := near(L, r)) == 0 else ' (none)' if d is None else ' (%+d)' % d) for r in z) or '–'
    O, B = [r for r in rows if odd(r['sp'])], [r for r in rows if not odd(r['sp'])]
    sims = {}; tO = tB = 0
    for s, g, q in G[L]:
        sims[s['name']] = (s['every'], s['need'])
        n = sum(1 for m in q for t in range(m, 1440, s['every']) if 720 <= t < 1200)
        # direction by the real trips that run the leg
        def same(r):                               # the trip runs in the leg's direction: most of the common stops in the same order
            z = [g['stops'].index(x) for x in r['S'] if x in g['stops']]; return sum(1 if b > a else -1 for a, b in zip(z, z[1:])) > 0
        c = collections.Counter(odd(r['sp']) for r in TR[L] if same(r))
        if (c[True] >= c[False]): tO += n
        else: tB += n
    o.append(f"| {lab.get(L, L)} | {'; '.join(f'{n} every {e}' for n, (e, _) in sims.items())} | {'; '.join(str(b) for _, b in sims.values())} | {len(O)} / {len(B)} | {tO} / {tB} | {f(O)} | {f(B)} |")
o += ['', '## 5. Stops on no line', ''] + [f'- {k} ({", ".join(v["lines"])}): {v["why"]}' for k, v in COV['uncovered'].items()] + ['',
 '## 6. Checks', '', open(os.path.join(ROOT, 'authoring', 'method_checks_1222.txt'), encoding='utf-8').read().strip(), '']
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(o))
print(len(o), 'lines')
