"""Writes method-check-2026-12-22.md: per line the real trips 12:00-20:00 each way, what is typed, what is left off and why, the buses of the 12 Dec draft and now. The counts come
from data/derived/schedule.json, facts.py and the audit files, the reasons are written here. Rerun after scripts/run.py --audits."""
import collections, json, os, re
from facts import *
D_ = os.path.join(ROOT, 'data', 'derived'); OLD = os.path.join(PIPE, '_snapshots', 'olk-2026-12-22', 'prostejovsko', 'data', 'derived', 'schedule.json')
S1 = json.load(open(os.path.join(D_, 'schedule.json'), encoding='utf-8')); S0 = json.load(open(OLD, encoding='utf-8'))
CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); LAB = CF['line_labels']
A = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
sims = lambda S: [(L, s) for L, x in S.items() if L[0] != '_' for s in x['sim']]
short = lambda z: z.replace('Prostějov, ', '').replace('autobusová stanice', 'bus st.').replace('autobusové nádraží', 'bus st.').replace('železniční stanice', 'rail. st.')
IN = lambda m: LO <= m < HI
def stretch(L):
    """the busiest pair of neighbouring stops served both ways: real and typed departures each way (all Simutrans lines of the number)"""
    st_t = [(t['S'], t['times']) for t in T[L]]; pairs = collections.Counter()
    for st, tm in st_t:
        for a, b, m in zip(st, st[1:], tm):
            if a != b and IN(m): pairs[a, b] += 1
    legs = [(s['every'], g['stops'], g['rt'], g['real']) for s in S1[L]['sim'] for g in s['legs']]
    ov = lambda a, b: sum(1 for st, tm in st_t if a in st and b in st[st.index(a) + 1:] and IN(tm[st.index(a)]))
    ty = lambda a, b: sum(1 for P, st, rt, r in legs if a in st and b in st[st.index(a) + 1:] for q in r for d in range((q + round(rt * st.index(a) / max(1, len(st) - 1))) % P, 1440, P) if IN(d))
    best = None
    for a, b in pairs:
        if a > b and (b, a) in pairs: continue
        ra, rb, ta, tb = ov(a, b), ov(b, a), ty(a, b), ty(b, a)
        if ta + tb == 0: continue
        k = (min(ra, rb), ra + rb)
        if best is None or k > best[0]: best = (k, a, b, ra, rb, ta, tb)
    return best
WHY = {   # the choice of each line, where the table does not say it
 '400': 'Nine out, eight back plus the pieces at Olšany: two lines every 90, 45 minutes apart in both directions, 11 a way with 3 buses; every 60 (8) is too thin. The Bystročice line keeps the real 13:00 and 14:30 and the real end at the bus station. Olšany, sokolovna and Žerůvky are on one trip (15:05), so they stay off (411 has Žerůvky). 412 ⇄ 400 at Olšany (12:20 / 12:21, 15:04 / 15:05): once each way, a connection in the export, not joined.',
 '401': ':30 at both ends keeps the 14:30 and the 15:30 each way.', '402': 'Turn of 1 minute at točna: the real 15:49 / 15:50, 16:49 / 16:50 and 19:49 / 19:50.',
 '412': 'Six trips each way between Biskupice and Olšany, three on to Prostějov: one bus every 80 covers all of them end to end (34 + 42 minutes and two turns of 2). Road of the 12:30 to Biskupice and the 14:10 from there; back the 14:50 and the 15:45.',
 '404': 'Two out and three back (one more out at 11:25). The three real buses take three roads, so two lines: 404 on the road of the 12:45 out and the 13:35 back, 404 Biskupice on that of the 14:15 out and the 15:40 back. Four of the six real trips keep their minute and their road, the 11:25 and the 15:00 their minute. One line on the road of the 11:25 also needs 3 buses for the real minutes and leaves no direct bus from Biskupice to Tovačov.',
 '405': "Five out, five back (one more out at 11:55). Of the six out three go by Bedihošť, ZŠ and three by Mubea, so two lines every 180 with one bus each, 2 buses as before: 405 Bedihošť gives Bedihošť its buses to Kralice, Hrubčice and Tovačov. 405 keeps the real 13:45 and, at Tovačov, the 12:50 back; 405 Bedihošť leaves at 15:05, ten minutes from the real 14:55. It comes back by Hrubčice, Otonovice (the real 11:42 from Tovačov and the 14:11 that starts there): 46 minutes, still 1 bus. It leaves Oplocany at 14:00: from Hrubčice the real buses take 18 to 23 minutes, so it has 19 minutes at Prostějov. On the shared road 405 is 8 minutes or more from 404 and 15 or more from 403 of Přerovsko; at 12:05 and not 12:15 so that it does not run with the 500 from Klopotovice to Tovačov or just before 931 to Bedihošť.", '406': 'Four each way. The 14:50 road back serves Víceměřice, ÚSP. The other way back is that of the 13:25 to Brodek and of the 14:07 of 408 from there by Ondratice and Sněhotice to Otaslavice, probably the same bus: 43 minutes, so the one bus still has 17 minutes at Otaslavice. Ondratice then has ten buses each way for ten (eight before), Sněhotice six from Brodek for six (four before).',
 '408': 'The real shuttle. The 13:10 school round and the 14:07 would need a bus of their own; 406 now runs through Ondratice and Sněhotice for them.', '409': 'Seven out, five of them to Otaslavice, two back. Three go out by Určice, three by Dobrochov, one straight: every 160 on four rows with one bus, the two roads by turns, turns of 2, 6, 8 and 15 minutes. The second road is that of the 16:20 to Brodek and of the 14:15 on to Otaslavice. Kobeřice, Dobrochov and Kelčice have their buses from Prostějov back.',
 '410': '', '957': 'The two real buses run this hourly.', '430': 'Seven trips from Prostějovičky, on two roads: every 120 on each, hourly together. Every 80 on one road (1 bus) gives six and takes Ohrozimská and VOP or Plumlov away.',
 '431': 'Five out, three back. Every 90 (2 buses) for the trips to Baldovec; the 12:25 and the 14:40 run by Nové Sady and Otinoves, pohostinství and are a round of their own (1 bus). Four rows every 180 on both roads would need 3 buses too. Back by Rozstání, hřbitov as every real bus, then by the road of the 10:45, the only one through both Bousín and Niva.',
 '433': 'Two loops one way, one the other: three rows with one time each, no made-up trip. The 961 school loop (15:08, Protivanov, ZŠ to Buková) is folded into 434.',
 '434': 'Five out, four back at Lipová; every 120 would be one short outbound. Back by Plumlov, Ohrozimská as the 14:50: 58 minutes, still 2 buses.', '435': 'Two school trips each way, exact, and each way one of them runs through Skřípov: two lines with one bus each. As one line they also need 2 buses.',
 '961': 'Seven out to Protivanov and five back: hourly, every second bus on to Boskovice (1 out, 3 back in the window, one more out at 11:45). Of the three back two run by tábor Metra (12:10, 14:40) and one by Benešov (17:10), so the way back goes by turns: two lines every 240 with one bus each, 961 Boskovice by the camp and 961 Benešov by Benešov, 2 buses as before. One line with four rows would need 3, because the two halves are two hours apart and a round takes three. With the 961 of Blanensko, Benešov, Buková, Pavlov and Suchý towards Protivanov then have five buses for the real five (three before), and tábor Metra four for four. 961 Hamry: three school-time rounds, all three typed, which takes a second bus. At 13:45 it leaves together with the 961 to Protivanov; the real bus is the one to Hamry and Vícov. Boskovice :00 in odd hours keeps clear of the 961 of Blanensko (12:10, 14:15, 15:10, 16:10, 18:15).',
 '436': 'Four each way. Every 120 needs 2 buses (63 + 63 minutes), every 90 the same 2. The minutes keep the 15:15 out and the 12:30, 15:27 and 18:30 back.', '437': 'Three out to Konice, two back; the rest to Maleny or Ptení. Only the 12:50 goes by Lutotín and Bílovice, which have no other afternoon bus: every second bus to Konice takes that road, the other the straight one of the 15:40; four rows every 240, 1 bus. With 437 Maleny a bus leaves Prostějov about every hour.',
 '438': 'The only line of Hluchov. Five out, six back: every 90 with one bus left 2 and 6 minutes to turn on the fastest running times and few real buses near a slot; every 60 with 2 buses puts eight of the eleven within 10 minutes.', '439': 'Fourteen trips on many roads: two lines between the same ends, by Těšetice (out 13:38; back 12:15, 15:05) and by Lutín. Through Přemyslovice the 439 is the only line to Pěnčín.',
 '440': 'Six leave Prostějov between 12:00 and 20:00 and one at 11:40; three come back. Every 90 with 2 buses. At 12:00 and every 90 the villages from Stařechovice to Konice saw five for the real seven; at 13:13 (11:43) the row runs beside the real buses, at Nová Dědina, Slavíkov and Budětsko six for seven, and each real bus but the 13:45 has a slot within half an hour (the 13:45: 32 minutes). From 441 it is 43 and 47 minutes away on the road to Laškov. 438 leaves three minutes before it at 14:40 and 17:40, by another road from Kostelec; the mean wait from Prostějov to Konice is still shorter than really. From Prostějov itself it is five for six; every 90 cannot give six at both ends. The bus has 6 minutes at Kladky, because the slowest real trip takes 88. Every 60 would give eight and need 3 buses.', '441': 'Five out, four back. Every 90 with 2 buses, all to Luká, the end of the 12:30; every 120 to Polomí with one bus gave four and left Luká out.', '442': 'Three to Olomouc, four back. Every 90 needs the same 2 buses as every 120.',
 '443': 'Its three loops at the real minutes, one row each: they run in both directions, so no interval stands for them. 1 bus.', '444': 'Two loops and the round to Horní Štěpánov at the real minutes, 1 bus. With 443 that is 2 buses for the real 2.',
 '445': 'The 444 of 13:45 to LINAPLAST waits there 10 minutes and the 14:05 of 445 leaves; at 15:05 the bus runs out to Šubířov and back. One bus carries all three, so they are one line, 444 + 445.',
 '446': 'Two rounds; Vysoká and the three stops before it are on one of them. The bus back from Vysoká is typed so that it passes Kladky at the real 16:02.', '447': '446 → 447 at Na srdéčku (14:03 / 14:03) is not joined: once a day. The 13:46 from Konice stands for the 14:03, the 16:05 for the 16:05 from Hvozd. 447 Březsko has a fourth slot for the 438 that runs on to Březsko (15:23).',
 '448': 'The loops have Nová Dědina, obchod. The trips to Raková, Polomí and Luká count with 301.', '449': 'Read on Monday 14 Dec: three workdays of five.', '935': '',
 '301': 'With 448: three out, three back on the road Konice – Bohuslavice. The real minutes need 3 buses; one bus every 120 gives four each way. Out by Konice, ZŠ as the 13:40. Hvozd is the start of the 12:50; 36 + 45 minutes still leave one bus. 301 → 304 at Luká (14:13 / 14:13) once a day: named, not joined. A second bus leaves Hvozd at 12:50, straight to Luká (12:55); it is left off.',
 '931': 'Four each way between Prostějov and Kojetín, one of them to Zlín and two from it (one of the two left Zlín at 11:30). Every 90 needs the same one bus as every 120 (40 + 37 minutes). The two trips of 771931 on this road (Prostějov 17:50, Kojetín about 15:05) are clear of ours. The 11:30 from Zlín stays out: two rounds Prostějov – Zlín take 492 of 480 minutes, so one bus cannot run both, and a second one would run one real trip and one empty one. With the pages of Kroměřížsko and Zlínsko the road Zlín – Kroměříž has more buses than really at every village (Zlín to Kroměříž 36 for 28, Holešov to Kroměříž 25 for 22); Kroměříž to Kojetín has 5 for 5 since 23 Dec (the 12:30 is on the Kroměřížsko page).',
 '932': 'By Bedihošť four out and three back, by Výšovice three out and two back; two more start at Skalka, lázně and Čelčice, and Pivín has two rounds. Two lines every 120 give eight each way between Čelčice and Němčice for seven and six. 932 Skalka goes on to Unčice, the end of the real 16:20 (the 16:55 ends at Dřínov). Its way back leaves Unčice at 12:56 every 120 and not at 13:26: from Čelčice to Skalka it then keeps clear of 932 Pivín (mean wait 41 for the real 76, 54 before); from Němčice to Čelčice the wait is 34 for the real 41. Still 2 buses.',
 '933': 'Every 90 with 2 buses. Out at 14:55, a real minute, which also keeps clear of 932 Skalka (14:50) and, at Dřínov, of the Zlínský half of 933 (its draft: Dřínov 12:36 and every 120); with 932 Skalka nine to ten departures each way at Dřínov for seven out and six back.', '934': 'Every 90 with 2 buses to Uhřice, the real end of the 15:45 and start of the 11:40; the same buses reach it. Back on the road of the 12:30, the one through Víceměřice and Jitřenka.',
 '785002': 'Out and back 18 minutes: every 40 closes with one bus.', '785004': 'Sixteen out, nineteen back: every 30 gave sixteen. Every 24 gives twenty with the same 2 buses (20 + 19 minutes and two turns of 48). With 61, 41, 7 and 16 the road Domamyslice – koupelky has 38 a way for the real 35, Drozdovice to the centre 26 for 25.', '785005': '17 each way between Čechůvky and the bus station, typed 16; 412 adds six on the Vrahovice road.',
 '785007': 'Every 240 is the shift pattern (13:18 / 17:21, 14:20 / 18:20) within 2 minutes.', '785009': 'Every 60 closes with one bus at the minutes of the shift trips (zone 14:40, 15:38, 15:41, 16:40; nemocnice 15:15, 16:15).',
 '785011': 'The 15:00 road back calls at Agrostav.', '785016': '', '785019': '', '785021': '', '785032': '32 OC: the two real rounds to the shopping centre, the second by Arkáda both ways, 1 bus. At 13:55 the hourly 32 leaves with it.', '785041': '', '785061': 'Ten from nemocnice to Domamyslice, eight back. Every 48 gives ten with the same 1 bus (20 + 22 minutes, turns of 4 and 2); every 60 gave eight. 48 is twice the 24 minutes of 4, so on the common road the two keep the same distance all day.',
 '780853': 'From the export of 22 Dec (the one of 9 Dec has no timetable from 13 Dec), Monday to Thursday. The real ends are Konice and Hanušovice both ways.'}
assert set(WHY) == set(D), set(WHY) ^ set(D)
assert all(need(a['every'], a['legs']) == b['need'] for L in D for a, b in zip(D[L]['sims'], S1[L]['sim'])), 'bus counts of design.py and 05_schedule differ'
n0, n1 = sims(S0), sims(S1); rows_ = lambda n: sum(len(s['legs']) for _, s in n); b_ = lambda n: sum(s['need'] for _, s in n)
o = ['# Method check, Prostějovsko, 22 Dec 2026', '',
 'Timetable: CIS JŘ export of 9 Dec 2026 on Tue 15 Dec 2026; 780449 read on Mon 14 Dec (the times of three workdays), 780853 from the export of 22 Dec. Real trips are those that leave between 12:00 and 20:00. '
 'Written by `authoring/write_method_check.py`; the 12 Dec design and its method check are in `_snapshots/olk-2026-12-22/prostejovsko/`.', '',
 '## Summary', '',
 f'- Simutrans lines {len(n0)} → {len(n1)}, rows {rows_(n0)} → {rows_(n1)}, buses {b_(n0)} → {b_(n1)} (the coach 780853, 2 buses, is new).',
 f'- {sum(1 for _, s in n1 if s["every"] < 480)} lines run at an interval, {sum(1 for _, s in n1 if s["every"] == 480)} every 480 on real minutes; {sum(1 for _, s in n1 if len(s["legs"]) > 2)} of them have more than two rows, four at most.',
 '- One Simutrans line carries two numbers, 444 + 445: one bus, three rows, all real minutes. Every other pair of the draft was tried apart; none needs fewer buses joined with every real trip typed in four rows.',
 '- Minutes were chosen for the whole sheet at once: distance of the real trips from the slots plus the mean wait on every road two or more lines share, both ways, the trips of Blanensko, Vyškovsko and Svitavsko counted in; then set by hand to the minutes most real trips keep.', '',
 '## Every line', '', 'Busiest stretch of the line served both ways: real and typed departures 12:00-20:00 each way, all Simutrans lines of the number together (loops and exact lines by their rows).', '',
 '| Line | Now | Stretch | Real | Typed | Buses 12 Dec → now |', '|---|---|---|---|---|---|']
nd = lambda S, L: sum(s['need'] for s in S[L]['sim']) if L in S else 0
for L in D:
    b = stretch(L); now = '; '.join(f"{s['name'].replace('MHD Prostějov ', '')} e{s['every']} {s['need']}b" for s in S1[L]['sim'])
    o.append(f"| {LAB.get(L, L)} | {now} | " + (f"{short(b[1])} – {short(b[2])} | {b[3]} / {b[4]} | {b[5]} / {b[6]}" if b else '– | – | –') + f" | {nd(S0, L)} → {nd(S1, L)} |")
o += ['', '## Pairs of lines', '',
 'The export names no run-on for these licences (no "bez přestupu", no "pokračuje"); its M rows are connections. Bus counts with every real trip typed:', '',
 '| Pair | Where | Evidence | Verdict |', '|---|---|---|---|',
 '| 409 → 406, 406 → 409, 406 → 408 | Otaslavice, Brodek | 12:55 / 12:55, 17:04 / 17:05; 406 ends at Brodek 13:47, 408 leaves 14:07 | apart: 409, 406 and 408 need one bus each, and together they fill 2.3, so a joined line saves none |',
 '| 412 ⇄ 400 | Olšany, u parku | 15:04 / 15:05, 12:20 / 12:21, once each way | apart |',
 '| 961 → 434 | Plumlov, Ohrozimská | 13:29 / 13:29, 17:10 / 17:11 | apart, named on 434 as probably the same bus |',
 '| 434 ⇄ 435 ⇄ 436 | Lipová; Horní Štěpánov | 13:06 / 13:15, 14:33 / 14:50; 13:00 / 13:15, 15:08 / 15:27 | apart: 435 is two lines with a bus each; 434 and 436 run at intervals, a joined line could not |',
 '| 433 ⇄ 961 school loop | Protivanov, ZŠ | 14:55 / 15:08, 15:24 / 15:26 | the loop is folded into 434 |',
 '| 444 → 445 | Skřípov, LINAPLAST | 13:55 / 14:05 | joined for that round only: one bus, the 13:45, 14:05 and 15:05 at their real minutes |', '| 446 → 447 | Ludmírov, Na srdéčku | 14:03 / 14:03 | apart, 1 bus each |',
 '| 932 / 933 / 934 | Dřínov, Vřesovice, Němčice, Nezamyslice | one pool of buses, no M row in the afternoon | apart: 9 buses (12 Dec: 8), every line between one pair of ends |',
 '| 301 → 304 | Luká | 14:13 / 14:13 | apart, named on 301 |', '', '## Line by line', '']
for L in D:
    rows, tr, near, hit = look(L); o.append(f'### {LAB.get(L, L)}' + ('' if L in LAB else ' ' + re.sub(r'\s*-\s*', ' – ', S1[L]['name'])) + '\n')
    if WHY[L]: o.append(WHY[L] + '\n')
    for q, (s, g) in enumerate(rows):
        o.append(f"- **{s['name']}**, every {s['every']}: {short(g['fr'])} → {short(g['to'])}, {g['rt']} min: {' '.join(map(hm, deps(s['every'], g))) if s['every'] < 480 else ' '.join(hm(tmin(x) - g.get('knot_rt', 0)) for x in (g.get('at') or g['knot_at']))}")
    far = [t for t in tr if near[id(t)] is None or abs(near[id(t)][2]) > FAR]; beyond = [t for t in tr if near[id(t)] and abs(near[id(t)][2]) <= FAR and not near[id(t)][4]]
    f = lambda ts: '; '.join(f"{hm(t['dep'])} {short(t['S'][0])} → {short(t['S'][-1])}" for t in ts)
    o.append(f"- Real trips {len(tr)}." + (f' More than {FAR} minutes from a slot, or with no row: {f(far)}.' if far else ' All within 15 minutes of a slot.') + (f' Near a slot, but they end off the row: {f(beyond)}.' if beyond else '')); o.append('')
u = S1['_coverage']['uncovered']; st4 = re.search(r'Timed legs: .*', A('audit-step4.md')).group(0).split('. (-)')[0]
ps = A('audit-passing.txt').split('\n')[0]; pt = re.search(r'total (\d+)', A('audit-path.txt')); br = A('audit-branch.txt').count('[BRANCH]')
PATHS = ', '.join(' '.join(x) for x in re.findall(r'^\s+([^:=]+): .*? slot (\d+:\d\d)', A('audit-path.txt'), re.M))
o += ['## Checks', '',
 f"- Coverage: {S1['_coverage']['served']} stops served 13:00-19:00, {S1['_coverage']['here']} on a line here, {len(u)} left with a reason: {', '.join(u)}.",
 f'- `audit-step4.md`: {st4}. EMPTY is the interval form: a slot with no real bus within 3 minutes; the exact lines pass. FEWER: rows whose other real trips belong to a second line or a shorter piece.',
 f"- `audit-passing.txt`: {ps.split(': ')[-1]}. The check lists real trips more than 3 minutes from a slot, which an interval has by design; counted by departures no line is thinner both ways (`thin_both.py`: 448 between Bohuslavice and Polomí, 932 at Obědkovice, U křížku and 933 at Mořice, křižovatka, "
 'second stops, or roads another line runs: 301 with 441, 931, 933 itself), and `village_check.py` over the five sheets of the kraj names no village of this sheet.',
 f'- `audit-path.txt`: {pt.group(1) if pt else 0} slots whose real trip leaves the typed road: {PATHS}; each is named on its card or in the coverage list.',
 f'- `audit-branch.txt`: {br} legs with a branch: trips that turn earlier or start on a side road (405 Hrubčice, 430 Žárovice, 431 Otinoves and others), named on the cards.',
 '- `audit-trips.txt`: one real trip stands for two slots, the 32 at 13:55 (it goes to the shopping centre: 32 OC; the hourly 32 leaves at the same minute).',
 '- Lines on two roads and loops, measured by hand at the stops they share (real and typed departures, mean wait in minutes 12:00-20:00): 409 Prostějov to Otaslavice 5 / 48 → 6 / 37, back 2 / 81 → 6 / 38; 437 with 436 Kostelec to Ptení 11 / 29 → 13 / 25, back 8 / 38 → 13 / 23; '
 '443 with 444 Konice to Brodek 5 / 64 → 5 / 64, back 5 / 55 → 5 / 55; 404 with 405 Prostějov to Tovačov 6 / 39 → 9 / 33, back 7 / 39 → 8 / 35; 431 Prostějov to Drahany 3 / 73 → 6 / 43, back 3 / 68 → 7 / 39; 32 with 32 OC to nemocnice 8 / 31 → 10 / 28, back 9 / 30 → 10 / 26; '
 '961 Prostějov to Plumlov 10 / 30 → 11 / 28, back 6 / 48 → 11 / 26. No wait is longer than really.',
 '- `spacing_check.py` with Blanensko, Vyškovsko, Svitavsko, Kroměřížsko, Olomoucko, Přerovsko and Zábřežsko: MHD 5 and 32 leave the bus station for nemocnice together four times, as the real 16:53 / 16:55 and 17:53 / 17:55; and 957 with 756 of Vyškovsko from Pustiměř to Vyškov, where the wait is no longer than really.',
 '- 32 more: every row has at most 8 times, every stop list is under 256 entries.']
o[-1] = f"- Every row has at most 8 times; the longest line has {max(sum(len(g['stops']) for g in s['legs']) for _, s in n1)} stop entries."
st = A('audit-settle.txt'); own_ = re.findall(r'^- (\S+/\d+) (\d+:\d\d) (.+?) -> (.+?): (\d+) \((.+?)\)\. (.+)$', st, re.M); oth = re.search(r'## Trips of other pages.*?\n(.*?)\n\n', st, re.S).group(1).split('\n'); tot = re.search(r': (\d+) short links of this sheet, (\d+) missing calls', st)
o += ['', '## Count per part-village and direction', '',
 f'`registers/PLK/settle_check.py` over the five sheets of the kraj and Blanensko, Vyškovsko, Svitavsko and Kroměřížsko, kept to the settlements of this sheet and grouped by the real trip that has no typed partner (`authoring/settle.py`, `audit-settle.txt`): {tot[1]} short links, {tot[2]} missing calls. '
 f'{sum(int(x[4]) for x in own_)} of them come from {len(own_)} trips of this sheet; almost every one is a trip that runs once an afternoon on a road of its own or leaves before 12:00. A line for such a trip would take a bus for one round.', '',
 '| Trip | Ends | Links | Places | Reason |', '|---|---|---|---|---|']
o += [f'| {a} | {b} {c.replace(",", ", ")} → {d.replace(",", ", ")} | {n} | {pl} | {w} |' for a, b, c, d, n, pl, w in own_]
o += ['', 'Trips of other pages behind the rest: ' + '; '.join(x[2:] for x in oth) + '.', '', re.search(r'## Settlements with fewer typed than real calls\n- (.*)', st).group(1).replace(' -> ', ' → ').join(('Settlements with fewer calls in all: ', '. Nezamyslice: really one bus ends there and the next begins, which counts twice; here they run through. Per road (real, typed): from Morkovice 5, 5, to Morkovice 5, 5, from Dobromilice 9, 9, to Dobromilice 7, 9; to and from Němčice see the table.'))]
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('method check:', len(o), 'blocks;', len(n0), '→', len(n1), 'lines,', rows_(n0), '→', rows_(n1), 'rows,', b_(n0), '→', b_(n1), 'buses')
