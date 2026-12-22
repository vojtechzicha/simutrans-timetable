## Joins and turns onto another line

DPMHK's timetables hold no run-on note (`registers/HKK/through.tsv` has none of its lines). So a join is a *switching* one, where everyone gets off, and is typed only where it saves a vehicle and fits in a few rows.

| Join | Evidence | Joined | Apart | Decision |
|---|---|---|---|---|
| 10 with 11 at Terminál HD | Timetable: 11 comes in 3, 3, 6, 6, 6 and 6 minutes before a 10 leaves (15:16–17:43), 10 comes in 2 to 4 minutes before an 11 leaves at 14:20, 14:52, 15:52, 16:22 and 16:52; alone, a bus of 10 stands 27 minutes at Terminál HD after 28 minutes of driving. Against it: no vehicle was seen changing over, tonight 115 stayed on 10 and 191 on 11 (two number groups, perhaps two types), and after 16:52 the chain breaks. | 3, three rows, turns of 5, 2 and 3 minutes | 2 + 2 | Apart: a pair nobody has seen stays apart (coordinator). One sentence under To check. The log of 23 Dec decides: that day 10 and 11 run nearly the timetable of 12 Jan |
| 3 Kukleny, Albert with 3 Plačice at Cihelna | One public line; every trolleybus turns at Cihelna in 7 minutes and leaves for the other end. | 5, four rows | 3 + 3 | One line |
| 9 Lesní hřbitov with 9 Malšovice at Terminál HD | One public line; from either end a bus comes in 17 minutes before the next 9 leaves, whichever end that goes to. | 4, six rows with one value each | 2 + 3 | One line; two lines every 40 are under To check |
| 16 to Stěžery by two roads | One public line between the same ends. Out in turn by zastávka and by Stěžírky; back all but two (14:10, 16:54) by zastávka. | 3, four rows every 60, but then every second bus goes back by Stěžírky and zastávka has two buses towards the centre from 15:00 to 17:00 for really four | 2 + 1 + 1, six rows | Three plain lines (review): 16, 16 Stěžírky, 16 Stěžírky out |
| 9 with 24 at Terminál HD | Timetable: 9 comes in 5 minutes before a 24 leaves (:04 → :09), 24 comes in 6 minutes before a 9 leaves (:15 → :21), nearly all afternoon; on their own lines they wait 17 and 14. No proof: the few evening turns on the map (22 Dec) stay on the line. | 6, as two lines of four rows (24 + 9 to each end every 40) or one of eight | 4 + 3 | Apart. If the log of 23 Dec shows the buses changing over in the afternoon, the join saves one |
| 9 with its trips to Industriální park | The trips lie in the 17 minutes 9 stands at Terminál HD, but then another bus has to take the next 9. | 5 | 4 + 1 | Apart |
| 10 with 9 Industriální park, 9 with 10 Industriální park | One bus could go 14:33 – 14:54 (9), 14:58 – 15:37 (10), 15:49 – 16:22 (10), 16:27 – 16:46 (9), 16:49 (10). Once each. | – | – | Apart: a one-off, more than four rows |
| 24 → 23 at Pod Strání, 1 → 2 at Nový Hradec Králové | 0 and 2 minutes, but one way only; the other way the waits are 17 and 19, so nothing is saved. | the same | the same | Apart |
| 18 from Podzámčí with 18 from Vysoká; 25 to both ends | The real buses do change ends. | 3; 3 | 1 + 2; 1 + 2 | A tie, so apart: every row is a plain line |
| 5 to both ends | The real buses change ends. | 2 | 1 + 1 | A tie, apart |

`scripts/07_turns.py [date] [--from 13:00 --to 18:00] [--all] [--lines]` reads the turns from the map log: in it the route number is line and path (24001 out, 24002 back), not a vehicle duty (two vehicles carry the same one at once), and the trip number is the departure time (2032 = 20:32).
Only the vehicle number ties trips together.

## Hand decisions, line by line

- **1, 2, 3, 4, 7, 13, 17, 21, 23, 24**: the real minutes, exact in the model window (23 at 16:45 is 3 minutes off).
- **6**: the rule's own window 13:10–15:10; Cihelna has no 14:52 any more. **8**: a daytime line, its last hours 12:00–14:00. **19**: 13:00–15:00, as many departures as 13:50–15:50, where one of them is the bus from the hospital to Cihelna. **14**: 14:00–16:00, as many as 14:30–16:30, and all twelve exact.
- **27**: the rule's window 13:50–15:50; from 14:20 on every 20 within 2 minutes, before that two extra departures. The five trips to or from Nový Hradec Králové (three and two) and the two from Alessandria stay named.
- **5**: real gaps 64 to 85 minutes to each end. Every 72 divides the day, is within 5 minutes from 15:00 to 17:10 and needs one bus an end; the draft typed three real round trips every 240 minutes with 3 buses. The two ends are set half a period apart.
- **9**: 15:00–17:00 by the rule. Two of three buses to Malšovice, one to Lesní hřbitov is also the share of the whole day (from Terminál HD 12:00–20:00 16 and 7). 11 of 12 slots exact.
- **9 Industriální park**: new in this timetable, four trips each way 13:00–19:00 (two of them parts of longer trips of 9), so a branch by the rule. Every 60 at the minutes two of three trips have.
- **10**: 15:00–17:00 by the rule; Říčařova 15:08 has no bus. **10 Industriální park**: Kotrčova has no other bus, so the one afternoon trip each way is typed exactly every 480.
- **11 and 17** go by Podhůrská, as the 13:54, 14:24 and 14:54 of 11 and the 13:01, 13:40 and 14:10 of 17 do: no other line has the stop, three real buses each way 13:00–19:00. 11 needs 52 instead of 49 minutes, 17 55 instead of 52; no bus more, 8 and 5 minutes at Terminál HD.
- **12**: Hlavní nádraží has a bus exactly every 15 minutes, :04 and :08; only the end changes during the afternoon. 15:00–16:30 is the half with every second one to Kingspan. Long form to Březhrad for all, because turning some at TESCO Březhrad saves no bus. By WLC towards the centre, the only afternoon service of that stop.
- **15**: no repeating minute at any stop. At Terminál HD the real line has six departures each way in two hours, every 14 to 25 minutes. Two lines every 40 minutes, the four offsets set together: from Lochenice 15:35 and 16:15 (real 15:35, 16:16), from Panelárna 15:55 (real), from Letiště 15:35 (real).
  Towards Letiště Terminál HD gets 15:15, 15:31, 15:55, 16:11, 16:35, 16:51 (real 15:17, 15:37, 15:55, 16:11, 16:36, 16:56), towards Plotiště 15:12, 15:38, 15:52, 16:18, 16:32, 16:58 (real 15:12, 15:27, 15:52, 16:14, 16:30, 16:44). The whole round serves Správčice and Obalovna, which have no other bus, both ways
  (real 13:00–19:00 five each way, typed nine). The draft's three lines every 120 were exact, but lumpy, left the 15:21 and the 15:52 out and needed 6 buses; really five are on the road.
- **16**: the regular timetable, which runs again since 18 Dec 2026. Without the short trips to and from Hlavní nádraží 14:00–16:00 and 15:00–17:00 have 17 departures each; 15:00–17:00 is taken, where the two roads to Stěžery alternate. Offsets set together: from Roudnička :05 and :35 to Stěžery, :20 and :50 to Kozlovka, back :20 and :50 and :15 and :45:
  every 15 minutes at Roudnička and Podzámčí, turns of 2 to 5 minutes at Roudnička. The :35 out goes by Stěžírky; back only the 16:50 (every 120) does, all others by zastávka. Stěžery, zastávka towards the centre: real 15:00, 15:30, 15:54, 16:23, typed 15:23, 15:53, 16:23 from 15:00 to 17:00; 13:00–19:00 real 8, typed 9. By Stěžírky towards the centre 13:00–19:00 real 2, typed 3.
  4 + 3 buses against the draft's 5 + 4; the real timetable needs 8 from 15:00 to 17:00.
- **18**: by the rule 13:10–15:10 (six rounds from Podzámčí in two hours, so every 20). The offsets are those of 14:13–17:13, where all nine real rounds are within 6 minutes of a slot; in the window itself 13:15, 13:31 and 14:00 are 11 to 16 minutes off. Line 20's two afternoon trips are covered by it.
- **25**: every 30 minutes at Podzámčí; Letiště until 16:00, Truhlářská later, so one an hour to each. Back from Letiště :27 is the real 16:27. :15 was tried (it would halve the gaps of 41 and 19 minutes at Alessandria: wait there 14.5 instead of 16.5 minutes): the five real departures would be 82 minutes from the slots together instead of 78,
  and what 25's own road gains is lost between Pouchov, U Lupínků and Věkoše, Slávie, where 13 and 14 run; over the 21 pairs of stops of the way back the sum of the waits is the same. So it stays.

## Left out

- **20, 26, 51, 52**, the school lines (Š) and the extra lines (R): on the page with the reason; every stop is on a line of the page.
- Named on the cards and not typed: short trips Magistrát města – Terminál HD (4, 7) and Magistrát města – Podzámčí (18), Hlavní nádraží – Podzámčí / Roudnička and Muzeum – Kozlovka (16), Rusecká (13, 14), Kingspan (14), Nový Hradec Králové and Alessandria (27), the extras of 24, the hospital – Cihelna bus of 19.
- **VT** (Christmas market) ended on 23 Dec 2026; 22, 33, 53 and 54 have no trip on a Tuesday.

## Stop names

The timetable writes one name without the town. The names now follow the regional pages where a stop is on both (`authoring/set_config.py`, FIX and OUT): "Stěžery, kostel", "Stěžery, Stěžírky", "Divec, obecní úřad", "Předměřice nad Labem, cukrovar", "Hradec Králové, Svinary, Škvárovka", "Hradec Králové, Plotiště nad Labem, škola",
"Hradec Králové, Pouchov, kostel", "Hradec Králové, Třebeš odbočka" (no comma, as on Pardubicko), "Hradec Králové, Malšovice, U Čechů", "Hradec Králové, nadjezd", "Hradec Králové, Březhrad, Makro", "Vysoká nad Labem, hostinec". 

Stops with another name on the regional pages, compared by the kilometres and minutes to the neighbours that both timetables have, and by the positions on the two live maps (22 Dec, 20:46–23:10, one position a minute in the city, one every two minutes for the regional buses):

| City | Regional | Evidence | Name here |
|---|---|---|---|
| Divec křižovatka | Divec, odbočka | The only stop between Slatina and Divec, obecní úřad in both: 2 km and 1 km, 3 (2–3) and 1 (1–2) minutes. City bus 113 passed it between 15.9144 and 15.9210 E; two regional 111 were at 15.9176 and 15.9180 E in its minute. | Divec, odbočka |
| Rusek - Jednota | Rusek, prodejna | Next to Rusek, škola in both: 1 km and 1 to 2 minutes to it, 1 minute from it, the next stop the other way 2 km off. City bus 420 passed it between 50.2528 and 50.2556 N; the 112 and the 311 both have it before their roads part at 50.256 N. | Rusek, prodejna |
| STĚŽERY | Stěžery, na růžku | On line 26 and on 101, 104 and 105 the only stop of Stěžery before the church: 3 km from Veterinární škola, then 1 minute to Stěžery, kostel, 6 km from the start. City bus 182 was at 50.2123, 15.7550 just before its end; a 101 at 50.2120, 15.7553 in the minute of na růžku. | Stěžery, na růžku |
| PILETICE | Pouchov, odbočka Piletice | Not the same: city bus 420 leaves the main road at 15.8585 E and turns in the village at 15.867 E, 600 m away; the regional buses pass on the main road. | Piletice |
| ČKD - PLOTIŠTĚ | Plotiště nad Labem, rondel ČKD | From nadjezd 3 km in the city timetable, 2 km in the regional one. | both names stay |
| Běleč | Běleč nad Orlicí, náves | From Svinary, Škvárovka 2 km and 3 minutes, regional 1 km and 2 minutes; no position. | both names stay |
| PLAČICE | Plačice, prodejna (109) | From Bláhovka 2 km, regional 1 km; no position. | both names stay |

## Not settled

- The turns 9 / 24 and 10 / 11 at Terminál HD in the afternoon: the map was logged only on the evening of 22 Dec (20:46–21:23) when this was written. All turns in it, about 25, stay on the line, also the one 10 (vehicle 115, 21:02 → 21:10), the one 11 (191, 21:09 → 21:24), the 9 (241) and the 24 (248); in the evening the minutes of these lines do not fit a change, so this says little about the afternoon. The log of 23 Dec, 13:00–18:00, shows them (10 and 11 run nearly the timetable of 12 Jan that day, 9 and 24 a partly different one): `python3 -I -X utf8 scripts/07_turns.py 2026-12-23 --from 13:00 --to 18:00`.
- Lengths of the vehicles: the map gives numbers only; `--lines` lists them per line for the register.
