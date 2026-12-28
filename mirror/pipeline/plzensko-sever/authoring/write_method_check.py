"""method-check-2026-12-22.md from data/derived/schedule.json and trips.json plus the hand decisions below.   python3 -X utf8 authoring/write_method_check.py   (after scripts/run.py)"""
import json, os, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json'); C = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); last = lambda z: z if len(z) < 22 else z.split(', ')[0] + ', ' + z.split(', ')[-1]
def fleet(L):          # the fewest buses that can run this line's own real trips 12:00-20:00, turning only where a trip ends
    tr = sorted([t for t in T[L] if 720 <= t['dep'] < 1200], key=lambda t: t['dep']); mt = [-1] * len(tr)
    adj = [[j for j, u in enumerate(tr) if u['dep'] >= t['arr'] and u['fr'] == t['to']] for t in tr]
    def go(i, seen):
        for j in adj[i]:
            if j not in seen:
                seen.add(j)
                if mt[j] < 0 or go(mt[j], seen): mt[j] = i; return True
        return False
    return len(tr) - sum(go(i, set()) for i in range(len(tr)))
WHY = {
'055': 'Real 12 out, 11 back: every 40 is the nearest interval with at least 12. Phase :10 at CAN (11 of 12 real departures within 15 min), 066 at +20, so Vejprnice has a bus every 20 minutes. 27 + 27 min and two turns: 2 buses.',
'066': 'Real 9 each way: every 60 gives 8, so every 40 (12). 25 + 19 min need 2 buses at every 40. The way back at :28 comes 18 to 22 min after 055 at Náves.',
'531': 'Per pair of ends 3 trips or fewer (Heřmanova Huť 3 out 1 back, Hněvnice 1/1, Kostelec 1/1, Přehýšov 1/1): exact. An interval every 120 with one bus would have moved the 13:45 or the 16:45 by 40 to 60 min. 3 buses = the real number. The 15:05 is typed 15:07: the bus of the 14:20 comes in at 15:05 (a real 0-minute turn).',
'532': 'Real 4 out, 3 back on two ends: exact, one bus on four rows as in reality.',
'533': 'The run-on 533 → 537 (15:42) is typed: six rows, one bus. The round 16:25 / 17:05 does not fit in and has a line of its own (1 bus more than the real one, which does everything).',
'537': 'The only real trips to Stříbro leave before noon; typed with their 480-minute repeats, which also stand for the 17:40 and the 18:10 of the short line. The two buses cross, so 2 are needed.',
'521': 'Real 6 out / 7 back between Bory and Nýřany and 9 to 10 at Zbůch. Every 60 (8) + DIOSS + one peak round to Zbůch = 10 each way at Zbůch. The 14:30 / 15:11 round is named; typing it needs a fourth bus.',
'371': 'Every 60 on the real :30 / :55 with one bus (23 + 24 + 2 min). Novem Car (shift change) is a stop of its own, so it has a side line; the evening round by Vochov (18:05 / 19:04) fits on the same bus and is typed there.',
'369': 'One link (12:16). Clean: one bus runs all three rounds and two trips of 371, no trip is left over that needs a line of its own.',
'368': 'Real 6 out, 4 back (two buses stay at Pernarec). Out minutes 12:45, 14:00, 15:45, 17:00, 18:45 + 15:00: all six real ones within 15 min. Two lines, because Lipno and Třebobuz, kaplička are on two different roads. 3 buses = the real number.',
'361': 'Real 5 out, 3 back. Krsy exact (Číhaná out, Lichov back: both parts have no other bus), the rest every 120 in two halves: straight by Radimovice (its only stop is the turn-off) and by Líšťany – Chrančovice, so both have as many buses out as really.',
'323': 'Exact every 120 both ways. Fast? no: the 15:05 and the 16:05 call at 27 and 26 of 34 stops and take 102 instead of 107 min (5 % faster). The 15:05 is the fifth out against four back: buses going home.',
'363': 'Real 5 out to Zahrádka / Hůrky, 6 back (+ 1 from Všeruby): every 60. To Hůrky all the way costs no bus. The round 14:00 to the Chotíkov school is left out: every stop of it is on the hourly line, 20 minutes earlier out and in the same minute back.',
'364': 'Two school trips; the way back on the road of the real 7:01 (trip 1), so that Tatiná, Žilov and Nekmíř have a bus to Horní Bříza too.',
'362': 'Real 7 out, 5 back: every 60, exact minutes :16 and :09. The 13:10 is the only bus of the afternoon from Třemošná to Ledce that leaves after 12:00: typed; back on the road of trip 9 (Třemošná, Belgická to Plzeň has no other bus).',
'322': 'At Dolní Bělá the real buses pass at :20 out and :40 back every hour, plus half-hours in the peak: the hourly line takes :30 at CAN and runs to Plachtín (3 links 322 ↔ 367, typed as one line), the others are a line every 120 to Horní Bělá, the real end of the 13:30 and the 14:52. 11 + 1 out / 9 back real, 12 typed. Out by Březín (367, trip 9), where the 12:45 and the 15:13 go. The way back joins trip 30 (Dražeň) and trip 42 (Horní Bříza, sídliště), so both have every bus.',
'367': 'What the hourly line does not do: the round to Úněšov, exact.',
'365': 'Exact, on four rows with the real end Kaznějov of the second round. The last round goes on to Úněšov and as 367 to Nečtiny (link typed): apart, with every trip to its real end, 365 and 367 need as many buses.',
'366': 'Two different ends and two roads (Buč, Krsy): exact on four rows, one bus as in reality.',
'321': 'Real 12 out, 10 back: every 60 on the real :35 / :13 + Kožlany every 120 = 12 each way. Fast? 13:00, 15:05, 17:05 and 15:53 call at 13 or 14 of 20 or 21 stops and reach Kralovice in 51 to 57 min instead of 59 (up to 14 % faster; the 15:53 back 52 instead of 60): no fast bus. On the straight road Třemošná would be one bus short, so the Kožlany line goes through.',
'334': 'Dobříč exact. The school round to Horní Bříza (13:33 / 14:55) is left out: 322 is at sídliště 3 minutes after it and leaves 5 minutes after the 14:55, 321 and 333 serve Třemošná. Fast? the 14:55 calls at 2 stops of 9 and takes 12 min instead of 21 to Okounová: one trip, stays named. The 12:35 has no way back.',
'335': 'Shift line, exact.', '370': 'Shift line, exact.', '534': 'One school round, exact.', '535': 'Two school rounds, exact. The real bus is probably that of 369 (13:04 in, 13:05 out; 15:12 in, 15:13 out): one line would have nine rows, so they stay two.', '333': 'Real 3 out, 2 back on two roads (Česká Bříza, Býkov): four exact rows, the 15:35 is a bus going home.',
'341': 'Real 6 out, 5 back. Kralovice – Kaznějov exact on four rows (four different roads), the short ones every 120 between Plasy and Kopidlo with one bus. 2 buses = real.',
'342': 'Real 5 out, 3 back: every 90 over the whole road with one bus; back by the village of Výrov (trip 7). The 321 trips run by Žebnice and are counted there.',
'343': 'Exact; the way back runs only on order and costs nothing.',
'344': 'Real 4 out, 3 back: every 90 with one bus (53 + 28 + turns = 85). Every 120 would leave the 15:25 more than 45 min off. Out by Ondřejov (trip 5), back by Korýtka (trips 14 + 10): both places have no other bus.',
'345': 'Real 6 out, 5 back at Mladotice, exactly hourly: two lines every 120 (Žihle, Chrášťovice, back by Velká Černá Hať as trip 8). Lubenec 3 out, 2 back: every 120 with the same bus, 6 minutes off at most (ruling 8).',
'351': 'Nine real trips of one bus on two roads: four rows, all typed.',
'352': 'Real 5 to 6 rounds by 2 to 3 buses: a round trip and a ring every 160 with one bus. The way back copies trip 21 (Studená, Hlince, KERAMO), because the plain way back (trip 19) skips them. Three of the ways back run only on order.',
'354': 'Real 3 out, 1 back: every 120 with the same bus, 7 minutes off at most (ruling 8); back by Řemešín and Bukovina (trip 6). Rabštejn: two rounds from Štichovice.',
'355': 'Real 4 out, 3 back: exact, one bus.',
'683': 'Two rounds, exact. The morning round to Jesenice is named: 573 (typed on Berounsko · Rakovnicko, every 120) stops at Žďár, Drahouš, Tlestky and Jesenice.',
'331': 'Exactly hourly: every 60, 2 buses.',
'332': 'Real 8 out, exactly hourly at :15: Liblín every 120 + Chotiná every 120. Back the two lines are 23 / 97 min apart; the fourth bus that would mend it is one more than reality has. Out trip 11 (Kostelec) joined with trip 17 (Robčice).',
'253': 'At Nová Huť 253 and 254 have 8 buses each way: every 60. Kyšice exact 3/3 at the half-hours, Chrást exact 2/2. 254 folded into the hourly line (same minutes out). Fast? 254 calls at 11 of 14 stops and takes 15 min instead of 19 (21 % faster), but three trips out and one back fit no interval.',
'336': 'Real 11 each way at Tymákov, 5 to 6 at Lhůta: two lines every 90, 45 min apart. Phase chosen so that Lhůta gets 6 arrivals 12:00-20:00 as really. Starý Plzenec exact.',
'221': 'Exact every 120. 5 out, 3 back: the 15:10 is a bus going home.',
'231': 'Volduchy every 120, one hour after 221, so Plzeň – Bušovice has a bus every hour; the four peak buses exact, two of them stretched from Chrást to Bušovice.',
'232': 'Real 10 out (two of them run on as 231), 8 back, exactly hourly: every 60 with one bus to Osek + the two run-ons on a line of their own (2 links, typed).',
'223': 'Real 8 out, 6 back. Rokycany :40, the real minutes: the real 223 (15:16) and 233 (15:15) leave Radnice together, so 223 is not moved away (rule of 23 Dec 2026). The buses of odd hours go on to Zvíkovec; from 12:40 in even hours both lines would leave Radnice within 5 minutes on the way back. Zvíkovec back joins trips 19, 29 and 37, so that Podmokly, Mlečice, u statku and Stupno all have a bus back.',
'224': 'Real 7 out, 6 back: every 60 (8) on the real :35. The one through pair to Plzeň is named: both halves have a bus within half an hour (222 for Ejpovice, 4 typed for 3 real).',
'222': 'Real 7 out, 6 back, exactly hourly at Rokycany: every 120 from Plzeň + every 120 from Rokycany. 546 (Berounsko · Rakovnicko) runs hourly on the same road.',
'233': '233 → 233 → 223 (13:10 to Podmokly) is typed with its real way back 14:10. The three rounds of 233 exact; out by Vejvanov (trips 5 + 9), back by Kamenec.',
'234': 'Two roads out and two back: one bus every 120 on four rows hits 12:11, 12:47, 13:45, 15:15, 15:45 and 17:12 within 3 min. Eight for five real rounds, but one bus and no village served one way only.',
'235': 'Exact.', '236': 'School rounds, exact.', '237': 'Two real rounds to two ends: exact on four rows.',
'238': 'Litohlavy 7 real rounds, one of them from the school by Klabava: one line every 120 with both rounds, 1 bus instead of 2.',
'239': 'Exact; out joins trips 7 and 1, so that Dobřív itself is served.',
'240': 'Real 5 out, 3 to 4 back: exact on two lines, both with the run-on to Cekov (2 links) and the one to Chříč.',
'241': 'Real 12 at Zbiroh – Kařez with 240, 4 at Líšná: every 60 with one bus, phase :42 at Kařez against the :22 of 240.',
'242': 'Exact.', '243': 'Only bus of Hradiště and Čilá, morning only: typed with its 480-minute repeats.', '247': 'Kařízek, morning only: typed with its repeats, from the school. The Cheznovice trips (6:35, 6:45) are named.',
'244': 'Real 5 out, 4 back: every 90 in two halves (Štítov, Příkosice: each has no other bus). Phase between 437 (12:45, 14:50).',
'245': 'Real 5 out, 6 back on a clean :10 / :27 with gaps at 16 and 18 h: every 60, one bus either way (every 80 would move every trip by 13 to 20 min).',
'437': 'Real 2 out, 3 back (one short): exact, one bus; the morning trips 10:05 and 11:42 come in as repeats. Lipnice (15:45 / 16:18) is a line of its own: Blovice, Štítov has no other bus to Blovice.',
'475211': 'Real 6 each way 12:50-16:10: every 60 with one bus (every 80 would leave only 2 of 12 real trips within 10 min).',
'246': 'Not typed: morning school trips, both villages have other buses.', '254': 'Not typed: see 253.', '450': 'Not typed: one morning trip, Losiná has 422 and 432.'}
o = ['# Plzeň-sever · Rokycansko: method check (22–23 Dec 2026, timetable of Tue 12 Jan 2027)', '',
     f"65 public lines, {sum(len(x['sim']) for x in S.values())} Simutrans lines, {sum(len(s['legs']) for x in S.values() for s in x['sim'])} rows, {sum(s['every'] == 480 for x in S.values() for s in x['sim'])} of them every 480, {sum(s['need'] for x in S.values() for s in x['sim'])} buses.",
     'Real trips = leaving their first stop 12:00–20:00. "Fewest buses" = the smallest number that can run the line\'s own real trips, turning only where a trip ends (real buses change lines and do with fewer). Over all lines together the real trips need at least 89 buses.', '']
for L in sorted(T):
    tr = [t for t in T[L] if 720 <= t['dep'] < 1200]; g = collections.defaultdict(list)
    for t in sorted(tr, key=lambda t: t['dep']): g[last(lib.nm(t['fr'])) + ' → ' + last(lib.nm(t['to']))].append(hm(t['dep']))
    o += [f"## {C['line_labels'].get(L, L)}", f"Real ({len(tr)} trips, fewest buses {fleet(L)}): " + ('; '.join(f"{k} {', '.join(v)}" for k, v in sorted(g.items(), key=lambda x: -len(x[1]))) or 'none in the afternoon') + '.']
    if L in S:
        for s in S[L]['sim']:
            P = s['every']; r = []
            for q in s['legs']:
                if q['untimed']: r.append(f"(→ {last(q['to'])} {q['rt']} min, {'empty' if q['note'].startswith('empty') else 'as ' + q['lines'][0]})"); continue
                r.append(f"{last(q['fr'])} → {last(q['to'])} " + ', '.join(hm(t) for t in sorted({x for m in q['real'] for x in range(m % P, 2880, P) if 720 <= x < 1200})) + f" ({q['rt']} min)")
            o.append(f"- **{s['name']}** every {P}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(r))
    o += [WHY[L], '']
o += open(os.path.join(ROOT, 'authoring', 'method_notes.txt'), encoding='utf-8').read().splitlines()
assert set(WHY) == set(T), set(WHY) ^ set(T)
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n'); print('method check', len(o), 'lines')
