"""Writes method-check-2026-12-22.md: per line the real trips 12:00-20:00 with the slot each one gets, the slots with no real bus, the reason of the choice (R, by hand),
the buses of the 12 Dec draft and now, and the audit flags explained. Rerun after scripts/run.py --audits:  python3 -X utf8 authoring/write_method_check.py"""
import json, os, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json')
OLD = {k: v for k, v in json.load(open(os.path.join(PIPE, '_snapshots', 'olk-2026-12-22', 'zabrezsko', 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60); n_ = lambda z: lib.AL(lib.nm(z)); LB = lambda L: lib.CONFIG['line_labels'].get(L, L)
def ab(s):
    for a, b in (('autobusová stanice', 'AS'), ('autobusové nádraží', 'AN'), ('železniční stanice', 'žst'), ('rozcestí', 'rozc.'), ('náměstí', 'nám.')): s = s.replace(a, b)
    return s
PAIR = collections.defaultdict(list)
for tr in T.values():
    for t in tr:
        z = [n_(x) for x in t['stops']]
        for a, b, p, q in zip(z, z[1:], t['times'], t['times'][1:]): PAIR[a, b].append(q - p)
def offs(g):
    o = [0]
    for a, b in zip(g['stops'], g['stops'][1:]): d = sorted(PAIR[a, b]) or [1]; o.append(o[-1] + d[len(d) // 2])
    return [round(v * g['rt'] / o[-1]) for v in o]
RUNS = collections.defaultdict(list)
for x in S.values():
    for s in x['sim']:
        for g in s['legs']:
            if g['untimed']: continue
            o = offs(g)
            for q in g['real']:
                for m in range(q, 1200, s['every']):
                    if m >= 720 - g['rt']:
                        for l in g['lines']: RUNS[l].append((s['name'], m, g, o))
def meet(t, r):
    st = [n_(z) for z in t['stops']]; name, m, g, o = r; R = g['stops']; best = None
    for i, z in enumerate(st):
        for j, w in enumerate(R):
            if z != w: continue
            c, k = 0, j
            for u in st[i:]:
                if u in R[k:]: k = R.index(u, k); c += 1
            if best is None or c > best[0]: best = (c, m + o[j] - t['times'][i], st[-1] in R[j:])
    return best if best and best[0] >= min(3, len(st)) else None
R = {
'246': 'Read at Šumperk, Zábřeh and Mohelnice. Šumperk → Zábřeh 18 / 15 real, beyond Zábřeh 11 / 11, Loštice 6 / 5. The real minutes are :10 and :40 with extras at :25 and :55 (13:25-15:25): two hourly lines and one peak bus. The :10 line runs to Mohelnice (the real 14:10, 15:10 and 17:10 do) and has 3 buses. Beyond Zábřeh that is 16 for 11 real ones; three exact trips to Mohelnice and the rest to Zábřeh would take 3 buses too. Every 120 to Mohelnice and every 120 to Zábřeh would do with 2, but only with 2-minute turns and Mohelnice at :09, 18 to 42 minutes from the real 12:51, 13:41 and 15:51 and 14 minutes before the Loštice line. '
       'Loštice :15 instead of :13 puts SIEMENS on :25, the end of the shift, so the shift bus Šumperk 13:25 / SIEMENS 14:25 needs no line. The way in by kino and SIEMENS is that of the 12:40 and 16:40, the way back that of the 18:12.',
'207': 'Five each way at uneven minutes. Every 90 gives five too but lies 14 minutes off on average, every 80 (six) 8 minutes, both 2 buses. The spur to Postřelmov, železniční stanice (lihovar has no other bus): see Joins.',
'212': 'Šumperk – Brníčko 5 / 6, from Zábřeh 3, the round Brníčko 12:35 – Hrabišín – Benkov – Brníčko 13:29: every trip but the 18:00 from Leština at its own minute, on three lines with 3 buses. 212: three exact rounds to Brníčko. 212 Benkov: the 18:30, the round and the 14:54, four rows; from Brníčko the round goes on to Zábřeh for the 13:24 from Dlouhomilov (real 13:53 at the station, here 13:57). 212 Zábřeh: 13:46 and 18:27 back, 15:05 out; its second way out is the real 11:35, which repeats at 19:35 (the 18:27 comes in at 19:30). Another time without a real bus, 12:48, would leave 18 minutes after the 12:30.',
'280': 'Two each way, exact; the 14:20 moved by 17 minutes saves a bus.', '279': 'One each way 12:00-20:00 (the draft typed the 11:30, outside it, and left the 15:05 off). Exact.',
'275': '4 / 5 of its own and the 12:10 of 272 to Klopina: every 90. Offsets: 12:50 (at SIEMENS 13:45, before the shift, 2 minutes after the real one) keeps 5 minutes from 271 Úsov at 18:45; 14:27 (at SIEMENS 14:32) is real. 2 buses either way.',
'271': "Every 120 to Kamenná stands for the 15:10, the round to Leština and 289's two rounds on the same road; 271 Úsov has the two real long trips. Together 5 / 5, as really; Zábřeh – Leština 11 / 11. The mean wait there is 32 minutes for 26: the evening buses leave at 18:45, 18:50 and 19:10.",
'272': 'All real trips but the 12:10 (road of 275). Uničov – Rohle has a time at Klopina, 15:40 and 18:59, where the real 14:55 stands from 15:27 to 15:40; the same bus goes on, so Veleboř, Kamenná and Rohle keep their direct bus from Uničov. From Klopina it takes the road of the 18:35, which also calls at Kamenná, ŽD (19:10). The other bus: one round trip to Kamenná and two rounds back to Klopina, four rows, 1 bus.',
'284': 'Bezděkov and Janoslavice 3 / 3: out 13:20, 15:05, 16:35, back 12:25 (932271/11, from Zábřeh 11:40), 14:15, 16:05. One pair Mohelnice – Kamenná and two pairs Úsov – Kamenná, 2 buses, no made-up run. The 16:35 is 3 minutes late, so that the bus of the 16:05 can turn at Úsov.',
'273': 'The two trips of 273 between Zábřeh and Štíty, exact, 1 bus; the three to Písařov and back, exact but the 19:05 from točna (škola 19:10, 8 minutes later at točna), 1 bus.',
'283': 'Its real afternoon on four rows, 1 bus: 12:32, 13:25, 14:20, 14:55, each on its own road. The turn of 1 minute at Štíty (13:24 / 13:25) is the real one. The last row ends at Zábřeh instead of Bušín, so no fifth row is needed for an empty run.',
'286': '4 / 4 at Zborov: every 120, 1 bus. The two shift trips are exact: NH 15:05 and Štíty, závod 14:07; that fixes both ends (60 + 49 minutes, turns 2 and 9). Out by the road of the 12:28 (Chromeč, Olšany, závod, Klášterec, rozcestí) and from Horní Studénky, rozcestí by that of the 15:05 (kostel); back by kostel as the 16:55 and from Horní Studénky, rozcestí as the 14:07.',
'274': '4 / 5 with the round to Jedlí: every 90, 1 bus (43 + 42 minutes and 5 minutes of turns).',
'287': '2 / 1: the 16:25 goes home to Štíty. Listing it only would leave Cotkytle and Crhov without the afternoon bus from Zábřeh (village check 4 of 6), and the same bus can run it, so it is typed, with a way back at 17:40 that has no real bus.',
'291': 'Exact, the real 0-minute turn at Heroltice (12:45 / 12:45, 16:30 / 16:31).',
'276': 'From Hněvkov 5, to Hněvkov 4; Zábřeh – Pobučí 4 / 4, three trips straight through Zábřeh. One line every 90 with 2 buses; two lines meeting at Zábřeh would take 2 buses as well and cut the through trips.',
'277': 'To Kosov 5 / 4: every 96, 1 bus, gives five each way (48 + 40 minutes, turns 2 and 6). Every 90 would take 2 buses.',
'278': '4 / 4: every 120, 1 bus, from and to NH (25 + 21 minutes). The pair around the shift is exact: Drozdov 14:17 – NH 14:38, NH 14:45. The other six are 13 to 57 minutes off; at NH :03 they would be 0 to 44 off, but would leave Zábřeh with 274 at 12:10 and 18:10.',
'289': 'Two real rounds, 12:15 / 13:00 to Dubicko, Textil and 15:05 / 15:45 to Mírov, 40 minutes of road in common: one line of four rows, all exact, 1 bus. Two lines would take a second bus. 13:45 to Dubicko, škola: see Joins.',
'242': '15 / 14: every 120 with four slots each way, exact, 2 buses. The 13:37 from the bus station is not the bus that comes in at 13:37.',
'241': '4 / 4 (one back only in even weeks): every 120. SIEMENS 14:30 is real; the row runs by the bus station, as the 6:35 does, where the other three real trips start, and by Mlýnská as the 12:40 and 14:30. The fifth out, SIEMENS 13:41 – Řepová, and the 13:53 of 253 back have a line of their own, 1 bus: see Joins. The bus of 244 Bílá Lhota has the time for them, but that would put three unrelated lines on one bus.',
'243': '4 / 3: every 120, 1 bus; SIEMENS 14:30, Veselí 13:15 and 15:15 are real.',
'244': '5 / 5 at Palonín, every trip on its own road. Four rows with 2 buses: out by Měník 12:05, 13:15, back 13:00, 14:20 from Litovel; out by Bílá Lhota 14:25, 16:08, back 15:40, 12:00. The 17:32 to Bílá Lhota and the 18:00 back need a third bus. From Mohelnice Bílá Lhota has 6 for 5 (250 three, 244 three, of which the 16:08 really starts at Loštice), Měník 3 for 3; from Loštice 3 and 2, as really. Papcel leaves 5 minutes before the Litovel bus station: the drive takes 5 minutes, the real 14:10 stands there for 5.',
'245': '4 / 4 to Jeřmaň, 3 / 3 to Vranová Lhota: every 120, 1 bus. SIEMENS 14:25 is real; Vranová :12 reaches SIEMENS at 13:51, before the shift.',
'247': 'Every 60, real. The way on to Palonín costs no bus; without it Palonín has 10 of 14 real buses.',
'248': '4 / 4: every 120, 1 bus; SIEMENS 14:30 and Radnice 13:10 are real.',
'249': 'Beyond Bouzov the real 11:20, 14:20 out, 12:45, 15:50 back; Mohelnice – Bouzov 3 / 3. All exact, 2 buses. The Bouzov bus has four rows, because the 19:10 and 19:35 take other roads than the 16:05 and 16:55 (not by SIEMENS; back by Jeřmaň and Vlčice). Javoříčko, Veselíčko, Střemeníčko and Březina have two buses each way.',
'250': 'To Hradečná 4 / 3 on two roads: 12:40, 16:00, 18:15 by Bílá Lhota and Pateřín, 14:30 by Měník and Měrotín. Two lines, 2 buses. The second also runs the 14:07 to Moravičany and the 14:19 back, 2 minutes early, and leaves at 14:32 instead of 14:30: 4 rows, no bus more.',
'251': 'Moravská Třebová 4 / 4: every 120, 1 bus; 13:32 and 14:30, 16:30 are real. The way back takes the road of the 12:28, which calls at Studená Loučka, Buková. Líšnice round: five exact trips by Mlýnská, SIEMENS 14:25 and 18:10 among them.',
'252': '5 / 4 between Mohelnice and Zvole. One bus runs four real trips: 12:00, 12:55 (SIEMENS 13:34, before the shift), 14:08 to Lukavice, náves, 14:35 back. The rest every 90, 1 bus (45 + 35 minutes), with SIEMENS 14:34 real.',
'253': '5 / 6 at Květín with the short trips: every 90, 1 bus (27 + 25 minutes, turns 2 and 36). SIEMENS 14:40 is real; the 13:34 from Mírov reaches SIEMENS at 13:55. The row joins the railway station, SIEMENS and the bus station (roads of 253, 241 and 251).',
'936001': 'Read at the railway station: 13:00, 14:00, 15:00, 16:00, 17:00, 18:01, 19:00. Every 60 at :00 there. Two buses "A" and "B" of the draft are gone.',
'936002': 'Five real rounds on two roads, three by Krytý bazén and two by sídliště Výsluní: every 120 each, 1 bus. At the railway station :30, half an hour from line 1.',
}
out = ['# Method check, Zábřežsko · Mohelnicko, 22 Dec 2026', '',
 'Timetable: CIS JŘ export of 11 Dec 2026, service day Tue 15 Dec 2026. Real trips: every trip that leaves its first stop 12:00-20:00. Typed: the slots in the same eight hours. "Now" is the slot nearest to the trip on the road they share '
 '(minutes later +, earlier -). The draft of 12 Dec is in `_snapshots/olk-2026-12-22/zabrezsko`; its method check is `method-check-2026-12-12.md`.', '']
W = out.append
tot = lambda X: (sum(len(x['sim']) for x in X.values()), sum(len(s['legs']) for x in X.values() for s in x['sim']), sum(len(g['real']) for x in X.values() for s in x['sim'] for g in s['legs']), sum(s['need'] for x in X.values() for s in x['sim']))
a, b = tot(OLD), tot(S)
W('## Totals'); W('')
W('| | Draft, 31 lines | Draft with MHD Zábřeh (it was on Šumpersko · Jesenicko) | Now, 33 lines |'); W('|---|---|---|---|')
for k, x, m, y in zip(('Simutrans lines', 'Rows', 'Typed values', 'Buses'), a, (2, 9, 8, 2), b): W(f'| {k} | {x} | {x + m} | {y} |')
W(''); W('The real afternoon needs 74 buses with every line on its own and 49 with all buses shared (trips 12:00-20:00, a new trip from the same stop, or 5 minutes later from another stop of the town).'); W('')
W('## Line by line'); W('')
for L, x in S.items():
    o = sum(s['need'] for s in OLD[L]['sim']) if L in OLD else 1
    W(f"### {LB(L)} – {', '.join(x['lics'])}"); W(''); W(R[L]); W('')
    W(f"Buses {o} → {sum(s['need'] for s in x['sim'])}. " + ' '.join(f"**{s['name']}** every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(f"{ab(g['fr'])} {' '.join(hm(m) for m in range(720, 1200) if m % s['every'] in g['real'])} → {ab(g['to'])} ({g['rt']} min)" for g in s['legs'] if not g['untimed']) + '.' for s in x['sim'])); W('')
    used = set(); rows = []
    for t in sorted((t for t in T[L] if 720 <= t['dep'] < 1200), key=lambda t: t['dep']):
        c = sorted(((abs(m[1]), -m[0], m, r) for r in RUNS[L] if (m := meet(t, r))), key=lambda z: z[:2])
        if c:
            q = min((z for z in c if z[0] <= c[0][0] + 3), key=lambda z: z[1]); used.add((q[3][0], q[3][2]['fr'], q[3][1]))
            w = f"{q[3][0]}: {ab(q[3][2]['fr'])} {hm(q[3][1])}, {q[2][1]:+d}" + ('' if q[2][2] else ', ends on the way') if q[0] <= 65 else 'left off'
        else: w = 'left off'
        rows.append(f"| {hm(t['dep'])} {ab(n_(t['fr']))} → {ab(n_(t['to']))} {hm(t['arr'])} | {w} |")
    W('| Real trip | Now |'); W('|---|---|'); out.extend(rows)
    free = sorted({(r[0], ab(r[2]['fr']), r[1]) for r in RUNS[L] if r[1] >= 720 and (r[0], r[2]['fr'], r[1]) not in used and r[0] in [s['name'] for s in x['sim']]})
    if free: W(''); W('Slots no real trip of the line is nearest to: ' + ', '.join(f'{n} {f} {hm(m)}' for n, f, m in free) + '.')
    W('')
W('''## Joins

None of the pairs is a through run: the export names no run-on for any licence of this page, and each pair happens once a day.

| Pair | Evidence 12:00-20:00 | Joined | Apart, every real trip typed | Now |
|---|---|---|---|---|
| 286 → 207 at Chromeč | once: in 14:30, out 14:35, both end / start there, licences 932 | 1 bus, 4 rows with a 30-minute empty run | 1 bus, 2 rows (207 Postřelmov); the 286 trip has its stops on 207 every 80 | apart |
| 289 → 275 at Dubicko, škola | once: in 14:22, out 14:31, both end / start there | 1 bus, 2 rows | 2 buses: the 13:45 needs a way back, the 14:31 a bus of its own (275 passes Dubicko 35 minutes earlier and later) | joined; Nový dvůr has no other bus |
| MHD Zábřeh 2 → 1 at the railway station | once: in 18:00, out 18:01 | 2 buses, 9 rows (bus A, bus B) | 2 buses, 2 rows | apart |
| 241 → 253 at Řepová, rozcestí Mírov | once: in 13:52, out 13:53, both end / start there | 1 bus, 2 rows | 2 buses, each with a made-up way back | joined (241 Řepová); Křemačov is short without it |
| 271 → 284 at Kamenná | no change of number: the 12:25 is the second half of the 271 from Zábřeh 11:40, on the road of 284 | 1 bus with the 16:05 | 2 buses | on 284 Úsov |

Other pairs that meet once (278 / 289 at Zábřeh 13:15 / 13:17, 253 → 250 at Mohelnice, kino 14:06 / 14:07, 203 → 212 at Leština 17:59 / 18:00): the lines are typed apart and the cards say nothing.

## SIEMENS

The real buses come in 13:24 – 13:46 and leave 14:25 – 14:40, so the shift changes at 14:00; a second, smaller wave is 17:22 – 17:48 in and 17:32 – 18:30 out. Minutes at SIEMENS, autobusová stanice, real → typed:

| Line | In before 14:00 | Out after the shift |
|---|---|---|
| 241 | 13:44 → 13:51 | 14:30 → 14:30 |
| 243 | 13:40 → 13:40 | 14:30 → 14:30 |
| 244 | 13:41 → 13:41 | 14:25, 17:32 → the same |
| 245 | 13:24 → 13:51 | 14:25 → 14:25; 18:30 → 18:25 |
| 246 | 13:38 → 13:38 | 14:25 → 14:25; 18:22 → 18:25 |
| 248 | 13:39 → 13:39 | 14:30 → 14:30 |
| 249 | 13:41 → 13:36 | 14:26 → 14:26; in 17:22 → 17:22 |
| 250 | 13:40 → 13:40 | 14:38 → 14:40 |
| 251 Líšnice | – | 14:25, 18:10 → the same |
| 252 | 13:34 → 13:34 | 14:34 → 14:34 |
| 253 | 13:38 → 13:55 | 14:40 → 14:40; in 17:48 → 16:55, 18:25 |
| 275 | 13:43 → 13:45 | 14:32 → 14:32 |

## Checks

- `authoring/check_design.py`: no real trip typed twice, every line runs six days with its buses and no slot is left empty, no stop pair that no real trip makes, all typed values (real − 61) mod every, at Klopina on 272 (real − 60). Turns under 2 minutes: 291 at Heroltice, 273 Písařov at the school, 252 Lukavice, 283 at Štíty, 241 Řepová at Řepová and 250 at Hradečná (13:14 / 13:15), all the real turn of one bus (same stop, 0 to 1 minute, one-to-one); 242 is listed because the other bus leaves in the minute this one comes.
- `simplify_check`: LIMIT 0, STOPS lists stops Olomoucko serves, stops only spelled differently now (č. 127, č. 4, restaurace STOP) and Zábřeh, Strejcova. SWITCH lists the two lines with two numbers (Joins). THIN 272 and 276: trips of two parts of the road typed as one (Klopina – Troubelice – Kamenná; Hněvkov – Zábřeh – Maletín); 283: the 15:46 Bušín – Jakubovice, left out.
- `thin_both`: only 241 Řepová – Mírov (the evening trips by Mírov; 253 and 289 serve Mírov).
- `village_check` on this page: Troubelice 12 → 8, because two real trips of 272 (to Troubelice and on) are one row; the bus is there as often as really.
- Count per part-village and direction with all pages of the kraj (`registers/PLK/settle_check.py`): two rows it shows are counting effects, checked by hand. Zábřeh, Skalička from the town 14 real, 21 typed, to the town 11 and 21: the town rounds start and end there and the script counts only the first call. Kamenná, Veleboř and Rohle from Uničov 2 and 2: the row is split at the timing point in Klopina. Otherwise short of the real number is only what is left out on purpose: Vyšehorky to Mohelnice (251, 13:16), Bohutín from Zábřeh 1 of 2 (286, 15:05), Bouzov, Podolí and Hrabí from Loštice (244, 16:20), Hrabová and Police from Zvole 1 of 2 (252, 18:25), Lukavice, papírny direct to Zábřeh 1 of 2 (289, 14:17), and trips that leave before 12:00 or belong to other pages (871, 883, 301 – 309, 206, 327).
- Mean waits on 42 roads by hand: longer than really only Zábřeh – Leština (26 → 32).
- `double_check`: no pair. `spacing_check` with Šumpersko, Olomoucko, Svitavsko and Orlickoústecko: no pair of this page but 241 + 245 inside Mohelnice (bus station – SIEMENS).
- `audit-step4`: the interval rows fail by design (bent minutes, two-hour window); the exact rows pass, except where a fill-in slot stands (212 Zábřeh 19:35, 280 14:37, 250 18:55, 251 Líšnice read at SIEMENS) and FEWER, where the other trips are on the sister line.
- `audit-branch`, `audit-path`: the ends named on the cards (280 bus station, 286 Chromeč, 244 Podolí).
- `audit-passing`: trips more than 3 minutes from a slot, as listed line by line above.''')
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(out), 'lines;', a, '→', b)
