# Method check, Jihlava (city page), 22 Dec 2026

The record of the design in `authoring/set_lines.py`; it replaces `method-check-2026-12-12.md`. Timetable: CIS JŘ bus and city-transport exports of 22 Dec 2026, trips of Tue 12 Jan 2027, the 21 licences of `scope.json`. Rules: `kb/rules/city-fleet-sheets.md` (own busiest two hours of 13:00–18:00, 15:00–17:00 where that is within one departure; every terminus a loop, typed = (real − 61) mod the interval) and the brief `registers/VYS/briefs/BRIEF.md`. Written by `authoring/write_method_check.py`; it stops when a card and the output differ.

## Totals

| | 12 Dec draft | now |
|---|---|---|
| Simutrans lines | 23 | 21 |
| Rows with a time | 88 | 44 |
| Lines every 480 | 10 | 2 |
| Vehicles | 39 | 39 |
| of them trolleybuses | 27 | 28 |

Real vehicles from 15:00 to 17:00: at least 31 trolleybuses and 13 buses, runs to and from the depot and the second school-day buses counted in (least number of vehicles that can run the real trips, going on from the stop where they end).

## Every row

Real / typed: departures read at the first stop, or at the reading point of the row where trips start elsewhere.

| Simutrans line | Every | From | To | Real minutes | Typed (Offset, Also at) | Min | Vehicles | Model window real / typed | 12:00–20:00 real / typed |
|---|---|---|---|---|---|---|---|---|---|
| A | 15 | Dopravní podnik | Hlavní nádraží | :12 :27 :42 :57 | 11 | 13 | 3 | 8 / 8 (15:00–17:00) | 30 / 32 |
|  | 15 | Hlavní nádraží | Dopravní podnik | :10 :25 :40 :55 | 9 | 13 |  | 9 / 8 (15:00–17:00) | 37 / 32 |
| B | 30 | Hlavní nádraží | Motorpal hala | :04 :34 | 3 | 31 | 5 | 4 / 4 (15:00–17:00) | 15 / 16 |
|  | 30 | Motorpal hala | Hlavní nádraží | :16 :46 | 15 | 31 |  | 5 / 4 (15:00–17:00) | 16 / 16 |
|  | 30 | Hlavní nádraží | Na Dolech | :19 :49 | 18 | 29 |  | 4 / 4 (15:00–17:00) | 16 / 16 |
|  | 30 | Na Dolech | Hlavní nádraží | :04 :34 | 3 | 28 |  | 4 / 4 (15:00–17:00) | 16 / 16 |
| C | 15 | Horní Kosov | Městské nádraží | :00 :15 :30 :45 | 14 | 27 | 5 | 8 / 8 (15:00–17:00) | 30 / 32 |
|  | 15 | Městské nádraží | Horní Kosov | :09 :24 :39 :54 | 8 | 26 |  | 8 / 8 (15:00–17:00) | 30 / 32 |
| D | 60 | Poliklinika | Hlavní nádraží | :27 | 26 | 24 | 1 | 2 / 2 (13:00–15:00) | 5 / 8 |
|  | 60 | Hlavní nádraží | Poliklinika | :00 | 59 | 27 |  | 2 / 2 (13:00–15:00) | 6 / 8 |
| D Březinova konečná | 60 | Poliklinika | Březinova konečná | :57 | 56 | 19 | 1 | 2 / 2 (15:00–17:00) | 5 / 8 |
|  | 60 | Březinova konečná | Poliklinika | :37 | 36 | 20 |  | 2 / 2 (15:00–17:00) | 5 / 8 |
| E | 60 | V Ráji | Motorpal hala | :15 | 14 | 20 | 1 | 2 / 2 (15:00–17:00) | 8 / 8 |
|  | 60 | Motorpal hala | V Ráji | :45 | 44 | 18 |  | 2 / 2 (15:00–17:00) | 7 / 8 |
| E Masarykovo náměstí | 60 | Masarykovo náměstí horní | Motorpal hala | :54 | 53 | 11 | 1 | 2 / 2 (15:00–17:00) | 5 / 8 |
|  | 60 | Motorpal hala | Masarykovo náměstí horní | :15 | 14 | 11 |  | 2 / 2 (15:00–17:00) | 7 / 8 |
| F | 30 | Dopravní podnik | Purmerendská | :05 :35 | 4 | 22 | 2 | 4 / 4 (15:00–17:00) | 15 / 16 |
|  | 30 | Purmerendská | Dopravní podnik | :27 :57 | 26 | 20 |  | 4 / 4 (15:00–17:00) | 15 / 16 |
| G | 20 | Horní Kosov | Antonínův Důl | :02 :22 :42 | 1 | 37 | 4 | 6 / 6 (15:00–17:00) | 19 / 24 |
|  | 20 | Antonínův Důl | Horní Kosov | :03 :23 :43 | 2 | 36 |  | 6 / 6 (15:00–17:00) | 20 / 24 |
| G Kaufland | 20 | Horní Kosov | Kaufland | :12 :32 :52 | 11 | 17 | 2 | 5 / 7 (14:00–16:20) | 8 / 24 |
|  | 20 | Kaufland | Horní Kosov | :12 :32 :52 | 11 | 17 |  | 6 / 7 (14:00–16:20) | 8 / 24 |
| H | 20 | Poliklinika | BOSCH Pávov | :00 :20 :40 | 19 | 24 | 3 | 6 / 6 (15:00–17:00) | 22 / 24 |
|  | 20 | BOSCH Pávov | Poliklinika | :18 :38 :58 | 17 | 22 |  | 6 / 6 (15:00–17:00) | 22 / 24 |
| 2 Smrčenská | 60 | Smrčenská | Velký Beranov, Obec | :50 | 49 | 27 | 1 | 3 / 2 (15:00–17:00) | 5 / 8 |
|  | 60 | Velký Beranov, Obec | Smrčenská | :20 | 19 | 30 |  | 3 / 2 (15:00–17:00) | 5 / 8 |
| 2 Zborná | 60 | Zborná | Malý Beranov | :30 | 29 | 27 | 1 | 3 / 2 (15:00–17:00) | 10 / 8 |
|  | 60 | Malý Beranov | Zborná | :59 | 58 | 29 |  | 2 / 2 (15:00–17:00) | 10 / 8 |
| 12 | 60 | Velký Beranov, Obec | Antonínův Důl | :44 | 43 | 48 | 2 | 4 / 2 (13:00–15:00) | 6 / 8 |
|  | 60 | Antonínův Důl | Velký Beranov, Obec | :49 | 48 | 45 |  | 3 / 2 (13:00–15:00) | 7 / 8 |
| 4 Heroltice | 60 | Masarykovo náměstí horní | Heroltice | :16 | 15 | 28 | 1 | 2 / 2 (15:00–17:00) | 10 / 8 |
|  | 60 | Heroltice | Masarykovo náměstí horní | :46 | 45 | 23 |  | 2 / 2 (15:00–17:00) | 9 / 8 |
| 4 V Ráji | 60 | V Ráji | Henčov | :45 | 44 | 24 | 1 | 2 / 2 (15:00–17:00) | 8 / 8 |
|  | 60 | Henčov | V Ráji | :12 | 11 | 28 |  | 2 / 2 (15:00–17:00) | 7 / 8 |
| 7 | 72 | Masarykovo náměstí dolní | Popice | 12:53 14:05 15:17 16:29 17:41 18:53 | 64 | 18 | 1 | 2 / 2 (15:00–17:00) | 5 / 6 |
|  | 72 | Popice | Masarykovo náměstí dolní | 12:01 13:13 14:25 15:37 16:49 18:01 19:13 | 12 | 18 |  | 2 / 2 (15:00–17:00) | 5 / 7 |
| 8 | 60 | Masarykovo náměstí | Hybrálec | :15 | 14 | 23 | 1 | 2 / 2 (15:00–17:00) | 5 / 8 |
|  | 60 | Hybrálec | Masarykovo náměstí horní | :40 | 39 | 19 |  | 2 / 2 (15:00–17:00) | 5 / 8 |
| 9 | 480 | Masarykovo náměstí dolní | NC AVENTIN | 13:50 15:40 18:10 | 69, 289, 399 | 9 | 1 | 3 / 2 (13:50–15:50) | 4 / 3 |
|  | 480 | NC AVENTIN | Masarykovo náměstí dolní | 14:03 15:50 18:25 | 84, 302, 409 | 10 |  | 2 / 1 (13:50–15:50) | 4 / 3 |
| 10 | 60 | Masarykovo náměstí dolní | Kosov | :25 | 24 | 10 | 1 | 2 / 2 (15:00–17:00) | 8 / 8 |
|  | 60 | Kosov | Masarykovo náměstí dolní | :40 | 39 | 10 |  | 3 / 2 (15:00–17:00) | 8 / 8 |
| 41 | 480 | Dopravní podnik | Swoboda-Stamping | 13:02 | 241 | 34 | 1 | 1 / 1 (13:00–15:00) | 1 / 1 |
|  | 480 | Moravské kovárny | Dopravní podnik | 14:10 | 309 | 35 |  | 1 / 1 (13:00–15:00) | 1 / 1 |

## Shared stretches, all lines together

| From | To | Lines | 15:00–17:00 real / typed | 12:00–20:00 real / typed |
|---|---|---|---|---|
| Horní Kosov | Masarykovo náměstí dolní | G | 17 / 20 | 58 / 80 |
| Masarykovo náměstí horní | Horní Kosov | C | 17 / 20 | 61 / 80 |
| Kaufland | Zadní Bedřichov | G, H, 12 | 13 / 14 | 53 / 56 |
| Zadní Bedřichov | Kaufland | G, H, 12 | 15 / 14 | 53 / 56 |
| Staré Hory | Romana Havelky | E | 4 / 4 | 18 / 16 |
| Kaufland | Staré Hory | E | 4 / 4 | 17 / 16 |
| V Ráji | Masarykovo náměstí dolní | E, 4 | 4 / 4 | 14 / 16 |
| Znojemská ulice | V Ráji | E, 4 | 4 / 4 | 15 / 16 |
| Poliklinika | Vysoká škola polytechnická | D, H | 9 / 10 | 37 / 40 |
| Nemocnice Jihlava | Dům kultury | B, F | 13 / 12 | 48 / 48 |
| Hruškové Dvory | Henčov | 4 | 4 / 4 | 12 / 16 |
| Henčov | Hruškové Dvory | 4 | 2 / 2 | 10 / 8 |
| Swoboda CZ | Hruškové Dvory | 4 | 4 / 4 | 15 / 17 |
| Smrčenská | Kaufland | 2 | 6 / 4 | 15 / 16 |
| Kaufland | Smrčenská | 2 | 6 / 4 | 15 / 16 |

Mean wait over all pairs of neighbouring stops (`scripts/08_waits.py`): 15:00–17:00 real 17.6, typed 14.0 minutes; 13:00–15:00 real 24.8, typed 21.2 minutes; 12:00–20:00 real 29.4, typed 22.1 minutes.

## Running times

Every row has the road and the minutes of one real trip. Slowest real trip on the same road from 12:00 to 18:00 where it is slower than the typed one: E Masarykovo náměstí from Masarykovo náměstí horní 11 → 12; 2 Smrčenská from Smrčenská 27 → 28; 10 from Kosov 10 → 11.

## Timetable files

Compared trip by trip for Tue 12 Jan 2027 (every file valid that day).

- 765002, 765008, 765012, 765109: the file from 1 January 2027 is read. 765008 and 765012 have the same trips as in the file of 14 December. 765002 differs in three runs (9:40 goes on to Helenín, 11:08 is gone, 10:52 from Helenín is new). 765109 differs in twelve: 13:12, 13:52 and 14:12 from Horní Kosov end at Fibichova instead of Chlumova, 12:57 and 13:17 to Horní Kosov start at Masarykovo náměstí dolní, the rest are early or late trips. It is not "almost completely" different.
- 765101: 217 and 536 are the same that day; they differ in one early trip that runs on another day. 765105: 364 and 458 are the same, 169 has three trips a minute later in the middle. 364 is read. 765110: 430, from 17 December, is the newest; the others differ by a minute at Kaufland. None of this touches a typed value.
- 765111 and 765112 have no file valid in January. All their stops are on other lines.
- 17. listopadu street is closed. The stop is listed only in files of 765102, 765108 and 765110 that ended on 31 December, so the January files are the timetable of the closure. Before the closure B and F had the same road with the stop between Vysoká škola polytechnická and Na Hliništi and the same running times (28 and 29, 20 and 22 minutes); H had it only towards Poliklinika.

## Turns

Read from the flow of vehicles at each end over the whole day (arrivals less departures from the first trip on).

- Poliklinika (D, H), Smrčenská (2) and Purmerendská (F): nothing stands there after a departure, so the vehicle that comes in leaves in the same minute. Turn 0 is real, `lay` 0.
- Purmerendská (F): the first one of the day comes at 5:27 and leaves at 5:27, and from then on every one leaves in the minute another comes. In the afternoon, from 13:47 to 17:07, one more may stand there. Typed at the real :27.
- Na Dolech (B): one trolleybus always stands there; at 8:49, 10:49 and 12:34 only the one of 16 minutes earlier can leave. So B has five, not four.
- Hlavní nádraží (A): from 5:01 on one trolleybus stands there between two departures. Turns of 0 minutes may happen in the morning peak, but the usual one is 15 minutes, so A has three, not the two of the draft.
- Kosov (10): the real turn is 1 minute nearly always (16:30 to 16:31, 17:34 to 17:35), 5 at 15:35 to 15:40.
- 9 at NC AVENTIN and Zborná / Malý Beranov on 2: 1 minute (15:49 to 15:50, a real trip) and 2 minutes.

## Decisions

- **Real minutes** (owner, 23 December: nothing is moved to space a line from another line). Every typed minute is a real one except one: 2 Zborná from Malý Beranov at :59. The real :56 cannot be held with one bus, which comes in from Zborná at :57; Zborná :30 has as many real trips. Lines that leave together really do so too.
- **Model hours.** By departures 765109, 765110, 765105, 765004, 765012, 765107 and 765009 are busiest between 13:00 and 15:30. For G, H, E and 4 the difference is extra trips for the shift changes at Motorpal, BOSCH and the Swoboda factories; their own pattern has the same minutes in both windows, so they are read at 15:00–17:00 and the extras of G are typed as a line (G Kaufland). D to Hlavní nádraží and 12 are read at 13:00–15:00.
- **B to Motorpal hala** is a regular branch (five out, four back from 13:00 to 19:00). With Hlavní nádraží twice in the schedule it costs no trolleybus; 13:04, 13:34, 15:04, 13:46, 14:16 and 15:46 are exact.
- **G Kaufland** every 20 minutes at :12 both ways has the minute of every real extra: from Horní Kosov 13:12, 13:32, 13:52, 14:12, 14:52, 15:12, 15:32 and 15:52, from Kaufland 13:52, 14:32, 14:52, 15:12, 15:32, 15:52 and 16:12. A round of 40 minutes, 3 minutes at each end, 2 trolleybuses. Three of the real ones run on as E to Motorpal hala (from Horní Kosov 13:12, 13:52, 14:12). A line of their own (G + E, one trolleybus and five rows, all day) was typed first and taken out on 23 December: three shift trips are no reason for an all-day line. They are named on the cards of G and E.
- **BOSCH Pávov to the centre.** Seven of 13:00–19:00 go there directly, six G and one 12. A G by BOSCH Pávov both ways does not fit its round, so 12 takes the road of the real 15:35 back (45 minutes instead of 43): one an hour each way, still two buses.
- **E and 4 at V Ráji** take turns at :45 in the real timetable (4 at 13:43, 15:45, 17:45 and 18:45, E at 14:45 and 16:45), and E starts in the centre when 4 goes. With all E from V Ráji the two would leave together every hour. So every second E runs only Masarykovo náměstí horní – Motorpal hala, as the real 15:54 and 16:15. V Ráji from 13:00 to 19:00: twelve leave really and typed, eleven and twelve come. Same vehicles.
- **B and E at Motorpal hala** leave a minute apart (:16 and :15, :46 and :45), as the real ones do.
- **2 and 12.** The draft typed five buses trip by trip (30 rows every 480). Smrčenská – Velký Beranov is one exact round of 60 minutes. Zborná – Malý Beranov is another. 12 every hour gives Velký Beranov its second bus. Velký Beranov from 15:00 to 17:00: four and four leave. 12 has the minutes of the 13:44 and the 14:49, two real buses each, which is also one real round; the first design had :00 and :07, picked partly to keep it away from line 2. With the full road (Malý Beranov, BOSCH Pávov, JIPOCAR) it passes Masarykovo náměstí at :04, the real 13:44 without those stops at :00. Real buses change between 2 and 12 at Velký Beranov and Malý Beranov, everyone gets off; the three rounds are full by themselves (60, 60 and 120 minutes), so one line would save no bus.
- **4.** The draft typed three buses trip by trip. From 15:00 to 17:00 the real departures at Masarykovo náměstí horní are 15:15, 15:53, 16:16 and 16:51, typed :16 and :53. Roads: out 12:58 (Hlavní nádraží, Swoboda, Henčov, Heroltice; 28 minutes from Masarykovo náměstí horní) and 15:45 (Hlavní nádraží, Moravské kovárny, Henčov); back 16:40 and 16:12 (both Swoboda, Hlavní nádraží). All four real trips towards the centre in those hours have that road. Until 23 December the first went out by Polenská ulice; Na Stráni and V Zahrádkách, where only 4 and 41 stop, then had half their buses. Polenská ulice has 180 and 181.
- **7 and 10** were one bus on one line every 72 minutes in the draft. After 15:15 the real ones are two buses. Apart they are two rows each, 10 every hour as really (eight and eight from 12:00 to 20:00), at the minutes of the real round 15:25 – 15:35 – 15:40 – 15:50.
- **8** was one line with both ends twice; every hour with one value a row it is within 5 minutes until 16:40.
- **9 and 41** stay exact: three trips each way, and a shift bus. NC AVENTIN and Fritzova have no other town line.

## Checks

- Step 4: 44 rows, none too dense or too thin. Nine rows have a slot with no real trip within 3 minutes: G Kaufland (14:32 and 16:12 from Horní Kosov), 12 (hourly for five or six trips), 4 Heroltice (:46 for the real 15:16 and 16:40), 4 V Ráji (the real 15:42 from Henčov is typed at 15:12 and 16:12), 7 (16:55 at 16:49), 8 and 10 (4 to 5 minutes off).
- branch_check: D and E (each has two ends, two lines read together; two trips of E start at Brtnická ulice). path_check: 4 has two slots whose real trip has another road (16:16 by Polenská ulice, 16:51 by the Swoboda factories); the card says that the road changes nearly every time.
- settle_check: Zborná, 10 real calls each way and 8 typed from 12:00 to 20:00. One of the ten is the second school-day bus of 15:25 / 15:30, and from 18:13 the real ones are 45 to 55 minutes apart. far_check: none. fast_check: none. places_check: Náměstí Svobody (five morning trips, on the card of A) and Škola Jungmannova (school bus).
- share_check over the seven sheets (places that lose a third or more of their buses): none in Jihlava, Malý Beranov, Velký Beranov or Hybrálec.
- oneway_check over 12:00–20:00: Moravské kovárny and Polenská ulice towards the centre have only 41 of the city lines, really nine to thirteen trips, none of them from 15:00 to 17:00; Polenská ulice on the way out has none, really eight; the regional 180 (zdarsko, every 80) and 181 (jihlavsko, every 60 on 22 December) serve both each way. Kaufland – Romana Havelky – Motorpal hala lacks the shift trips of E. The rest are runs to the depot, shift buses, and stops passed at other hours.
- Stops from 13:00 to 19:00: 122 of 123 on a line. Longest schedule 87 entries (B).
- Run-ons: `registers/VYS/through.tsv` has no link of a DPMJ licence and their files hold no such note.
- Battery running: no source here says where the wires end, so no card says anything about it.
