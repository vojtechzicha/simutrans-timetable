"""Writes method-check-2026-12-22.md and through-links.tsv from the design (data/derived/schedule.json, compare.json) and the decisions below.     python3 -X utf8 authoring/write_method_check.py
Run after scripts/run.py and scripts/compare.py."""
import collections, csv, json, os, statistics
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); D = os.path.join(ROOT, 'data', 'derived')
ld = lambda *p: json.load(open(os.path.join(*p), encoding='utf-8')); hm = lambda m: f'{m // 60 % 24}:{m % 60:02d}'
S = {k: v for k, v in ld(D, 'schedule.json').items() if k[0] != '_'}; COV = ld(D, 'schedule.json')['_coverage']; C = ld(D, 'compare.json'); K = ld(ROOT, 'config.json')
OLD = {k: v for k, v in ld(PIPE, '_snapshots', 'hkk-2026-12-22', 'nachodsko', 'data', 'derived', 'schedule.json').items() if k[0] != '_'}
sh = lambda z: z.replace('autobusová stanice', 'aut. st.').replace('železniční stanice', 'žel. st.').replace('nad Metují', 'n. Met.')
WHY = {
 '375': 'Every 60 on the real :35 / :25 (3 buses); the half hours between are 305: Broumov :05 (the real 13:05, 15:05 and 17:05 of 375 to Náchod are 305 here) and Náchod :55. Together 16 / 16 for 13 in and 19 out; outbound surplus = buses going home to Broumov (11 trips of 305 and 5 of 375 leave Broumov by 10:05). V. Poříčí: 375 by náměstí, 305 by Krausova.',
 '305': 'Real end Praha: 24 h 7 to Praha, 7 back; 4 buses, 3 without Praha. České Meziříčí runs to Broumov, the real end of 642305/56 and /24, 3 buses; 662305/6 (15:10) takes that road too, to Náchod. From Praha 6 real, 4 typed (going home). Out of Hradec Králové every hour at :40, the minute of a real bus in every hour 12:40-19:40, instead of :10 / :40 (gaps 30 and 90). Real 14 out (one of them licence 662305, 15:10), 7 back; six out without a slot (:10). Road of 305 České Meziříčí out: /24 to Náchod, /56 on to Broumov (Krausova, Police railway station); back /15 to Náchod, /65 on.',
 '351': 'Radvanice exact. Two roads Hronov - Stárkov (out 6 / 3, back 4 / 4 real): a line for each, real minutes, 1 bus each; one line every 240 on 4 rows for both was a bus cheaper, but moved the 16:20 by Rokytník and the 18:16 by Horní Dřevíč by an hour and more. 351 Jívka, four rows, one bus, all on real minutes: 5:08 (13:08) to the factory (trip 1), 14:10 from it (trip 48), 14:46 and 15:18 by Jívka II. Trip 48 is also the 14:02 slot of 351: that slot belongs to the interval and skips the factory, and without the 14:10 no bus runs from SKJ to Hronov, so both stay. 13:42 Hronov - ATAS - Náchod (trip 12) and 14:05 Náchod - Stárkov (trip 35) are one row of 351 Stárkov (63 minutes with one minute at Náchod, as the timetable has it): four rows, the same one bus.',
 '352': 'The real afternoon of one bus is regular: every 120, 4 rows. ATAS: 13:17 by Malá Čermná (trip 15), 14:07 (trip 19 as far as Hronov; its way on to Žďárky is the 14:17 of 352), 18:17 (trip 27) and on at 18:47 (trip 33, marked run-on of the same number), one bus; the 13:17 and 18:17 run beside the bus of 352. 13:42 is on 351 Stárkov. Licence 001352: 4 trips cut at Malá Čermná.',
 '340': 'Real 10 / 11 all the way and 3 / 2 short hops between the two stations of Červený Kostelec: 13 to 14 departures on that road, so every 30 (16). Every 40 would bend every minute for the same 2 buses.',
 '303': 'Every 80 (6 / 6 for 5 / 6). Offsets chosen together with 302 (Kramolna) and 411.',
 '300': 'Exact. Outbound more than inbound: going home. Čertovina: one stop of Horní Rybníky with 1 trip each way a day; the village has 301; an exception.',
 '302': 'Every 80 (6 / 6 for 7 / 5; outbound 7 with one to Studnice). Offsets with 303 at Náchod 50 minutes, with 411 at Náchod 20 and at Česká Skalice 37 minutes.',
 '306': 'Exact, and the peak pair 14:45 / 17:35 (trips 35 and 38) on a line of its own. The 14:45 also calls at Velký Třebešov, škola (3 minutes), a school with buses of its own in the morning (7:54, 7:55; ruling 1).', '411': 'Every 80 (6 / 6 for 6 / 5), 2 buses for 3. ZOO: 3 of 11 trips, many other lines there. At Česká Skalice 7 to 13 minutes from 306.',
 '382': '4 / 3 real, every 120. Ends at the last Czech stop; 36 minutes at Kaufland = the run to Kudowa and back.',
 '360': 'Exact, 2 buses that cross at Teplice / Police (every other form moves one end by 27 minutes). Vlásenka: the real end of one trip a day.',
 '361': 'Main line 3 rows: Bělý has 7 real buses, 8 typed; back by Bezděkov 7 real, 4 + 5 typed; out 11 real, 8 + 5 typed. 361 Velké Petrovice: trips 13, 21, 25 out and 26, 28, 30, 32, 34 back, all real minutes, and 15:50 and 18:50 out only to bring the bus (no bus more); trip 22 (12:19) cannot be had with one bus; only 13 and 21 really go by Velké Petrovice, 25 by Vysoká Srbská, odbočka. Not joined with 363: the timetable marks through buses 361 / 363 only on other days, and apart needs no bus more.',
 '363': 'Two rounds, 7 real, 8 typed.', '371': '371 + 408: 3 + 3 marked run-ons 12:00-20:00 (6 more in the morning), 3 buses for 4 apart; no time at Adršpach, Trutnov :38 instead of :35 keeps both halves within a few minutes. Teplice line from Olivětín, Veba (2 of 4 real start there).',
 '408': 'Partner, licence 641408 only. Typed here: the slots Trutnov 12:38, 14:38, 16:38, 18:38 and Adršpach 12:34, 14:34, 16:34, 18:34 = every real 641408 trip of 12:00-20:00 (the 18:35 to Jívka too). Trutnovsko types 691408 (13:35 / 14:12 to Jívka, SKJ).',
 '372': 'Božanov 8 / 8 every 60; out on the road of the 14:35, which calls at every stop of the line in Martínkovice and Božanov, for the same bus. Otovice 5 / 5 every 90, both ways by Velká Ves. Chmelnice (5 real buses a day, 3 in the afternoon) is a stop of Martínkovice and an exception: a detour there took every second bus out from Velká Ves.',
 '374': 'Every 80, 6 / 6.', '373': '1 / 0 in the afternoon; the 6:58 back comes round at 14:58.', '376': '7 / 7 to each village: one line through Broumov every 60, 2 minutes at both ends (the real buses turn in 0 to 1).',
 '364': '364 + 366 is a switching pair (no mark): 1 bus for 2 apart, 4 rows. After Vižňov the bus also runs to Starostín and back (4 minutes; ruling 1, real 366 at 7:14). 364 Broumov for Hynčice and Lučná; the real pair crosses on the road (2 buses), the way back 20 minutes later saves one.',
 '366': 'On 364.', '321': 'Every 60 on the real :35 / :01, 1 bus: 8 / 8 for 5 / 4; every 90 left Červená Hora with 5 of 6 and Stolín with 16 of 20.', '320': 'Two rounds, exact. The through trips to and from Červený Kostelec (13:30, 13:55, 17:35) are a line of their own; its 17:10 only brings the bus.',
 '421': 'Two roads Hořičky - Česká Skalice (3 / 4 and 5 / 3 real): one line each, a bus every 120, exact, 1 bus each; 421 has four rows every 240 so that the 18:35 (and with it the 14:35) goes by Maršov (trip 41), no bus more; one line on one road would leave Lhota pod Hořičkami or Světlá with buses one way only.',
 '308': 'Exact, 10 out, 7 back: three outbound extras.', '332': 'Every 90 (6 / 5 for 5 / 4), 1 bus; the 18:45 is 43 minutes from a slot. Blažkov 13:56 / 13:58 and 15:56 / 15:58 onto 308 is not marked in the timetable: no join.',
 '330': '313 + 330 (every 120, 8 of the 14 real trips) is typed on Rychnovsko, the page of the longer part. Here the other six, all on real minutes. 13:40 / 14:02 cross on the way: 2 buses. The 13:40 runs on from Náchodská to náměstí Republiky (road of 332/15, as which the real bus goes on), so that the round closes. 330 Zvole meets 112 at 18:06.', '307': 'On 333.',
 '333': 'Two switching pairs instead of three lines: 2 buses for 3. Together 4 / 4 on the two roads, as really. The 15:35 also runs to Papírny and back (10 minutes; ruling 1, a works where the real 7:00 from Česká Skalice ends at 7:47).', '334': 'Three each way: AMMANN pair exact; the other two every 120 with 1 bus (Náchod 14:12 and 18:12, Nové Město 13:15 and 19:15 for 13:00 and 19:15), 4 / 4 for 2 / 2. Every 240 moved the 13:00 to 15:15.',
 '336': 'Exact; turns of 1 minute are real.', '337': 'Every 90 (6 / 5 for 5 / 5), 1 bus for 3. Every 60 would fit the same bus but types 8 for 5.', '312': 'Roads: Zaloňov 4 / 1, straight 4 / 6 real; typed 4 / 2 and 4 / 6.', '314': 'Exact. 314 HARTMANN is one real bus: 13:00, 13:41 (the change of shifts; also 5:00 and 21:00) and on at 14:00 by Svinišťany (trips 2, 1, 14); the 18:35 back is on the road and minute of trip 19, whose own slot is the 18:25 of 314.',
 '316': 'Every 120, 4 / 4, two rows for the eleven of the draft.', '341': 'Exact, one row, three rounds. The Pančák road has 301 every 120 both ways on Trutnovsko, more than its real buses.', '381': 'Every 80, 6 rounds for 6 real departures and 6 arrivals at Pavlišov.', '383': 'Every 60 on the real :50 / :00, 1 bus: 3 / 4 real and 1 / 1 of 381 to Skalka; after 15:10 the slots have no real bus.'}
out = ['# Method check, Náchodsko, 22 Dec 2026', '', 'Timetable: export of 22 Dec 2026, Tue 12 Jan 2027. Real trips = leaving their first stop 12:00-20:00. A minute off = the nearest typed slot on the same road (plus: the slot is later). Buses: draft of 12 Dec -> now.', '']
nb, no = sum(s['need'] for x in S.values() for s in x['sim']), sum(s['need'] for x in OLD.values() for s in x['sim'])
rows = sum(len(s['legs']) for x in S.values() for s in x['sim']); ro = sum(len(s['legs']) for x in OLD.values() for s in x['sim'])
sims = [s for x in S.values() for s in x['sim']]; sio = [s for x in OLD.values() for s in x['sim']]
out += [f"Totals: public lines {len([l for l in S if l != '408'])} and 408 as a partner; Simutrans lines {len(sio)} -> {len(sims)}; rows {ro} -> {rows}; every-480 lines {sum(s['every'] == 480 for s in sio)} -> {sum(s['every'] == 480 for s in sims)}; buses {no} -> {nb}.", '']
def dirs(L):
    g = collections.OrderedDict()
    for t in C['real'].get(L, []): g.setdefault((t['fr'], t['to']), []).append(f"{hm(t['dep'])}" + (f" ({t['off']:+d})" if t['off'] else '' if t['off'] == 0 else ' (none)'))
    return g
for L, x in S.items():
    o = sum(s['need'] for s in OLD.get(L, {}).get('sim', [])); n = sum(s['need'] for s in x['sim'])
    out += [f"## {L}  ({o} -> {n} buses)", ''] + ['Real: ' + '; '.join(f"{sh(a)} → {sh(b)} {' '.join(v)}" for (a, b), v in dirs(L).items()), '']
    for s in x['sim']:
        P = s['every']; out.append(f"- **{s['name']}**, every {P}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(f"{sh(g['fr'])} → {sh(g['to'])} " + ('runs on, no time' if g['untimed'] else ' '.join(hm(t) for t in sorted(m for r in g['real'] for m in range(r, 1440, P) if 720 <= m < 1200)) + f" (typed {', '.join(map(str, g['set']))})") + f", {g['rt']} min" for g in s['legs']))
    if L in WHY: out += ['', WHY[L]]
    out.append('')
out += ['## Coverage', '', f"{COV['served']} afternoon stops, {COV['here']} here, {len(COV['elsewhere'])} on other pages ({', '.join(COV['elsewhere'])}), exceptions: {', '.join(COV['uncovered'])}.", '']
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(out))
# ---- the run-ons
JOIN = {('330', '313'): '313 + 330 (page Rychnovsko)', ('313', '330'): '313 + 330 (page Rychnovsko)', ('371', '408'): '371 + 408', ('408', '371'): '371 + 408', ('301', '421'): '301 + 421 (page Trutnovsko)', ('421', '301'): '301 + 421 (page Trutnovsko)'}
SAME = {'312': 'the same number there and back: rows of 312 and 312 Zaloňov, 2 to 23 minutes at Dubenec', '352': 'the same number: 352 ATAS, one bus, Hronov 18:17 - ATAS 18:46 / 18:47 - Hronov'}
DROP = {('642301', 19): 'no slot within 50 minutes on 301 + 421', ('642421', 48): 'no slot within 50 minutes on 301 + 421', ('641364', 13): 'the same number: the typed 13:45 turns back to Broumov at Ruprechtice; the second piece is a slot of 364 + 366', ('662330', 27): 'one-off to Jasenná; both trips stay slots (330 Zvole here)', ('662112', 24): 'the other way Zvole runs on once; a join needs four rows every 480 beside the interval line of 112 and leaves two Zvole trips over', ('662330', 29): 'as 112 14:50 + 330 15:50',
 ('642300', 44): 'new every-480 line beside two hourly lines', ('662306', 29): 'an extra trip; new every-480 line beside the hourly 306', ('662308', 26): 'new every-480 line beside the hourly 308', ('662308', 44): 'new every-480 line beside the hourly 308 and 332 every 90',
 ('662312', 23): 'new every-480 line beside 312 every 120', ('662314', 14): 'both trips typed on their real minute (314 HARTMANN 14:00 here, 313 České Meziříčí 14:24 on Rychnovsko); joined, the factory round and the way back would need more than one bus', ('662330', 2): 'new every-480 line beside 332 every 90', ('662330', 14): 'the first trip is a slot of 313 + 330', ('662333', 6): 'cuts the four rows of 333 Říkov, a bus more',
 ('662336', 4): 'the second trip is on 337 every 90', ('662337', 14): 'new every-480 line beside the hourly 308', ('662337', 10): 'new every-480 line beside 331 every 60 and 337', ('642340', 50): 'new every-480 line beside 340 every 30 and 303 every 80', ('642421', 31): 'new every-480 line beside the hourly 421',
 ('662267', 14): 'one-off; the 14:02 of 330 is on the line 330', ('662311', 30): 'new every-480 line beside 312 every 120'}
R = list(csv.reader(open(os.path.join(PIPE, 'registers', 'HKK', 'through.tsv'), encoding='utf-8'), delimiter='\t')); H = R[0]; own = set()
for x in ld(ROOT, 'scope.json')['lines']:
    own |= set(x['lic'])
led = [['licence1', 'trip1', 'licence2', 'trip2', 'place', 'arrival', 'departure', 'typed or dropped', 'where / why']]; cnt = collections.Counter()
for r in R[1:]:
    r = dict(zip(H, r))
    if r['second_leaves_12_20'] != 'yes' or not {r['licence1'], r['licence2']} & own: continue
    a, b = r['licence1'][-3:], r['licence2'][-3:]; k = (r['licence1'], int(r['trip1']))
    if k in DROP: st, w = 'dropped', DROP[k]
    elif a == b: st, w = 'typed', SAME[a]
    else: st, w = 'typed', JOIN[a, b]
    cnt[st] += 1; led.append([r['licence1'], r['trip1'], r['licence2'], r['trip2'], r['place'], r['arr1'], r['dep2'], st, w])
with open(os.path.join(ROOT, 'through-links.tsv'), 'w', encoding='utf-8', newline='') as f: csv.writer(f, delimiter='\t', lineterminator='\n').writerows(led)
print(out[4]); print('run-ons 12:00-20:00:', dict(cnt))
