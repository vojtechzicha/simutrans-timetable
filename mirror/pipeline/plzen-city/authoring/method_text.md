The pairs that wait longer, with the reason: Hokejová hala → Zadní Skvrňany and Hodonínská → Ke Kovářce are the straight 24 and the 25 by Radčice (24 always by Radčice, 25 always straight here); U Práce → Náměstí Republiky and Mrakodrap → Goethova are depot runs; Nová Hospoda ↔ U Nové Hospody has 15 every 40 minutes and the four 17s for 2.6 uneven real trips an hour;
Goldscheiderova and Škoda VIII. brána have three real 32s from 14:00 to 16:00 and one an hour later; Koterov → Barvínková is only the straight way (every second 22 goes by U Přivaděče); Malvíny has five uneven 22s in two hours against every 30; Letkov, Zruč-Senec, Podhájí and Třemošná: single trips at their real times, so the measure (60 at most) says nothing.

## One line for two ends, or two lines

PMDP's feed has no vehicle duties and no run-on marks, so a join is a *switching* one. Decided by the turns of the timetable, by the number of duties logged on 18 Sep 2026 (seznam-autobusu.cz, `../plzen-trolleybus/data/derived/vypravenost_2026-09-18.json`, `../plzen/…`) and by the vehicles each form needs; a tie goes apart unless the timetable itself shows that the vehicles change ends.

| Line | Evidence | One line | Apart | Decision |
|---|---|---|---|---|
| 4 Univerzita / Bory at Košutka | A tram leaves every 3 minutes, 3 to 5 after another came in from either end; first in, first out gives 31 + 28 changes of end against 12 + 11 stays (14:00–19:00). Map, 22 Dec 23:31: tram 336 from Univerzita → 23:37 to Bory. | 19 | 10 + 10 with 3 minutes to turn (9 + 9 with 2) | One line, Košutka twice |
| 10 Čechurov / Černice at Tylova | From 14:08 to 17:08 one leaves in the very minute one comes in: the real trolleybuses go straight on (6 duties logged, 7 needed with a wait). Čechurov lies on the road to Černice. | 5 with four rows every 24; Černice then has 5 in two hours for really 6 | 5 with every one to Černice, two rows every 12 | Every one to Černice (coordinator, review): never thinner, two rows |
| 11 Křimice / Malesice at Ústřední hřbitov | 6 minutes at Ústřední hřbitov, always on to the other end. | 5 | 3 + 3 | One line |
| 22 Malvíny / Škoda VIII. brána at Koterov | First in, first out (5–6 minutes): 6 + 6 changes, 3 stays from 13:00 to 19:00. | 5 | 3 + 3 | One line |
| 28 Bukovec / Papírna Bukovec at CAN Husova | 7 minutes, 9 + 9 changes, 2 stays. | 5 | 3 + 3 | One line |
| 15 Borská pole / Nová Hospoda at Lobzy | They mix (5 of 6 go to Borská pole), they do not alternate; one line would need a row for every departure of the hour (12 rows) and save one trolleybus. | 8 | 7 + 2 | Two lines |
| 13, 14 | One pair of ends in the peak. | – | – | – |
| 30 Bory / Borská pole at Sídliště Košutka | Two rows every 15 minutes to each end need no more buses than the four rows of 15:30–17:30. | – | 7 + 8 | Two lines |
| 41 CAN Husova / Křimice at Vinice | Buses wait 12–20 minutes at Vinice, two or three at a time, so the timetable does not show who goes where; three of four go to CAN Husova. | – | 6 + 3 | Two lines |
| 26 Lhota / Nová Ves, and 42, at Bory | A bus comes in and leaves every 10 minutes. 42 had no duty of its own on 18 Sep, 26 had five, just what both lines need together: probably one pool. | 5 (eight rows) | 2 + 1 + 2 | Three plain lines; one sentence on 26 |
| 33 + 40 at both ends | No duty of 40 has been logged since 1 Sep 2026; 33 has ten, what both need, so the buses change between the numbers. Which way a bus goes on is open: at Hlavní nádraží first in, first out changes the number every time (7–9 minutes), at Sídliště Košutka it does not (11 and 14 minutes), but 4 and 6 minutes would be enough to change there too. | 4 + 4 (out as one, back as the other) at the real minutes | 5 + 4 at the real minutes; 4 + 4 only with 33 leaving Sídliště Košutka 3 minutes off (:14 for :02 / :17) all afternoon | Two pairs of two rows: they save a bus at the real minutes |
| 24 straight / by Radčice, 25 straight / by Radčice at Bory and Bolevec | One way both kinds alternate. | 3 (four rows) | 3 + 3 for 24 and 25 with one road each | One road each: 24 by Radčice, 25 straight |
| 32 Škoda VIII. brána / Bory at NC Černice | The hourly bus from Škoda VIII. brána closes its round in 60 minutes alone. | 3 | 2 + 1 | A tie, two plain lines |
| 51 by Sedlec / straight | Really three and three. | 1 with a turn of one minute | – | All by Sedlec, two rows |
| 34 with 58 at Okounová, 21 + 36 + 26 + 39 at Bory | Shared terminus, nothing in the timetable ties them. | – | – | Apart |

`scripts/07_turns.py [date] --from 13:00 --to 18:00 [--line 33,40] [--types]` reads the turns from the map log (trip ids looked up in the whole feed, so the holiday days work too).

## Hand decisions, line by line

- **Windows.** The rule's window for every line, with these by hand: 15 Nová Hospoda 13:30–18:00 and 32 Škoda VIII. brána 13:30–16:30 (branches with one or two trips an hour); 33 + 40 together (33 alone is densest from 13:00 to 15:00, when 40 does not run yet: 13 buses from Nemocnice Lochotín to the centre for 8 typed, under To check); 17 its afternoon trips; 18 14:00–18:00
  (the two pairs of 13:22 / 13:30 and 14:08 / 14:18 are the shift change, then it is hourly); 31 15:00–17:00 (hourly; 14:45 and 15:30 fall into one window by chance); 56, 58, 23, 12 Letkov and 22 Jasmínová the hours of their trips.
- **Every 5 and every 6 minutes.** 12 (23 and 21 real departures in two hours), 16 (22 and 21) and 41 (22 and 22) have a real headway of 5.5 minutes. Every 5 gives 24, every 6 gives 20: the nearest interval that is not thinner is 5. Under To check with the other form (11, 11 and 7 vehicles instead of 13, 13 and 9).
- **1, 2**: 1 at its exact peak minutes. 2 from Skvrňany at :02 (mod 5), its real minute from 15:22 to 16:22; it is at Hlavní nádraží at :04, 3 minutes after 1 and 2 before the next. From Světovar at :03, its real minute from 14:43 to 15:43. Turns 3 minutes at both ends. Towards the centre 2 is at Hlavní nádraží 1 minute after 1, as really from 14:52 to 15:52 (before that in the same minute, from 15:58 on 2 to 3 minutes after it); towards Světovar 3 minutes after it, really 2 until 15:33, then 3.
- **10 and 13** share the road U Radbuzy – Černice: 13 every 12 minutes at its real minutes, 10 between them. Tylova real :08 (mod 12), every real departure from 14:08 to 17:08 exactly; Černice :06, 2 minutes before the real :08, so that there are 2 minutes at Tylova. 23 + 11 + 24 + 2 = 60, 5 trolleybuses. The wait is 2.4 to 2.8 minutes from Slovany to Čechurov (really 2.4 to 2.5) and 2.5 to 2.7 from there to Černice (really 3.7). From 15:00 to 17:00 Černice has 20 of both lines for really 16.
- **Turns of 0 or 1 minute in the timetable** (Areál FN, Bílá Hora, Litice, Sídliště Litice, Pařížská, Tylova, Bolevec for 25, Hradiště, Okounová on NC Karlovarská): the vehicle goes straight on, usually through a loop. Typed 1 or 2 minutes later than really (at Tylova the trolleybus comes in 2 minutes earlier), so that it can keep its time; that costs no vehicle. Evidence for the short turns: duties logged on 18 Sep (49 two, 20 three, 21 two, 14 two), fewer than a wait at both ends would need.
- **12 Letkov, 22 Jasmínová, 23, 56, 58**: every 480, two rows each, one vehicle each, because stops of theirs have no other line of the page (Letkov, V Podlesí; K Bukové also has the regional 336, on the Plzeň-sever page; Jasmínová; Chválenická, and with 32 Podhájí, Kruhová and Nad Úhlavou; Vochov to Město Touškov; Třemošná, Pod Luhovou to U Kondrů). 12 Letkov: 13:40 for the real 13:47 and 14:18 for 14:15, so one trolleybus does both rounds.
  56: 12:48 and 13:25 for 12:50 and 13:35, so one bus does all four rounds. 58: exact; the third way back has no real bus.
- **15**: Borská pole every 10 (11 real trips each way from 14:00 to 16:00, 12 typed), Nová Hospoda every 40, in the gaps: 9 each way from 13:00 to 19:00, really 9 from Lobzy or Hlavní nádraží and 8 back. From Lobzy that is about one an hour more than really (15:00–17:00: 15 for 13), from Hlavní nádraží to Borská pole and back one an hour fewer from 14:00 to 16:00 (15 for 17 each way). The short trips Hlavní nádraží – Borská pole (six out, five back from 13:00 to 19:00) are no branch: from 15:00 to 17:59 there are two out and none back.
- **17**: shift trips, so exact, every 480: Doubravka 13:11, 13:39, 15:20 and 17:12, Nová Hospoda 14:06, 14:18, 16:10 and 18:07 (really only to Hlavní nádraží, then to the depot), 2 trolleybuses. Left out: from Nová Hospoda 13:30 and 14:11 (both ends need the same number; 16 and 15 leave Doubravka's road and Borská pole within 10 minutes) and the 12:57 from Hlavní nádraží. 15 and 16 have its stops. From Nová Hospoda 15 and 17 together leave 11 times from 13:00 to 18:00, really 13.
- **18**: rows at the hourly minutes, :30 and :05.
- **22**: at Koterov within 7 minutes of every real departure from 14:11 to 17:12, 13 typed for 13 real; in its densest two hours (14:10–16:10) 8 for 10, under To check. Of the 10, four go to Škoda VIII. brána (14:26, 15:05, 15:43 and 16:09); the table of rows counts only the 14:26 there, because it alone goes by U Přivaděče. Malvíny at :18 / :48 is up to 15 minutes from the real 15:06, 15:33, 16:08 and 16:35; at :05 / :35 the line would need 6 trolleybuses. The way by U Přivaděče (14:26, 15:26 and 16:26, the stop has no other afternoon service) is taken by every trip to Škoda VIII. brána.
- **24, 25**: from 13:00 to 19:00 Náves Radčice – Ke Kovářce has 24s and 25s: really 11 towards Bolevec and 9 back, typed 12 and 12. 24 starts at :17, 25 at :07, as from 15:07 to 15:47.
- **26 / 42**: Bory a bus every 10 minutes from 14:00 to 15:50, as typed. Lhota 42 at :12 for the real :14: 2 buses instead of 3.
- **30**: at Bory towards Košutka a bus every 7 to 8 minutes from 14:01 to 17:55, every second one by NC Úněšovská, exactly as typed (from Borská pole 8 for 12 from 14:10 to 16:10, under To check); only the starting point changes (from 13:29 to 15:16 Borská pole, later Bory for three of four). Four an hour from Borská pole is the mean of 13:00–19:00 (23 from it, 18 to it; typed 24 each way).
- **32**: at Bory and at NC Černice every 20 minutes, one an hour from and to Škoda VIII. brána. The way by Podhájí (eight trips a day, one after 13:00) is on 23.
- **33, 40**: every 15 as from 14:40 to 16:40, all four rows at the real minutes: 33 leaves Sídliště Košutka at :02, :17, :32 and :47 from 14:47 to 16:32. 25 + 4 + 22 + 9 = 60 and 22 + 6 + 25 + 7 = 60.
- **35**: every 30, a connection with 11 at Malesice (11 comes in at :28 and :58, 35 leaves at :34 and :04).
- **36**: ends at 14:58, so its hours are 13:00–15:00. In the gaps of 21. **38**: really every 15 until 14:43 (with turns of one minute), then every 30; 6 trips in two hours, so every 20. **39**: one round, every 30 as until 15:56.
- **440070 NC Karlovarská**: DOREZA's shopping bus, one bus, three rows every 120 minutes.

## Left out

- **19, 37, 48**: one or two trips a day, every stop on another line. **N1, N2, N3, N7**: night lines; Sladová and U Světovaru are stops of N2 only. **43** has no trip on 12 January and its licence ended on 31 Dec 2026, as that of **111** (445111, CAN – NC Studentská, not in PMDP's feed); **50, N4, N5, N6, N11, N12** run at weekends and on holidays.
- Named on the cards and not typed: trips to and from the depots (Karlov, Cínová, Zátiší, Vozovna Slovany), the short trips of 11, 12, 13, 14, 15, 20, 22, 24, 25, 26, 27, 28, 29, 30, 33, 34, 40, 41 and 51, three 17s, the 51s that go straight. Every trip of 12:00–20:00 between other ends than those typed is named with its minute or its hours.

## Trolleybuses without a wire

From the September reading of the overhead wire (OpenStreetMap, stops more than 60 m from a wire): 11 beyond CAN Husova, 12 beyond Božkov, 13 beyond U Staré Kovárny, 22 from Vodárna to Koterov (Jasmínová too), 49 beyond U Práce. 26 Tr 565–582, all 26 TrNU and all 27 TrNU have a battery: the numbers 565 to 626. Needed on these lines: 5 + 1 + 7 + 6 + 2 = 21 of 62.

## Stop names

The end of 56 is "Město Touškov, centrum" since 4 January 2027 (`registers/PLK/2026-12-22/works_2027.md`; the feed still has "Město Touškov"), as on the regional page. PMDP writes its stops without the town. Three names were mended in `authoring/set_config.py` ("Plzeň, Plzeňka", "Plzeň, Náměstí Generála Píky", "Plzeň, Náměstí Českých bratří"). Out of town the names equal those of the regional pages (Třemošná, Zruč-Senec, Starý Plzenec, Vochov, Kozolupy). "Plzeň, Orlík" and "Třemošná, Orlík" are two stops, 750 m apart. "CAN Husova", "CAN Tylova", "NC Černice" and "Areál FN" are the names on PMDP's signs; "Nová Ves [PJ]" is the village by Lhota.

## Works and changes of January 2027

From `registers/PLK/2026-12-22/works_2027.md`, part 2: the feed holds the changes of 4 January (line 48 on school days, tram 4 from Košutka 14:07, 14:10 and 14:13). Letkov, Plzeňská street: closed to about 30 June 2027, 12 typed as it runs (the feed has no other road for it). Slovanská alej: only stop posts move (22, 29, 30, 51 at Slovany towards Světovar). No tram closure is published for January.

## Not settled

- The turns 33 / 40 and 26 / 42 and at Vinice (41): when this was written the map log held only the night from 22 to 23 Dec. After the afternoon of 23 Dec: `python3 -I -X utf8 scripts/07_turns.py 2026-12-23 --from 13:00 --to 18:00 --line 33,40` (and 26,42; 41; 4; 10).
- The duties of 18 Sep 2026 belong to the September timetable; as far as the September sheet shows them, the minutes of 10, 11, 28, 33, 40 and 49 around 16:00 are the same; the others were not compared.
