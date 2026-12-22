"""Writes method-check-2026-12-22.md: per public line the real trips of 12:00-20:00 each way, what is typed, what is left off and why, the buses of 12 Dec and now, and every hand
decision. The counts come from data/derived/schedule.json, facts.py and the audit files, the reasons are written here. Rerun after scripts/run.py --audits."""
import collections, json, os, re
from facts import *
D_ = os.path.join(ROOT, 'data', 'derived'); OLD = os.path.join(PIPE, '_snapshots', 'pak-2026-12-22', 'svitavsko', 'data', 'derived', 'schedule.json')
S1 = json.load(open(os.path.join(D_, 'schedule.json'), encoding='utf-8')); S0 = json.load(open(OLD, encoding='utf-8')); CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))
LAB = CF['line_labels']; lab = lambda L: LAB.get(L, L)
sims = lambda S: [(L, s) for L, x in S.items() if L[0] != '_' for s in x['sim']]
vals = lambda S: sum(len(g['real']) for _, s in sims(S) for g in s['legs'] if not g['untimed']); rows_ = lambda S: sum(len(s['legs']) for _, s in sims(S)); buses = lambda S: sum(s['need'] for _, s in sims(S))
sh = lambda z: z.replace(', autobusové nádraží', '').replace(', autobusová stanice', '').replace('železniční stanice', 'railway station')
def parity(L, g):
    """the direction of a row of line L: odd trip numbers (out) or even ones (back)"""
    c = collections.Counter()
    for t in T[L]:
        k = [g['stops'].index(z) for z in dict.fromkeys(t['S']) if z in g['stops']]
        if len(k) > 1: c[t['sp'] % 2] += sum(1 if y > x else -1 for x, y in zip(k, k[1:]))
    return max(c, key=lambda p: c[p]) if c else 1
def counts(L):
    r = [sum(1 for t in T[L] if t['sp'] % 2 == p and LO <= t['dep'] < HI and mine(L, t)) for p in (1, 0)]; t_ = [0, 0]
    for s, g in own(L): t_[0 if parity(L, g) else 1] += len(deps(s['every'], g)) if not g.get('untimed') else 0 if g.get('note') else 1
    return r, t_
WHY = {
 '036': 'Kept: plain, hourly, exact at both ends. Hradec Králové sends eight buses, so the hour is needed; Svitavy has five.',
 '800': 'Kept. 128 minutes of driving a round: three buses are the fewest. 800 Biskupice stays a line of its own: three stops with no other bus, one real trip, exact.',
 '801': 'Kept.',
 '802': 'Exact: three trips back. The fourth value back (11:43 = 19:43) is the trip whose bus runs the 12:57 out; all seven real trips are typed (12 Dec: six).',
 '803': 'Kept: exact.',
 '804': 'Exact: three trips each way, all six on their minutes, one bus. The road past Hradec has a fourth real bus from Svitavy, the 11:52, which comes there after noon; every 120 would give four each way and meet two of the six minutes.',
 '805': '12 Dec: every 120, by Třebovice out and straight back, so Opatovec had no bus to or from Opatov and Česká Třebová. Every 240 with four rows, one bus, the two roads in turn: four each way for three. 17:05, 14:10, 15:05 and 16:20 are exact, 18:15 is five minutes off, 12:05 an hour. Turns 20, 10, 30 and 5 minutes.',
 '808': 'Kept as on 12 Dec, every 90. Opatovec has seven real buses from Svitavy: five of 808, one of 805, one of 910; typed are five of 808 and two of 805.',
 '809': '12 Dec: every 180, two or three each way. Four real each way: every 120, one bus (88 minutes of driving). Out by Banín (three of four), back straight (three of four); the 16:47 back by Banín and the 14:39 out by Radiměř, obecní úřad have no row of their own: one trip each, both villages have 802, 804 and 853.',
 '811': '12 Dec: one line every 120 with four rows, 3 buses. Now two plain lines every 120, one bus each: Litomyšl moves from :00 to :12-:13. Trstěnice, škola, Vendolí, točna and two more stops in Vendolí are only on 811: 811 Vendolí goes round by točna both ways, back on the road of trip 42 (Litomyšl 11:52, 58 minutes).',
 '814': 'Exact for Pardubice: one out and two back, 85 minutes apart, so two buses; the second trip out is the real 11:20. The short trips every 160 with one bus: exact they would need two. One bus more than 12 Dec.',
 '816': 'Three lines every 120, one bus each. The two ways to Proseč (four real by Horní Újezd, three by Desná) are apart; back all but one real trips go by Horní Újezd. 816 comes back by Václavky as the real 12:45 does. It leaves Litomyšl at :00: at :48 it would leave three minutes after 824 all afternoon, on the same road to Poříčí (mean wait Litomyšl - Horní Újezd 53 minutes, now 44, really 38). The short trips to Desná, Poříčí and Budislav are one line to their farthest end, Budislav.',
 '818': 'Kept. Choceň, kino (three trips) is a coverage exception: with it the Choceň departure would move from the real :36 to :41.',
 '819': 'Kept: two plain lines, one bus each; every stop has its real direction.',
 '824': '12 Dec: joined with 827, changing number at Litomyšl and Polička. Now 824 every 120 by Desná, the road of three of the four trips from Polička, and the fourth with the real 17:30 back on a line of its own for Krásnoves. Two buses, as the real trips need. The 16:50 slot leaves five minutes after the 16:45.',
 '825': 'Kept: hourly at the real minutes. Every 90 would do for five and four real trips; same bus.',
 '827': 'Nine real from Litomyšl, five to it, a short pair to Široký Důl. Two lines every 120 that take turns: eight each way, one bus each. The 12:05 from Litomyšl goes back through Sebranice and Lezník, the road of 824 and 825, so Široký Důl has eight from Litomyšl, as typed. All by Flídr or by Střítež alone would leave the other stops with MHD Polička only.',
 '828': '12 Dec: one line every 60 with four rows, 16 each way for 9 and 11 real, 3 buses. Two lines every 80 give 12 each way with 2 buses; the five trips by Pomezí have six slots, the four and six straight ones six.',
 '830': 'Kept: one real afternoon trip, exact; the bus goes back untimed.',
 '833': '12 Dec: every 120, four each way for two real ones. Now exact, one bus.',
 '834': 'The three real departures from Polička are two hours apart; the exact form needs two buses (12:40 out and 12:45 back at the same time). The way back takes the road of the real 12:45 by Modřec, which had no bus from Jedlová towards Polička, and leaves Bohuňov at :44: 62 + 2 + 54 + 2 = 120 minutes, no spare minute.',
 '835': '12 Dec: every 90, five each way for three. The exact form needs two buses (13:08 and 13:23), so every 120 with one bus: three real minutes exact. Every 160 would give just three each way with the same bus, but keeps only two of the real minutes.',
 '839': '12 Dec: every 120 to Rohozná only. The same line, and the one trip each way on to Bohuňov on a line of its own, exact: five each way for five. One bus more; the real trips need two.',
 '840': 'Kept: hourly at the real :35. The way out now goes round by Trpín, Hlásnice, točna as the real 14:35 (three minutes more, still two buses): on 12 Dec that stop had no bus from Polička.',
 '141': 'Minutes kept. The way back now goes by Krásné, as the real 14:27: on 12 Dec Krásné had no bus towards Polička. Six minutes longer, still two buses.',
 '850': '12 Dec: joined with 851 both ways, 2 buses. Apart they also need 2, with every real trip of both typed, so they are apart. Four real each way would be every 120; the road Svitavy - Březová has eleven real buses out (851 seven), and with 851 every 90 only every 90 on 850 keeps ten. Same bus. It leaves Svitavy 34 minutes after one 851 and 56 before the next: mean wait Svitavy - Březová 23 minutes out and 22 back. Exactly in the middle it would be 22 and 22, but the real 15:37 and 16:18 would be ten minutes off.',
 '851': 'Six leave Svitavy and four come back: buses sleep at Březová. Every 90 gives six and five with one bus that is always on the road; every 80 needs two. In Pohledy seven real buses come from Svitavy (the 11:42 after noon) and six are typed: a bus going home.',
 '852': 'Exact: all seven real trips on their minutes, one bus; the fourth value back (18:45) is the bus of the 18:30 going home. Runs from and to Březová, the real end of one trip each way.',
 '853': '12 Dec: every 480, two each way for five and three. Every 90 gives five each way with one bus. Lavičné and Banín stay on it. The 16:20 goes on from Svojanov as 809 at 16:47: everyone gets off there, both are typed on their own lines.',
 '861': 'Kept: two plain lines, one bus each. By the dam four of the five real trips back have a slot; the stop has eight buses as really (three out and five back).',
 '862': '12 Dec: every 240, two each way. Four each way on the road to Víska, three to Kladky: every 120, one bus. The exact form needs two. The way back by Hartinkov, as the 12:10.',
 '864': 'The run 864 + 861 of 12 Dec (five rows, one bus) is gone: everyone gets off at Křenov, and apart both ways need the same buses. 864 exact, two each way. 864 Jevíčko is the other real bus: 13:30, 14:47 and 15:55 on their minutes, then empty back to Březová. The real 13:25 from Městečko Trnávka goes on to Březová; here one changes at Brněnec. Running it on would push the 17:00 from Brněnec three minutes back.',
 '865': 'Kept, but the way back is now the road of the 12:20 by Bohdalov and Stará Roveň: on 12 Dec Stará Roveň had no bus towards Městečko Trnávka (two real).',
 '880': 'Kept joined, three rows, 2 buses. Apart 880 every 60 needs 2 and 882 every 90 one more. All 18 real trips have a slot.',
 '882': 'See 880.',
 '881': 'Kept.',
 '883': '12 Dec: every 480, two each way for four real. Every 120, four each way, one bus.',
 '884': '12 Dec: every 120 with four rows, eight trips for three. Now exact, two rows: every trip goes by the sanatorium to Zadní Arnoštov.',
 '901': 'Every 60 as before, with 2 buses instead of 3: Litomyšl :41 to :36, Ústí nad Orlicí :28 to :31. 901 Vlčkov: exact for two trips each way (12 Dec: every 120).',
 '910': 'Only the slow line is here. The fast trips (Svitavy 14:05, 15:05, 16:05, 18:05; Lanškroun 13:20, 14:20, 15:20) are the through line 910 + 870 on Orlickoústecko: three of them run on as 870 with passengers on board (through-links.tsv); they are not counted here. By Luková two out and three back, two hours apart in reality: every 120 kept, one bus. The exact form would need a third departure from Svitavy that does not exist.',
 '921': '12 Dec: two of four and five real trips by Nová Sídla. Now two lines every 120, one bus each. The way out has both Horky and Morašice as the real 12:50. Nová Sídla has four from Vysoké Mýto for five: a fifth (every 90) needs a second bus.',
 '685001': 'Kept joined: three loops with one bus against three lines with three. Four rows. Every 240 instead of 480: the round takes 160 minutes and the bus stood five hours.',
 '685002': 'See MHD Polička 1.', '685003': 'See MHD Polička 1.', '685010': 'Kept: one circuit of the one real bus, always on the road. Apart (rings, Záhradí, Pazucha) it would need more buses.', '721852': 'Kept: exact, one coach.',
 '680075': 'New. It runs on Fridays (out), Sundays and holidays (back); read on Fri 18 and Sun 20 Dec 2026 (scope.json, other_days). Exact, two rows. The coach from Praha is at Polička at 18:08 and the trip back leaves at 16:45, so the round does not close with one coach: two.'}
o = []; W = o.append
W('# Method check, Svitavsko, 22 Dec 2026'); W('')
W('Timetable: CIS JŘ export of 9 Dec 2026 on Tue 15 Dec 2026. Real trips are those that leave their first stop between 12:00 and 20:00; every afternoon trip here runs on every workday, only the coach 680075 on Fridays and Sundays. Written by `authoring/write_method_check.py`; the 12 Dec design and its method check are in `_snapshots/pak-2026-12-22/svitavsko/`.')
W(''); W('## Summary'); W('')
ex_ = [s for _, s in sims(S1) if s['every'] == 480]
W(f'- 46 public lines on 12 Dec, 47 now (coach 680075); Simutrans lines {len(sims(S0))} -> {len(sims(S1))}, rows {rows_(S0)} -> {rows_(S1)}, typed values {vals(S0)} -> {vals(S1)}, every 480: {sum(s["every"] == 480 for _, s in sims(S0))} -> {len(ex_)}, buses {buses(S0)} -> {buses(S1)}.')
W('- More than two rows: 880 + 882 (three), 805, MHD Polička and MHD Litomyšl (four), each on an interval with one time a row, and 864 Jevíčko (every 480, three timed rows and the empty run back).')
W('- Number changes kept: 880 + 882 (2 buses, apart 3) and MHD Polička 1 + 2 + 3 (1 bus, apart 3). Given up: 850 + 851 both ways (2 and 2), 824 + 827 (3 on 12 Dec with fewer trips, 4 now with every road), 864 + 861 (4 and 4 with the 861 lines).')
W('- Run-ons with passengers staying on: only 910 -> 870 at Lanškroun, three of them 12:00-20:00, typed on Orlickoústecko as 910 + 870 (`through-links.tsv`).')
W('- Rule used for three or fewer trips each way: exact every 480 where one bus can run them; where the exact trips need a second bus (834, 835, 862, 814 Holice) the plainest interval that one bus runs.')
W('- Minutes were chosen for all lines together: distance of the real trips from the slots plus the mean wait on every road two or more lines share, both ways; then set by hand to the minutes most real trips keep.')
W(''); W('## Every line'); W('')
W('Real and typed: departures 12:00-20:00 out / back (odd / even trip numbers of the timetable), all Simutrans lines and short trips of the number.'); W('')
W('| Line | Now | Real | Typed | Buses 12 Dec -> now |'); W('|---|---|---|---|---|')
b0 = collections.Counter()
for L, s in sims(S0): b0[L] += s['need']
for L in D:
    r, t_ = counts(L); b = lambda S: b0[L] if S is S0 else sum(s['need'] for s in S1[L]['sim'])
    now = '; '.join(f"{s['name']} e{s['every']} {s['need']}b" for s in S1[L]['sim']) or ('on 880' if L == '882' else 'on MHD Polička 1')
    W(f"| {lab(L)} | {now} | {r[0]} / {r[1]} | {t_[0]} / {t_[1]} | {b(S0)} -> {b(S1)} |")
W(''); W('12 Dec: 850 also ran 851, 824 and 827 shared their buses, 864 + 861 ran a trip of 861.')
W(''); W('## Line by line'); W('')
for L in D:
    rows, tr, near, hit = look(L); W(f'### {lab(L)}'); W('')
    ends = {}
    for t in tr: ends.setdefault((t['S'][0], t['S'][-1]), []).append(t['dep'])
    W('Real: ' + ('; '.join(f'{sh(a)} - {sh(b)} {" ".join(map(hm, sorted(v)))}' for (a, b), v in ends.items()) or 'none between 12:00 and 20:00 (Olomouc 7:35, Hradec Králové 11:40)') + f'. Buses out at once: {real_need(tr)}.'); W('')
    for s in D[L]['sims']:
        W(f"- {s['name']}, every {s['every']}, {need(s['every'], s['legs'])} bus" + ('es' if need(s['every'], s['legs']) > 1 else '') + ': ' + '; '.join(f"{sh(g['fr'])} - {sh(g['to'])} {' '.join(map(hm, deps(s['every'], g))) or 'untimed'} ({g['rt']} min)" for g in s['legs']))
    fr = []
    for t in tr:
        b = near[id(t)]
        if b is None: fr.append(f"{hm(t['dep'])} {sh(t['S'][0])} - {sh(t['S'][-1])} (no row)")
        else:
            q = [(s, g) for s, g in rows if (g['fr'], g['to']) == (rows[b[1]][1]['fr'], rows[b[1]][1]['to'])]; off = b[3] + b[2]
            best = min(abs((off - m + s['every'] // 2) % s['every'] - s['every'] // 2) for s, g in q for m in slots(s['every'], g))
            if best > FAR: fr.append(f"{hm(t['dep'])} {sh(t['S'][0])} - {sh(t['S'][-1])} ({best} min)")
    W(''); W(('More than 15 minutes from a slot: ' + '; '.join(fr) + '. ' if fr else '') + WHY[L]); W('')
W('## Checks'); W('')
W(open(os.path.join(ROOT, 'authoring', 'checks.md'), encoding='utf-8').read())
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(o).rstrip() + '\n')
assert set(WHY) == set(D), set(D) ^ set(WHY)
print('method check written:', len(o), 'lines')
