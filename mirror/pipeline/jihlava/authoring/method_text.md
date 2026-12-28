## Timetable files

Compared trip by trip for Tue 12 Jan 2027 (every file valid that day).

- 765002, 765008, 765012, 765109: the file from 1 January 2027 is read. 765008 and 765012 have the same trips as in the file of 14 December. 765002 differs in three runs (9:40 goes on to Helenín, 11:08 is gone, 10:52 from Helenín is new). 765109 differs in twelve: 13:12, 13:52 and 14:12 from Horní Kosov end at Fibichova instead of Chlumova, 12:57 and 13:17 to Horní Kosov start at Masarykovo náměstí dolní, the rest are early or late trips. It is not "almost completely" different.
- 765101: 217 and 536 are the same that day; they differ in one early trip that runs on another day. 765105: 364 and 458 are the same, 169 has three trips a minute later in the middle. 364 is read. 765110: 430, from 17 December, is the newest; the others differ by a minute at Kaufland. None of this touches a typed value.
- 765111 and 765112 have no file valid in January. All their stops are on other lines.
- 17. listopadu street is closed. The stop is listed only in files of 765102, 765108 and 765110 that ended on 31 December, so the January files are the timetable of the closure. Before the closure B and F had the same road with the stop between Vysoká škola polytechnická and Na Hliništi and the same running times (28 and 29, 20 and 22 minutes); H had it only towards Poliklinika.

## Turns

Read from the flow of vehicles at each end over the whole day (arrivals less departures from the first trip on).

- Poliklinika (D, H) and Smrčenská (2): nothing stands there after a departure, so the vehicle that comes in leaves in the same minute. Turn 0 is real, `lay` 0.
- Purmerendská (F): the same is likely (the first one of the day comes at 5:27 and leaves at 5:27), but in the afternoon one more may stand there. The slot is :28 instead of the real :27, so there is one minute; no vehicle more, 17 minutes stay at Dopravní podnik.
- Na Dolech (B): one trolleybus always stands there; at 8:49, 10:49 and 12:34 only the one of 16 minutes earlier can leave. So B has five, not four.
- Hlavní nádraží (A): from 5:01 on one trolleybus stands there between two departures. Turns of 0 minutes may happen in the morning peak, but the usual one is 15 minutes, so A has three, not the two of the draft.
- 9 at NC AVENTIN and Zborná / Malý Beranov on 2: 1 minute (15:49 to 15:50, a real trip) and 2 minutes.

## Decisions

- **Model hours.** By departures 765109, 765110, 765105, 765004, 765012, 765107 and 765009 are busiest between 13:00 and 15:30. For G, H, E and 4 the difference is extra trips for the shift changes at Motorpal, BOSCH and the Swoboda factories; their own pattern has the same minutes in both windows, so they are read at 15:00–17:00 and the extras of G are typed as a line (G Kaufland). D to Hlavní nádraží and 12 are read at 13:00–15:00.
- **B to Motorpal hala** is a regular branch (five out, four back from 13:00 to 19:00). With Hlavní nádraží twice in the schedule it costs no trolleybus; 13:04, 13:34, 15:04, 13:46, 14:16 and 15:46 are exact.
- **G Kaufland** every 20 minutes at :12 both ways has the minute of every real extra: from Horní Kosov 13:12, 13:32, 13:52, 14:12, 14:52, 15:12, 15:32 and 15:52, from Kaufland 13:52, 14:32, 14:52, 15:12, 15:32, 15:52 and 16:12. A round of 40 minutes, 3 minutes at each end, 2 trolleybuses. Three of the real ones run on as E to Motorpal hala (from Horní Kosov 13:12, 13:52, 14:12). A line of their own (G + E, one trolleybus and five rows, all day) was typed first and taken out on 23 December: three shift trips are no reason for an all-day line. They are named on the cards of G and E.
- **BOSCH Pávov to the centre.** Seven of 13:00–19:00 go there directly, six G and one 12. A G by BOSCH Pávov both ways does not fit its round, so 12 takes the road of the real 15:35 back (45 minutes instead of 43): one an hour each way, still two buses.
- **E and 4 at V Ráji** take turns at :45 in the real timetable (4 at 13:43, 15:45, 17:45 and 18:45, E at 14:45 and 16:45), and E starts in the centre when 4 goes. With all E from V Ráji the two would leave together every hour. So every second E runs only Masarykovo náměstí horní – Motorpal hala, as the real 15:54 and 16:15. V Ráji from 13:00 to 19:00: twelve leave really and typed, eleven and twelve come. Same vehicles.
- **B and E at Motorpal hala** leave a minute apart. A shift of B by 15 minutes would halve the wait there (15 to 8 minutes, really 19), but B would lose its real minutes; it stays.
- **2 and 12.** The draft typed five buses trip by trip (30 rows every 480). Smrčenská – Velký Beranov is one exact round of 60 minutes. Zborná – Malý Beranov is another. 12 every hour gives Velký Beranov its second bus. Velký Beranov from 15:00 to 17:00: four and four leave; 12 comes in at :52 and 2 Smrčenská at :17. At :00 the 12 has the real 13:00 and, at Malý Beranov, the real 17:08; :07 at Antonínův Důl is the real 18:07. Real buses change between 2 and 12 at Velký Beranov and Malý Beranov, everyone gets off; the three rounds are full by themselves (60, 60 and 120 minutes), so one line would save no bus.
- **4.** The draft typed three buses trip by trip. From 15:00 to 17:00 the real departures at Masarykovo náměstí horní are 15:15, 15:53, 16:16 and 16:51, typed :16 and :53. Roads: out 12:58 (Hlavní nádraží, Swoboda, Henčov, Heroltice; 28 minutes from Masarykovo náměstí horní) and 15:45 (Hlavní nádraží, Moravské kovárny, Henčov); back 16:40 and 16:12 (both Swoboda, Hlavní nádraží). All four real trips towards the centre in those hours have that road. Until 23 December the first went out by Polenská ulice; Na Stráni and V Zahrádkách, where only 4 and 41 stop, then had half their buses. Polenská ulice has 180 and 181.
- **7 and 10** were one bus on one line every 72 minutes in the draft. After 15:15 the real ones are two buses. Apart they are two rows each, 10 every hour as really (eight and eight from 12:00 to 20:00).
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
