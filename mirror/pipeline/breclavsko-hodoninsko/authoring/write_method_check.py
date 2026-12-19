"""Writes method-check-2026-12-18.md: one paragraph per line (the hand reading and choice), with the Step 4 figures of every Simutrans line
from data/derived/schedule.json, then the joined lines, the audits and the coverage. Rerun after scripts/run.py --audits."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived')
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); COV = S.pop('_coverage')
C = json.load(open(os.path.join(D, 'line_class.json'), encoding='utf-8')); CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))
A = lambda n: open(os.path.join(ROOT, n), encoding='utf-8').read()
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
R = {
'521': 'Every half hour in the early afternoon only (Hrušovany 14:35-16:05, Hustopeče 13:51-15:21); every 30 would type slots with no bus outside those hours, so the five round trips are typed as they run. The Hustopeče – Židlochovice, railway station hourly trips after 16:21 are a branch by the passing rule (4 each way at a repeating minute): own line, exact. Through 521/25 → 522/53 at Velké Němčice, škola (GTFS block, 13:54 / 13:55, same on 15 Dec): one Simutrans line with an empty run back.',
'522': 'Židlochovice :25 from 14:25, Hustopeče irregular (13:38, 14:08, 14:38, 15:38, 16:12, 17:12, 18:27): no interval passes at Hustopeče, typed as it runs, 7 each way. Šitbořice shorts (2 out, 1 back) off the pattern; stops on the line. The row back takes Nikolčice, obecní úřad and Jednota, as the commonest afternoon road does.',
'531': 'Three round trips in the afternoon with 80-120-minute gaps; one bus. Exact every 480. The 17:15 and the Šakvice – Popice round are off the pattern.',
'543': 'Hourly :50 / :51, two buses; typed as six slots each way 12:50-18:51 (the 19:43 and 19:51 only reach the Šakvice railway station). One hour is the through bus 543/73 → 542/46 at Hustopeče (block, 15:07 / 15:13, same on 15 Dec); its round is typed as the bus runs (13:50 out as 543, 14:51 back, on as 542 to Velké Pavlovice and back as 542 at 15:30, the line\'s own turn), so 543 itself skips that hour at both ends, balanced.',
'542': 'Břeclav :14 / Hustopeče :53 hourly, passes. Peak extras (14:44, 15:44, 13:44, Hustopeče 14:23) off the pattern. The Gumotex trips (12:43 out, 14:16 back) are counted on the hourly slots 12:53 and 14:14, 10 minutes off (Step 8: Gumotex, BORS and Pohansko are on the town lines); FEWER at Břeclav is the 14:16 Gumotex trip and the 14:44 extra. Hustopeče – Velké Pavlovice shuttles at 13:13/13:30 and 16:13/16:30 exact every 480; 15:13/15:30 are on 543 + 542, 14:30 off.',
'540': 'Hustopeče :01 / Mikulov :12 hourly. FEWER at Mikulov: 13:27 and 14:27 are extra buses from Mikulov that do not come back (at Mikulov 8 leave and 6 arrive, 12:00-19:00); there is no plate record, so they are named off the pattern. Dolní Dunajovice, Jednota is only on some trips: the row towards Mikulov takes it (16:01, 18:01).',
'541': 'Hustopeče :27 / Velké Hostěrádky :40 hourly, exact 10 and 9 times. Three buses by the pattern (57 + 16 + 52 + 55 min). Boleradice and Klobouky shorts off the pattern.',
'550': 'Velké Pavlovice :04 / Milovice :22 hourly; model hour set to 16:00 because the busiest hours are the Mikulov extension trips and the Rakvice shorts, whose stops are on lines. The Mikulov stops are on 550 + 570 + 555 + 159. Rakvice roadside stops and Zaječí, škola: coverage exceptions.',
'551': 'Velké Pavlovice :08 / Klobouky :05 hourly, exact 12 and 13 times. Through buses on 109 + 551 and 662 + 551.',
'570': 'Břeclav :07 / Mikulov :33 hourly (auto :07, 12 of 13 within 3 min), three buses; the row out goes by Lednice, Nejdek. Joint lines from the GTFS blocks of 28 Sep, all with the same trip numbers and minutes (±2) on 15 Dec: 570/30 → 555/17 and 555/18 → 570/31 at Lednice (one round, 570 + 555 Hlohovec); 570/36 → 555/21 (570 + 555 Valtice, empty back); 550/101 → 570/121 → 555/102 → 159/17 (Milovice, Lednice, Podivín; 550 + 570 + 555 + 159, back as 159/22 and then empty).',
'555': 'Podivín :18 from 13:18, Valtice bus station :12 with 13:02 (read at the bus station, knot; Úvaly is 7 minutes on); typed as they run, six each way, two buses. Boří Dvůr and kasárna only on the 15:18 / 16:00: own line, so the Úvaly line skips that hour. Buses that end or start at the bus station are run on to Úvaly (Svitavsko 801 precedent).',
'571': 'From 14:22 one bus hourly, Břeclav :22 / Valtice :51 (model hour 15:00, the only hours with a repeating minute); 13:16 is 585 + 571, 14:16 and 14:02 off.',
'585': 'Mikulov :10 hourly, Valtice 13:11, 14:11, 15:17, 16:03, 16:50, 18:18: no interval passes at Valtice, typed as they run (6 each way, three buses by the pattern), with Mikulov, G-centrum on the row out. Through 585/18 → 571/16 at Valtice (block, 13:12 / 13:16): 585 + 571, empty back to Mikulov.',
'574': 'Břeclav :10 / Ladná :35 hourly, one bus. The Rakvice round (Gumotex 14:20, Rakvice 15:03) is the only bus at Podivín, mech. stř. and Rakvice, U Šutráku: own line.',
'573': 'Outstation at Prušánky (6 arrive, 4 leave 12:00-19:00; the evening block 573 → 556 at Prušánky shows buses running on there): timed at the inbound rate, every 120, Prušánky 13:10 / 15:10 / 17:10 exact. FEWER at Břeclav: 13:46, 14:14 and 15:21 off the pattern.',
'174': 'Two buses with no repeating minute; typed as they run, four round trips. The 15:08 starts at Lidická VÚPP, two minutes after lékárna: the row back is read there (knot). 174/102 Drnholec 19:45 is the through bus from 530 (Brno-venkov sheet).',
'556': 'Hodonín :56 / Podivín :15 hourly by the Dolní Bojanovice road (the commonest at those minutes); the Lužice trips are the other road (572 serves Lužice). Peak extras 14:26, 15:26 and 12:45, 14:45 off.',
'109': 'Four patterns read at Brno, Klobouky, Čejč and Hodonín. Brno :14 / Hodonín :17 hourly (exact 17 / 15 times). Brno :44 – Čejč :10 hourly (ČSAD Hodonín). Hodonín :47 – Čejč :51 hourly (BDS-BUS; the Brno – Čejč and Čejč – Hodonín trips meet at Čejč at the same minute but belong to two operators, so they are not through buses). Brno – Klobouky shorts: 10 arrive at Klobouky and 5 leave (outstation), typed at the rate back as they run. Through 109/171 and 109/175 → 551/62 and 551/64 at Klobouky (blocks, 12 and 7 min) on 109 + 551 with an empty run back; 655/107 → 109/229 at Čejč on card 655.',
'106': 'Brno :42 / Kyjov :57 hourly, exact 14 and 13 times. The Brno :12 extras do not come back (at Kyjov 7 arrive and 4 leave 13:00-17:00): off the pattern. Through 660/143 → 106/22 and 106/23 → 660/142 at Žarošice: one round, on card 660.',
'642': 'Kyjov – Bučovice irregular (Kyjov 14:11, 15:11, 17:11, Bučovice 15:17, 16:17, 18:17): exact every 480, two buses. Kyjov – Ždánice shorts at :41 are a branch by the passing rule: own line at the rate back (3 each way). FEWER on it: 12:41, 16:11 and 18:21 go out and stay (at Ždánice 6 arrive, 3 leave).',
'655': 'Every half hour Ždánice – Násedlovice: one an hour to Čejč, read at Násedlovice (:43, mixed origins), and the Násedlovice turns typed as they run. Through 655/107 → 109/229 at Čejč (15:01 / 15:01) and 655/12 → 660/28 at Žarošice (16:57 / 16:57), both GTFS blocks, same on 15 Dec: one Simutrans line each with an empty run back.',
'660': 'Dambořice :07 hourly, Kyjov irregular: typed as they run, five round trips. Outstation at Dambořice (6 arrive, 5 leave 12:00-19:00): Kyjov 17:26 and 18:41 off. 660 + 106 is one bus round through both blocks at Žarošice (15:39/15:42 and 17:57/18:00).',
'661': 'Four afternoon trips, all stops on 106 and 655: listed (Step 8), no line.',
'662': 'Two branches split by destination (Kobylí, Čejč). Kobylí :39 both ways, typed as they run (3/3, so that no 480 repeat falls in the afternoon). Čejč: 7 out, 3 back (outstation; buses run on at the Čejč pulse): at the inbound rate, 3/3, FEWER explained. Through 662/25 → 551/136 and 551/135 → 662/28 at Kobylí (blocks, 0 min; 1 min turn at Velké Pavlovice): one round, 662 + 551.',
'663': 'Half-hourly with gaps from Hodonín (no :17 at 14:17 and 15:47) and :10 / :40 from Kyjov: every 30 fails at Hodonín, so typed as it runs (8 each way), plus the quarter-hour buses 13:25-14:32 (3 each way) and the Dubňany, kostel shorts (8 each way, exact). All trips go by Milotice, rozcestí; the Kyjov railway-station extensions add only stops on 666.',
'664': 'About every half hour with no repeating minute; typed as it runs, 8 each way. The Tomáš / Kyjov airfield road (3 each way, stops with no other bus) is its own line. 6 + 3 buses by the pattern of the typed trips; the real buses also swap between the two roads (14:10 via Tomáš arrives 14:48, the 14:56 Tomáš trip back), which two separate lines cannot share.',
'665': 'Kyjov :40, Strážnice :45 hourly, model hour 15:00 (passes). Kyjov has 13:30 for 13:40 and no 16:40: the slots run anyway, named on the card. Bzenec shorts off.',
'666': 'Many roads, no repeating minute at Osvětimany: typed as it runs, 7 each way, timed at the Kyjov bus station with the line starting at the railway station (the :42 buses). Kyjov – Žeravice shorts (2 each way) are their own line so the back row may follow the Vlkoš and Kelčany road.',
'667': 'A 27-minute loop from Kyjov, seven times 12:59-18:34 at uneven gaps: exact every 480 (2 buses, because 13:59 and 14:24 are 25 min apart; the card says so).',
'668': 'Hourly :53 / :23, one bus. EMPTY at 17:23: the real 17:13 is 10 minutes earlier (named on the card); 13:08, 14:08, 18:33 off.',
'671': 'On card 672.',
'672': 'Kyjov town lines: two buses chain the afternoon trips at Langobardská and Traktorka (a stop where one line only arrives and the next only leaves). Switching joins, kept because they save a bus: apart (each line its own Simutrans line with empty runs) 3 buses, joined 2 (counted with 05_schedule both ways, scratch alt run).',
'673': 'On card 672.',
'901': 'Bažantnice :00/:30 – cemetery :00/:30 every 30, exact 20 times each way. The bus-station trips by the shopping centre and Albert (stops with no other bus): own line, 2 each way. The 15:23 and 18:53 from the bus station are the 15:30 and 19:00 from Bažantnice (counted there); the 15:00 and 18:00 from the cemetery are its :00 slots. Na Pískách (fix 19 Dec): the two trips off the pattern that call there (Bažantnice 14:40, cemetery 18:20) are their own line 901 Na Pískách, every 480, 1 bus; the six other calls are slots of the half-hourly rows.',
'902': 'Hourly 13:45-16:05, one bus, exact.',
'903': 'One afternoon loop (13:15); its stops have no other bus: every 480.',
'911': 'Every 30 Hodonín – Veselí only 12:50-15:39, then the Hodonín buses end at Strážnice: typed as they run (7 each way) and the Strážnice turns as their own line at the rate back (2/2; 16:50 and 18:20 go out and stay).',
'912': 'Every 120 (Hodonín :10 even hours, Bzenec :13 odd hours) passes in the model hour; 14:30, 15:10, 17:20, 13:03, 14:13 off. Through 912/102 → 159/32 at Ratíškovice (block, 18:37 / 18:37): 912 + 159, empty back.',
'913': 'Hodonín :52 / Čejč :24 hourly, passes; Hodonín 14:32 and Čejč 12:54, 14:54, 18:54 off. Čejkovice shorts are a branch by the passing rule: own line at the rate back (2/2).',
'572': 'About every half hour, no repeating minute at Břeclav: typed as it runs, 8 each way (the 16:20 and 17:20 start at náměstí TGM). Lanžhot, Jednota and Týnec shorts are their own lines (Kostice and Lanžhot stops only they serve); Tvrdonice, MŠ is a coverage exception.',
'159': 'In pieces around Mutěnice. Mutěnice – Dubňany hourly from 16:09 (0-min real turn at Dubňany), the Rohatec and Ratíškovice single rounds own lines (Ratíškovice, Hradčany and Rohatec, Kolonie, rozcestí only there). Through trips at Podivín and Ratíškovice on cards 570 and 912.',
'920': 'One bus alternating Radějov and Tvarožná Lhota from Strážnice :00 / :30: one line every 90 with Strážnice twice, exact.',
'931': 'Veselí :19 / Strážnice :37 hourly in the model hour 16:00; Strážnice :07 until 15:07 off.',
'930': 'Ends split by the branch check: Nová Lhota, horní zastávka (1/1), Vápenky through the mlýny (2/2) and Javorník (3/3), each typed as it runs. Through buses with 940 at Hroznová Lhota on 930 + 940.',
'940': 'All afternoon trips are run by one bus (with the real 0-min turn at Kuželov 16:31) with the 930 through trips (blocks 930/13 → 940/8, 940/7 → 930/16, 930/103 → 940/42, 940/45 → 930/104, all on 15 Dec at the same minutes): one Simutrans line, 930 + 940, 12 entries.',
'932': 'Three ends: Suchov (6 out, 3 back: at the rate back), Nová Lhota, horní (2/2) and Vápenky (1/1, mlýny stops only there). Typed as they run.',
'933': 'Outstation at Žeravice (3 in, 6 out): 3/3 as they run. The Uherský Ostroh round (Hutník, Chaloupky, Břestek, Milokošť, Uherský Ostroh) has no other bus: own line with a 5-minute empty run.',
'934': '5 each way as they run (14:08 goes out and stays at Žeravice); Ořechov on the row out. Bzenec – Žeravice round own line.',
'935': 'Kuželov :59 / Velká nad Veličkou :25 hourly from 14:59, one bus with a 0-minute real turn at Velká.',
'910': 'IDS JMK 910 through Slovakia; only its Czech stops are read (Zastavky country CZ). Every 120 at Hodonín :16 / Veselí :39, exact.',
'000446': 'Daily coach Jablonec – Mladá Boleslav – Praha – Brno – Ukraine, Czech stops only. Two coaches at the same minute each way (they part abroad): one slot each way, every 480, 2 coaches by the pattern. It has no stop in okres Břeclav or Hodonín (the plan put it here, probably by its exit at Lanžhot CLO): reported.',
'561': 'No repeating minute at either end: typed as it runs (8 each way); the Gumotex variants of the early afternoon (4 each way) are their own line.',
'562': 'Hourly :20 / :55, exact 16 and 14 times; real 2-minute turn at Charvátská Nová Ves.',
'563': 'Rest of 563 typed as it runs (4/4). 568 + 563 (switching, no block): with 2-minute turns (19 Dec) joined 2, apart 2 (568 with an empty run back, 1; the four 563 trips as 563 FOSFA with an empty run out, 1; counted with 05_schedule): a tie on lines not built, so apart. The real 16:27 number change at FOSFA is named on both cards.',
'568': 'On card 563.',
'564': 'Hourly :46 / :13, one bus, 0-min real turn at Stará Břeclav (the GTFS blocks link each out and back trip).',
'565': 'Hourly :30 / :45, one bus, 0-min real turn at Stará Břeclav.',
'566': 'Hourly :35 / :50 from 15:35, one bus, 0-min real turns at Valtická (blocks); the earlier trips at other minutes are off the pattern (named on the card).',
'567': 'Every 30 :22 / :52 from 15:22, one bus, 0-min real turns at Valtická; the :11 / :41 trips before 15:00 are off the pattern (named on the card).',
'569': 'No repeating minute at Charvátská Nová Ves: typed as it runs, 7 each way.'}

R.pop('000446', None)
R['541'] = 'Five each way 13:00-19:00 typed as they run on every 480 (3 buses, the same as the hourly row, which typed 17:27, 18:40 with no bus).'
R['109'] = R['109'].replace('the 11:44 and its bus back at 13:47 are one typed round', 'the 11:44 and its bus back at 13:47 are listed (typed on every 480 the 11:44 would repeat at 19:44 with no bus)')
R.update({
'109': 'Read at Brno, Klobouky, Čejč and Hodonín. Brno :14 / Hodonín :17 hourly. The Brno – Čejč trips (4/4) and the Hodonín – Čejč shuttles (2/2 at the rate back; 4 arrive at Čejč, 2 leave) are typed as they run on every 480, so no slot lacks a real trip. Four trips run through Čejč under one trip number (109/19 Brno 11:44, 109/181 17:44, 109/111 18:44, 109/40 Hodonín 13:47): the 11:44 and its bus back at 13:47 are one typed round; the 17:44 and 18:44 go to Hodonín in the evening and do not come back (off the pattern). Through 109/171 and 109/175 → 551 at Klobouky on 109 + 551; 655/107 → 109/229 at Čejč on card 655.',
'159': 'Mutěnice – Dubňany typed as it runs (4/4, the Rohatec and 912 through trips on their own lines); the Ratíškovice round is listed (Step 8: its stops are on this line, 664 and 912; the 14:53 back does not stop at Hradčany). Rohatec round kept: Rohatec, Kolonie, rozcestí has no other bus.',
'913': 'Seven each way as they run (an hourly row would type slots with no real bus at the same 3 buses). Čejkovice and Dolní Bojanovice short trips listed (Step 8).',
'902': 'Three round trips as they run, 1 bus (same as hourly, which typed ghosts after 16:05).',
'665': 'Five each way as they run, 2 buses (the hourly row typed 13:40 and 16:40 with no bus).',
'540': 'Every 60 fails Step 4 at Mikulov (13:27 and 14:27 in the window against two slots); at Mikulov 8 arrive and 8 leave 12:00-19:00 (the 13:27 comes back as Hustopeče 14:31). Typed as it runs, 8 each way, 4 buses: the exact row passes, the hourly one does not.',
'933': 'Outstation at Žeravice (3 in, 6 out): 3/3 as they run. The Uherský Ostroh round is listed: Chaloupky, Břestek, Milokošť and Uherský Ostroh are on line 956 of the Uherskohradišťsko sheet (paused); Veselí, Hutník u školy (two trips) is on the owner check, 1 bus.',
'911': 'Typed as it runs to Veselí, 7 each way. The Strážnice turns (4 out, 2 back) are not a branch (3+ each way at a repeating minute is needed) and every stop is on the line: listed.',
'663': 'Hodonín – Kyjov typed as it runs (8 each way); the quarter-hour buses 13:25-14:32 run the same road with no stop of their own: listed (Step 8), so both legs read FEWER in the early afternoon. Dubňany, kostel shorts 8/8.',
'668': 'Hourly :53 / :23, one bus; the 17:23 slot stands for the real 17:13 (owner check, with the exact every-480 option at 2 buses); ghost slots 13:23, 14:23, 18:23, 17:53, 18:53 named on the card.',
'174': 'Two buses with no repeating minute; typed as they run, four round trips. Drnholec 19:45 → Nový Přerov (174/102) is the bus of 530/111 from Vranovice; 530 is an every-60 line on Brno-venkov, so by the 18 Dec rule the pair stays apart; this line has no bus at Drnholec at 19:45, so 174/102 is listed (Nový Přerov is on the line).',
'572': 'Typed as it runs, 8 each way; the row towards Hodonín takes Kostice, Břeclavská and kaplička. Lanžhot, Jednota shorts kept (2/2; Lanžhot, Jednota has no other bus). Týnec shorts listed (Step 8).',
'934': '5 each way as they run (14:08 goes out and stays at Žeravice); Ořechov on the row out. Bzenec – Žeravice trips listed (Step 8).',
'666': 'Many roads, no repeating minute: typed as it runs, 7 each way, the row back through Vlkoš and Kelčany. Žeravice shorts listed (Step 8).',
'932': 'Suchov (at the rate back, 3/3) and Nová Lhota, horní (2/2) typed as they run; the Vápenky trips are listed (the mlýny are on 930 Vápenky).',
'930': 'Vápenky through the mlýny (2/2, the only bus at Petruchovy and Podhajské mlýny) and Javorník (3/3) typed as they run; the Nová Lhota, horní trips are listed (stops on 932). Through buses with 940 on 930 + 940.',
'910': 'Every 120 at Hodonín :16 / Veselí :39; the 14:16 ends at Strážnice, so that slot is approximate (named on the card).'})
assert set(R) == {k for k in S}, set(S) ^ set(R)
o = ['# Method check, Břeclavsko · Hodonínsko, 18 Dec 2026 (bus schedule method v4, joined lines rule of 18 Dec 2026)', '',
 'Timetable: CIS JŘ bus export of 9 Dec 2026 (every licence of the sheet is in the bus export; none in the city export), versions valid on Tue 15 Dec 2026; '
 'the trip counts per line equal `scope.json`. 001910 runs through Slovakia: only its Czech stops are read; 000446 is cut to its Czech part. Written by '
 '`authoring/write_method_check.py`.', '',
 'A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. Lines with no '
 'repeating minute are typed as they run on every 480 with up to 8 slots (an exact multi-slot row beats a simpler interval that fails Step 4). "e/3/n" = exact / '
 'within 3 min / all own trips 5:00-23:00.', '', '## Lines', '']
# regrouped by the real buses (18 Dec 2026, evening): the GTFS of 28 Sep gives each trip's departure time at its last stop, which is the
# vehicle's next departure (94 % of the weekday trips with a wait there match a trip that starts there then); matched to 15 Dec by line, trip number and minute
R.update({
'521': 'Every half hour in the early afternoon only (Hrušovany 14:35-16:05, Hustopeče 13:51-15:21), then hourly Hustopeče – Židlochovice, railway station from 16:21. '
       'Regrouped by the real buses (GTFS 28 Sep, next departure at the last stop; all trip numbers and minutes the same on 15 Dec) and by operator (licences 729521, '
       '728521, 727521): 521/102 → 103 → 104 → 105 (729521; Hustopeče 13:51, Hrušovany 14:35, Hustopeče 15:21, Hrušovany 16:05) **521**; 521/32 → 31 → 38 (Hustopeče 14:21, '
       'Hrušovany 15:05, then the 15:41 short trip) **521 Hrušovany**; 521/34 → 33 → 42 → 37 (Hustopeče 14:51, Hrušovany 15:35, Hustopeče 17:21 to Židlochovice, back 17:55) '
       '**521 Židlochovice**; 521/44 → 39 (Hustopeče 18:21, back 18:55) **521 Židlochovice 2**; 521/28 → 25 = 522/53 (Hustopeče 12:51, Hrušovany 13:35, on at Velké '
       'Němčice as 522; block) **521 + 522**, its round closed by the real 12:51 instead of an empty run. 7 buses → 5. A first regrouping (4 buses) put 16:21, 16:55 and '
       '18:21 on one bus; the confirming review found no link: 521/40 (16:21, 728521) has no 521 trip after it, and 521/73 (Židlochovice 16:55, 727521, BDS-BUS) is '
       'the bus of 522/102 (Hustopeče 15:38, 727522, at Židlochovice 16:32), another line and operator. Both are now off the pattern. Also off the pattern: Hrušovany 12:35 '
       '(the first trip of the 13:51 bus), Židlochovice 13:55 (the only bus at Židlochovice before it is 522/24, arriving 13:47), Hustopeče 19:21 (back after 20:00). '
       'At most 3 buses are on the road at once; the line needs 5 because the round trips of different buses do not join into fewer rounds without an invented turn.',
'664': 'About every half hour with no repeating minute; the Tomáš / Kyjov airfield road (stops with no other bus) is run by the same buses as the main road. Regrouped by '
       'the real buses (GTFS 28 Sep next-departure links, same trip numbers and minutes on 15 Dec): 664/27 → 34 → 39 (Hodonín 14:10 and Kyjov 14:56 by Tomáš, Hodonín 16:45 '
       'by the main road), closed by Kyjov 18:24 (a named swap: the chain gives the 18:24, 664/46, to the 14:26 bus after its 17:15; the 16:45 bus has no trip back): **664 Tomáš**; 664/30 → 33 → 40 → 41 (Kyjov 14:26 and Hodonín 15:05 by Tomáš, Kyjov 16:14 and Hodonín 17:15 by the main '
       'road): **664 Tomáš 2**; 664/25 → 32 → 35 → 42 (Hodonín 13:35, Kyjov 14:34, Hodonín 15:35 by the main road, Kyjov 16:51 by Tomáš): **664 Tomáš 3**; the main-road '
       'buses 664/26 → 29 → 36 → 37 → 44, 664/103 → 104 and 664/23 → 28 → 31 → 38 on **664** (five each way, 3 buses; Hodonín 12:49 now typed, the first trip of the 13:44 '
       'bus). 9 buses → 6 (the records show 6 regular buses; with every trip at most 8 are on the road). Off the pattern: Hodonín 14:35 by Tomáš (664/105) and Kyjov 15:04 '
       '(664/142): buses with no trip back in the afternoon (the 15:04 bus next leaves Hodonín at 18:15); as a line of their own they would cost two buses for stops the '
       'lines serve.',
'932': 'Regrouped by the real buses. Suchov: 932/12 → 103 → 104 and 105 → 106 (728932, ČSAD Hodonín: 13:29 and 14:49, back 14:03 and 15:52) are linked in the GTFS of 28 Sep; '
       '12:19 / 12:52 (727932, ČSAD Kyjov Bus, turning at Suchov in the same minute) have no link to the 13:29 and are typed on the same bus by assumption (the records show '
       'only two buses on 932; split apart they would cost a bus): **932 Suchov** 2 → 1 bus, the card says the link is assumed. 932/107 → 108 → 109 → 110 (Veselí 15:19, '
       'Nová Lhota 16:10, Veselí 17:19 through the mlýny to Vápenky, back 18:07) **932 Vápenky**, 1 bus (the Vápenky round was listed before; it costs no bus on the bus that '
       'runs it). The round 932/13 → 16 (Veselí 14:09, Nová Lhota, horní zastávka 15:05) is listed (Step 8): every stop is on 932 Vápenky. 4 buses → 2 (the records show 2 '
       'regular 932 buses).',
'109': 'Read at Brno, Klobouky, Čejč and Hodonín. Brno :14 / Hodonín :17 hourly. The Brno – Čejč trips (4/4) typed as they run on every 480. Hodonín – Čejč: the GTFS of 28 Sep '
       'links 109/229 (the 655 bus, on at Čejč 15:01) → 109/232 (Hodonín 15:47), and that bus is the only one at Čejč for the 16:51 back; so 15:47 and 16:51 move to **655 + 109** '
       '(card 655, the same bus). The round 109/230 → 231 (Hodonín 14:47, back 15:51) is then listed (Step 8, as 930 Nová Lhota, horní): every stop is on 109 and on 655 + 109. '
       '109 Hodonín – Čejč: 2 buses → 0. Brno – Klobouky at the rate back (5/5). Four trips run '
       'through Čejč under one trip number (109/19 Brno 11:44, 109/181 17:44, 109/111 18:44, 109/40 Hodonín 13:47): off the pattern (typed on every 480 the 11:44 would repeat '
       'at 19:44 with no bus). Through 109/171 and 109/175 → 551 at Klobouky on 109 + 551 (the 15:39 bus first runs Brno 13:59 – Klobouky 14:49 – Brno; typed apart it '
       'needs the same buses, so 109 Klobouky keeps them). 109 in all: 15 buses → 13 (and 655 + 109 still 1).',
'655': 'Every half hour Ždánice – Násedlovice: one an hour to Čejč, read at Násedlovice (:43, mixed origins), and the Násedlovice turns typed as they run. Through 655/107 → 109/229 '
       'at Čejč (15:01 / 15:01) and 655/12 → 660/28 at Žarošice (16:57 / 16:57), both GTFS blocks, same on 15 Dec. 655 + 109 now goes on as that bus really does: 109 Hodonín 15:47 '
       'to Čejč and back 16:51 (GTFS next-departure link 109/229 → 109/232), then empty back to Ždánice; still 1 bus. 655 + 660 has an empty run back.',
'920': 'One bus alternating Radějov and Tvarožná Lhota from Strážnice. Every 90 holds only 15:00-17:37 (Radějov 15:00, Lučina 15:30, Radějov 16:30, Lučina 17:00); read every 90, '
       'the line typed 8 slots with no bus 13:00-19:00 (13:30, 14:00, 18:00, 18:30 at Strážnice and their returns). Typed instead as the bus runs on every 480 with Strážnice '
       'twice: three rounds (13:00 Radějov / 13:40 Lučina, 15:00 / 15:30, 16:30 / 17:00), 12 real slots 13:00-19:00 and none without a bus, the same 1 bus. Off the pattern: '
       '12:00 Lučina, 14:30 and 19:00 Radějov, the 13:51 from the school.',
'940': 'All afternoon trips are run by one bus (with the real 0-min turn at Kuželov 16:31) with the 930 through trips (blocks 930/13 → 940/8, 940/7 → 930/16, 930/103 → 940/42, '
       '940/45 → 930/104, all on 15 Dec at the same minutes): one Simutrans line, 930 + 940, 12 entries, typed whole as the through rule asks. Its 11:49 from Veselí repeats on '
       'every 480 at 19:49, when no bus runs: the one named slot with no real trip, on the card.',
'574': 'About hourly Břeclav – Ladná (Břeclav 12:55, 14:05, then :10 from 15:10; Ladná 13:15, 14:28, then :35 from 15:35), 6 each way 12:55-18:35: it balances. Read every 60 '
       'it needed 1 bus but typed 13:10, 14:10, Ladná 13:35, 14:35 with no bus; typed exactly it needs 2, which is what really runs (two operators, licences 727574 and '
       '729574; the records show two regular buses). Regrouped by the real buses: 727574 runs 12:55, 14:05, 15:10 and back 13:15 (to Gumotex), 14:28, 15:35 (**574**); '
       '729574 runs the Rakvice round (Gumotex 14:20, Rakvice 15:03, the only bus at Podivín, mech. stř. and Rakvice, U Šutráku) and then 16:10 to 18:35, and goes back '
       'without passengers to Gumotex (**574 Rakvice**). 2 buses → 2, no typed slot without a bus.',
'935': 'Kuželov – Velká nad Veličkou: 7 departures each way 12:00-20:00, so it balances (the earlier "would not balance" read only 13:00-19:00). Read every 60 it needed 1 bus '
       'and typed 5 departures with no bus 13:00-19:00; typed exactly, 7 each way, it needs 2, which is what really runs (the records show two regular buses, 2BL9976 and '
       '2BL9982). 1 bus → 2.',
'573': R['573'].replace('FEWER at Břeclav: 13:46, 14:14 and 15:21 off the pattern.', 'FEWER at Břeclav: 13:46 and 15:21 off the pattern; the 14:14 from Pohansko passes the bus station at 14:21 and is that slot.'),
'901': R['901'] + ' Every 20 read in the 13:00-15:00 window (it runs every 20 then at Bažantnice) was tried: 19 slots with no bus 13:00-19:00 and 4 buses, against 6 and 2 '
       'at every 30, so every 30 stays.',
'663': R['663'] + ' Regrouping by the real buses was tried: the GTFS links mix the Kyjov and Dubňany trips on the same buses (663/181 → 182 → 183 → 184, 663/42 → 33 → 48), '
       'but one mixed bus taken out (Hodonín 13:52 Dubňany, 15:17 Kyjov) leaves 663 at 4 and 663 Dubňany at 3: 8 either way, so the two lines stay as they are. '
       'The records (seznam-autobusu, 1-18 Dec) average 7.4 buses a day on 663 over all days, weekends included.',
})
tot = 0
for L, x in S.items():
    tot += sum(s['need'] for s in x['sim'])
    sims = '; '.join(f"**{s['name']}** every {s['every']}, need {s['need']}: " + ', '.join(
        ('untimed' if g['untimed'] else f"{g['fr'].split(', ')[-1]} {' '.join(hm(t) for t in sorted({r for r in g['real']}))} ({g['stat']['exact']}/{g['stat']['w3']}/{g['stat']['n']})")
        for g in s['legs']) for s in x['sim'])
    o.append(f"**{L}** {C[L]['name']}. {R[L]}" + (f" — {sims}." if sims else ''))
    o.append('')
step4 = re.search(r'## breclavsko-hodoninsko: (.*)', A('audit-step4.md')).group(1)
fl = [l for l in A('audit-step4.md').splitlines() if l.startswith('| ') and not l.startswith('| Line') and not l.startswith('|---')]
o += ['## Joined lines (18 Dec 2026 rule)', '',
 'Evidence: the IDS JMK GTFS of 28 Sep 2026 (`block_id`, the only feed with trips; the 18 Dec feed has no trips.txt), each pair checked against the 15 Dec JDF trips '
 '(same trip numbers, same stops, minutes equal or within 2 min). The JDF Navaznosti `M` rows of these licences carry no target trip (they mark the guaranteed '
 'connections of the IDS JMK pulse at Kyjov, Čejč and other hubs); the only ones with a text (564 → 569) do not run on Tuesdays. The bus records of 1-18 Dec 2026 '
 '(`registers/JMK/2026-12-18`, same_day_lines.txt) were read for switching turns: 901 + 902 (1BS1900) and 901 + 903 (2BL5048) are the same bus on one day, a tie in buses, so they stay apart and the cards name them.', '',
 'Through (passengers stay on), each one Simutrans line, the second trip leaving 12:00-20:00: 521/25 → 522/53 Velké Němčice 13:54/13:55; 543/73 → 542/46 Hustopeče '
 '15:07/15:13; 551/135 → 662/28 and 662/25 → 551/136 Kobylí 14:09 and 13:48 (0 min); 555/18 → 570/31 and 570/30 → 555/17 Lednice 13:58/14:00 and 12:58/13:01; 570/36 → '
 '555/21 Lednice 14:55/15:01; 550/101 → 570/121 → 555/102 → 159/17 Milovice 14:41, Lednice 14:58/15:02, Podivín 15:11/15:16; 585/18 → 571/16 Valtice 13:12/13:16; '
 '109/171 → 551/62 and 109/175 → 551/64 Klobouky 15:23/15:35 and 16:28/16:35; 655/107 → 109/229 Čejč 15:01; 655/12 → 660/28 Žarošice 16:57; 660/143 → 106/22 and '
 '106/23 → 660/142 Žarošice 15:39/15:42 and 17:57/18:00; 912/102 → 159/32 Ratíškovice 18:37; 930/13 → 940/8, 940/7 → 930/16, 930/103 → 940/42, 940/45 → 930/104 '
 'Hroznová Lhota. Where only one direction runs through, the round is closed by the line\'s own trip where the same bus runs one (543 + 542, 550 + 570 + 555 + 159; '
 'since the regrouping 521 + 522 by Hustopeče 12:51 and 655 + 109 by Hodonín 15:47 and Čejč 16:51, both linked to the through trip in the GTFS of 28 Sep as the bus\'s next '
 'departure), otherwise by an empty run (never by an invented switching turn).', '',
 'Across sheets: 530/111 Vranovice 19:15 → Drnholec 19:45 → 174/102 Drnholec 19:45 → Nový Přerov 19:56 (block; 174/102 the same on 15 Dec, 530 not read here). 530 has '
 'more stops, so a joint line would belong to the Brno-venkov sheet; but 530 runs every hour there, so by the 18 Dec rule the two stay apart (as card 174 says), '
 'and 174/102 is listed on card 174 (this line has no bus at Drnholec at 19:45; Nový Přerov is on the line).', '',
 'Switching (bus counts both ways with 05_schedule, scratch alternative config): 568 + 563 at FOSFA, joined 2 buses, apart 2 with 2-minute turns: apart (19 Dec). Kyjov 672 + 673 + 671 at Langobardská '
 'and Traktorka, joined 2, apart 3: kept. No other switching join was modelled; the M-row pulse connections are connections, not turns.', '',
 '## Audits', '', f'Step 4: {step4}. The failing legs, each judged by hand:', '']
o += [l for l in fl]
o += ['', '668 EMPTY: Čeložnice 17:13 is 10 minutes before its slot (card). FEWER at 542 (the Gumotex trip and a peak extra), 540 (Mikulov extras), 573 (Prušánky outstation), 642 Ždánice (outstation at Ždánice), 662 Čejč (Čejč pulse, buses run on) and 901 autobusové nádraží '
      '(cemetery 15:00 and 18:00 off): extra departures out of one end that do not come back; no plates exist for this kraj, so the counts at the turning point are '
      'the reason, written on the cards.', '',
      'Branch check (`audit-branch.txt`): every leg read at a midpoint is ok. Path check (`audit-path.txt`): every slot whose trip takes another road is named on its card '
      '(ROADS in `set_lines.py`). Passing check (`audit-passing.txt`): the EACH WAY flags left (' + ', '.join(re.findall(r'\[EACH WAY\] (\S+)', A('audit-passing.txt'))) + ') are off-pattern trips at mixed minutes, each named on its card; the branches it found (521 Židlochovice, 642 Ždánice, 913 Čejkovice, 666 Žeravice, 561 Gumotex, 572 Lanžhot / Týnec, 930 Vápenky) are lines.', '',
      f"## Coverage", '', f"{COV['served']} stops served 13:00-19:00; {COV['here']} on this sheet's Simutrans lines; {len(COV['uncovered'])} exceptions, each with its reason:", '']
o += [f"- {k}: {v['why']}" for k, v in COV['uncovered'].items()]
o += ['', f'Not modelled: ' + '; '.join(f'{k} ({v})' for k, v in CF['unmodelled'].items()), '',
      f"Totals: {sum(len(x['sim']) for x in S.values())} Simutrans lines, {tot} buses by the pattern; the longest Simutrans line has " + str(max(sum(len(g['stops']) - 1 for g in s['legs']) for x in S.values() for s in x['sim'])) + " schedule entries (stops of all legs), under 256."]
open(os.path.join(ROOT, 'method-check-2026-12-18.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('method check written:', len(S), 'lines,', tot, 'buses')
