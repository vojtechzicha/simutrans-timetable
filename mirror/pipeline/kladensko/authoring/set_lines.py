"""The line designs of the Kladno town lines (MHD Kladno, Arriva City) for the Kladensko page: config.json -> lines, unmodelled,
coverage_exceptions, owner_checks, network_state. Designed by hand with the bus schedule method v4 (17 Dec 2026, timetable of Tue 15 Dec 2026,
CIS JŘ export of 9 Dec); the reasoning is in method-check-2026-12-17.md. Stop names are found by substring among the line's own stops, so a renamed
stop stops the run. Edit and rerun scripts/run.py."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    if 'Kladno, ' + key in pool: return 'Kladno, ' + key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None): return next(t for t in T[L or CUR] if t['sp'] == sp)
def path(sp, L=None): return trip(sp, L)['S']
def leg(fr, to, at=None, sp=None, L=None, **k):
    """L: a leg of another line (a through or switching bus): its stops and trips are that line's (lines=[L])"""
    d = dict(fr=S(fr, L), to=S(to, L))
    if L: k['lines'] = [L]
    if sp:                                               # the stops and the running time of one real trip, fr to to
        t = trip(sp, L); i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
        k.setdefault('stops', t['S'][i:j + 1]); k.setdefault('rt', t['times'][j] - t['times'][i])
    if at is not None: d['at'] = at if isinstance(at, list) else [at]
    for x in ('via', 'notvia', 'stops_via'):
        if x in k: k[x] = [S(v, L) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x], L)
    if at is None and 'knot_at' not in k: k['untimed'] = True
    d.update(k); return d
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[S(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

NS = 'náměstí Svobody'
# ------------------------------------------------------------------------------------------------ 601
CUR = '225601'
line(CUR, ['Smečenská', 'Rakovnická', NS, 'Okrsek 0', 'OAZA'],
 'Most of the day two buses run across the town, read at náměstí Svobody: west at :02 and :32, east at :19 and :51 (Rakovnická :13, Smečenská :44). '
 'From 14:40 to 17:15 the line is busiest and has no regular minute: from náměstí Svobody west 15:37, 15:57, 16:17, 16:25, 16:37, 16:47, 17:07, east 15:36, 15:51, '
 '16:16, 16:34, 16:51, 17:06, 17:19. It is timed there (the busiest two hours), as it runs: each west end its own Simutrans line, every 120 with the real '
 'departures of the two hours. The east end changes from trip to trip: Smečenská trips run to OAZA (15:44, 16:44, 16:59; the 16:09 turns at Okrsek 0) and back from '
 'Okrsek 0 (15:40, 16:30, 16:50; the 16:04 starts at OAZA); they are read where they pass Okrsek 0, and the line runs round OAZA, as the 16:04, so Pražská and Meta '
 'keep a bus both ways. Rakovnická trips run Okrsek 0 – Rakovnická (16:00, 16:20; back 16:28, 17:13). The short trips náměstí Svobody – OAZA (13:05, 14:05, '
 '15:05; back 13:27, 14:27, 15:30) are run by 602 buses: they are on card MHD Kladno 602, Simutrans line 602 + 601. The 15:44 to OAZA is a 612 bus, once a day. '
 'One circuit over both west ends (Okrsek 0 twice in the schedule) would need 5 buses too: the waits at the east end stay the same. '
 '601 Smečenská and 602 + 601 run the same road between náměstí Svobody and OAZA a minute or two apart, once an hour: towards OAZA in odd hours '
 '(602 + 601 out of náměstí Svobody at :05, 601 Smečenská past it at :06; real: 13:05 and 15:05 the 602 + 601 bus, 17:06 the Smečenská trip), '
 'and back in even hours (601 Smečenská out of OAZA at :26, 602 + 601 at :27; real: 14:27 the 602 + 601 bus, 16:30 a Smečenská trip from Okrsek 0, '
 '12:26 and 18:26 none). Each time the real timetable has one bus at most, so the two typed buses stand for one: 601 Smečenská keeps its round to OAZA, '
 'and 602 + 601 runs every hour. '
 'Diversion for the Sítenský most works (since 16 Nov): no stop at C.Boudy (between Sítná and gymnasium).',
 sim('601 Smečenská', 120, 'Smečenská – Rozdělov – náměstí Svobody – Sítná – Okrsek 0 – Meta – OAZA, 25 minutes, and back from OAZA, 28 minutes; four departures each way '
     'in two hours, at the real minutes.',
     leg('Smečenská', 'OAZA', ['15:44', '16:09', '16:44', '16:59'], core_to='Okrsek 0', sp=154),
     leg('OAZA', 'Smečenská', knot='Okrsek 0', knot_at=['15:40', '16:08', '16:30', '16:50'], knot_rt=4, sp=291)),
 sim('601 Rakovnická', 120, 'Okrsek 0 – Sítná – náměstí Svobody – Rozdělov – Rakovnická, 24 minutes, back 20 minutes; two departures each way in two hours, at the real minutes.',
     leg('Okrsek 0', 'Rakovnická', ['16:00', '16:20'], sp=265), leg('Rakovnická', 'Okrsek 0', ['16:28', '17:13'], sp=272)))

# ------------------------------------------------------------------------------------------------ 602
CUR = '225602'
line(CUR, [NS, 'Ronovka'],
 'Every 12 minutes all afternoon: náměstí Svobody :05 :17 :29 :41 :53, Ronovka :00 :12 :24 :36 :48, 18 minutes each way. One bus an hour runs as 602 and 601 '
 'in turn: from Ronovka :46 it comes in at náměstí Svobody at :04, goes on at :05 as 601 to OAZA, back from OAZA at :27 as 601 to náměstí Svobody (:45), '
 'and leaves there as 602 to Ronovka (13:48, 14:46, 15:52). The timetable joins these trips (13:04 > 13:05, 13:45 > 13:48; 14:04 > 14:05, 14:45 > 14:46; 15:04 > 15:05, '
 '15:51 > 15:52; in the morning at 6:04, 7:04 and 8:04 too). That is the Simutrans line 602 + 601; the other four departures an hour each way are the Simutrans line 602. '
 'The joint line leaves náměstí Svobody at :49, within 3 minutes of all three. It needs 2 buses: its round takes two hours, so its bus waits 40 minutes at '
 'Ronovka (the real one goes on there with a 602 trip; the timetable does not say which). Giving the joint line one more 602 round (Ronovka :12, back from '
 'náměstí Svobody :17) would make it 3 buses and 602 3, 6 in all instead of 7. From 16:00 the round to OAZA has no real trip, and the real :41 from náměstí Svobody '
 'runs 8 minutes before the joint line\'s :49; Ronovka :48 is the joint line\'s :46. '
 'The joint line and 601 Smečenská (card MHD Kladno 601) run the same road between náměstí Svobody and OAZA a minute or two apart, once an hour: '
 'towards OAZA in odd hours (this bus out at :05, 601 Smečenská past at :06; real: 13:05 and 15:05 this bus, 17:06 a Smečenská trip) and back in even '
 'hours (601 Smečenská out of OAZA at :26, this bus at :27; real: 14:27 this bus, 16:30 a Smečenská trip from Okrsek 0, none at 12:27 and 18:27). '
 'Each time the real timetable has one bus at most, so the two typed buses stand for one. In the joint line\'s whole-day lists, "on as 601" and '
 '"on from 601" mark the joined trips; the other times are 602 trips nearest its minute.',
 sim('602', 60, 'náměstí Svobody – autobusové nádraží – Havlíčkovo náměstí – Ronovka, 18 minutes each way; the four departures an hour of each end that run only as 602.',
     leg(NS, 'Ronovka', [5, 17, 29, 53]), leg('Ronovka', NS, [0, 12, 24, 36], lay=3)),
 sim('602 + 601', 60, 'Ronovka – náměstí Svobody, on as 601 to OAZA, back as 601 to náměstí Svobody, on as 602 to Ronovka: one bus, as the timetable joins the trips '
     '(13:00–16:00 and 6:00–9:00). It passes náměstí Svobody without a stop in the timetable when it changes to 601 (in at :04, out at :05) and waits there '
     'from :45 to :49 when it changes back to 602.',
     leg('Ronovka', NS, [46], sp=192),
     leg(NS, 'OAZA', None, sp=310, L='225601', starts=True, note='runs on as 601 (in at :04 as 602, out at :05)'),
     leg('OAZA', NS, [27], sp=311, L='225601', starts=True, notvia=['u nemocnice']),
     leg(NS, 'Ronovka', [49], sp=105),
     window=['13:00', '16:00']))

# ------------------------------------------------------------------------------------------------ 603
CUR = '225603'
line(CUR, ['OAZA', NS, 'V.Lanny', 'Okrsek 4'],
 'Every 12 minutes from OAZA (:06 :18 :30 :42 :54) and from V.Lanny (:00 :12 :24 :36 :48) until 17:00; the :42 runs one stop on to hřbitovy, which has '
 'no other line, and comes back past V.Lanny at :12. Buses arrive at Okrsek 4 and leave from OAZA, the next stop, so the stop list ends at Okrsek 4 '
 '(everyone gets off) and starts again at OAZA. After 17:00 the hřbitovy trips stop and the :42 runs to V.Lanny. '
 'Diversion for the Sítenský most works (since 16 Nov): no stop at C.Boudy (between Sítná and gymnasium).',
 sim('603', 60, 'OAZA – Sítná – náměstí Svobody – Ostrovec – V.Lanny, 25 minutes; back to Okrsek 4, 24 minutes. Four departures an hour from each end.',
     leg('OAZA', 'V.Lanny', [6, 18, 30, 54], sp=97), leg('V.Lanny', 'Okrsek 4', [0, 24, 36, 48], sp=102)),
 sim('603 hřbitovy', 60, 'The fifth bus of the hour: OAZA :42 – V.Lanny – hřbitovy, 26 minutes; back from hřbitovy :10 to Okrsek 4, 26 minutes.',
     leg('OAZA', 'hřbitovy', 42, core_to='V.Lanny', sp=103), leg('hřbitovy', 'Okrsek 4', knot='V.Lanny', knot_at=[12], knot_rt=2, sp=96)),
 anchor='13:00')

# ------------------------------------------------------------------------------------------------ 604
CUR = '225604'
line(CUR, ['U zvonečku', NS, 'sokolovna', 'Dvorská'],
 'Every 20 minutes between náměstí Svobody and Dvorská from 13:30 to 17:30 (náměstí Svobody :13 :33 :53, Dvorská :17 :37 :57), the trips in turn running '
 'on to U zvonečku or starting and ending at náměstí Svobody: each kind every 40 minutes. The 17:17 from Dvorská, in the slot of the short trips, runs on to U zvonečku. '
 'Off the pattern: U zvonečku 14:45 and 17:55, Dvorská 13:25, 13:55, 17:37 (to U zvonečku), 17:55. '
 'Once a day, in the morning, a 601 bus runs on as 604: in at náměstí Svobody 4:30 from Meta, out 4:34 to Dvorská; not modelled.',
 sim('604', 40, 'U zvonečku – náměstí Svobody – Kročehlavy – sokolovna – Dvorská, 28 minutes each way.',
     leg('U zvonečku', 'Dvorská', knot=NS, knot_at=['15:13'], sp=71), leg('Dvorská', 'U zvonečku', '15:37', core_to=NS, sp=80)),
 sim('604 náměstí Svobody', 40, 'náměstí Svobody – Kročehlavy – sokolovna – Dvorská, 20 minutes out, 21 back.',
     leg(NS, 'Dvorská', '15:33', sp=73), leg('Dvorská', NS, '15:17', sp=78)))

# ------------------------------------------------------------------------------------------------ 605
CUR = '225605'
line(CUR, ['Okrsek 0', 'u Kauflandu', NS, 'aquapark'],
 'Every 15 minutes all afternoon. Until 15:46 Okrsek 0 :01 :16 :31 :46 and aquapark :04 :19 :34 :49; from 15:56 ten minutes later (Okrsek 0 :11 :26 :41 :56, '
 'aquapark :14 :29 :44 :59). The line is timed at 16:00, so the 13:01–15:46 departures are 5 minutes off. The buses come in at Okrsek 0 two minutes before '
 'they leave again; with nothing to show that the same bus turns so fast, the need counts the usual 3 minutes there.',
 sim('605', 15, 'Okrsek 0 – Okrsek 2 – u Kauflandu – Svépomoc – Divadlo – náměstí Svobody – aquapark, 25 minutes; back through Pražská křižovatka, 25 minutes.',
     leg('Okrsek 0', 'aquapark', 11, sp=197, lay=3), leg('aquapark', 'Okrsek 0', 14, sp=114)))

# ------------------------------------------------------------------------------------------------ 606
CUR = '225606'
line(CUR, ['OAZA', NS, 'Energie', 'Okrsek 4'],
 'Every 12 minutes all afternoon: OAZA :00 :12 :24 :36 :48, Energie :08 :20 :32 :44 :56, 24 minutes out, 23 back. Buses arrive at Okrsek 4 and leave from '
 'OAZA, the next stop: the stop list ends at Okrsek 4 (everyone gets off) and starts again at OAZA.',
 sim('606', 12, 'OAZA – Pražská křižovatka – Divadlo – náměstí Svobody – u kostela – Energie, back to Okrsek 4.',
     leg('OAZA', 'Energie', 0, sp=185), leg('Energie', 'Okrsek 4', 8, sp=276)))

# ------------------------------------------------------------------------------------------------ 609
CUR = '225609'
line(CUR, ['Tylova', NS, 'Barré', 'železniční zastávka město'],
 'Every 30 minutes: Tylova :24 :54, Barré :18 :48, 21 minutes there and 20 back. Buses arrive at železniční zastávka město and leave from Tylova, the stop '
 'after it: the stop list ends at železniční zastávka město (everyone gets off) and starts again at Tylova.',
 sim('609', 30, 'Tylova – náměstí Svobody – autobusové nádraží – Poldi – Barré, back to železniční zastávka město.',
     leg('Tylova', 'Barré', 24, sp=1043), leg('Barré', 'železniční zastávka město', 18, sp=1036)))

# ------------------------------------------------------------------------------------------------ 610
CUR = '225610'
line(CUR, ['tržnice', 'Sítná', 'Zádušní'],
 'Every 30 minutes until 18:33: tržnice :05 :35, Zádušní :03 :33, 18 minutes there and 16 back. Diversion for the Sítenský most works (since 16 Nov): '
 'towards Zádušní the line runs Sítná – J.Hory – Vrbenského – náměstí Starosty Pavla instead of via C.Boudy, Central, Divadlo and autobusové nádraží '
 '(Central, Divadlo and autobusové nádraží keep 602 and 614; C.Boudy has no bus during the works).',
 sim('610', 30, 'tržnice – Sítná – J.Hory – Zádušní, back through autobusové nádraží.',
     leg('tržnice', 'Zádušní', 5, sp=39), leg('Zádušní', 'tržnice', 3, sp=22)))

# ------------------------------------------------------------------------------------------------ 612
CUR = '225612'
line(CUR, [NS, 'Pražská křižovatka', 'Belgická'],
 'Hourly from 15:57: náměstí Svobody :57 (15:57, 16:57, 18:00), Belgická :22 (16:22 to 19:22). Before that the trips follow the shifts of the industrial '
 'zone (náměstí Svobody 13:17, 14:27, 14:55; Belgická 14:02, 14:12, 15:02, 15:20); they are off the pattern, and the line is timed at 16:00. '
 'At náměstí Svobody the same bus runs on twice a day: 612 in 15:43, out as 601 at 15:44 to OAZA; 614 from Dříň 17:43 in 17:59, out as 612 '
 'at 18:00 to Belgická (timetable links; named only). Diversion for the Sítenský most works (since 16 Nov): no stop at C.Boudy (between Sítná and gymnasium).',
 sim('612', 60, 'náměstí Svobody – Sítná – Pražská křižovatka – Dr.Oetker – Billundská – Belgická, 23 minutes each way.',
     leg(NS, 'Belgická', 57, sp=21), leg('Belgická', NS, 22, sp=42)),
 anchor='16:00')

# ------------------------------------------------------------------------------------------------ 614
CUR = '225614'
line(CUR, ['Dříň', 'sokolovna', NS, 'u Tesca', 'Belgická'],
 'Every 30 minutes from Dříň in the afternoon: at about :17 to Belgická (13:15, 14:19, 15:15, 16:17, 17:17, 18:17) and at :43, which runs to Belgická too '
 '(12:43, 13:43, 16:43, 18:43) except 14:45 and 15:43 (they end at u Tesca) and 17:43 (it ends at náměstí Svobody, 17:59, and the bus goes on as 612 at 18:00 to Belgická, once a day; named only). Back hourly from Belgická at :07 '
 '(14:02; 13:42 and 14:42 extra) and from u Tesca at :47 (12:47, then from 15:47). So the :43 bus reaches Belgická at :16 and has no trip back from there: it lets everyone '
 'off and runs empty to u Tesca (5 minutes) for the :47. The buses turn at Dříň in 2 to 3 minutes (in from Belgická at :40, out at :43; in from u Tesca at :15, '
 'out at :17), so it is one Simutrans line with Dříň twice in its schedule. In the hours it is timed for (15:30–17:30) the :43 runs once each way, 15:43 to '
 'u Tesca and 16:43 to Belgická; over the afternoon (12:30–18:30) 4 of the 7 run to Belgická, so the line follows them. Before 15:00 the line also runs short '
 'trips u Tesca – sokolovna (13:02 to 15:02 hourly) and extra trips for the shifts at Belgická; their stops are on the line, so it is timed at 16:00.',
 sim('614', 60, 'Dříň – sokolovna – autobusové nádraží – náměstí Svobody – u Tesca – Belgická, 33 minutes, and back, 33 minutes; again Dříň – Belgická '
     '(everyone gets off there), then empty to u Tesca and back from there to Dříň, 28 minutes.',
     leg('Dříň', 'Belgická', 17, core_to='u Tesca', sp=81), leg('Belgická', 'Dříň', knot='u Tesca', knot_at=[12], knot_rt=5, sp=88),
     leg('Dříň', 'Belgická', 43, core_to='u Tesca', sp=85), leg('u Tesca', 'Dříň', 47, sp=84)),
 anchor='16:00')

c['lines'] = LINES
# two Simutrans lines whose typed departures leave the same stop on the same road within 3 minutes of each other and stand for one real bus at most:
# named on both cards (the claims check lists every such pair; one not named here fails kraj/kladensko_check.py)
c['doubles'] = [dict(a='601 Smečenská', b='602 + 601', where='náměstí Svobody – OAZA, both ways',
                     why='towards OAZA in odd hours (602 + 601 out of náměstí Svobody :05, 601 Smečenská past :06; real 13:05, 15:05 the 602 + 601 bus, '
                         '17:06 the Smečenská trip) and back in even hours (601 Smečenská from OAZA :26, 602 + 601 :27; real 14:27 the 602 + 601 bus, '
                         '16:30 the Smečenská trip from Okrsek 0, 12:26 and 18:26 none): one real bus at most each time; said on cards 601 and 602')]
c['unmodelled'] = {
 '225613': 'Three round trips in the early afternoon (OAZA 13:18, 14:01, 14:54; sokolovna 14:09, 14:32, 15:25), on the diversion for the Sítenský most works '
            '(via J.Hory, no stop at C.Boudy or Central). Every stop is on 603, 605, 609, 610 or 614.',
 '225608': 'Two trips a day (u Kauflandu 5:06 → Belgická, Belgická 22:24 → u Kauflandu), none in the afternoon. Its stops are on 603, 612 and 614.',
 '225607': 'No trips from 14 to 21 December 2026 (the version valid then).',
 '225611': 'No trips from 14 to 21 December 2026: the version valid then (31 Aug – 31 Dec 2026) runs on no date at all.'}
c['coverage_exceptions'] = {}
c['owner_checks'] = [
 ['225601', '601 is timed at its busiest two hours (15:30–17:30), every 120 with the real departures: Smečenská 4 each way, Rakovnická 2 each way, exact.',
  'the pattern of the rest of the day: two Simutrans lines every 60 (Rakovnická :13, back past Okrsek 0 at :45; Smečenská :44, back past Okrsek 0 at :15), exact 9:00–14:30 '
  'and after 17:30, but 2 departures an hour each way where the busiest hours have 3 to 4; 2 buses.']]
c['network_state'] = [
 ['in', 'Diversion timetables valid from 16 Nov 2026 (works on Sítenský most) on 601, 603, 610, 612, 613; from 25 Sep on 614; from 31 Aug on 605',
  'These versions are the ones valid on Tuesday 15 Dec 2026 and are modelled as they run. Kladno, C.Boudy has no bus during the works; 610 and 613 run via J.Hory instead of Central.'],
 ['out', '607 Okrsek 4 – Zimní stadion and 611 Okrsek 0 – Průmyslová', 'No trips on a Tuesday.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))
