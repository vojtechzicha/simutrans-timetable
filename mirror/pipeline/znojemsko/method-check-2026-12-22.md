# Method check, Znojemsko, 22 Dec 2026: simpler cards

The every-480 lines with many rows and the one-bus lines are plain lines now (rules: kb/rules/bus-sheets.md "Simplified cards", audit/SIMPLIFY_BRIEF.md with its correction of the evening of 22 Dec), and the lines that typed fewer trips than reality run at their real frequency (audit/THIN_BRIEF.md). Timetable of Tue 15 Dec 2026, as on 18 Dec. Lines not named here keep the design and the reasoning of method-check-2026-12-18.md. `(-)`: a slot of 12:00-20:00 with no real bus within 3 minutes. Every 480 repeats every eight hours, so a slot may stand for a real morning or evening trip.

## Summary

- Simutrans lines 72 → 70, buses 108 → 112. Longest every-480 card 14 → 6 rows; over the limit 15 → 0.
- No stop lost its line (simplify_check section 5: 0); the uncovered stops are the ones of 18 Dec.

| Public line | Before: lines, rows, buses | Now: lines, rows, buses |
|---|---|---|
| 819 | 819 (10 r, 1 b) | 819 (2 r, 1 b) |
| 108 + 158 | 108 + 158 Miroslav (11 r, 1 b), 108 + 158 Miroslav 14:40 (3 r, 1 b) | 108 + 158 Miroslav (4 r, 1 b), 108 + 158 Kašenec (4 r, 1 b), 108 + 158 Hostěradice (4 r, 1 b) |
| 820 | 820 (4 r, 1 b), 820 B (4 r, 1 b) | 820 (2 r, 2 b) |
| 821 | 821 (6 r, 1 b), 821 + 820 Hevlín (5 r, 1 b) | 821 (2 r, 1 b), 821 Křídlůvky (2 r, 1 b), 821 Valtrovice (2 r, 1 b), 821 + 820 Hevlín (3 r, 1 b) |
| 812 | 812 (4 r, 1 b), 812 + 443 (5 r, 1 b), 812 + 443 Horní Kounice (4 r, 1 b), 812 + 443 Horní Kounice 16:45 (4 r, 1 b) | 812 (2 r, 1 b), 812 + 443 (3 r, 1 b), 812 + 443 Horní Kounice (4 r, 1 b), 812 + 443 Němčičky (4 r, 1 b) |
| 443 | 443 (2 r, 2 b) | 443 (2 r, 2 b) |
| 432 + 810 | 432 (2 r, 2 b), 432 Moravský Krumlov (2 r, 1 b), 432 Moravský Krumlov 12:49 (4 r, 1 b), 432 + 810 (9 r, 1 b) | 432 (2 r, 3 b), 432 Moravský Krumlov (2 r, 1 b), 432 + 810 (3 r, 1 b) |
| 816 | 816 Vratěnín (4 r, 1 b), 816 Vratěnín B (2 r, 1 b), 816 Vranov (4 r, 1 b), 816 + 830 Šumná + 831 (7 r, 1 b), 816 + 830 Štítary (5 r, 1 b) | 816 Vratěnín (2 r, 2 b), 816 Vranov (2 r, 1 b), 816 + 830 Šumná (4 r, 1 b) |
| 830 | 830 (2 r, 1 b) | 830 (2 r, 2 b) |
| 831 | 831 + 816 (6 r, 1 b) | 831 (2 r, 1 b), 831 + 816 (4 r, 1 b) |
| 440 | MHD Moravský Krumlov (8 r, 1 b) | MHD Moravský Krumlov (1 r, 1 b), MHD Moravský Krumlov průmyslová zóna (3 r, 1 b) |
| 810 | 810 (2 r, 3 b) | 810 (2 r, 2 b) |
| 442 | 442 Hrotovice (4 r, 1 b), 442 Rouchovany (2 r, 3 b) | 442 (2 r, 2 b) |
| 446 | 446 (4 r, 1 b) | 446 (2 r, 1 b) |
| 825 | 825 (2 r, 2 b), 825 Plenkovice (2 r, 1 b) | 825 (2 r, 2 b) |
| 835 | 835 (2 r, 1 b) | 835 (2 r, 1 b) |
| 815 by Kravsko | 815 Pavlice (2 r, 1 b) | 815 Blanné (2 r, 1 b) |
| 441 | 441 EDU (2 r, 1 b), 441 Hrotovice (2 r, 2 b) | 441 (2 r, 2 b) |
| 450 | 450 (2 r, 1 b) | 450 (2 r, 1 b) |
| 164 + 446 | 164 (2 r, 2 b), 164 + 446 (7 r, 1 b) | 164 (2 r, 2 b), 164 + 446 (4 r, 1 b) |
| MHD Znojmo 801 | MHD Znojmo 801 (2 r, 3 b) | MHD Znojmo 801 (2 r, 2 b), MHD Znojmo 801 Nemocnice (2 r, 1 b) |
| MHD Znojmo 802 | MHD Znojmo 802 (2 r, 3 b) | MHD Znojmo 802 (2 r, 2 b) |
| MHD Znojmo 803 | MHD Znojmo 803 (2 r, 4 b) | MHD Znojmo 803 (2 r, 4 b) |
| MHD Znojmo 804 | MHD Znojmo 804 hřbitov 13:01 (6 r, 1 b), MHD Znojmo 804 točna 13:06 (6 r, 1 b), MHD Znojmo 804 hřbitov 13:17 (8 r, 1 b), MHD Znojmo 804 točna 13:26 (8 r, 1 b), MHD Znojmo 804 Nesachleby 12:54 + točna 13:16 (14 r, 2 b), MHD Znojmo 804 hřbitov 13:11 + 807 (10 r, 1 b), MHD Znojmo 804 točna 13:46 (8 r, 1 b) | MHD Znojmo 804 (2 r, 4 b), MHD Znojmo 804 Nesachleby (2 r, 3 b), MHD Znojmo 804 K Suchopádu (2 r, 1 b), MHD Znojmo 804 K Suchopádu via Nemocnice (2 r, 1 b), MHD Znojmo 804 + 807 (5 r, 1 b) |
| Coach 102 |  | 102 (2 r, 2 b) |
| MHD Znojmo 807 | MHD Znojmo 807 (2 r, 1 b), MHD Znojmo 807 nádraží (10 r, 1 b) | MHD Znojmo 807 (2 r, 2 b), MHD Znojmo 807 nádraží (2 r, 1 b) |

## After the independent review

- 432 every 60 instead of 90: it was one departure thin from Moravský Krumlov to Znojmo (+1 bus).
- 821 Křídlůvky: the village had lost its bus towards Znojmo (+1 bus).
- MHD Znojmo 804 every 15 instead of 20: the real line has up to five trips an hour in the afternoon (+1 bus).
- Exact trips on their real road and time: 108 + 158 17:47, 812 + 443 15:21, 804 17:01 (three more short lines, the same buses).
- Coach 102 Praha – Znojmo is on the sheet (+2 coaches).
- Left as they are: 450 every 90 (every 60 needs one more bus) (the reviewer's Zblovice point was solved later, see 830).

## Interval form or exact form

| Simutrans line | Interval form | Buses | Exact form, buses |
|---|---|---|---|
| 819 | every 60 | 1 | 2 |
| 821 | every 90 | 1 | 3 |
| 812 | every 120 | 1 | 3 |
| 443 | every 90 | 2 | 3 |
| 432 | every 60 | 3 | 3 |
| 432 Moravský Krumlov | every 60 | 1 | 2 |
| 816 Vranov | every 90 | 1 | 3 |
| 102 | every 240 | 2 | 4 |
| 830 | every 60 | 2 | 3 (with a line to Štítary) |
| MHD Znojmo 804 | every 15 | 4 | 5 (every 30, two trips each time) |
| MHD Znojmo 807 | every 30 | 2 | 2 |
| MHD Znojmo 807 nádraží | every 120 | 1 | 1 |
| 820 | every 60 | 2 | 2 |
| 441 | every 60 | 2 | 3 (four of six trips) |
| 450 | every 90 | 1 | 1 (three of six) |
| 810 | every 60 | 2 | 3 (two of seven) |
| 442 | every 60 | 2 | 4 (three of six) |
| 446 | every 120 | 1 | 1 (one of three) |
| 835 | every 60 | 1 | 1 (three of five) |
| 825 | every 60 | 2 | 3 (825 and 825 Plenkovice) |
| 815 Blanné | every 120 | 1 | 1 (one of three) |
| 164 | every 60 | 2 | 2 (four of eight) |
| MHD Znojmo 802 | every 30 | 2 | 3 (eight of 13) |
| MHD Znojmo 803 | every 20 | 4 | 4 (eight of 21) |
| MHD Znojmo 801 | every 60 | 2 | 3 (eight of 11, both lines) |
| MHD Znojmo 801 Nemocnice | every 120 | 1 | - |

The other redesigned lines have three trips or fewer each way, or are through runs: exact form.

## Lines thinner than reality (second pass)

audit/thin_both.py listed ten lines. Fixed (busiest stretch, 12:00-20:00 each way):

| Line | Now | Real | Typed before | Typed now | Buses |
|---|---|---|---|---|---|
| MHD Znojmo 801 | every 60 to Hradiště + every 120 to the hospital | 11 / 11 | 8 / 8 | 12 / 12 | 3 → 3 |
| MHD Znojmo 802 | every 30 | 13 / 12 | 8 / 8 | 16 / 16 | 3 → 2 |
| MHD Znojmo 803 | every 20 | 21 / 19 | 8 / 8 | 24 / 24 | 4 → 4 |
| 441 | every 60 | 6 / 6 | 4 / 4 | 8 / 8 | 3 → 2 |
| 450 | every 90 | 6 / 5 | 3 / 3 | 6 / 5 | 1 → 1 |
| 164 | every 60 | 8 / 8 | 4 / 4 | 8 / 8 | 2 → 2 |

Left, and still listed by the tool:

- 158, Břežany ⇄ Pravice: 2 and 3 real trips run on to Hrušovany, Lidická. Pravice and Hrušovany have 822 every hour on the same road.
- 445, Miroslav ⇄ Miroslav, kostel: the main line is typed as often as it runs; the gap is the bus Miroslav – Kadov and back, two trips each way. Kadov has 432.
- 825, Kasárna ⇄ Mramotice, u čekárny: three real trips each way take that road, 825 now always the other one (see 825). With 815 and 815 Blanné Kasárna has 12 buses from Znojmo for 13 real ones and 12 to Znojmo for 11, Mramotice, u čekárny 12 for 9 and 4 for 5.
- 446, Loděnice, obecní úřad ⇄ škola: two stops of one village; 164 stops at both every hour each way.

## Villages

audit/village_check.py (trips calling at a village 12:00-20:00, all five sheets of the kraj together): no village is thin. The ones it named, or that were found beside them:

| Village | Real | Typed on 22 Dec before this | Typed now |
|---|---|---|---|
| Bantice | 11 | 5 | 17 |
| Stošíkovice na Louce | 20 | 11 | 33 |
| Kyjovice | 10 | 6 | 16 |
| Dobřínsko, Dolní Dubňany, Horní Dubňany, Rešice | 11 | 7 | 16 |
| Rouchovany | 13 | 9 | 18 |
| Kravsko | 17 | 11 | 24 |
| Zblovice | 3 | 1 | 9 |
| Jezeřany-Maršovice (from Moravský Krumlov 1 of 3) | 25 | 24 | 28 |
| Plenkovice | 12 | 10 | 16 |

The lesson: a one-way surplus ("buses going home") may be left out only where the villages on the road have another line. Looked at again and left: 158 (Pravice has 822), 443, 445 (Kadov has 432), 820 and 822 (their stops off the main road lie in villages that have it, or 819), 817 (8 of 10 trips, no gap longer than the real one).

## Lists on the page

A leg whose real trips are read further on (810, 819, 825, 830, 835, 441, 442, MHD Znojmo 801) lists them moved back to its first stop; the card says where they are read. 835 back is read at Kyjovice now, so the 13:35 and the 17:31 count; the trips that start at Prosiměřice (6:09, 10:09, 12:49) are no longer in the list of that row (the 12:49 is in To check). A slot said "no real bus" where a real bus of the line leaves at that minute, because that bus is also typed on a joint line or ends sooner: 432 16:38 and 18:56, 830 13:25 and 15:25, 164 13:39, 802 12:19 and 19:19, 804 Nesachleby 16:44, 835 17:31. They count now; no typed value changed by this. 807 13:19, 16:19 and 17:19 stay out of the Koželužská row: those buses go to the station, another branch (To check).

## Doubled slots

audit/double_check.py (two lines within 2 minutes on a stretch that is thin once they count as one): 825 is solved. Five pairs are left:

- 802 and 804 Nesachleby, 802 and 804 + 807: the check spreads the running time evenly over the stops. With the real times they are 2 minutes apart at Oblekovice, U Řeky only; 802 then goes round by Nový Šaldorf, so they are 8 minutes apart at the station and 7 at the hospital (5 to 8 minutes the other way). Moving 804 Nesachleby would cost its exact minutes from 14:37 to 16:44, so it stays.
- 801 and 817, station to Hradiště: 801 comes from Kuchařovice at its real :41 and passes the station at :58, 817 starts there at its real :00. Moving either costs exact minutes; 12 buses are typed for 11 real ones.
- 432 and 441, five stops inside Moravský Krumlov: both at their real minutes, to different towns.
- 804 K Suchopádu and 807 nádraží, once (17:43).

## Switching pairs

The two switching joins of 18 Dec (816 14:02 → 830 14:45, 5 rows; 816 16:02 → 831 17:35, inside 7 rows; same trip numbers, no block) and the turn 816 13:02 → 831 14:05 are apart. The trips to Vranov, those to Štítary and those to Uherčice now need 1 bus on 816 Vranov, none of their own on 830 (every 60) and 1 on 831, so a joined line cannot save one. None of these lines runs back empty. Empty runs on the lines designed today: 821 + 820 Hevlín (49 min), 812 + 443 (58 min) and MHD Znojmo 804 + 807 (9 min); each closes a through run with no through trip back, and they go to three different places, so no two of them make one line.

## Trips simplify_check calls lost

43 trips, expected in the interval form: 442 5, 443 3, 446 2, 450 4, 810 2, 812 2, 815 1, 819 2, 821 4, 825 2, 830 3, MHD Znojmo 801 5 are more than 10 minutes from a trip (11 to 40; 812 and 443 the furthest). For 816 1, MHD Znojmo 804 4, MHD Znojmo 807 3 the check takes the nearest slot of any line of the same number, which goes to another end; to their own end they have a slot at most 14 minutes away (804), 9 minutes (830 13:21 from Lubnice), 15 to 45 minutes (807 to the station) and half an hour (816 14:02). The 14:45 Vranov – Štítary (830) starts at Lesná now.

## Audits

- step 4: EMPTY and IRREGULAR on the interval lines are the bent minutes (see To check on the page). FEWER = the audit counts the trips the other Simutrans lines of the same card type. 158 + 443, 815 Pavlice, 820 Jaroslavice, 821 + 820 Velký Karlov and 830 + 816 are flagged as on 18 Dec.
- branch: 812 "beyond" is the 14:21 to Rouchovany, which has its own line; 164 + 446 "beyond" are the trips of 164 to Moravský Krumlov, read at Loděnice; 810 "beyond" are its two buses on to Miroslav (To check). 158 as on 18 Dec.
- path: 812 16:45 and 18:42 back really go by Stupešice and Ratišovice; the line serves them on the way out, and 812 + 443 Němčičky on the way back. 825 13:59 and 14:59 back really go by Kasárna, as the 13:21 and 14:21 out do (see 825).
- passing: 801 to 804, 807, 821, 443, 450 and 164 are flagged for the bent minutes: each has at least the real number of trips each way (counts below). 432 is flagged at Petrovice, named on the card, 442 and 810 for bent minutes. 816 is flagged for its runs on the through lines, which are typed. 445, 158, 104 and 811 as on 18 Dec.

## Line by line

### 819

Real 12:00-20:00, 819: 7 one way (nádraží → Chvalovice, Hatě, FREEPORT 12:20 15:00 17:00 19:00; nádraží → Chvalovice 13:18 14:18 16:00); 7 the other (Chvalovice, Hatě, FREEPORT → nádraží 12:54 15:32 17:32 19:32; Chvalovice → nádraží 13:44 14:39 16:34).

Before: 819: 1 bus. Now 1. Typed 12:00-20:00, run-ons counted: 819 16 for 14 real (both ways together).

- **819**, every 60, 2 rows, 1 bus
  - nádraží → Chvalovice, Hatě, FREEPORT: :00 (8 in 12:00-20:00, 4 with no real bus); 30 min; typed 59
  - Chvalovice, Hatě, FREEPORT → nádraží: :32 (8 in 12:00-20:00, 5 with no real bus); 23 min; typed 31

FREEPORT is one stop past Chvalovice and every trip serves the village: one pair of ends, run to the farther one. Seven trips each way: every 60 gives eight with 1 bus, the exact form needs 2. Minutes: Znojmo :00 (four of seven), FREEPORT :32 (Chvalovice :37).

### 108 + 158

Real 12:00-20:00, 108: 26 one way (Brno, ÚAN Zvonařka → nádraží 12:25 12:55 12:55 13:25 13:55 13:55 14:25 14:25 14:55 14:55 15:25 15:25 15:55 15:55 16:25 16:25 16:55 16:55 17:25 17:55 18:25 19:25; Brno, ÚAN Zvonařka → Miroslav, rozcestí 4.0 13:40 14:40 16:40 18:55); 14 the other (nádraží → Brno, ÚAN Zvonařka 12:12 13:12 13:42 14:12 14:42 15:12 15:42 15:42 16:12 17:12 18:12 19:12; Miroslav, rozcestí 4.0 → Brno, ÚAN Zvonařka 15:00 17:55).
Real 12:00-20:00, 158: 9 one way (Višňové, náměstí → Hrušovany nad Jevišovkou, Lidická VÚPP 12:59; Tavíkovice, hostinec → Břežany, u hostince 13:37 15:40; Miroslav, autobusová stanice → Dolenice 13:48; Miroslav, autobusová stanice → Miroslav, rozcestí 4.0 14:48 17:47; Horní Dunajovice, obecní úřad → Břežany, u hostince 15:06 17:06; Horní Dunajovice, obecní úřad → Jiřice u Miroslavi 19:06); 13 the other (Miroslav, autobusová stanice → Tavíkovice, hostinec 13:18; Hrušovany nad Jevišovkou, Lidická VÚPP → Horní Dunajovice, obecní úřad 13:33; Dolenice → Miroslav, autobusová stanice 14:22; Miroslav, rozcestí 4.0 → Miroslav, autobusová stanice 14:25 15:25 17:25; Hrušovany nad Jevišovkou, Lidická VÚPP → Tavíkovice, hostinec 14:40; Břežany, u hostince → Horní Dunajovice, obecní úřad 15:42 17:53 19:50; Hrušovany nad Jevišovkou, Lidická VÚPP → Miroslav, autobusová stanice 16:14; Jiřice u Miroslavi → Horní Dunajovice, obecní úřad 17:02; Miroslav, rozcestí 4.0 → Hostěradice, náměstí 19:40).

Before: 108 + 158 Miroslav, 108 + 158 Miroslav 14:40: 2 buses. Now 3. Typed 12:00-20:00, run-ons counted: 108 40 for 40 real; 158 21 for 22 real (both ways together).

- **108 + 158 Miroslav**, every 480, 4 rows, 1 bus
  - Brno, ÚAN Zvonařka → Miroslav, rozcestí 4.0: 14:40 16:40; 45 min; typed 339 459
  - Miroslav, rozcestí 4.0 → Miroslav, autobusová stanice: runs on as 158, 8 min
  - Miroslav, autobusová stanice → Miroslav, rozcestí 4.0: 15:45(-) 17:47; 8 min; typed 46 404
  - Miroslav, rozcestí 4.0 → Brno, ÚAN Zvonařka: runs on as 108, 45 min
- **108 + 158 Kašenec**, every 480, 4 rows, 1 bus
  - Brno, ÚAN Zvonařka → Miroslav, rozcestí 4.0: 13:40; 45 min; typed 279
  - Miroslav, rozcestí 4.0 → Miroslav, autobusová stanice: runs on as 158, 8 min
  - Miroslav, autobusová stanice → Miroslav, rozcestí 4.0: 14:48; 12 min; typed 347
  - Miroslav, rozcestí 4.0 → Brno, ÚAN Zvonařka: runs on as 108, 45 min
- **108 + 158 Hostěradice**, every 480, 4 rows, 1 bus
  - Brno, ÚAN Zvonařka → Miroslav, rozcestí 4.0: 18:55; 45 min; typed 114
  - Miroslav, rozcestí 4.0 → Hostěradice, náměstí: runs on as 158, 16 min
  - Hostěradice, náměstí → Miroslav, rozcestí 4.0: 12:59(-); 16 min; typed 238
  - Miroslav, rozcestí 4.0 → Brno, ÚAN Zvonařka: runs on as 108, 45 min

Through (blocks of 28 Sep: 108 13:40, 14:40, 16:40, 18:55 → 158; 158 14:48, 17:47 → 108; 158 4:59 → 108 5:15). Exact form, each on its real road: the 14:48 goes round Kašenec, točna (12 minutes, no other bus there), the 17:47 straight (8 minutes), so the 13:40 and 14:48 are a line of their own. The 14:40 bus stays at Miroslav until 6:17; typing the 6:17 needs one bus more, a 15:45 none. 158, 158 + 443 and 108 every 30 are unchanged; the trips of 108 and 158 with no slot (expresses, Dolenice shorts) had none before.

### 820

Real 12:00-20:00, 820: 11 one way (nádraží → Hrádek, škola 12:15; nádraží → Jaroslavice 13:30 14:30; Dyjákovice, škola → Hevlín, škola 13:44 15:24; nádraží → Hevlín, škola 14:00 15:00 16:00 17:00 19:00; nádraží → Strachotice, Micmanice 14:15); 7 the other (Hrádek, škola → nádraží 13:26; Hevlín, škola → Dyjákovice, škola 13:54; Jaroslavice → nádraží 14:12; Hevlín, škola → nádraží 14:59 15:59 16:59; Hevlín, škola → Jaroslavice 17:59).

Before: 820, 820 B: 2 buses. Now 2. Typed 12:00-20:00, run-ons counted: 820 21 for 18 real (both ways together).

- **820**, every 60, 2 rows, 2 buses
  - nádraží → Hevlín, škola: :00 (8 in 12:00-20:00, 3 with no real bus); 50 min; typed 59
  - Hevlín, škola → nádraží: :59 (8 in 12:00-20:00, 4 with no real bus); 51 min; typed 58

With its short trips the line has eight departures from Znojmo besides 820 Jaroslavice: every 60 gives eight, with the same 2 buses, at the minutes the Hevlín buses keep (:00, :59). The road back is that of the 14:59, by Hrádek, škola. 820 Jaroslavice is unchanged.

### 821

Real 12:00-20:00, 821: 10 one way (nádraží → Velký Karlov 12:30 15:10 16:10 17:10 19:10; nádraží → Dyjákovice, škola 13:04 14:44; nádraží → Valtrovice, Formosa 13:45; Dyjákovice, škola → Velký Karlov 14:00; nádraží → Božice, škola 14:07); 6 the other (Velký Karlov → nádraží 12:30 13:38 16:00 17:38; Valtrovice, Formosa → nádraží 14:22; Božice, škola → nádraží 15:10).

Before: 821, 821 + 820 Hevlín: 2 buses. Now 4. Typed 12:00-20:00, run-ons counted: 821 21 for 16 real (both ways together).

- **821**, every 90, 2 rows, 1 bus
  - nádraží → Velký Karlov: 12:45(-) 14:15(-) 15:45(-) 17:15(-) 18:45(-); 39 min; typed 74
  - Velký Karlov → nádraží: 12:03(-) 13:33(-) 15:03(-) 16:33(-) 18:03(-) 19:33(-); 40 min; typed 32
- **821 Křídlůvky**, every 480, 2 rows, 1 bus
  - nádraží → Velký Karlov: 12:30; 42 min; typed 209
  - Velký Karlov → nádraží: 13:38; 48 min; typed 277
- **821 Valtrovice**, every 480, 2 rows, 1 bus
  - nádraží → Valtrovice, Formosa: 13:45; 31 min; typed 284
  - Valtrovice, Formosa → nádraží: 14:22; 31 min; typed 321
- **821 + 820 Hevlín**, every 480, 3 rows, 1 bus
  - nádraží → Dyjákovice, škola: 14:44; 40 min; typed 343
  - Dyjákovice, škola → Hevlín, škola: runs on as 820, 6 min
  - Hevlín, škola → nádraží: empty, 49 min

Křídlůvky has one bus towards Znojmo, the 13:38 from Velký Karlov by Hrádek, škola and Tasovice, škola: exact, with the 12:30 out, 1 bus. The other four trips out and two back besides the through lines: every 90 gives five and six with 1 bus, the exact form needs 3. The minutes keep 8 minutes clear of the other 821 lines on the road. Valtrovice, Formosa has no other bus: its one trip each way exact. Block 821 14:44 → 820 15:24: through one way, closed empty as before. 821 Božice and 821 + 820 Velký Karlov (blocks 13:04 → 13:44, 13:54 → 14:00; 5 rows, all of the through round) are unchanged.

### 812

Real 12:00-20:00, 812: 6 one way (nádraží → Tavíkovice, hostinec 13:01 15:21 16:21 18:21; nádraží → Plaveč 13:41; nádraží → Rouchovany 14:21); 7 the other (Tavíkovice, hostinec → nádraží 13:00 14:50 16:45; Plaveč → nádraží 14:05; Rouchovany → nádraží 15:36; Tavíkovice, hostinec → Mikulovice, škola 18:42; Rouchovany → Tavíkovice, hostinec 19:24).

Before: 812, 812 + 443, 812 + 443 Horní Kounice, 812 + 443 Horní Kounice 16:45: 4 buses. Now 4. Typed 12:00-20:00, run-ons counted: 812 15 for 13 real (both ways together).

- **812**, every 120, 2 rows, 1 bus
  - nádraží → Tavíkovice, hostinec: 13:41 15:41(-) 17:41(-) 19:41(-); 61 min; typed 40
  - Tavíkovice, hostinec → nádraží: 12:45(-) 14:45(-) 16:45 18:45; 54 min; typed 104
- **812 + 443**, every 480, 3 rows, 1 bus
  - nádraží → Tavíkovice, hostinec: 19:17(-); 61 min; typed 136
  - Tavíkovice, hostinec → Moravský Krumlov žst: 12:24; 46 min; typed 203
  - Moravský Krumlov žst → nádraží: empty, 58 min
- **812 + 443 Horní Kounice**, every 480, 4 rows, 1 bus
  - nádraží → Tavíkovice, hostinec: 18:21; 54 min; typed 80
  - Tavíkovice, hostinec → Horní Kounice: 19:16; 11 min; typed 135
  - Horní Kounice → Tavíkovice, hostinec: 13:18(-); 11 min; typed 257
  - Tavíkovice, hostinec → nádraží: runs on as 812, 54 min
- **812 + 443 Němčičky**, every 480, 4 rows, 1 bus
  - nádraží → Tavíkovice, hostinec: 15:21; 57 min; typed 380
  - Tavíkovice, hostinec → Horní Kounice: 16:24; 11 min; typed 443
  - Horní Kounice → Tavíkovice, hostinec: 19:53(-); 11 min; typed 172
  - Tavíkovice, hostinec → nádraží: runs on as 812, 60 min

Through (blocks): 812 11:17 → 443 12:24; 812 15:21 → 443 16:24; 812 18:21 → 443 19:16; 443 3:53 → 812 4:05; 443 5:18 → 812 5:30. Horní Kounice is through both ways, two trips, exact, no empty run; the 15:21 goes by Němčičky (57 minutes) and the 18:21 straight (54, and it must be at Tavíkovice for the 19:16), so each is a line on its real road, 1 bus each. The 11:17 is through one way and keeps its empty return: closing it with the real 443 13:42 and 812 14:50 saves no bus and no real bus makes that turn. The rest, three trips out and four back with the shorts to Plaveč and Mikulovice folded in: every 120 gives four and four with 1 bus, the exact form needs 3. The way out is the road of the 13:01 (Křepice, Stupešice, Ratišovice). No slot, as before: Rouchovany 19:24 → Tavíkovice. 812 Rouchovany is unchanged.

### 443

Real 12:00-20:00, 443: 6 one way (Moravský Krumlov žst → Tavíkovice, hostinec 12:42 13:42 14:42 15:42 17:42 19:42); 8 the other (Tavíkovice, hostinec → Moravský Krumlov žst 12:24 13:14 14:14 15:24 17:24 18:24; Tavíkovice, hostinec → Horní Kounice 16:24 19:16).

Before: 443: 2 buses. Now 2. Typed 12:00-20:00, run-ons counted: 443 18 for 14 real (both ways together).

- **443**, every 90, 2 rows, 2 buses
  - Moravský Krumlov žst → Tavíkovice, hostinec: 12:12(-) 13:42 15:12(-) 16:42(-) 18:12(-) 19:42; 49 min; typed 41
  - Tavíkovice, hostinec → Moravský Krumlov žst: 12:34(-) 14:04(-) 15:34(-) 17:04(-) 18:34(-); 46 min; typed 63

Its 13:42 and 15:24 were on 812 + 443 and the 17:42 had no slot. Five trips out and four back besides the through lines: every 90 gives six and five with 2 buses, the exact form needs 3. The minutes keep 10 minutes clear of the through buses at Tavíkovice 12:24 and 14:14.

### 432 + 810

Real 12:00-20:00, 432: 13 one way (Ivančice, náměstí → nádraží 12:38 13:38 14:38 15:38 17:38; Ivančice, náměstí → Moravský Krumlov AN 12:58 13:58 14:58 15:58 16:58 18:18 19:48; Ivančice, náměstí → Hostěradice, náměstí 16:38); 12 the other (Moravský Krumlov AN → Ivančice, náměstí 12:49 13:29 14:29 15:29 16:29 18:49; nádraží → Ivančice, náměstí 12:56 13:56 14:56 15:56 16:56 18:56).

Before: 432, 432 Moravský Krumlov, 432 Moravský Krumlov 12:49, 432 + 810: 5 buses. Now 5. Typed 12:00-20:00, run-ons counted: 432 34 for 25 real (both ways together).

- **432**, every 60, 2 rows, 3 buses
  - Ivančice, náměstí → nádraží: :38 (8 in 12:00-20:00, 2 with no real bus); 75 min; typed 37
  - nádraží → Ivančice, náměstí: :56 (8 in 12:00-20:00, 2 with no real bus); 76 min; typed 55
- **432 Moravský Krumlov**, every 60, 2 rows, 1 bus
  - Ivančice, náměstí → Moravský Krumlov AN: :58 (8 in 12:00-20:00, 3 with no real bus); 23 min; typed 57
  - Moravský Krumlov AN → Ivančice, náměstí: :29 (8 in 12:00-20:00, 4 with no real bus); 24 min; typed 28
- **432 + 810**, every 480, 3 rows, 1 bus
  - Ivančice, náměstí → Hostěradice, náměstí: 16:38; 46 min; typed 457
  - Hostěradice, náměstí → nádraží: 17:26; 42 min; typed 25
  - nádraží → Ivančice, náměstí: 18:56; 76 min; typed 115

Through (block 432 16:38 → 810 17:26), closed with the real 432 18:56 instead of an empty run: exact. Long trips: six each way with it, seven from Moravský Krumlov to Hostěradice. Every 90 (2 buses) was one short there, so every 60 at the real minutes (Ivančice :38, Znojmo :56), 3 buses, as many as the exact form; it runs together with 432 + 810 at Ivančice 16:38 and Znojmo 18:56. Short trips, seven and six: every 60 gives eight with 1 bus, the exact form needs 2; they keep a line of their own for Budkovice and Rokytná. Towards Znojmo the long line goes through Kadov, which no other line here serves. Petrovice has one bus that way (the 16:38) for four real ones: no real bus serves both, and two lines every 120, one by each, need 4 buses. It is on the way back and on 445 every hour. 810 is unchanged.

### 816

Real 12:00-20:00, 816: 12 one way (nádraží → Vranov nad Dyjí, Zámecký hotel 12:02 13:02 14:02 14:32 16:02 18:02; nádraží → Vratěnín 13:32 15:02 17:02 19:02; nádraží → Lesná, penzion 13:55 14:55); 8 the other (Vranov nad Dyjí, Zámecký hotel → nádraží 13:15 15:15 17:15; Vratěnín → nádraží 13:28 15:28 17:28; Lesná, penzion → nádraží 13:55 14:55).

Before: 816 Vratěnín, 816 Vratěnín B, 816 Vranov, 816 + 830 Šumná + 831, 816 + 830 Štítary: 5 buses. Now 4. Typed 12:00-20:00, run-ons counted: 816 27 for 20 real (both ways together).

- **816 Vratěnín**, every 480, 2 rows, 2 buses
  - nádraží → Vratěnín: 13:32 15:02 17:02; 78 min; typed 1 271 361
  - Vratěnín → nádraží: 15:28 17:28 19:28(-); 80 min; typed 27 147 387
- **816 Vranov**, every 90, 2 rows, 1 bus
  - nádraží → Vranov nad Dyjí, Zámecký hotel: 13:02 14:32 16:02 17:32(-) 19:02; 34 min; typed 1
  - Vranov nad Dyjí, Zámecký hotel → nádraží: 12:25(-) 13:55(-) 15:25(-) 16:55(-) 18:25(-) 19:55(-); 33 min; typed 54
- **816 + 830 Šumná**, every 480, 4 rows, 1 bus
  - nádraží → Lesná, penzion: 13:55; 29 min; typed 294
  - Lesná, penzion → Šumná, obecní úřad: runs on as 830, 7 min
  - Šumná, obecní úřad → Lesná, penzion: 14:51; 3 min; typed 350
  - Lesná, penzion → nádraží: runs on as 816, 35 min

Through (blocks 816 13:55 → 830 14:25 and 830 14:51 → 816 14:55): Šumná, 4 rows, its tail 16:02 / 17:35 cut off. Vratěnín: three trips besides 816 + 830 Dešná (whose 11:02 slot is the real 19:02), so exact, balanced by the real 11:28. Vranov: four trips out and only the 15:15 back. The longest interval with four trips is 120; every 90 needs the same 1 bus and hits the real 13:02, 14:32 and 16:02; every 120 would hit 14:02 and 16:02 but leave Znojmo together with the through buses of 12:02 and 18:02, so 90. The exact form needs 3 buses. 816 + 830 Dešná and 816 + 831 Podhradí are unchanged.

### 830

Real 12:00-20:00, 830: 10 one way (Lesná, penzion → Lubnice, škola 12:25 14:25; Vratěnín → Dešná 12:40; Lesná, penzion → Štítary, obecní úřad 13:25 16:25; Lesná, penzion → Šumná, obecní úřad 14:25; Vranov nad Dyjí, Zámecký hotel → Štítary, obecní úřad 14:45; Lesná, penzion → Bítov, náměstí 15:25 19:25; Lesná, penzion → Lubnice, u kostela 17:25); 9 the other (Bítov, náměstí → Lesná, penzion 12:53 17:53; Dešná → Vratěnín 13:07; Lubnice, škola → Lesná, penzion 13:21 15:31; Štítary, obecní úřad → Lesná, penzion 13:43 15:13; Šumná, obecní úřad → Lesná, penzion 14:51; Lubnice, u kostela → Vranov nad Dyjí, Zámecký hotel 19:12).

Before: 830: 1 bus. Now 2. Typed 12:00-20:00, run-ons counted: 830 24 for 19 real (both ways together).

- **830**, every 60, 2 rows, 2 buses
  - Lesná, penzion → Lubnice, škola: :25 (8 in 12:00-20:00, 1 with no real bus); 50 min; typed 24
  - Lubnice, škola → Lesná, penzion: :20 (8 in 12:00-20:00, 7 with no real bus); 63 min; typed 19

830 was cut: Štítary trips on 816 + 830 Štítary, others without a slot. All its short trips run on the road to Lubnice, so they count there: six out and five back besides the through lines. The longest interval with six is 90; every 60 needs the same 2 buses and keeps every real minute at Lesná (:25, where 816 is met), so 60. Back at Štítary (:12) only the 19:51 (Lubnice 19:12) is far off, 21 minutes. It comes back by Zblovice, as the real 13:21 does (63 minutes instead of 53, still 2 buses): Zblovice has three real buses (12:02 and 16:02 towards Bítov, 13:49 towards Lesná) and had one. The exact form with a line to Štítary needs 3. 830 + 816 is unchanged at 6 rows: blocks 830 13:43 → 816 13:55 and 816 14:55 → 830 15:25, the other two rows (13:25, 17:53) are the real trips that close the round, 1 bus and no empty run.

### 831

Real 12:00-20:00, 831: 5 one way (Vranov nad Dyjí, Zámecký hotel → Podhradí nad Dyjí 12:35; Vranov nad Dyjí, Zámecký hotel → Uherčice, u parku 14:05 15:35 17:35 19:35); 3 the other (Podhradí nad Dyjí → Vranov nad Dyjí, Zámecký hotel 12:53; Uherčice, u parku → Vranov nad Dyjí, Zámecký hotel 14:42 16:42).

Before: 831 + 816: 1 bus. Now 2. Typed 12:00-20:00, run-ons counted: 831 10 for 8 real (both ways together).

- **831**, every 480, 2 rows, 1 bus
  - Vranov nad Dyjí, Zámecký hotel → Uherčice, u parku: 14:05 15:35 17:35; 31 min; typed 34 304 394
  - Uherčice, u parku → Vranov nad Dyjí, Zámecký hotel: 12:02(-) 14:42 16:12(-); 32 min; typed 181 341 431
- **831 + 816**, every 480, 4 rows, 1 bus
  - Uherčice, u parku → Vranov nad Dyjí, Zámecký hotel: 16:42; 32 min; typed 461
  - Vranov nad Dyjí, Zámecký hotel → nádraží: runs on as 816, 33 min
  - nádraží → Vranov nad Dyjí, Zámecký hotel: 18:02; 32 min; typed 61
  - Vranov nad Dyjí, Zámecký hotel → Uherčice, u parku: 19:35; 31 min; typed 154

Through (block 831 16:42 → 816 17:15), closed with the real 816 18:02 and 831 19:35, 4 rows. Three trips out and one back are left: exact form, 1 bus, with the real 4:02 (20:02) and a 16:12 with no real bus; the real 9:42 instead of it would need a second bus.

### 440

Real 12:00-20:00, 440: 7 one way (Moravský Krumlov, průmyslová zóna → Moravský Krumlov žst 14:09; Moravský Krumlov žst → Moravský Krumlov žst 15:12 16:12 16:42 17:12 17:42; Moravský Krumlov žst → Moravský Krumlov, Rakšice, restaurace 18:12); 2 the other (Moravský Krumlov, Rakšice, restaurace → Moravský Krumlov, průmyslová zóna 13:14; Moravský Krumlov, Rakšice, restaurace → Moravský Krumlov žst 19:49).

Before: MHD Moravský Krumlov: 1 bus. Now 2. Typed 12:00-20:00, run-ons counted: 440 9 for 9 real (both ways together).

- **MHD Moravský Krumlov**, every 480, 1 row, 1 bus
  - Moravský Krumlov žst → Moravský Krumlov žst: 15:12 16:12 16:42 17:12 17:42 19:42(-); 27 min; typed 11 41 161 371 431 461
- **MHD Moravský Krumlov průmyslová zóna**, every 480, 3 rows, 1 bus
  - Moravský Krumlov, Rakšice, restaurace → Moravský Krumlov, průmyslová zóna: 13:14; 24 min; typed 253
  - Moravský Krumlov, průmyslová zóna → Moravský Krumlov žst: 14:09; 30 min; typed 308
  - Moravský Krumlov žst → Moravský Krumlov, Rakšice, restaurace: 18:12; 19 min; typed 71

The loop is one row with its real trips, 1 bus, as many as every 60 would need, so it stays exact; the 19:42 stands for the last bus back (at the railway station 20:09, as the real 19:49 from Rakšice). The industrial zone is a triangle of three real trips, no empty run.

### 810

Real 12:00-20:00, 810: 7 one way (nádraží → Oleksovice, hostinec 12:42 13:42; nádraží → Vítonice 14:52; nádraží → Miroslav, autobusová stanice 15:12 17:32; nádraží → Hostěradice, náměstí 16:42 19:37); 4 the other (Oleksovice, hostinec → nádraží 13:28 14:18; Vítonice → nádraží 15:26; Hostěradice, náměstí → nádraží 17:26).

Before: 810: 3 buses. Now 2. Typed 12:00-20:00, run-ons counted: 810 17 for 11 real (both ways together).

- **810**, every 60, 2 rows, 2 buses
  - nádraží → Hostěradice, náměstí: :42 (8 in 12:00-20:00, 5 with no real bus); 46 min; typed 41
  - Hostěradice, náměstí → nádraží: :30 (8 in 12:00-20:00, 8 with no real bus); 47 min; typed 29

After the kraj-wide review. Seven real trips from Znojmo and four back; two each way were typed on it, the last from Znojmo at 13:42, so nobody could reach Bantice or Oleksovice after that. On 18 Dec and in the first version of this check the missing trips were called buses going home and the gap at Hostěradice, lom an artefact: wrong, these villages have no other line. Every 60 gives eight each way with 2 buses, one fewer than before, at the real minute of the 12:42, 13:42 and 16:42. It runs to Hostěradice, náměstí: four of the seven real buses go there or further, and 46 + 2 + 47 + 25 minutes is still 120, 2 buses. Out by the road of the 16:42; back Hostěradice :30, Oleksovice :40, by Stošíkovice na Louce as the 13:28 (no real trip runs that road from Hostěradice: its first 10 minutes are those of the 17:26). Back the 13:28 is 12 minutes off, the 14:18 and 15:26 are 22; the 17:26 is typed on 432 + 810, 4 minutes before the 17:30. An earlier start is not possible (the bus arrives at :28), a later one is further from the real buses. Miroslav (15:12, 17:32) is a change to 158, which leaves Hostěradice at 13:24 to 17:24 and 19:24, 56 minutes after the 810 arrives; from the 810 of 17:28 it is almost two hours.

### 442

Real 12:00-20:00, 442: 6 one way (Moravský Krumlov žst → Rouchovany 13:42 16:42 18:42; Moravský Krumlov AN → Rouchovany 14:30; Moravský Krumlov žst → Hrotovice AN 14:42; Moravský Krumlov AN → Rešice, restaurace 15:50); 4 the other (Hrotovice AN → Moravský Krumlov žst 13:10 16:10; Rouchovany → Moravský Krumlov AN 14:24 15:12).

Before: 442 Hrotovice, 442 Rouchovany: 4 buses. Now 2. Typed 12:00-20:00, run-ons counted: 442 16 for 10 real (both ways together).

- **442**, every 60, 2 rows, 2 buses
  - Moravský Krumlov žst → Hrotovice AN: :42 (8 in 12:00-20:00, 4 with no real bus); 54 min; typed 41
  - Hrotovice AN → Moravský Krumlov žst: :45 (8 in 12:00-20:00, 8 with no real bus); 54 min; typed 44

The same mistake as on 810: from Moravský Krumlov nothing was typed after 14:50, though real buses leave at 15:50, 16:50 and 18:50; Dobřínsko, Dolní and Horní Dubňany and Rešice have no other line. The three ends (Rešice, Rouchovany, Hrotovice) lie on one road: one line to the farthest. Every 60 and every 90 both need 2 buses; every 60 keeps five of the six real minutes, so 60. 2 buses instead of 4, no empty run. Out by the road of the 11:42 with Tulešice, křižovatka, as the 14:30 and both real buses back run (54 minutes; the 14:50 leaves the stop out and takes 51): Hrotovice :36, back at :45 as before.

### 446

Real 12:00-20:00, 446: 6 one way (Moravský Krumlov AN → Loděnice, škola 12:16; Jezeřany-Maršovice, točna → Loděnice, škola 12:55; Jezeřany-Maršovice, točna → Loděnice, obecní úřad 14:03 15:45; Moravský Krumlov AN → Loděnice, obecní úřad 14:46 16:46); 5 the other (Loděnice, škola → Jezeřany-Maršovice, točna 12:47 13:55 15:19; Loděnice, obecní úřad → Moravský Krumlov AN 16:00; Loděnice, obecní úřad → Jezeřany-Maršovice, točna 19:00).

Before: 446: 1 bus. Now 1. Typed 12:00-20:00, run-ons counted: 446 12 for 11 real (both ways together).

- **446**, every 120, 2 rows, 1 bus
  - Moravský Krumlov AN → Loděnice, obecní úřad: 12:46(-) 14:46 16:46 18:46(-); 26 min; typed 105
  - Loděnice, obecní úřad → Moravský Krumlov AN: 12:00(-) 14:00(-) 16:00 18:00(-); 25 min; typed 59

Jezeřany-Maršovice had one bus from Moravský Krumlov for three real ones. Every 120 the whole way, 1 bus as before and two rows instead of four: exact 14:46, 16:46 and 16:00. The short turns Loděnice – Jezeřany (12:47, 15:19) go; with 164 + 446 the village has as many buses to and from Loděnice as really.

### 825

Real 12:00-20:00, 825: 7 one way (nádraží → Hluboké Mašůvky, hostinec 12:01 13:21 14:21; nádraží → Plenkovice, u rybníka 15:21 16:21 17:21 19:21); 5 the other (Hluboké Mašůvky, hostinec → nádraží 12:39 13:59 14:59; Plenkovice, u rybníka → nádraží 16:03 18:03).

Before: 825, 825 Plenkovice: 3 buses. Now 2. Typed 12:00-20:00, run-ons counted: 825 16 for 12 real (both ways together).

- **825**, every 60, 2 rows, 2 buses
  - nádraží → Hluboké Mašůvky, hostinec: :21 (8 in 12:00-20:00, 2 with no real bus); 33 min; typed 20
  - Hluboké Mašůvky, hostinec → nádraží: :59 (8 in 12:00-20:00, 6 with no real bus); 36 min; typed 58

One line. Until the evening of 22 Dec it was 825 every 480 and 825 Plenkovice every 480, then every 120, which left Znojmo together at 13:21 (and Plenkovice at 14:03) for one real bus, while the real 16:21 had none. The trips use two roads of the same length, by Kasárna (3 out, 3 back) and by Přímětice, Plenkovická and Mramotice, u hřbitova (4 out, 2 back). Every 60 by the second gives eight each way with 2 buses instead of 3, exact from Znojmo from 13:21 on and at Hluboké Mašůvky 13:59 and 14:59 and Plenkovice 16:03 and 18:03. The road: Přímětice, Plenkovická and Mramotice, u hřbitova have only 804 + 807 besides; Kasárna has 815 every hour and 815 Blanné every two hours each way. The stops are those of the 15:21 and 16:03 with the last 4 minutes, Plenkovice to Hluboké Mašůvky, of the 14:21 and 14:59; no real trip runs that road to Hluboké Mašůvky, the running times are the same as by Kasárna (33 and 36 minutes). Kasárna then has 12 buses from Znojmo for 13 real ones (12 for 11 back), Mramotice, u čekárny 4 to Znojmo for 5 (12 for 9 the other way).

### 835

Real 12:00-20:00, 835: 4 one way (Lechovice, zámek → Kyjovice 13:10; Lechovice, zámek → Žerotice, požární zbrojnice 14:00 15:00 17:00); 5 the other (Prosiměřice, hostinec → Lechovice, zámek 12:49; Kyjovice → Lechovice, zámek 13:35; Žerotice, požární zbrojnice → Lechovice, zámek 14:31 15:31; Žerotice, požární zbrojnice → Prosiměřice, hostinec 17:31).

Before: 835: 1 bus. Now 1. Typed 12:00-20:00, run-ons counted: 835 16 for 9 real (both ways together).

- **835**, every 60, 2 rows, 1 bus
  - Lechovice, zámek → Žerotice, požární zbrojnice: :00 (8 in 12:00-20:00, 5 with no real bus); 25 min; typed 59
  - Žerotice, požární zbrojnice → Lechovice, zámek: :31 (8 in 12:00-20:00, 5 with no real bus); 24 min; typed 30

Kyjovice had 6 buses for 10. Every 60 needs the same 1 bus and hits every real minute but the 13:10 and 12:49 (ten minutes).

### 815 by Kravsko

Real 12:00-20:00, 815: 10 one way (Moravské Budějovice AN → nádraží 12:04 14:04 15:04 16:04 18:04 19:58; nádraží → Blanné 12:15 13:45 18:10; nádraží → Pavlice, na kopci 14:40); 9 the other (Blanné → nádraží 12:56 17:16; nádraží → Moravské Budějovice AN 13:10 14:10 15:10 16:10 17:10 19:10; Pavlice, na kopci → nádraží 15:51).

Before: 815 Pavlice: 1 bus. Now 1. Typed 12:00-20:00, run-ons counted: 815 24 for 19 real (both ways together).

- **815 Blanné**, every 120, 2 rows, 1 bus
  - nádraží → Blanné: 12:40(-) 14:40 16:40(-) 18:40(-); 41 min; typed 99
  - Blanné → nádraží: 13:26(-) 15:26(-) 17:26(-) 19:26(-); 42 min; typed 25

Kravsko had 11 buses for 17 (815 and 825). The short trips by Kravsko, škola go to Blanné and Pavlice, three out and two back: every 120 to Blanné, four each way, the same 1 bus. The minutes fall between those of 825 (13 minutes at Kravsko). 815 every 60 is unchanged.

### 441

Real 12:00-20:00, 441: 6 one way (Moravský Krumlov žst → Dukovany, obec 13:42 19:42; Moravský Krumlov žst → Dukovany, EDU 14:42 16:42; Moravský Krumlov žst → Hrotovice AN 15:42 18:42); 6 the other (Dukovany, obec → Moravský Krumlov žst 12:43 14:15; Dukovany, EDU → Moravský Krumlov žst 15:38 17:38; Hrotovice AN → Moravský Krumlov žst 16:28 19:28).

Before: 441 EDU, 441 Hrotovice: 3 buses. Now 2. Typed 12:00-20:00, run-ons counted: 441 16 for 12 real (both ways together).

- **441**, every 60, 2 rows, 2 buses
  - Moravský Krumlov žst → Hrotovice AN: :42 (8 in 12:00-20:00, 2 with no real bus); 46 min; typed 41
  - Hrotovice AN → Moravský Krumlov žst: :30 (8 in 12:00-20:00, 6 with no real bus); 44 min; typed 29

Second pass. Jamolice: 6 real trips each way, 4 typed. The three ends lie on one road (village, power station, Hrotovice), so one line to the farthest. Every 90 and every 60 both need 2 buses; every 60 keeps all six real minutes at Moravský Krumlov (:42) and is 2 minutes from the real ones back, so 60.

### 450

Real 12:00-20:00, 450: 6 one way (Miroslav, autobusová stanice → Jiřice u Miroslavi 12:10 13:10 14:46 15:46 16:46 18:46); 5 the other (Jiřice u Miroslavi → Miroslav, autobusová stanice 12:01 13:01 14:06 15:36 17:36).

Before: 450: 1 bus. Now 1. Typed 12:00-20:00, run-ons counted: 450 11 for 11 real (both ways together).

- **450**, every 90, 2 rows, 1 bus
  - Miroslav, autobusová stanice → Jiřice u Miroslavi: 12:16(-) 13:46(-) 15:16(-) 16:46 18:16(-) 19:46(-); 39 min; typed 45
  - Jiřice u Miroslavi → Miroslav, autobusová stanice: 13:05(-) 14:35(-) 16:05(-) 17:35 19:05(-); 39 min; typed 4

Second pass. 6 and 5 real trips, 3 typed each way. Every 90 gives six and five with the same 1 bus (every 60 needs 2).

### 164 + 446

Real 12:00-20:00, 164: 10 one way (Loděnice, škola → Moravský Krumlov AN 13:05; Pohořelice, náměstí → Loděnice, škola 13:39; Pohořelice, průmyslová zóna jih → Moravský Krumlov AN 14:04; Olbramovice, restaurace → Moravský Krumlov AN 14:34; Pohořelice, náměstí → Moravský Krumlov AN 14:39 15:39 16:39 17:39; Pohořelice, náměstí → Kubšice, křižovatka 16:10; Pohořelice, náměstí → Loděnice, obecní úřad 18:44); 10 the other (Moravský Krumlov AN → Pohořelice, průmyslová zóna jih 12:54; Moravský Krumlov AN → Olbramovice, restaurace 14:01 15:04 18:41; Loděnice, obecní úřad → Pohořelice, náměstí 14:10; Moravský Krumlov AN → Pohořelice, náměstí 14:34 15:34 16:34 17:41; Olbramovice, restaurace → Pohořelice, náměstí 19:30).
Real 12:00-20:00, 446: 6 one way (Moravský Krumlov AN → Loděnice, škola 12:16; Jezeřany-Maršovice, točna → Loděnice, škola 12:55; Jezeřany-Maršovice, točna → Loděnice, obecní úřad 14:03 15:45; Moravský Krumlov AN → Loděnice, obecní úřad 14:46 16:46); 5 the other (Loděnice, škola → Jezeřany-Maršovice, točna 12:47 13:55 15:19; Loděnice, obecní úřad → Moravský Krumlov AN 16:00; Loděnice, obecní úřad → Jezeřany-Maršovice, točna 19:00).

Before: 164, 164 + 446: 3 buses. Now 3. Typed 12:00-20:00, run-ons counted: 164 20 for 20 real; 446 12 for 11 real (both ways together).

- **164**, every 60, 2 rows, 2 buses
  - Pohořelice, náměstí → Moravský Krumlov AN: :39 (8 in 12:00-20:00, 3 with no real bus); 50 min; typed 38
  - Moravský Krumlov AN → Pohořelice, náměstí: :34 (8 in 12:00-20:00, 5 with no real bus); 59 min; typed 33
- **164 + 446**, every 480, 4 rows, 1 bus
  - Pohořelice, náměstí → Loděnice, obecní úřad: 13:39 18:44; 16 min; typed 103 278
  - Loděnice, obecní úřad → Jezeřany-Maršovice, točna: runs on as 446, 7 min
  - Jezeřany-Maršovice, točna → Loděnice, obecní úřad: 12:15(-) 14:03; 7 min; typed 194 302
  - Loděnice, obecní úřad → Pohořelice, náměstí: runs on as 164, 13 min

Second pass, 164: 8 real trips each way at Rakšice, 4 typed. Every 60 gives eight at the real minutes (Pohořelice :39, Moravský Krumlov :34) with the same 2 buses. Its 13:39 leaves Pohořelice together with the through bus. 164 + 446: through both ways (blocks 164 13:39 → 446 13:55; 446 14:03 → 164 14:10; 164 18:44 → 446 19:00; 446 20:15 → 164 20:24): two real trips each way, so the empty return goes. The turn at Jezeřany 14:03 is the timetable's own. 446 is unchanged.

### MHD Znojmo 801

Real 12:00-20:00, MHD Znojmo 801: 11 one way (nádraží → Kuchařovice, točna 12:53 14:43 15:53 19:13; náměstí Komenského → Nemocnice 13:47; sýpka → Kuchařovice, točna 14:00 15:11 16:11; nádraží → Nemocnice 15:03 17:03; sýpka → Nemocnice 17:41); 11 the other (Kuchařovice, točna → náměstí Komenského 12:41; Kuchařovice, točna → sýpka 13:41 15:11 16:11 17:41 19:41; Nemocnice → nádraží 14:15 18:35; Kuchařovice, točna → nádraží 14:41 16:41; Nemocnice → sýpka 15:35).

Before: MHD Znojmo 801: 3 buses. Now 3. Typed 12:00-20:00, run-ons counted: MHD Znojmo 801 24 for 22 real (both ways together).

- **MHD Znojmo 801**, every 60, 2 rows, 2 buses
  - Kuchařovice, točna → sýpka: :41 (8 in 12:00-20:00, 0 with no real bus); 28 min; typed 40
  - sýpka → Kuchařovice, točna: :11 (8 in 12:00-20:00, 6 with no real bus); 30 min; typed 10
- **MHD Znojmo 801 Nemocnice**, every 120, 2 rows, 1 bus
  - Nemocnice → nádraží: 12:15(-) 14:15 16:15(-) 18:15(-); 21 min; typed 74
  - nádraží → Nemocnice: 13:03(-) 15:03 17:03 19:03(-); 23 min; typed 2

Second pass. Between Kuchařovice and the station 11 real trips each way, 8 typed; to Hradiště 6 and 4, to the hospital 4 and 3, both typed 0. Both side roads have three trips or more each way, so each end gets a plain line: Hradiště every 60 (8), hospital every 120 (4), together 12 each way on the common road with the same 3 buses. The minutes keep the two lines about 20 minutes apart at the station.

### MHD Znojmo 802

Real 12:00-20:00, MHD Znojmo 802: 12 one way (Nemocnice → U Řeky 12:21 12:56 13:46 14:26 14:46 15:26 15:46 16:26 16:46 17:46 18:46; Jubilejní park → Nesachleby 19:50); 14 the other (U Řeky → nádraží 12:19; nádraží → Nemocnice 12:35; U Řeky → Nemocnice 12:59 13:19 13:59 14:19 14:59 15:19 15:59 16:19 18:19; U Řeky → Jubilejní park 16:59; Nesachleby → Nemocnice 17:16; Nesachleby → Jubilejní park 19:16).

Before: MHD Znojmo 802: 3 buses. Now 2. Typed 12:00-20:00, run-ons counted: MHD Znojmo 802 32 for 26 real (both ways together).

- **MHD Znojmo 802**, every 30, 2 rows, 2 buses
  - U Řeky → Nemocnice: :19 :49 (16 in 12:00-20:00, 8 with no real bus); 27 min; typed 18
  - Nemocnice → U Řeky: :21 :51 (16 in 12:00-20:00, 15 with no real bus); 23 min; typed 20

Second pass. 13 and 12 real trips at the station, 8 typed: every 30 gives 16 (every 60 gives 8), 2 buses instead of 3. The trips from and to Nesachleby (17:16, 19:16, 19:50) count on the road from Oblekovice; Nesachleby has 804.

### MHD Znojmo 803

Real 12:00-20:00, MHD Znojmo 803: 19 one way (Pod Soudním vrchem → nádraží 12:30; Nemocnice → Dobšice, požární zbrojnice 12:48 13:13 13:53 14:13 14:33 14:53 15:13 15:33 15:53 16:08 16:48 17:58 18:28; Pod Soudním vrchem → Dobšice, požární zbrojnice 13:35 16:30 17:10 17:30 19:00); 20 the other (nádraží → Pod Soudním vrchem 12:16 13:11; Dobšice, požární zbrojnice → Nemocnice 12:44 13:27 13:49 14:09 14:29 14:49 15:09 15:29 16:09 17:04 17:44; nádraží → Nemocnice 13:26; Dobšice, požární zbrojnice → Pod Soudním vrchem 15:49 16:29 16:44 17:24 18:34 19:34).

Before: MHD Znojmo 803: 4 buses. Now 4. Typed 12:00-20:00, run-ons counted: MHD Znojmo 803 48 for 39 real (both ways together).

- **MHD Znojmo 803**, every 20, 2 rows, 4 buses
  - Nemocnice → Dobšice, požární zbrojnice: :13 :33 :53 (24 in 12:00-20:00, 16 with no real bus); 30 min; typed 12
  - Dobšice, požární zbrojnice → Nemocnice: :09 :29 :49 (24 in 12:00-20:00, 14 with no real bus); 27 min; typed 8

Second pass. 21 and 19 real trips at Pražská Kolonka, 8 typed: every 20 gives 24 (every 30 gives 16), at the real minutes, with the same 4 buses. The trips that turn at Pod Soudním vrchem are folded in. All buses go round by Dobšice, MŠ, which has no other line; without it 3 buses would do.

### MHD Znojmo 804

Real 12:00-20:00, MHD Znojmo 804: 37 one way (Nesachleby → hřbitov 12:09 12:54 13:34 14:04 14:44 15:14 15:44 16:14 16:44 17:59 19:34; točna → hřbitov 12:26 12:41 13:06 13:16 13:26 13:56 14:16 14:26 14:36 14:56 15:06 15:26 15:36 15:56 16:06 16:26 16:36 17:46 18:16 18:36 18:56 19:16; točna → K Suchopádu 13:46 17:01 17:31; U Řeky → hřbitov 17:17); 37 the other (hřbitov → Nesachleby 12:16 13:01 13:31 14:11 14:37 15:07 15:37 16:07 16:36 17:21 18:02 19:01; hřbitov → točna 12:26 12:46 13:11 13:17 13:41 13:51 13:57 14:31 14:51 15:01 15:21 15:31 15:51 16:01 16:21 16:51 17:01 17:36 18:37 19:17 19:41; nádraží → točna 12:51; K Suchopádu → točna 14:19 17:49 18:19).

Before: MHD Znojmo 804 hřbitov 13:01, MHD Znojmo 804 točna 13:06, MHD Znojmo 804 hřbitov 13:17, MHD Znojmo 804 točna 13:26, MHD Znojmo 804 Nesachleby 12:54 + točna 13:16, MHD Znojmo 804 hřbitov 13:11 + 807, MHD Znojmo 804 točna 13:46: 8 buses. Now 10. Typed 12:00-20:00, run-ons counted: MHD Znojmo 804 104 for 74 real (both ways together).

- **MHD Znojmo 804**, every 15, 2 rows, 4 buses
  - točna → hřbitov: :11 :26 :41 :56 (32 in 12:00-20:00, 22 with no real bus); 25 min; typed 10
  - hřbitov → točna: :14 :29 :44 :59 (32 in 12:00-20:00, 14 with no real bus); 25 min; typed 13
- **MHD Znojmo 804 Nesachleby**, every 30, 2 rows, 3 buses
  - Nesachleby → hřbitov: :14 :44 (16 in 12:00-20:00, 11 with no real bus); 32 min; typed 13
  - hřbitov → Nesachleby: :07 :37 (16 in 12:00-20:00, 9 with no real bus); 34 min; typed 6
- **MHD Znojmo 804 K Suchopádu**, every 480, 2 rows, 1 bus
  - točna → K Suchopádu: 13:46 17:31; 30 min; typed 30 285
  - K Suchopádu → točna: 14:19 18:19; 27 min; typed 78 318
- **MHD Znojmo 804 K Suchopádu via Nemocnice**, every 480, 2 rows, 1 bus
  - točna → K Suchopádu: 17:01; 35 min; typed 0
  - K Suchopádu → točna: 17:49; 27 min; typed 48
- **MHD Znojmo 804 + 807**, every 480, 5 rows, 1 bus
  - Nesachleby → hřbitov: 16:44; 27 min; typed 463
  - hřbitov → u čekárny: runs on as 835807, 9 min
  - u čekárny → hřbitov: 17:26; 10 min; typed 25
  - hřbitov → točna: runs on as 835804, 25 min
  - točna → Nesachleby: empty, 9 min

Through (blocks 804 16:44 → 807 17:11, 807 17:26 → 804 17:36): a line of its own, 9 empty minutes from točna to Nesachleby; its 16:44 is also a slot of the Nesachleby line, doubled rather than cut. točna – hřbitov: up to five trips an hour between 13:00 and 17:00 (16 and 15 in the four hours), so every 15 (17 typed), 4 buses; every 20 with 3 buses would match the eight-hour count but thin the busiest hours. Every real trip is within 7 minutes of a slot. K Suchopádu (no other bus): the real trips exact; the 17:01 goes by the hospital (35 minutes), so it has a line of its own with the 17:49 back, 1 bus each. Nesachleby – hřbitov: 11 and 12 trips: every 30 (every 60 gives eight), 3 buses, exact from 14:37 to 16:44. The minutes at točna (:11) and hřbitov (:14) are set so that the buses to and from Nesachleby run between them, 5 to 10 minutes apart. No slot, as before: 12:51 from the station.

### Coach 102

Real 12:00-20:00, Coach 102: 2 one way (Praha, ÚAN Florenc → nádraží 12:00 18:00); 2 the other (nádraží → Praha, ÚAN Florenc 13:00 16:30).

Before: not on the sheet. Now 2 coaches. Typed 12:00-20:00, run-ons counted: Coach 102 4 for 4 real (both ways together).

- **102**, every 240, 2 rows, 2 buses
  - nádraží → Praha, ÚAN Florenc: 12:30(-) 16:30; 195 min; typed 209
  - Praha, ÚAN Florenc → nádraží: 12:00 16:00(-); 190 min; typed 179

New on the sheet: both coaches recorded on the line are known now (registers/JMK/2026-12-22, coaches_other_sheets.md). Three real coaches each way over the day: every 240 gives three each way with the 2 recorded coaches, the exact form needs 4. Exact: Znojmo 16:30, Praha 8:00 and 12:00.

### MHD Znojmo 807

Real 12:00-20:00, MHD Znojmo 807: 14 one way (točna → Koželužská u mostu 12:04 12:49 13:49 14:19 14:49 15:19 15:49 16:49 18:04; točna → nádraží 13:19 16:19 17:19 19:04; u čekárny → hřbitov 17:26); 14 the other (Koželužská u mostu → točna 12:41 13:26 14:26 14:56 15:26 15:56 16:26 17:26 18:41; nádraží → točna 13:58 16:58 17:58 19:43; hřbitov → u čekárny 17:11).

Before: MHD Znojmo 807, MHD Znojmo 807 nádraží: 2 buses. Now 3. Typed 12:00-20:00, run-ons counted: MHD Znojmo 807 42 for 28 real (both ways together).

- **MHD Znojmo 807**, every 30, 2 rows, 2 buses
  - točna → Koželužská u mostu: :19 :49 (16 in 12:00-20:00, 6 with no real bus); 22 min; typed 18
  - Koželužská u mostu → točna: :26 :56 (16 in 12:00-20:00, 9 with no real bus); 21 min; typed 25
- **MHD Znojmo 807 nádraží**, every 120, 2 rows, 1 bus
  - točna → nádraží: 13:04(-) 15:04(-) 17:04(-) 19:04; 20 min; typed 3
  - nádraží → točna: 13:43(-) 15:43(-) 17:43(-) 19:43; 19 min; typed 42

Koželužská: nine trips each way, one more than every 60 gives and one more than a row of eight holds: every 30, 2 buses, at the real minutes. Station: four each way, every 120, 1 bus, set between the half-hourly buses. The real two buses as two hourly lines would leave Koželužská with eight trips for nine.

## Thin places corrected

After the audit of thin stretches (`registers/JMK/2026-12-22/thin_audit.md`). For the lines named here this section replaces what the sections above say; the reasons "Pravice has 822", "Kadov has 432" and "817, 8 of 10 trips" no longer stand. Counts are the buses of this page on the stretch, 12:00-20:00, there / back. The 319 trips of 104, 158, 432, 445, 810, 811, 817, 820 and 836 were compared with the export of 11 Dec, stop by stop: all the same.

Simutrans lines 70 → 76, buses 112 → 118.

| Gap | Stretch | Real | Typed before | Typed now | Done | Buses |
|---|---|---|---|---|---|---|
| 2 | Lechovice - Tasovice | 3 / 2 | 0 / 0 | 4 / 4 | new line 836, all eight real trips of the day | +1 |
| 5 | Višňové - Medlice | 3 / 2 | 1 / 0 | 3 / 2 | new line 158 Tavíkovice | +1 |
| 9 | Miroslav - Kadov | 2 / 2 | 0 / 0 | 4 / 4 | new line 445 Kadov, the real minutes of morning and afternoon | +1 |
| 16 | Pohořelice - Vlasatice | 10 / 9 | 8 / 8 | 10 / 10 | new line 104 Hrušovany, back by Pastviny | +1 |
| 17 | Břežany - Pravice | 9 / 10 | 8 / 8 | 10 / 10 | new line 158 Hrušovany | +1 for 17 and 18 |
| 18 | Damnice - Miroslav | 8 / 7 | 6 / 6 | 8 / 8 | the same line | |
| 19 | Vrbovec - Načeratice, křižovatka | 3 / 0 | 1 / 0 | 3 / 0 | 820 Jaroslavice with three trips each way | 0 |
| 21 | Hostěradice - Miroslav | 9 / 8 | 7 / 8 | 15 / 16 | 810 runs on to Miroslav | 0 |
| 24 | Bezkov - Podmolí | 5 / 5 | 4 / 4 | 5 / 6 | 817 every 90 | 0 |
| - | Dobelice - Petrovice | 4 / 6 | 1 / 9 | 5 / 9 | 432 every 120 by Kadov, new line 432 Petrovice every 120 | +1 |
| section 3 | Horní Dunajovice, Domčice - Želetice, škola | 8 / 7 | 6 / 7 | 14 / 7 | 811 + 444 back by Želetice, škola, 2 minutes longer | 0 |

Why this form:

- 17 and 18 are one line. The audit had 158 lengthened to Hrušovany (0 buses, both rows change) and a line Miroslav - Dolenice (+1). One line Miroslav - Hrušovany closes both with the same +1 and leaves 158 alone. Hrušovany 16:14 is the real 729158/144; Hrušovany 14:03 is at Dolenice at 14:22, the minute of 729158/216. Out it takes the road of 729158/213 by Kašenec as far as Dolenice, then that of 727158/33. Miroslav 13:02 and 15:02 lie between the hourly :32; the bus cannot leave at the real 13:48 and be at Hrušovany for 14:03.
- 158 Tavíkovice: Tavíkovice 13:37 is real. Horní Dunajovice 12:44 and 15:44 are the real 12:42 and 15:42 (727158/8, /32, one bus with the 158 from Miroslav) 2 minutes later: the 158 arrives in that very minute, and here people change. The real 15:40 back crosses the 15:42, so with one bus it leaves at 16:14; with the 15:40 it needs 2 buses.
- 836, 445 Kadov: an every-480 row repeats eight hours later, so the morning trips were taken for the extra values. Every value typed is a real departure.
- 104 Hrušovany: 729104/361 (Pohořelice 12:00), 729104/301 (Brno 14:40) and 727104/84 (Hrušovany 13:10) to the minute. Back it takes the road of 729104/362 by Pastviny as far as Pohořelice, so the stop is no longer uncovered; 5 minutes longer, 1 bus either way. The 11:30 also runs at 19:30, with no real bus.
- 820 Jaroslavice: Jaroslavice 13:32 is the real 13:26 from Hrádek. 14:12 → 14:13 because the bus of the 13:30 comes at 14:11; the feed shows no 1-minute turn there. 2 buses as before.
- 810: two of its real trips, and most of the day's, run to and from Miroslav. No bus more, still every 60. The new way back leaves Hostěradice at :52, 26 minutes after 432 + 810 (17:26), before at :30, 4 minutes after it.
- 817: every 90 at Znojmo 14:30 and Čížov 12:12 keeps five real minutes (the audit's 12:00 and 12:42 three); the added line would have cost a bus.
- 432: two lines every 120 as ordered. One line every 120 with both roads in its schedule (4 rows) would need 3 buses; it is the other way in To check. Petrovice is in the odd hours (13:38, 15:38, 17:38), so that it does not double 432 + 810 at 16:38.

What stays short, `oneway_check.py` 79 → 40 rows:

| Rows | Reason |
|---|---|
| Brno → Znojmo, 22 → 16 | the 108 expresses, named on the card |
| 803 Pod Soudním vrchem, 6 → 0 | buses start there; here at the hospital, by the other road (card, To check) |
| 825 by Kasárna, 4 rows, 3 → 0, 3 → 0, 6 → 4, 5 → 4 | 825 takes the other road; Kasárna has 815 every hour (To check) |
| 818 Havraníky → Sedlešovice, 3 → 0 | the way back goes round Konice (card) |
| 811 Tvořihráz, Loucký mlýn → Žerotice, Kyjovická, 2 → 0 | two early trips go by Kyjovice, which has 835 every hour (card); with 4 minutes more the 811 misses its minute at Trstěnice |
| Loděnice, škola → obecní úřad, 12 → 10 | 446 turns at obecní úřad, one stop away; 164 stops at both every hour (To check) |
| Višňové, škola → náměstí, 2 → 0 | the 444 that start at the school (card of 811) |
| Vémyslice, váha → Petrovice, 2 → 0 | the 443 and 444 by Dobelice, obecní úřad (Left out) |
| Moravský Krumlov, Kavalírka → Durdice, 10 → 8 | three of the 164 skip the town centre (card of 164) |
| 814 (2 rows), 813 / 814 at Jevišovice | the 16:01 stays at Slatina |
| 450 Bohutice and Olbramovice → Jiřice, 6 → 5 | six leave Miroslav as in reality; our last one, 19:46, passes after 20:00 |
| 450 and 164 in Olbramovice (2 rows), 164 Pohořelice → industrial zone, 445 Miroslav → Moravský Krumlov, 812 Ratišovice, 809 / 818 Popice | one bus short, named in To check |
| Znojmo, Přímětická Resslova → Křížový sklep, 17 → 16 | the 814 of 16:01 |
| the other rows | single trips on side roads: 811 Trstěnice 12:07 and Znojmo 13:51; 812 Tavíkovice 13:00 and Rouchovany 19:24; 814 Pulkov 13:55 (2 rows); 820 Znojmo 12:15 on to Hrádek; 802 12:21; 803 13:27; 818 19:00 (3 rows); 432 Znojmo 15:56 by Budkovice; 440 19:49; 830 Vranov 11:15 |

`thin_both.py` keeps 446 and 825 (above); 158 and 445 are gone. `settle_check.py`: 16 rows of 158 to and from Tavíkovice and one of Miroslav from Hrušovany are lost direct rides, everyone changes at Horní Dunajovice (2 minutes) and at Břežany; every stretch on the way has its buses. `spacing_check.py`: 817 + 801 is gone; 802 + 804 Nesachleby as before. `double_check.py`: 817 + 801 three times (ten different minutes for eleven real ones, before eight); 432 and 432 Petrovice with 441 inside Moravský Krumlov, 802 with 804, and 804 with 807 as before. `simplify_check.py` against the published page: over the limit 0, stops lost 0; six trips have no trip within 10 minutes or a shorter one now: four of 817 (30 minutes), 158/125 (change at Horní Dunajovice), 445/104 (its nearest is the Kadov bus of the same minute; to Moravský Krumlov the 14:27).

## 108 rychlík (22 Dec 2026, night)
Fast buses are typed where they fit an interval (owner; kb/rules/bus-sheets.md "Fast buses are typed"). Eight real ones leave Brno for Znojmo without stops (12:55, 13:55, 14:25, 14:55, 15:25, 15:55, 16:25, 16:55; 725108/265, /261, /105, /183, /263, 729108/243, 728108/143, /231) and one Znojmo (15:42, 729108/244).
108 rychlík every 60, two rows: Brno 54 (:55, exact for five of the eight), Znojmo 56 (:57, halfway between the slow :42 and :12; the real 15:42 is 15 minutes off). Round 52 + 10 + 52 + 6 = 120 minutes, 2 buses. Typed 8 for 8 out, 8 for 1 back. The slow line is unchanged: with it 24 for 22 out.
Every 30 costs 4 buses for the same number of real trips; the exact trips every 480 cost 4 as well. Afternoon ride from the wish to leave to Znojmo, 13:00 – 17:00: really 69 minutes, before 90, now 78.

## 814 to Pulkov (23 Dec 2026)
Two real buses reach Pulkov (814/25 at 13:55, 814/83 at 14:56) and two leave (814/30 at 13:55, 814/84 at 15:25), one each way was typed (audit/share_check.py): the every-120 line turned at Biskupice. It now takes the road of 814/25 and /30 to Pulkov: Znojmo 0 (13:01 exact), Pulkov 56 (:57; the real bus turns in the same minute, here 2 minutes), round 54 + 2 + 53 + 11 = 120, 1 bus as before.
