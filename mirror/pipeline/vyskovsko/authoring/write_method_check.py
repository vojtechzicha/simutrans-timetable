"""Writes method-check-2026-12-18.md: the hand-written reading and choice of each line, with the Step 4 figures taken from
data/derived/schedule.json and the audit counts from the audit files. Rerun after scripts/run.py --audits."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived')
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); C = json.load(open(os.path.join(D, 'line_class.json'), encoding='utf-8'))
B = {b['sim']: b for b in json.load(open(os.path.join(D, 'busy.json'), encoding='utf-8'))}; CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
A = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
R = {
'107': 'Vyškov → Brno at :16 / :46 (12:46 – 19:16; no 13:16, no 18:46; extra 14:31); Brno → Vyškov every 15 13:34 – 16:04 (no 13:19), then every 20, then 18:34, 19:34. 13:00 – 19:00 19 buses leave Brno for Vyškov against 11 back on 107 and 4 by Luleč (730 → 107 at Rousínov): timed at the rate from Vyškov (outstation rule; the reason is the counts). Every 30 would type Vyškov 13:16 and 18:46 (no bus) and Brno 16:34, 17:34 (10 min from the real buses), so the line is its real trips: one 480 line with both ends twice, Vyškov :46 with Brno :04 and Vyškov :16 with Brno :34 (16:24, 17:24 in the 20-minute hours). Off the pattern: Vyškov 14:31, Brno 13:49, 14:19, 14:49, 15:19, 15:49, 16:44, 17:44, 19:34 (passing check ONE WAY at Vyškov, garáže ČSAD). 5 buses (every 30 would need 4 with the four wrong slots).',
'730': 'Vyškov ↔ Rousínov by Luleč about every 30. Blocks (28 Sep, same trips on 15 Dec): 730 Vyškov 13:56, 14:30, 15:30, 16:30 → 107 at Rousínov; 602 Brno 14:21, 15:21, 16:21 → 730 at Rousínov. The three 602 → 730 rounds and the 730 → 107 rounds 14:30 – 16:30 form one circuit with a switching turn at Brno (107 arrives :23, 602 leaves :21 an hour later): 3 buses joined, 2 + 3 apart, so kept. The 13:56 → 107 bus and the other 730 trips (Vyškov 13:26, 15:00, 17:00, 17:30, 18:00; Rousínov 13:00, 14:00, 15:30, 17:30, 18:30) are one line of two buses as they run, with an empty run Brno → Vyškov after the 14:53 (review of 18 Dec: as two lines they needed 3). Rousínov, EDP (only 730 serves it) gets its 14:35 / 14:45 round as a 1-bus line; the 18:15 out is off the pattern and its bus comes back as the 18:30. Through legs at Rousínov are timed (3 – 4 min wait).',
'602': 'Brno → Bučovice :51 hourly (13:51 – 18:51), Bučovice → Brno :02 read at the bus station (13:02 and 14:00 start at u školy). Every 60, 3 buses. Approximate (on the card): the 18:02 ends at Rousínov (the game bus goes on to Brno), 19:02 has no bus. Brno – Rousínov shorts are on 730; Komořany 15:07 → Bučovice is 631 + 602. Passing check ONE WAY at Bučovice, dům mládeže: the u školy starts (12:57, 13:27, 13:50). Holubice, nadjezd (only the 12:57 of 602 here, by Velešovice, u hřiště) is on line 106 of the Břeclavsko · Hodonínsko sheet, 18 buses 13:00 – 19:00; the shared coverage check cannot read that sheet, so the stop carries that reason.',
'631': 'Vyškov :14 hourly and Kobeřice → Vyškov passing Slavkov, autobusová stanice at :13 (read at that knot): every 60, 3 buses. Approximate (on the card): Kobeřice 17:48 has no bus (the 18:13 starts at Slavkov), the 19:14 is the 19:15 that ends at Slavkov. Blocks: Vyškov 14:56 → Komořany → 602 → Bučovice (631 + 602, empty back, 1 bus) and Kobeřice 14:53 → Slavkov → 601 15:13 → Brno; that bus comes as the 13:44 from Vyškov and goes back as the next 601 (Brno 16:21), then empty to Vyškov (631 + 601, 1 bus). Off: Vyškov 14:44 (Kobeřice 13:00 – 19:00: 8 arrive, 5 leave for Vyškov, 1 for Slavkov) and the shorts at Slavkov. Branch check: the 13:37 from Slavkov, poliklinika read at the knot (a short).',
'601': 'Slavkov → Brno :13 (12:13 – 17:13, 18:43), Brno → Slavkov :21 (12:21, 13:11, 14:21, 15:21, 17:21, 18:21). The 15:13 is the 631 + 601 bus and the 16:21 its way back, the 14:51 runs on as 632: '
       'every 60 would type them twice, so the rest is typed as it runs (Step 5, the variant takes its hour): 6 and 6, 2 buses, exact.',
'632': 'Six trips a day; afternoon Bučovice 14:29 → Slavkov 14:50 → back 14:50 (0-min turn, real), one bus, 480. The 15:25 is the 601 bus (601 + 632: Brno 14:51 → Slavkov 15:24 → Bučovice 15:46, '
       'empty back to Brno, 1 bus). 13:29 from u školy off (stops on the line).',
'620': 'Křenovice → Slavkov :40 hourly (13:40 – 18:40), Slavkov → Křenovice :24 until 15:24 then :36. Blocks: 630 Hodějice 14:10 → Slavkov 14:22 → 620 14:24, and 620 Křenovice 18:40 → Slavkov, '
       'železniční stanice 18:55 → 630 18:58 → Hodějice. The 14:24 bus then runs 620 all afternoon (0-min turns at Křenovice 14:40, 15:40); the second bus starts at Křenovice 16:40 and ends as the 18:58 '
       'to Hodějice. Each bus is one Simutrans line (630 + 620, 620 + 630), 2 buses. Typed apart (620 as its trips plus the two joins with empty returns) it needed 3 + 1. Off: Slavkov, poliklinika 13:31 and Křenovice 13:40.',
'630': 'Hourly through Šaratice towards Lovčičky (:31) and Otnice towards Hodějice (:50): every 60 at those timing stops passes Step 4 (review of 18 Dec), 3 buses. Slots with no bus: Šaratice 18:31 (Hodějice 17:47), Hodějice 18:47 (last real 17:58; the 19:31 at Šaratice starts at Slavkov 19:16), Otnice 13:50 and 17:50 (Lovčičky 13:44, 17:44): on To check, with the exact 480 typing (4 buses) as the other option. Southbound stop list as the 16:47 runs (straight through Slavkov; only the 12:42 and 13:37 go round the railway station loop, the 14:58 skips Němčany), Hodějice 44 min before Šaratice. Approximate at the ends (on the card): Hodějice :47 (real 12:42, 13:37, 14:58, 15:47, 16:47), 14:58 and 15:47 end at Otnice, Lovčičky 16:44 has no bus (start Otnice 16:50), 18:44 ends at Slavkov. Blocks: 630 + 611 (two rounds, 2 buses); 630 → 620 and 620 → 630 on the card of 620. Passing check EACH WAY at Slavkov, železniční stanice: the Slavkov – Němčany – Hodějice shuttles, Křenovice – Šaratice shorts, Hostěrádky 15:56 / 16:24 and the untimed through legs at Šaratice.',
'611': 'Sokolnice → Milešovice :26 hourly (14:26 and 15:26 on to Otnice), back from Milešovice :39 (Otnice 13:31, 15:31, 16:31 start there). Typed with their real ends (review of 18 Dec): one line of two buses, with an 8-min empty run Milešovice → Otnice to the 15:31; stop lists as each trip runs. The 14:26 is the Brno line 73 block (on the Brno buses sheet); the 13:31 from Otnice is off the pattern (it would need a third bus).',
'610': 'Sokolnice ↔ Dambořice hourly at :26 all day: every 60, 2 buses. Buses at :56: Sokolnice 13:56, 14:56, 16:56, Dambořice 14:56, 15:56, 17:56, typed as they run (2 buses). The 13:56 is the 151 bus from Brno, Jírova 13:15 (block); 151 runs every 60 on Brno-venkov and that trip is one of its slots, so the run-on cannot leave its line and stays apart (18 Dec rule): typed here as its own trip, the through bus named on the card. Off: Sokolnice 15:56 (by Bohumilice), 17:56, 18:56. The :56 Sokolnice leg is typed by the direct road (13:56 and 14:56; only 15:56 and 16:56 go round Klobouky u Brna, Bohumilice, which is on line 541 of the Břeclavsko · Hodonínsko sheet). Partner: 73 Areál Slatina 15:21 → 610 15:56 → Lovčičky (Brno buses). Lovčičky shorts off (no repeating minute out; Lovčičky on 630): passing check EACH WAY at Lovčičky.',
'720': 'Pozořice :28 → Holubice, železniční stanice and back :46, hourly 13:28 – 19:46 (and 5:28 – 8:46), one bus, exact. No bus 8:46 – 13:28: the game line runs all day (on the card).',
'731': 'Two buses. The first runs Rousínov – Vítovice hourly (:05 / :17) to 16:17, then Rousínov – Olšany by Vítovice (16:35, 17:07, 17:35, 18:07). It stands at the bus station 13:27 – 14:05 and 15:27 – 16:05 '
       'while 732 runs its two loops (13:40 – 14:00, 15:45 – 15:55; same operator, no other bus): a switching join, 1 bus joined against 2 apart, so 731 + 732 is one line. The second bus runs from Olšany '
       '(13:07 and 15:17 round Rousínov, škola to Slavíkovice, 14:17 / 14:35 and 16:17 to Rousínov). No repeating minute: both typed as they run, 1 bus each. Off: 19:17 and later.',
'732': 'Town loop Rousínov bus station – Rousínovec – Kroužek – Čechyně, náves; only bus there. Afternoon 13:40 loop and 15:45 Kroužek and back: on the card of 731 (731 + 732).',
'750': 'Opatovice (Vyškov 13:10, 14:10, 15:30, 16:30, 17:50; back 13:40, 14:28, 15:55, 16:55, 18:25) and Nové Sady (Vyškov 13:30, 14:55, 16:50, 18:20; back 12:33, 14:18, 15:44, 17:33). Five operators share the line: one line with all 18 trips paired into two buses, each starting the day of the other in the next cycle, no empty runs, 2 buses (as two lines 3; review of 18 Dec). 250 schedule entries (limit 255). Each Nové Sady trip keeps its own road (13:30 and 18:20 round Opatovice). Passing check EACH WAY at Dědice, náměstí Svobody: the Dědice, Rychtářov and Studnice shorts (stops on the line) and the untimed 16:25 of 756 + 750.',
'756': 'Vyškov ↔ Podivice / Radslavičky at no repeating minute (out 13:07, 14:07, 15:02, 15:17, 16:17; back 13:04, 13:51, 14:35, 15:57, 18:04). Block: Podivice 15:57 round Radslavice and sídliště V. Nejedlého '
       '→ Dědice, kasárna 16:25 → 750 → Vyškov 16:35 (through, at once). Each of the two buses is typed as it runs; the 756 + 750 bus starts at Podivice 13:04 and its 480 cycle repeats there at 21:04 '
       '(a real trip). Empty runs: Radslavičky → Vyškov after the 15:02 and Podivice → Vyškov after 18:58 (the real bus has no trip there).',
'957': 'Afternoon: Vyškov 14:32 → Pustiměř, ZŠ; Pustiměř 16:35 → Drysice → Želeč; evening Vyškov 20:17 → Želeč, Želeč 20:47 → Vyškov. One line of the 14:32, 16:35 and 20:47, 1 bus; the cycle repeats the 20:47 at 12:47 with no bus (on the card). The line is split by licence: 780957 (Prostějovsko, a paused design that types nothing yet) runs the same road, so the card says these stops are on it too and that this becomes a listed variant once it is modelled.',
'751': 'Vyškov 14:05, 15:05, 16:35, 18:35; Lysovice 13:05, 14:35, 15:35, 16:55 (0-min turn at 16:55). No repeating minute (hourly 14:05 – 15:35 only); typed as it runs, 1 bus.',
'752': 'Vyškov 14:08, 14:41, 15:11, 16:36, 18:26; Vážany 13:02, 14:43, 15:09 (0-min turn), 15:43, 17:13. Two buses 14:40 – 15:30. Typed as they run, 2 buses. Path check: the 14:08 goes round Palánek '
       'and Tyršova (on 753 and 754); the line types the usual road.',
'753': 'Vyškov → Pačlavice 14:41, 16:16, 17:21, 18:21; Pačlavice → Vyškov 12:59, 15:34, 17:04, 19:09; block Vyškov 15:04 → Medlovice 15:25 → 754 → Orlovice 15:34. One line of two buses as they run (the second runs the 15:04 through, empty back from Orlovice, then the 17:21): 2 buses (as two lines 3; review of 18 Dec). Passing check EACH WAY at Švábenice: Dětkovice and Ivanovice – Pačlavice shorts and the Morkovice 15:21 / 16:28 (stops on 753, 754, 983).',
'754': 'Ivanovice → Orlovice 14:21, 14:51, 15:31, 16:26, 17:31, 18:31; Orlovice → Ivanovice 13:00, 14:50, 15:30, 17:05, 17:30, 19:10: no repeating minute, 6 + 6 as they run, 2 buses. '
       'Vyškov 13:18 → Orlovice (round Chvalkovice na Hané, the only afternoon bus there) and Orlovice 14:20 → Vyškov: 754 Vyškov, 1 bus. Medlovice 15:25 → Orlovice is the 753 bus; Orlovice 15:45 → '
       'Moravské Málkovice off.',
'983': 'Licence 771983 (Zlínský kraj, Z-Group bus), named Morkovice – Vyškov – Brno; on 15 Dec only Morkovice ↔ Vyškov (13:35, 16:50 from Vyškov; 14:44 from Morkovice). The 13:35 / 14:44 pair, 1 bus; the 16:50 off. Morkovice is also served by 771280 (Kroměřížsko) and 780934 (Prostějovsko), paused designs: kept for now, the card says it becomes a listed variant once those sheets are modelled.',
'156': 'Vyškov :05 (12:05 – 17:05, then 18:35), Bučovice :06 (12:06 – 17:06, then 19:08): every 60 passes Step 4, 2 buses. Slots with no bus 18:05 / 18:06 on To check (other option: the real trips on a 480 cycle, same 2 buses); 18:35 and 19:08 off the pattern. Block 156 14:35 → 166 on the card of 166. Passing check ONE WAY at Vyškov, železniční stanice: Bohdalice shorts.',
'166': 'Vyškov 13:02 → Brankovice, škola, back 14:03; Vyškov 16:02 → Brankovice, železniční stanice, back 16:59: one bus, typed as it runs. Block: 156 Vyškov 14:35 → Bohdalice → 166 → Brankovice, '
       'železniční stanice 15:25 (through, at once), and the same bus back 15:27 to Bohdalice and 15:58 by Pavlovice to Vyškov (all 166): one line 156 + 166, 1 bus, no empty run. '
       'Passing check ONE WAY at Bohdalice: the Vyškov – Bohdalice shorts (14:32, 15:02, 16:37) and Bohdalice 17:28 / Vyškov 18:32 to Brankovice, motorest (stops on the lines; motorest is on 643).',
'167': 'Vyškov → Blansko 12:45, 13:45, 14:45, 15:45; Blansko → Vyškov 13:37, 14:37, 15:13, 16:15, 17:13: more come back than go out; typed at the outgoing rate, 4 + 4 as they run (the 13:37 off, '
       'the others pair with the Vyškov departures one hour earlier), 3 buses. Passing check EACH WAY at Vyškov, nemocnice: Senetářov and Krásensko shorts (stops on the line).',
'640': 'Bučovice → Rašovice 13:41 (from u školy 13:36), 14:29, 16:21, 17:51; Rašovice → Bučovice 12:45, 14:00 (0-min turn), 15:50, 17:20: typed as they run, 1 bus. Between them the bus runs Rašovice – '
       'Křižanovice, železniční stanice shorts (passing check EACH WAY at Rašovice): every stop is on the line.',
'641': 'Bučovice 14:10 (from u školy 14:05), 15:20, 16:10, 18:10 → Mouřínov, back 14:38, 15:38, 16:38, 18:38: every 60 at Mouřínov but not at Bučovice; typed as it runs, 1 bus.',
'644': 'Bučovice 13:38, 14:38, 16:08, 18:08 → Kojátky, back 12:32, 14:02, 15:02, 16:32: hourly only 13:38 – 15:02; typed as it runs, 1 bus.',
'643': 'School-day line at no repeating minute; two afternoon buses typed as they run (6 and 5 real trips), 1 bus each; every afternoon trip is typed, the empty runs are Nesovice → Bučovice and '
       'Brankovice, motorest → škola. Brankovice, motorest gets its only modelled bus from the 18:06.',
'650': 'Two afternoon buses, typed as they run. The block Brankovice, škola 13:05 → Nesovice 13:19 → 650 13:22 → Koryčany, závod 13:44 starts one of them (651 + 650: then 14:17, 14:56, 16:00, 16:22, 17:20, '
       'empty back to Brankovice); the other runs 13:20, Nemotice 14:22 / 14:32 (0-min turn), 16:39, 16:56 and Nemotice 18:20 / 18:31 (empty Bohdalice → Nesovice after the 13:20). 1 bus each.',
'651': 'One afternoon bus: Nesovice 13:49 → Střílky, 14:57 back; 15:29 → Kožušice, 15:55 back; 16:24 → Střílky (empty back); 17:19 → Kožušice, 18:05 back: typed as it runs, 1 bus. '
       'The 13:05 from Brankovice is 651 + 650; Nesovice 13:44 → Brankovice and 14:03 back off (stops on 643 and on this line).',
'741': '741 (poliklinika → bus station → Palánek → Tyršova → Fritzmeier) and 742 (Fritzmeier → Na vyhlídce → Agrodům → poliklinika) are the two halves of one round; neither runs back on its own, '
       'so apart they need empty returns: 2 + 2 buses against 1 + 1 joined (switching at both ends). Hourly with one bus in the morning; in the afternoon two buses at no repeating minute, each typed as it runs '
       '(poliklinika 13:15 → Pustiměřská, 14:40, 15:40 → Fritzmeier, 17:15 → Remagg; bus station 13:40 → Pustiměřská, poliklinika 15:10, 16:20 → Fritzmeier; back 14:12, 14:25, 15:10, 15:40, 16:10, 17:10, 17:42).',
'742': 'The second half of the 741 round: on the card of 741.',
'743': 'Bus station → poliklinika 13:14, 14:04, 14:54, 15:44, 16:24 and back 13:40, 14:30, 15:20, 16:10, 16:50: one bus every 50 min, no game interval; typed as they run, 2 buses (the 16:24 / 16:50 round '
       'is a second bus). 17:24 and 18:24 off.',
'744': 'One bus: Na vyhlídce 13:00 → Dědice, kasárna, 13:25 → Fritzmeier, 14:10 → Dědice, 14:35 → Na vyhlídce, 15:05 → VTÚPV (only bus there), 15:30 back, 15:50 → Dědice (0-min turn), 16:10 back. '
       'Typed as it runs, 1 bus (every 240 would hold it but repeat at 17:00 – 20:10 with no bus).',
}
L_ = [k for k in S if k[0] != '_']
assert set(R) == set(L_), (set(R) ^ set(L_))
cls = lambda g: (lambda sl, dp, em: 'EMPTY' if sl and len(sl) - len(em) < 0.8 * len(sl) else 'MORE' if len(sl) > len(dp) + 1 else 'FEWER' if len(sl) < len(dp) - 1 else 'ok')(g['window']['slots'], g['window']['deps'], g['window']['empty'])
legs = [(L, s, g) for L, x in S.items() if L[0] != '_' for s in x['sim'] for g in s['legs'] if not g['untimed']]
fail = [x for x in legs if cls(x[2]) != 'ok']; tot = sum(b['buses'] for b in B.values())
flag = lambda f, pat: re.findall(pat, A(f), re.M)
pas = flag('audit-passing.txt', r'^\[(EACH WAY|ONE WAY)\] (\S+)'); pth = [l.split(':')[0].strip() for l in A('audit-path.txt').splitlines() if l.startswith('  ') and ' slot ' in l]; brn = [(k, l.rstrip(':')) for k, l in flag('audit-branch.txt', r'^\[(?!ok)(\w+)\] (\S+)')]
cl = A('audit-claims.txt'); gh = re.search(r'^1\..*: (\d+)', cl, re.M).group(1); db = re.search(r'^2\..*: (\d+)', cl, re.M).group(1)
n480 = sum(1 for L, x in S.items() if L[0] != '_' for s in x['sim'] if s['every'] == 480)
o = ['# Method check, Vyškovsko, 18 Dec 2026 (bus schedule method v4, joined-lines rule of 18 Dec 2026)', '',
 'Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026 (the town lines 815741 – 815744 are in the bus export too). Every licence of `scope.json` was read from the version valid on the day; '
 'each line\'s trips (all its licences: IDS JMK lines are run by up to five operators, one licence each) equal `scope.json`. Written by `authoring/write_method_check.py`.', '',
 'A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg\'s real trips 5:00-23:00. '
 'A line with no repeating minute in the afternoon is typed as its real trips on one 480-minute cycle (Step 8: a one-bus sequence becomes a circuit on a period that holds it; every slot of the afternoon a real trip). '
 'Where an hourly pattern would type a slot with no bus, or a trip a joined line types, the line is typed as its real trips the same way, except 630 and 156, whose every-60 patterns pass Step 4 with fewer or the same buses: their no-bus slots are on To check (review of 18 Dec).', '',
 '## Summary', '',
 f"- {len(L_)} lines: {sum(1 for k in L_ if S[k]['sim'])} cards with Simutrans lines, 732 and 742 on the cards of 731 and 741. {len(B)} Simutrans lines, {tot} buses; {n480} of them are typed as real trips on a 480 cycle.",
 f"- {len(legs)} timed legs: {len(legs) - len(fail)} pass Step 4" + (f", {len(fail)} do not: " + ', '.join(f'{L} {s["name"]} {g["fr"]}' for L, s, g in fail) if fail else ', none fails') + '.',
 f"- Claims check (`scripts/claims_check.py`, `audit-claims.txt`): typed slots 13:00 – 19:00 with no real trip within 3 min: {gh} (630 Hodějice 17:47, Lovčičky 13:44 and 17:44; 156 18:05 and 18:06: the To check items; 630 Hodějice 18:47 is on To check too, its Šaratice slot 19:31 being a bus that starts at Slavkov); real trips typed by two legs: {db}.",
 f"- Coverage: {S['_coverage']['served']} stops served 13:00-19:00, {S['_coverage']['here']} on a line here; " + (', '.join(S['_coverage']['uncovered']) or 'none') + ' are on lines 106 and 541 of the Břeclavsko · Hodonínsko sheet (see 602, 610).',
 f"- branch_check: {len(brn)} flag ({', '.join(l for k, l in brn)}); path_check: {len(pth)} slots ({', '.join(pth)}); passing_check: EACH WAY on {', '.join(l for k, l in pas if k == 'EACH WAY')}; "
 f"ONE WAY on {', '.join(l for k, l in pas if k == 'ONE WAY')}. Each is explained under its line.",
 f"- The longest stop list has {max(sum(len(g['stops']) - 1 for g in s_['legs']) for k, x in S.items() if k[0] != '_' for s_ in x['sim'])} entries (750; the limit is 255).",
 '- To check (owner checks): 630 and 156 slots with no bus, each with its other option. Every other choice is settled by a rule.', '',
 '## Buses and how busy each line is', '', 'Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.', '',
 '| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |', '|---|---|---|---|---|---|']
o += [f"| {b['sim']} | {b['every']} | {b['buses']} | {b['model']:g} | {b['peak']:g} (from {b['peak_from']}) | {b['minutes']} |" for b in B.values()]
o += ['', '## Buses that change line', '',
 'IDS JMK\'s JDF `Navaznosti.txt` rows carry no target (type M / m, trip and stop only, empty text), so they show no continuation. The evidence is the 28 Sep 2026 IDS JMK GTFS `block_id` '
 '(the 18 Dec feed has no trips.txt): every block with a trip of a line of this sheet, workdays, the second trip leaving 12:00 – 20:00, compared trip by trip with 15 Dec (same trip numbers, the same '
 'minutes at the joining stop, the same ends): all were the same. Bus records (seznam-autobusu.cz 1 – 18 Dec, `registers/JMK/2026-12-18`) came after the design: buses on two of these lines the same day are 730/3 with 750/3, '
 'courses 166/2 with 756/1 and 741/1 with 744/2 (no times; none of these turns is modelled). No switching turn here rests on them: each joined one saves a bus.', '',
 '| Lines | Where | Evidence | Modelled |', '|---|---|---|---|',
 '| 730 → 107 | Rousínov, autobusová stanice | blocks: 730 Vyškov 13:56, 14:30, 15:30, 16:30 → 107 14:30, 15:00, 16:00, 17:00 (3-min wait) | through: 602 + 730 + 107 (3 rounds) and the 13:56 in 730 + 107 (the 730 line, empty back from Brno) |',
 '| 602 → 730 | Rousínov, autobusová stanice | blocks: 602 Brno 14:21, 15:21, 16:21 → 730 15:00, 16:00, 17:00 | through: 602 + 730 + 107 |',
 '| 107 → 602 | Brno, ÚAN Zvonařka | switching: 107 arrives :23, 602 leaves :21 an hour later | joined: 3 + 1 buses against 2 + 3 apart |',
 '| 631 → 602 | Komořany, EDP | block: 631 Vyškov 14:56 → 602 15:07 → Bučovice 15:30 | through: 631 + 602, empty back, 1 bus |',
 '| 631 → 601 | Slavkov u Brna, autobusová stanice | block: 631 Kobeřice 14:53 → 601 15:13 → Brno | through: 631 + 601 (with the 631 13:44 and the 601 16:21 of the same bus), 1 bus |',
 '| 601 → 632 | Slavkov u Brna, autobusová stanice | block: 601 Brno 14:51 → 632 15:25 → Bučovice | through: 601 + 632, empty back, 1 bus |',
 '| 630 → 611, 611 → 630 | Hostěrádky-Rešov, Šaratice | blocks: 630 Slavkov 13:56, 14:56 → 611 14:22, 15:22 → Sokolnice; 611 Sokolnice 14:56, 15:56 → 630 15:08, 16:08 → Slavkov | through: 630 + 611, 2 rounds, 2 buses |',
 '| 630 → 620 | Slavkov u Brna, autobusová stanice | block: 630 Hodějice 14:10 → 620 14:24 → Křenovice | through: 630 + 620 with that bus\'s 620 afternoon, 1 bus |',
 '| 620 → 630 | Slavkov u Brna, železniční stanice | block: 620 Křenovice 18:40 → 630 18:58 → Hodějice | through: 620 + 630 with that bus\'s 620 trips from 16:40, 1 bus |',
 '| 156 → 166 | Bohdalice | block: 156 Vyškov 14:35 → 166 14:58 → Brankovice, železniční stanice | through: 156 + 166 with the bus\'s 166 return to Vyškov, 1 bus |',
 '| 651 → 650 | Nesovice, železniční stanice | block: 651 Brankovice 13:05 → 650 13:22 → Koryčany, závod | through: 651 + 650 with the bus\'s 650 afternoon, 1 bus |',
 '| 753 → 754 | Medlovice, rozcestí 1.0 | block: 753 Vyškov 15:04 → 754 15:25 → Orlovice | through: in 753 + 754 (the 753 line, empty back) |',
 '| 756 → 750 | Vyškov, Dědice, kasárna | block: 756 Podivice 15:57 → 750 16:25 → Vyškov | through: 756 + 750 with that bus\'s 756 afternoon, 1 bus |',
 '| 741 ⇄ 742 | poliklinika, Fritzmeier, Pustiměřská, Remagg | town lines that only run one way each | switching: joined, 1 + 1 buses against 2 + 2 apart |',
 '| 731 → 732 → 731 | Rousínov, autobusová stanice | the 731 Vítovice bus stands 13:27 – 14:05 and 15:27 – 16:05 while 732 runs 13:40 – 14:00 and 15:45 – 15:55; same operator, no other bus | switching: joined, 1 bus against 2 |',
 '| 151 → 610 | Sokolnice, železniční stanice | block: 151 Brno, Jírova 13:15 → Sokolnice 13:50 → 610 13:56 → Dambořice 14:31 | apart: the 151 trip is a slot of the every-60 151 (Brno-venkov), so the run-on cannot leave its line; 610 13:56 typed here, both cards name it |',
 '| 73 → 610 | Sokolnice, železniční stanice | block: 73 Brno, Areál Slatina 15:21 → Sokolnice 15:47 → 610 15:56 → Lovčičky 16:13 | partner: Brno buses sheet (13 stops, 8) |',
 '| 73 → 611 | Sokolnice, železniční stanice | block: 73 Areál Slatina 14:06 → Sokolnice 14:24 → 611 14:26 → Otnice, zdravotní středisko 14:56 | partner: Brno buses sheet (13 and 13 stops: a tie; with the other 73 block) |',
 '| 166 → 156, 957 → 631 → 602, 602 → 631 → 751, 602 → 730 | Bohdalice, Vyškov, Rousínov | blocks with the second trip leaving 20:58, 21:16, 22:23, 21:00 | not modelled (outside 12:00 – 20:00) |',
 '| 602 → 602, 630 → 630 (several), 611 → 611 | | blocks within one line (a trip split in two) | read as one trip of the line |', '',
 '## Line by line', '']
for L, x in S.items():
    if L[0] == '_': continue
    o += [f"### {CF['line_labels'].get(L, L)} {C[L]['name']}", '', R[L], '']
    for s in x['sim']:
        o.append(f"- **{s['name']}**, every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}, window {hm(s['window'][0])}-{hm(s['window'][1])}")
        for g in s['legs']:
            if g['untimed']: o.append(f"  - {g['fr']} → {g['to']}: not timed ({g.get('note') or 'leaves on arrival'}), {g['rt']} min"); continue
            w = g['window']; sl = ' '.join(hm(t) + ('(-)' if t in w['empty'] else '') for t in w['slots']) or 'no slot'
            o.append(f"  - {g['fr']} → {g['to']}" + (f" (as {g['lines'][0]})" if g['lines'] != [L] else '') + f": {cls(g)}; slots {sl}, real {' '.join(hm(t) for t in w['deps']) or 'none'}; "
                     f"exact / within 3 / all {g['stat']['exact']} / {g['stat']['w3']} / {g['stat']['n']}; {g['rt']} min; typed {' '.join(map(str, g['set']))}")
    o.append('')
o += ['## Found in the data', '',
 '- 728641 (641) has two versions valid 13 Dec 2026 – 11 Dec 2027 (12174.zip, 2148.zip); they differ only in a morning trip (10:18 or 10:23 from Mouřínov). The shared rule reads 12174.zip.',
 '- IDS JMK lines carry one licence per operator: 750 (five), 602 and 631 (five), 730 (four), 107 and 620 (three) and others two; each line\'s trips are read together.',
 '- 983 is a Zlínský kraj licence (771983, Z-Group bus) named "Morkovice-Slížany-Pačlavice-Vyškov-Brno", with no trip beyond Vyškov on 15 Dec.',
 '- 957 reaches Prostějov (Olomoucký kraj) only in the morning (5:32 out, 6:31 back).', '',
 '## Not checked', '', '- Vehicles: the JMK records arrived after the design and are not matched to the lines here (the coordinator hands out buses); outstation reasons are counts only.', '- Guaranteed connections and timed hubs; stands.', '- The sheet page: 04_roster and 06_render were not run.', '']
open(os.path.join(ROOT, 'method-check-2026-12-18.md'), 'w', encoding='utf-8').write('\n'.join(o))
print(len(legs), 'legs,', len(fail), 'fail; buses', tot)
