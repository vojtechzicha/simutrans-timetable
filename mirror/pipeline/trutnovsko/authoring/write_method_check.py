"""method-check-2026-12-22.md from the built sheet and the hand decisions below:  python3 -X utf8 authoring/write_method_check.py   (after scripts/run.py)
Real and typed departures 12:00-20:00 are counted on the busiest stretch of each public line, each way; a real trip counts by the time it passes the stretch."""
import collections, json, os, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]
os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json')
B = {k: v for k, v in json.load(open(os.path.join(PIPE, '_snapshots', 'hkk-2026-12-22', 'trutnovsko', 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}
hm = lambda m: f'{m // 60}:{m % 60:02d}'; IN = lambda m: 720 <= m < 1200
sh = lambda s: s.replace('autobusová stanice', 'bus st.').replace('železniční stanice', 'rail. st.').replace('Dvůr Králové nad Labem', 'Dvůr Králové').replace('autobusové nádraží', 'bus st.')
R = {L: [([lib.AL(lib.nm(z)) for z in t['stops']], t['times'], t) for t in sorted(tr, key=lambda t: t['dep'])] for L, tr in T.items()}
rows = collections.defaultdict(list)
for L, x in S.items():
    for y in x['sim']:
        prev = None
        for g in y['legs']:
            q = g['real'] if not g['untimed'] else [(m + prev[1]) % y['every'] for m in prev[0]]; prev = (q, g['rt'])
            if g['untimed'] and len(g['stops']) <= 2: continue
            for l in g['lines']:
                o = []
                for i, z in enumerate(g['stops']):
                    d = [tm[st.index(z, st.index(g['stops'][0]))] - tm[st.index(g['stops'][0])] for st, tm, _ in R.get(l, []) if g['stops'][0] in st and z in st[st.index(g['stops'][0]):]]
                    o.append(round(statistics.median(d)) if d and g['stops'].count(z) == 1 else round(g['rt'] * i / max(1, len(g['stops']) - 1)))
                rows[l].append((y['name'], y['every'], g['stops'], o, q))
def real(L, a, b): return sum(1 for st, tm, _ in R[L] if a in st and b in st[st.index(a) + 1:] and IN(tm[st.index(a)]))
def typed(L, a, b): return sum(1 for _, P, st, o, q in rows[L] if a in st and b in st[st.index(a) + 1:] for m in q for d in range((m + o[st.index(a)]) % P, 1440, P) if IN(d))
def busiest(L):
    best = None
    for st, tm, _ in R[L]:
        for a, b in zip(st, st[1:]):
            if a == b: continue
            x, y = real(L, a, b), real(L, b, a); k = (min(x, y), x + y)
            if best is None or k > best[0]: best = (k, a, b, x, y, typed(L, a, b), typed(L, b, a))
    return best
WHY = dict(
 summary=['Run-ons marked "přímý vůz" (`registers/HKK/through.tsv`): 22 with the second trip 12:00-20:00, each in `through-links.tsv`: typed 301 + 421 (5 links), 407 + 451 (2), 423 + 424 (2), the same number going on (402, 417, 460: 5 links); 371 + 408 (6) typed on Náchodsko; two single links dropped. The three joins run every 120, so they add no every-480 line.',
  'Second round, 22 Dec, 22:30, after the independent review (`registers/HKK/2026-12-22/reports/review-trutnovsko.md`) and `briefs/RULINGS.md`: every exact row on its own real road (422, 417, 401 Křenov), 414 as the real round, 406 by Stav, 460 to the railway station, 401, 413 and 301 as one line each (3 buses less), 404, MHD Trutnov 7 and MHD Dvůr Králové 2 exact, 403 by Janské Lázně and 407 every hour (1 bus more each). Buses 83 → 82.',
  'Third round, 22:40, after the confirm report: 457 on a card of its own (1 bus), 975 back by Bukovina u Čisté and the Martinice railway station, four sentences. Buses 82 → 83. After it: Smiřice, Trotina on 410, and one sentence on 301 under To check.',
  '23 Dec, 0:30, after the mended `settle_check.py` and `far_check.py` (`registers/PLK`): 423 runs on to Tmavý Důl every two hours again (1 bus more), three real trips named on 410 and 460. Buses 83 → 84.',
  '23 Dec, 1:00: the coach 330801 is left out (last recorded on 26 August 2021, 3 records in all; `kb/rules/bus-sheets.md`: no record for a year or more). Its card and 2 buses are gone, no other value changed. Buses 84 → 82.',
  'The draft joins without a mark went apart: 453 + 410 (Pec 13:08 → 13:18, 15:08 → 15:18), 403 + 453 (Malá Úpa, 4 to 20 minutes), 452 + 413 (Vrchlabí 15:47 → 15:50, once), MHD Trutnov 1 + 5 (1 minute, three times, three places). Apart they need no more buses than joined with every trip typed: 453 + 410 every 120 would take 4 buses for 5, but the three trips of 453 to and from Malá Úpa then need a line of their own (a tie, so apart).',
  'Every licence of every number is read (406, 408 three; 301, 407, 410, 419, 451, 460, 522, 975 two or three). 691422, a second licence of 422 (Úpice – Trutnov), runs only from June 2027.',
  'Season: every licence was read for seven Tuesdays from January to November 2027. Only 169223 differs (16:45 from Pec in January to March and July, August; 17:10 otherwise), and the five Špindlerův Mlýn town and ski lines end in March.'],
 lines={
 '169223': 'Rate of the way back: three coaches to Praha in the afternoon, two from it. 13:17 and 16:15 typed, 16:45 (30 minutes later, winter) left off: with a third pair (the 10:55 from Praha, which would come back at 18:55 as a ghost) 4 buses instead of 2. The 12:40 road with all stops, 178 minutes; the 16:20 takes 153.',
 '169230': 'Once each way, exact.',
 '406': 'Every 120 needs 3 buses as well and gives 4 of 5 trips; every 90 gives 5 or 6 with 3 buses, and its minutes at Nová Paka (:00 / :30) are the real 13:30, 15:00, 18:00. From Jičín on the road of the 12:32 by Úbislavice, Stav (107 minutes, 9 to turn): Stav has 8 for 5. Nová Paka – Jičín needs 9 out and 8 back: three exact pairs beside it, also by Stav. Lužany (one real trip) is served by 507.',
 '522': 'Every 60 fits the real :35 and holds the short trips to Miletín. Lanžov has stops of its own: the hourly line alternates (two lines every 120, 1 bus each), which costs no bus; each line goes by Lanžov one way, so that both real Lanžov trips are typed (12:30 as 12:35 from Dvůr Králové, 14:35 exact from Hořice). The straight road has 4 departures for 5 real ones from Dvůr Králové and 4 for 4 from Hořice. Turns 9 to 17 minutes. Lanžov on its real minutes beside an hourly line: 3 buses.',
 '408': 'Three trips each way go on as 371 and 371 as 408: typed on Náchodsko (every 120, Trutnov :38 in even hours, which also covers the 18:35 to Horní Vernéřovice). Read in its schedule on 22 Dec 21:25. Left for this page: the Jívka factory trip, exact.',
 '301': 'Real 8 from Trutnov to Úpice, 6 back. One trip each way runs through to Náchod and needs 2 buses whether once in 480 or every 120. Every 120 they also have the time for the short round Náchod – Červený Kostelec between (Náchod 15:58 → 16:05, 16:25 → 16:35, 16:55 → 17:05, all real minutes): one line of four rows, 2 buses (apart 3), turns 7 to 10 minutes. In the hours between 301 + 421 (Trutnov :35, exact 15:35; Maršov :31, exact 12:31 and 16:31), 1 bus. 300 (Náchodsko) runs hourly on the same road Úpice – Náchod at the other half hour. Dropped: 301 14:15 → 422 14:43 (one link, would need a third line from Trutnov) and 300 18:55 → 301 19:00 (one link).',
 '421': 'Only Úpice – Maršov u Úpice, garáž is ours: 642421/9, 11, 15 out and 10, 48, 16 back (3 / 3), typed 4 / 4 as 301 + 421. The rest is on Náchodsko (421 and 421 Světlá, together hourly at :35 / :37), its 18:37 by Maršov included.',
 '422': 'Two rounds, exact, four rows: back at 14:17 through Radeč (its only bus there), at 15:09 through Maršov.',
 '423': 'Malé Svatoňovice :05 and Úpice :38 hourly is what 423 and 424 give together (7 / 7). In odd hours the bus goes on to Odolov and Tmavý Důl, exact at Úpice 13:38, 15:38, 17:38 and at Malé Svatoňovice 15:05, 17:05, 19:05 back; in even hours it turns at Malé Svatoňovice. Two lines every 120, 1 bus each; one hourly line to Malé Svatoňovice took 1 bus, but Úpice and Batňovice had no straight bus to Petrovice, Strážkovice, Odolov and Tmavý Důl (3 real). The real wait of 12 to 15 minutes at Malé Svatoňovice is left out (29 minutes for 41 and 44). The round Tmavý Důl 14:19 → 15:32 with its two marked run-ons is one Simutrans line, every 120. Velké Svatoňovice, pomník has 3 direct buses to Úpice for 4 real ones; Velké Svatoňovice, Valy has the hourly 423.',
 '424': 'What the round leaves: 12:33 and 15:33 out, 13:06 and 16:00 back, exact, and a third pair for the 17:42 round (Úpice 17:30, Bohuslavice 18:00).',
 '451': 'Runs with 407 (two marked run-ons 12:00-20:00, one more at 20:49). Dvůr Králové – Jaroměř 4 / 4 for 3 / 2 real. The 12:50 Hradec Králové – Vrchlabí (left Vrchlabí 5:32) is a bus going home: Hradec Králové – Dvůr Králové 7 out, 3 back with 410.',
 '975': 'Every 120 with 2 buses. The road by Souvrať has the 15:33 back only, Horní Brusnice the 13:38 and 17:33: two lines every 240, 1 bus each, keep both without a bus more. The 975 back has the stops of the 17:33 (Studenec, u Trojice and Bukovina u Čisté) with the Martinice railway station put in as on the 5:36, 78 minutes for 76; no other line on the pages serves that station.',
 '690101': 'Two each way, exact, 3 buses.', '690102': 'Two each way, exact, 3 buses; the way to Praha is in the morning, so it shows again at 14:55 and 17:55 (no other way with two coaches).',
 '400': 'Every 60 with 2 buses, split by road, because each road has stops of its own: each bus out by one road and back by the other. The real 13:33 to 16:37 do the same; the 16:30 and 18:30 from Trutnov and the 12:37 and 18:37 from Vrchlabí go through the town, so the 18:30 has its town stops an hour from a slot.',
 '401': 'Real minutes: buses that arrive through Poříčí at :27 leave the other way round at :33, those that arrive at :48 leave at :13. So one line every 120 with four rows and 3 buses (three lines took 4): turns of 6 and 25 minutes with the usual 74 and 75 minutes; the 12:13 really takes 79 minutes and would have 1 minute (the real one leaves at 13:38). The way round by Babí alternates Královec / Lampertice, exact but 18:45. Křenov: the two real rounds, four rows, exact: the second out by Lampertice to Bernartice, náměstí. Lampertice → Bernartice 5 for 6 (the sixth is the 11:33 from Trutnov, there after 12:00), Královec 5 for 5. Left off: 15:07 Žacléř – Trutnov by Královec, then straight to Trutnov, not by Poříčí; Žacléř → Trutnov 14 real, 16 typed. It could be a fifth row of 401 Křenov without a bus; left named, because no village gets thinner.',
 '402': 'Four each way. Every 120 and every 90 both take 1 bus; every 90 keeps 14:30, 16:05 and 17:35. All to Pilníkov, the end of two of the four; the two that turn at Horní Staré Buky are 11 minutes shorter.',
 '403': 'Three out, two back (the third bus goes on as 453, 16:21, everyone changes): exact, on the road by Janské Lázně of the 14:55 and 17:15, 2 buses. On the road of the 12:50 with a bent 17:55 it would be 1 bus, but nobody could ride from Janské Lázně, kolonáda to Malá Úpa. The 15:20 from Malá Úpa is the way back of the third bus.',
 '404': 'Two real runs of its own from Trutnov (13:50 to Pec, 19:15), two short ones from Svoboda (12:48, 16:48), back 13:05 (to Svoboda) and 16:55: exact, three pairs, 1 bus. The 13:50 to Pec is the slot 13:50 of 410, which leaves out Dolní Staré Město and Kalná Voda: Kalná Voda → Horní Maršov 3 for 4.',
 '407': 'Trutnov – Dvůr Králové 5 / 6 real, typed 8 / 8, every hour: 407 + 451 every 120 (13:35, 15:35 and Jaroměř 15:25 exact) and 407 alone every 120 in the other hours (14:35, 18:45; 12:40, 14:43, 16:43). 4 buses; every 240 alone it was 1 bus less, but the 14:43 from Dvůr Králové had nothing within 50 minutes.',
 '410': 'To Pec two real trips each way and one more back; through to Trutnov four out and three back. Every 120 all the way, 3 buses; it takes in 404 13:50 (Trutnov – Pec), 410 18:03 on to Svoboda and 18:15 Trutnov – Dvůr Králové. Left off as buses going home: 13:40 and 16:55 from Hradec Králové. The short line is exact. Towards Hradec Králové 410 also stops at Smiřice, Trotina, 2 minutes after Holohlavy, where really only 306 stops twice (6:08, 7:14): 150 minutes for 149, 39 minutes left at Hradec Králové before, 38 now.',
 '413': 'Every 120 exact, and the short trips to Hostinné in the hours between: one line of four rows, 2 buses (apart 3), turns 14, 33, 5 and 3 minutes. Vrchlabí – Hostinné 8 / 8 for 7 / 6 real with 451. Hostinné at :15, not at the real 15:45, saves a bus and stands for the 14:10 of 451. 18:35 by Dolní Dvůr: 454 passes at 18:35.',
 '419': 'Four out, three back. Every 90 keeps 14:33, 16:05, 17:35 and 14:55, 16:25, 1 bus; all to Kladruby.',
 '452': 'Two and one, exact. The real way back of the second is 413 15:50, which the short row of 413 types; here an extra 16:05.',
 '453': 'Vrchlabí and Malá Úpa exact. A line that turns at Pec needs 2 buses too and stands there 103 minutes; on to Malá Úpa it stands 45. Malá Úpa: 4 of 453 and 3 of 403 each way for 4 / 4 real. The Svoboda shorts (14:42, 19:23; 14:01) are a peak bus: 6 / 5 real between Vrchlabí and Svoboda. The start of the 14:10 at Špindlerův Mlýn (13:40) is left off: from there to Vrchlabí 405 has four, 530 one, 169230 one trip.',
 '454': 'Five each way and 413 18:35: every 60 and every 90 take 1 bus, every 60 keeps 12:35, 13:35, 14:35, 15:40, 18:35.',
 '455': 'Four and three. Every 120 to Zadní Ždírnice, 1 bus; exact with the real ends (Zadní Ždírnice and Dolní Kalná apart) 2.',
 '456': 'Three rounds, exact.',
 '460': 'Rudník every 60 to and from the Hostinné railway station, as the 12:43, 16:43, 18:43 and the 16:02, 19:02 really run; at the bus station :45, exact but the 13:33 (AKWEL). Back always by AKWEL: 5 minutes more, the same bus, two rows instead of four. The shift trips 13:33, 14:17 and 14:30 exact. Čermná every 90 keeps 13:16, 14:45, 16:06 and 15:08 with 1 bus. 15:23 – 15:50 by Lázně Fořt on to Vrchlabí in one row, back the real 20:40.',
 '414': 'The real afternoon of the one bus, every 240, five rows with one value each: 12:35 round by Verdek first, 13:38 and 15:38 round by Kocbeře first, 14:39 / 15:07 Starobucké Debrné and back; turns 16, 14, 1 (real), 5 and 10 minutes. Verdek → Nemojov 6 for 6 with 413 (the 451 of 12:50 is going home), Kocbeře → Vítězná 6 for 6, back 4 for 4. One row over the limit, by the coordinator.',
 '415': 'Two and three rounds in the two directions by one bus: every 180 each, 14:20 and 15:20 exact.',
 '417': 'The two real rounds, exact, each row on its own real road (four rows, 1 bus; the 1-minute turns at Libotov are marked run-ons). The 16:00 (by Malý Libotov and Libotov to Dubenec) is a bus going home: three out, two back. Dvůr Králové → Dubenec 6 for 7 with 107, Libotov → Hřibojedy → Dubenec 1 for 2.',
 '457': 'The one real round a day, exact, 1 bus: Nová Paka 6:00 by Borovnička 6:19 / 6:20 to Pecka 6:40, Pecka 15:30 by Borovnička 15:47 / 15:55 to Nová Paka 16:15. The road Pecka – Borovnice has no other line on any page, and no other bus goes straight from Borovnička to Nová Paka. The two trip numbers of each way are one run of the same number.',
 '462': 'Two and one, exact, 2 buses that meet on the road. The 16:45 is typed through to Dvůr Králové.',
 '695211': 'Every 20 both ways: 16 from Horní Staré Město and 19 back in reality; every 30 would leave three back without a bus. 3 buses.',
 '695212': 'Every 120 keeps 13:30, 17:25, 14:04 and 18:13 (at the průmyslová zóna).', '695213': 'Left out as a line: its one afternoon loop, 17:10, is a slot of MHD Trutnov 7.',
 '695214': 'Exact every 60 to Lhota. Petříkovická has MHD Trutnov 1 every 20.',
 '695215': 'The real pieces are linked to lines 1 and 6 by 1-minute turns without a mark: everyone changes. Two whole trips each way on the roads of the 7:03 and the 7:16 serve every stop of the line, two rows.',
 '695216': 'Every 60, 1 bus, for 8 / 8 bunched trips on the road of MHD Trutnov 1.', '695217': 'The four real loops, exact, and at 17:10 the loop of line 3 (all its stops, on the longer road of 7).',
 '695481': 'The real pattern is every 40 from 14:03 (14:40, 15:23, 16:03 …) with changing ends; every bus to Strž.', '695482': 'The three real loops from Žireč exact; 13:03, 17:04 and 17:49 hold the real pieces: 13:35 bus station – Žireč, 17:14 from 17. listopadu round to Žireč, 17:49 Žireč – bus station. 1 bus.',
 '695901': 'Every 45 keeps 12:45, 13:30, 14:15, 15:45, 16:25.', '695902': 'Every 60 keeps 12:50, 13:55, 14:55, 13:20, 14:25, 15:30.', '696001': 'Exact, every 60.', '696002': 'Left out: two morning trips.', '696003': 'The real 75 minutes do not divide the day; every 80, at most 10 minutes off.',
 '696480': 'No repeating minute, two buses. To odbočka Strážné every 90 (five trips each way), 13:30, 18:00, 14:00 and 18:30 exact; Herlíkovice twice each way (Berlín, Valteřická) and Střelnice once, exact, both with stops of their own. 8 / 8 for 7 / 7 real.'},
 checks=['`simplify_check.py` (against the draft): LIMIT 0 (its limit is about every-480 lines; 414 every 240 has five rows), SWITCH 3, all marked run-ons, THIN 417 (4 slots for 6 trip numbers: the 12:05 and the 12:50 are one run, the 16:00 is going home). STOPS lists 16: Mladá Boleslav, Sobotka, Jičín, Lidické náměstí, Městec Králové, Nový Bydžov (405 and 425, other pages), Lužany (2) and Úlibice, hostinec (507), Velké Svatoňovice, Horní Valy (on the round; the tool skips rows without a time) and names that are only spelled differently now.',
  '`places_check.py`: no settlement of this page without a line. Two stops: Dvůr Králové, Raisova garáže (one trip, 6:55) and Kuks, parkoviště (one trip each way), both with a reason. The Martinice railway station is on 975 now.',
  '`far_check.py --min 45` over the five pages: nothing of 457 and 975 any more. What is left of this page is named on the cards (400 18:30, 401 15:07, 406 14:30, 414 16:38, 421 at Maršov, 424 12:33) or a bus going home (410 13:40, 455 17:35), left Trutnov or Pec before 12:00, or is the tool, which reads the parts of 423 + 424 apart.',
  '`thin_both.py`: 408 and 421 (typed on Náchodsko); 695214 at Petříkovická (MHD Trutnov 1 every 20).',
  '`oneway_check.py`: what is left is named on the lines above: buses going home from Hradec Králové (3) and Dvůr Králové (417 16:00), Velké Svatoňovice, pomník 3 for 5, trips that left before 12:00, and single roads inside towns.',
  '`village_check.py` over the four regional pages: no village.',
  '`spacing_check.py` with Náchodsko, Hradecko · Jičínsko and Rychnovsko: no pair of this page. By hand (rings and joined lines): Trutnov – Dvůr Králové 410 at :10 and :18, 407 at :35; back 410 at :12 and :15, 407 at :43 and :49; Trutnov – Úpice :35 / :40 in turn, 300 at :05; Úpice – Trutnov 301 :50 and :01, 300 :31; 401 against 400 as in reality (:33 / :30).',
  '`double_check.py`: four pairs, one to four doubled minutes each, at an every-60 to every-120 line with a town line or a coach; no real trip is lost by them.',
  'One bus followed round every changed line: the smallest turns are 1 minute where the real bus does it (417 at Libotov, 414 at Starobucké Debrné, 404 at Janské Lázně), 2 on 422, 3 on 413 and MHD Dvůr Králové 2, 6 on 401, 7 on 301.',
  '`branch_check.py` and `path_check.py`: 8 slots of interval lines whose real trip takes another road, named on the cards. `step4`: 36 of 134 rows with a slot without a real bus in their two hours, the price of the plain intervals.'])
out = []; W = out.append
nb, na = sum(y['need'] for L, x in B.items() for y in x['sim']), sum(y['need'] for x in S.values() for y in x['sim'])
rb, ra = (sum(not g['untimed'] for x in Z.values() for y in x['sim'] for g in y['legs']) for Z in (B, S))
e4 = lambda Z: sum(y['every'] == 480 for x in Z.values() for y in x['sim'])
W('# Method check, Trutnovsko, 22 Dec 2026\n'); W('Timetable: export of 22 Dec 2026, Tue 12 Jan 2027 (every licence of a number; 10 numbers have two or three). Rules: `kb/rules/bus-sheets.md` "Simplified cards", `registers/HKK/briefs/BRIEF.md`. Draft = `_snapshots/hkk-2026-12-22/trutnovsko` (12 Dec).\n')
W('## Summary\n'); W(f'- Simutrans lines {sum(len(x["sim"]) for x in B.values())} → {sum(len(x["sim"]) for x in S.values())}, timed rows {rb} → {ra}, every-480 lines {e4(B)} → {e4(S)}, buses {nb} → {na}. The draft held 425 and 405 too (8 buses, 2 lines), and not 408 to Adršpach.')
for z in WHY['summary']: W('- ' + z)
W('\n## Busiest stretch of every line\n'); W('Departures 12:00-20:00 on the stretch, each way (there / back), all Simutrans lines that run the number together.\n'); W('| Line | Stretch | Real | Typed | Simutrans lines | Buses draft → now |'); W('|---|---|---|---|---|---|')
for L in T:
    k = busiest(L)
    if not k: continue
    nm = '; '.join(f"{y['name']} e{y['every']}" for y in S.get(L, dict(sim=[]))['sim']) or '–'
    W(f"| {L} | {sh(k[1])} – {sh(k[2])} | {k[3]} / {k[4]} | {k[5]} / {k[6]} | {nm} | {sum(y['need'] for y in B.get(L, dict(sim=[]))['sim'])} → {sum(y['need'] for y in S.get(L, dict(sim=[]))['sim'])} |")
W('\n## Line by line\n')
for L in T:
    W(f'### {L}\n'); W(WHY['lines'].get(L, '') + '\n')
    if L in B and B[L]['sim']: W('- Draft: ' + '; '.join(f"{y['name']} (every {y['every']}, {sum(not g['untimed'] for g in y['legs'])} rows, {y['need']} b)" for y in B[L]['sim']) + '.')
    for y in S.get(L, dict(sim=[]))['sim']:
        W(f"- **{y['name']}**, every {y['every']}, {y['need']} bus{'es' if y['need'] > 1 else ''}: " + '; '.join(f"{sh(g['fr'])} → {sh(g['to'])} " + ('without a time' + (', empty' if g['note'].startswith('empty') else f", as {g['lines'][0]}") if g['untimed'] else ' '.join(hm(m) for m in range(720, 1200) if m % y['every'] in g['real']) + ' (typed ' + ' '.join(map(str, g['set'])) + ')') + f", {g['rt']} min" for g in y['legs']) + '.')
    a = [f"{hm(t['dep'])} {sh(st[0]).split(', ')[-1]} → {sh(st[-1]).split(', ')[-1]}" for st, tm, t in R[L] if IN(t['dep'])]
    W(f'- Real trips that leave 12:00-20:00 ({len(a)}): ' + '; '.join(a) + '.\n')
W('## Checks\n')
for z in WHY['checks']: W('- ' + z)
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(out), 'lines')
