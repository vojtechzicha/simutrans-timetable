"""Writes method-check-2026-12-28.md: per line the real trips 12:00-20:00 with the typed departure each one gets, the departures with no real trip, the reason of the choice (R, by hand), the buses, the joins and the flags of the
checks explained. Rerun after scripts/run.py --audits:  python3 -X utf8 authoring/write_method_check.py"""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json')
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60); n_ = lambda z: lib.AL(lib.nm(z)); LB = lambda L: lib.CONFIG['line_labels'].get(L, L)
def ab(s):
    for a, b in (('Karlovy Vary, terminál', 'KV'), ('železniční stanice', 'žst'), ('autobusová stanice', 'AS'), ('rozcestí', 'rozc.'), ('náměstí', 'nám.')): s = s.replace(a, b)
    return s
PAIR = collections.defaultdict(list)
for tr in T.values():
    for t in tr:
        z = [n_(x) for x in t['stops']]
        for a, b, p, q in zip(z, z[1:], t['times'], t['times'][1:]): PAIR[a, b].append(q - p)
RUNS = []
for L, x in S.items():
    for s in x['sim']:
        prev = None
        for i, g in enumerate(s['legs']):
            c = [0]
            for a, b in zip(g['stops'], g['stops'][1:]): d = sorted(PAIR[a, b]) or [1]; c.append(c[-1] + d[len(d) // 2])
            o = [round(v * g['rt'] / c[-1]) for v in c]; q = g['real'] if not g['untimed'] else [(r + prev[1]) % s['every'] for r in prev[0]]
            if not (g['untimed'] and g['lines'] == [L]):
                for r in q:
                    for m in range(r % s['every'], 1330, s['every']):
                        if m >= 600: RUNS.append((L, s['name'], i, m, g, o))
            prev = (q, g['rt'])
def best(t, L):
    st = [n_(z) for z in t['stops']]; B = None
    for (l, nme, i, m, g, o) in RUNS:
        if l != L and not (' + ' in nme and L in nme): continue
        R = g['stops']; k = 0; hit = []
        for z, tm in zip(st, t['times']):
            if z in R[k:]: k = R.index(z, k); hit.append((k, tm)); k += 1
        if len(hit) < max(2, .5 * len(st)): continue
        j, tm = hit[0]; d = m + o[j] - tm; key = (abs(d) - 8 * len(hit) / len(st), nme, i, m)
        if B is None or key < B[0]: B = (key, d, nme, i, m, st[-1] in R, g)
    return B
R = {
'222': 'Real 16 out and 14 back 12:00-20:00, on :00 and :30 but for the trips to and from Kraslice and Vřesová, which are typed at their real minutes on 202 + 222 (Karlovy Vary 12:55, 14:15, 15:00, 18:00; Chodov 15:18, 17:35, 18:00). Its 23 own trips: six departures every 240 each way, 2 buses, chosen by a search over every quarter hour that keeps 2 buses (shortest mean wait with the buses of 202, real minutes wherever possible): 16 / 15, at most 15 minutes off, mean wait 23 > 16 and 21 > 18. Karlovy Vary 13:45 and 17:45 instead of 14:00 and 18:00, because the 18:00 would leave together with the bus to Kraslice. Exact: 3 buses.',
'202': 'Kraslice 4 in, 3 out, seven run-ons with 222 (through-links.tsv): exact, four lines every 480 with 4 buses (all of Dopravní podnik Karlovy Vary). 202 + 222 Vintířov: Karlovy Vary 12:55 (222/4 + 202/4), Kraslice 16:35 (202/9 + 222/9), Karlovy Vary 18:00 (222/12 + 202/12, the whole road by Šindelová) and empty back. 202 + 222: Karlovy Vary 15:00 (222/102 + 202/102), Kraslice 17:00 (202/109 + 222/109). 202 Vintířov: 202/5 and 202/6. 202 + 222 Vřesová: 14:15 / 15:10. Two lines every 240 (one bus less) left out the 12:55, 65 minutes from the next departure and two hours at Chodov, sídliště. Mean wait Kraslice - Rotava with 201, 203, 206 and 302 of Sokolovsko 36 > 17, back 22 > 19. At Rotava, parlament towards Kraslice only 202/4 (13:45) and 202/6 (14:54) stop.',
'300': 'Nejdek 9 / 9: by Mezirolí five out and seven back, by Otovice three out and one back, by the Smolné Pece turn-off one each way. 300 every 80 (6 / 6, 1 bus); 300 Smolné Pece exact (300/27 at 13:45, 300/30 at 14:50, 1 bus), because the turn-off is the only stop of that village and 300 its only line; 300 Otovice every 120 on two rows (4 / 4, 1 bus). Minutes of 300 Otovice from a search over both offsets with 1 bus: 14:30 out and 15:12 back keep all four real trips within 27 minutes; at 14:40 the 14:45 from Nejdek is 37 off, at 14:03 / 14:45 the real 12:55 and 14:40 are 52 and 37 off. Exact by Otovice needs two buses. The 14:50 leaves Karlovy Vary 10 minutes before the 15:00 of 300; the spacing of 300, 306 and 307 was searched again with it: 1 minute less wait at best, not changed.',
'306': 'Nová Role 11 / 10, Chodov 5 / 4. Two lines every 80, 1 bus each, 30 and 50 minutes apart at Karlovy Vary with 300 in the longer gap: 306 by Božičany, 306 Jimlíkov by Jimlíkov and Mírová. The short buses to Nová Role would be enough for the count; they run on because the 13:50 goes by Jimlíkov to Chodov and no other line of the page does, at no bus more (35 + 35 minutes). 300, 306 and 307 were spaced together, with 216 of Sokolovsko as it is typed: at Karlovy Vary 300, 306 Jimlíkov and 306 leave 25 to 30 minutes apart, at Chodov 306 Jimlíkov, 307 and 306 15 to 44 (before, 306 Jimlíkov and 307 left Chodov together).',
'301': 'Chodov 2 / 2, Vintířov 2 / 2: exact, two pairs, 1 bus each, as really. At Chodov the real bus turns at once (13:10, 15:00).',
'303': 'Three rounds: exact.',
'304': '3 / 3: exact, 2 buses as really. All from and to METALIS (real 12:15 and 15:35 from and to the bus station).',
'307': 'Ostrov - Chodov 6 / 6, five of six by Merklín: every 80, 2 buses. On to Vřesová, kombinát at no bus more, where really one bus goes each way (13:40, 14:44). Offsets: see 306; at Ostrov 15 to 30 minutes from the buses of 304. The short round Vykmanov - Ostrov - Merklín (14:08, back 14:33) and the ends at Vintířov (12:40) and Vykmanov (12:35) are named.',
'308': 'Karlovy Vary - Ostrov by Sadov and Hájek 17 / 13 with 309. Boží Dar 5 / 5 with the short round from Jáchymov (14:20 / 14:30): every 90 (5), 2 buses, as many as every 120 needs. Mariánská 2 / 2: the real 13:45 / 17:45 and 15:10 / 19:10 are every 240 exactly, 1 bus. The rest (Ostrov 7 and Jáchymov 1 out, 4 back): every 80, 1 bus.',
'309': 'Four roads of 309. Direct to Jáchymov 6 / 6 (13:00 - 17:05): every 60 at the real :05 and :50, 2 buses; back by Ostrov, Průmyslová zóna II (309/222 and 309/232 stop there, the same 40 minutes). Direct to Ostrov 7 out, back 2 direct and 4 by Dalovice: every 60, 1 bus, out direct, back by Dalovice. Potůčky / Horní Blatná 4 / 5 on pieces of the road (from Ostrov, Abertamy, Jáchymov): every 120 the whole road, 2 buses, and 309 Ostrov – Potůčky with the real 309/13 (Ostrov, Zámek 14:00) and 309/20 (Potůčky 15:05, to Karlovy Vary), 1 bus: Horní Blatná - Abertamy 5 / 5, Sadov - Dalovice, náměstí 5 / 5. The 17:50 from Horní Blatná would need two rows more on that line. Offsets of 308 and 309 were chosen together (own search over all offsets that keep the bus count): mean wait at Karlovy Vary towards Ostrov 11 -> 8 minutes, back 13 -> 9, at Karlovy Vary towards Sadov 20 -> 17, back 24 -> 18, at Jáchymov 20 -> 17.',
'310': 'Abertamy 4 out, 2 back; the 16:35 and the 18:05 from Karlovy Vary end there. Every 120 (4 / 4) with 1 bus, instead of 2 exact. The Hroznětín school bus (13:43 - 15:50) is one real bus: four rows, exact. At Abertamy 310 and 309 meet: really the bus of the 12:50 goes on as 309 to Potůčky (13:45) and comes back for the 15:05; no mark, joined it saves no bus, apart.',
'311': '311 14:12 and the 312 round 15:15 / 16:05 are one real bus (KV 15:05 / 15:15): one line of three rows and an empty way, all real, 1 bus instead of 2. No mark; everybody gets off at Karlovy Vary.',
'312': '3 / 3 with 311: Stráň 13:15 and 16:45 out, 13:50 back (really only to Dalovice) and one way back with no real bus. By Nová Víska and Bor, statek as the 13:15.',
'313': 'Jakubov 5 / 5. Every 120 (4) keeps 15:15, 17:15, 19:10 and 16:05, 18:10 within 5 minutes with 1 bus; the fifth pair is the one that goes through Šemnice (14:24 in, 15:45 out), exact, 1 bus. That bus also runs the school pair Kyselka 13:10 - Šemnice, most and back 13:20 (313/18, 313/15) with the way from and to Jakubov (12:52, 13:46): four rows, no bus more. Every 90 needs 2 buses too and moves four trips by 30.',
'314': '4 / 4 within four hours, one bus: every 90 (5), 1 bus, at most 25 minutes off; every 120 (4) leaves the 13:55 55 minutes off. All to Lučiny (2 minutes of slack less than the round has).',
'315': '5 / 4, one bus: every 90 (5), 1 bus, all to Perštejn.',
'401': 'KV - Žlutice 5 / 5 and Bochov - Žlutice 6 / 6 at :00 and about :10: hourly, 2 buses. Two lines every 120. Out: even hours through Andělská Hora (the 14:00; 8 real buses stop there from Karlovy Vary with 305, 6 of 305 are typed), odd hours by Bražec (three of five). Back: even hours by Verušice and Ratiboř (the 13:50), odd hours by Bražec (the 12:30). 53 + 58 and 54 + 58 minutes of 120. The road Čichalov - Verušičky - Bochov (12:45) has no other bus in that direction: 401 Čichalov, a line and a bus of its own, empty back. The 13:05 from Bochov runs at the same time and would need another bus: left out, 29 minutes from a departure. Between them 305 of Berounsko - Rakovnicko (KV :30, Bochov :53).',
'402': 'Two operators. ZEPRA runs 7, 10, 12, 13, 14, 15: 402 Radošov is that one bus, four rows, every trip at its minute; the 12:15 runs on to Valeč and back while the real bus stands at Verušičky (passes Verušičky 13:16, Radošov 13:24, Bochov 13:42, really 13:15, 13:27, 13:45). VV autobusy runs 9 and 11 (13:05, 14:40): 402 + 403, the 14:40 goes on as 403 to Žlutice (15:19 / 15:19, no mark), two rows and an empty way back, 1 bus.',
'403': 'Žlutice - Valeč 2 / 3 and the round to Lubenec with two marked run-ons (17 > 20 > 22). One real bus 13:35 - 17:46, 1 bus, five rows: the 15:30 runs straight on at Valeč as the 16:35 to Lubenec (16:34 / 16:35), so Valeč needs no time there; the 16:50 from Lubenec waits at Vrbice, Bošov from 17:14 to 17:25, a timing point on the way (typed 25, real - 60), so that Chyše and Žlutice are at their real minutes. The 15:19 of 403 is on 402 + 403.',
'413': '1 / 2: every 120 (Žlutice 15:45, Valeč 14:55 and 16:55) hits all three real minutes with two rows and 1 bus. To Valeč through the village of Týniště (3 minutes, the spur of 413/2, its only bus): the bus stands 28 minutes at Valeč. Not on the way back, where 2 minutes are left at Žlutice.',
'404': 'Three rounds, 1 bus: one row, all in the direction of the 18:00 round.',
'353': '1 / 1: exact. Its run-ons at Manětín are in the morning.',
'405': 'Toužim - Žlutice 4 back and one from Brložec, 3 out: exact, every 480, on two lines with 2 buses, every real trip at its minute. 405 straight by Borek (Toužim 13:45, 15:15, 17:10 on the road of 405/6 by Toužim, škola and on to Zlaté hrábě as 405/16; Zlaté hrábě 14:42, 16:26, 18:30, of which only the 16:26 is real). 405 Prohoř on four rows: 12:35 (405/9), Toužim 14:30 to the railway station 15:18 (405/8), from there 15:20 to Brložec 15:57 (405/11 without its first stop Nádražní), Brložec 16:00 (405/12) and on to Zlaté hrábě. Turns 70, 2, 3 and 250 minutes. Toužim 15:15 meets 415 from Mariánské Lázně (in at 15:06).',
'409': '9 / 8 on :10 and :20, hourly with 2 real buses: every 60 at the real minutes, 2 buses, at most 10 minutes off but for the 12:40 from Bochov (30). Every second bus by Sovolusky (two real ones out, one back in the morning), so two lines every 120. With 1 bus the way back would leave at :33 and miss 305 at Bochov (:53). Three operators.',
'415': 'Toužim - Teplá 7 / 7, Mariánské Lázně 3 / 3. Hourly at Toužim (:10) and Teplá (:43 / :13): 415 every 120 to Mariánské Lázně (14:20 and 16:20 real) and 415 Teplá every 120, which goes round by Bezděkov, Dobrá Voda and Políkno; 1 bus each. Exact, Mariánské Lázně alone needs 3 buses.',
'408': 'Nine trips on five ends, two kinds of bus: the timetable names a small one for trips 1 to 14, 17 and 18 and none for 15, 16, 19 and 20. Two lines, 2 buses, every trip at its real minute: 408 is the small bus trip by trip (9 at 10:50, 10, 11 + 13, 12 + 14 with the two marked run-ons), 408 Otročín the bigger one on two rounds from Toužim (15 + 16, 19 + 20 by Chylice).',
'410': 'Toužim 4 / 5 at :10 and :50: every 120 on the real minutes, 2 buses, alternating with 323 of Plzeň-sever - Rokycansko (KV :10 in even hours). Both ways by Chylice (76 and 77 minutes of 240): Chylice, Přílezy and Odolenovice have really two buses towards Toužim (410/9 and 408/14) and three from there, only 410 comes from Karlovy Vary. Hlinky once (14:10 / 15:20): exact, on 410 + 412.',
'411': '4 / 4, one bus on the round Pila - Javorná: every 240 on four rows with the real ends, 1 bus, at most 15 minutes off. At Karlovy Vary 10 minutes after 410 (really 5 and 20 minutes). Every 120 to Javorná on two rows leaves the 17:30 60 minutes off.',
'412': 'Two rounds, one with a small bus (14:15 / 14:55) and one with a bigger one (16:00 / 17:08; vehicles_and_maps.md, part B): not one line. The bigger one comes straight after the Hlinky round of 410 (KV 15:56 / 16:00, no mark): 410 + 412, four rows, all real, 1 bus. 412 two rows, 1 bus. Together 2 buses, as with 412 on four rows and Hlinky alone.',
'414': 'Four real rounds of one bus, four rows, each on its own road: 414/19 with the 9 minutes from Bochov to Kozlov before it (414/15), 414/16 on to Bochov as 414/18, 414/18, 414/24. Těšetice twice, the short round once: two rows, 1 bus.',
'426001': '6 / 6 at Nemocnice, about every 80 to 90 minutes: every 80, 1 bus, at most 17 minutes off.',
'426002': '2 / 2: exact.',
'426003': 'Lidl round 13:51, exact, on one line with 426004: one real bus, 1 bus instead of 2, four rows.',
'426004': 'Round 12:30, Vykmanov 15:00 and back 15:10: exact, on the card of 426003.',
'427001': 'Radnice - Škola 2 out (12:00, 13:50) and 2 back (12:10, 14:00), radnice - Fibichova 3 (12:20, 14:10, 14:55), back 2 by the school (13:10, 14:37): one real bus, exact on four rows, 1 bus. Left out: the 14:55, the last bus of the day, 45 minutes after a departure; a third time on every row invents three trips.',
}
A = [s for x in S.values() for s in x['sim']]
out = ['# Method check, Karlovarsko, 28 Dec 2026', '', 'Timetable: CIS JŘ export of 25 Dec 2026, Tuesday 12 Jan 2027; 420401 and 420413 as they run while the road from Čichalov to the I/6 is closed (until 10 Dec 2027). Real trips: every trip that leaves its first stop 12:00-20:00. "Typed" is the departure nearest to the trip on the road they share '
 '(minutes later +, earlier -). Nothing was designed for this page before.', '',
 f"Totals: {len(S)} public lines, {len(A)} Simutrans lines ({sum(s['every'] == 480 for s in A)} every 480), {sum(len(s['legs']) for s in A)} rows, {sum(len(g['real']) for s in A for g in s['legs'])} typed values, {sum(s['need'] for s in A)} buses. "
 'The real afternoon needs 87 buses with every line on its own and 64 with the buses of each operator shared.', '']
W = out.append
for L in T:
    W(f'## {LB(L)}'); W(''); W(R[L]); W('')
    if L not in S: W('Not typed.'); W(''); continue
    for s in S[L]['sim']:
        W(f"- **{s['name']}** every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(f"{ab(g['fr'])} " + ('' if g['untimed'] else ' '.join(hm(m) for m in range(720, 1200) if m % s['every'] in g['real'])) + f" → {ab(g['to'])} ({g['rt']} min; {next((l.get('src') for c in [lib.CONFIG['lines'][L]['sim']] for z in c if z['name'] == s['name'] for l in [z['legs'][i]]), '') or 'empty'})" for i, g in enumerate(s['legs'])))
    W(''); used = set(); W('| Real trip | Typed |'); W('|---|---|')
    for t in sorted((t for t in T[L] if 720 <= t['dep'] < 1200), key=lambda t: t['dep']):
        b = best(t, L)
        if b: used.add((b[2], b[3], b[4]))
        W(f"| {t['sp']}: {hm(t['dep'])} {ab(n_(t['fr']))} → {ab(n_(t['to']))} {hm(t['arr'])} | " + (f"{b[2]} {hm(b[4])} from {ab(b[6]['fr'])}, {b[1]:+d}" + ('' if b[5] else ', ends on the way') if b and abs(b[1]) <= 60 else 'left out') + ' |')
    free = [f"{nme} {ab(g['fr'])} {hm(m)}" for l, nme, i, m, g, o in RUNS if l == L and 720 <= m < 1200 and (nme, i, m) not in used and not g['untimed']]
    W('')
    if free: W('Departures no real trip of the line is nearest to: ' + ', '.join(free) + '.'); W('')
exec(open(os.path.join(ROOT, 'authoring', 'method_tail.py'), encoding='utf-8').read())     # joins, checks
open(os.path.join(ROOT, 'method-check-2026-12-28.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(out), 'lines; without a reason:', [L for L in T if L not in R])
