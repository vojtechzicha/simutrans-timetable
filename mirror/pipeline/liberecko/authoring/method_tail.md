## Joins

| Pair | Evidence 12:00-20:00 | Decision |
|---|---|---|
| 077 → 070 at the Chrastava railway station | marked, twice (14:18, 15:18) | typed: 077 + 070, every 60, 1 bus |
| 362 → 366 at Kobyly, Nechálov | marked, twice (14:00, 16:00) | typed: 362 + 366, every 240 on two roads, 1 bus |
| 074 → 073 at the Chrastava railway station | marked, once (19:25) | dropped: a new every-480 line beside the interval lines of 073 and 074 |
| 362 → 733 at Kobyly, Nechálov | marked, once (19:01) | dropped: a new every-480 line, one bus more; 733 is on Mladoboleslavsko |
| 345 → 630 in Liberec | marked ("pokračuje … jako linka IDOL 630"), once (19:25) | dropped: one fast bus a day, 345 is on Mladoboleslavsko |
| 650 Hejnice and 651 (13:38 from Hejnice) | no mark; the bus of the short line stands at Hejnice then | one line of four rows, 1 bus; apart 2 |
| 652 out, 651 back at Nové Město | no mark; 652 has no way back in the afternoon | one line of two rows, 1 bus; apart 2 |
| 074 round and 075 | no mark; the same small bus (small-bus trips in the timetable) | one line of four rows, only real trips, 1 bus; apart 2 |
| 088 and 081 (14:12 from Hodkovice) | no mark; the same small bus | one line of four rows, only real trips, 1 bus; apart 2 |
| 273 Heřmanice and 272 Petrovice | no mark; one small bus does both (Heřmanice 13:25 – Petrovice 13:58) | apart: a round of four rows that changes its number where everyone gets off, 1 bus saved |
| 733 → 345 at Mnichovo Hradiště (13:42, 13:52) | marked | on Mladoboleslavsko |

## Checks (with liberec, jablonecko, ceskolipsko, semilsko, hradecko-jicinsko and trutnovsko)

- `settle_check --min 2`: what is left is named on the cards. 081: Vesec, Dlouhý Most and Záskalí to and from Český Dub (3 and 2 through buses, 340 every hour), Doubí and Rochlice from Vlčetín and Proseč (2); 070 / 077: Horní and Dolní Vítkov straight to Liberec (2); 362: Přepeře from Český Dub (2); 100 and 420: from Praha 19 → 17. Rudolfov and Starý Harcov (18 → 13 and so on) are the town lines 18 and 19; of 145 only the 11:42 from Hrabětice is missing there.
- `far_check`: 276 the evening bus on order; 362 the 11:35, 12:02 and 17:35, the 13:35 at Přepeře and the 18:35 at Lažany, the 16:40 and 18:41 back at Přepeře; 650 the 14:25 and 15:06 (one changes at Hejnice). All named.
- `places_check`: no place without a line. Single stops on no line: Chrastava, Školní (morning and evening trips), Paceřice, Husa (one at 4:56), Mimoň, autobusová stanice (270 at 23:35; Českolipsko has it).
- `share_check`, `village_check`, `double_check`: nothing on this page. `simplify_check`: LIMIT 0. `spacing_check`: no pair of this page.
- `fast_check`: 630 (one trip), 340 at 18:45 (one), 660 at 18:18 (one, by the main road past Bulovka) named. 074 is listed three times each way against the long road of 071; it is typed, every 120.
- `oneway_check`: the same rows as above, and stretches inside Raspenava, Bedřichovka and Žibřidice where buses take one of two streets.
- By hand, lines every 60 or more that pass within 6 minutes three times or more: 270 and 086 towards Liberec (Semerink 14:04 and 13:59; really 8 to 19 minutes apart): the minute of 086 is the latest one that closes its round with one bus. 641 and 662 from Frýdlant (13:08 and 13:13) are the real minutes. 660 and 661 from Bulovka (:27 and :28 in even hours): really 660 passes by the main road then; the mean wait there is 29 minutes, really 38. 340 and Semilsko's 350 from Liberec, both at :30 in even hours: :30 is the real minute of 340.
- Mean waits at 28 points on the shared roads: shorter than really at every one.
- Bus rounds followed with the slowest real trip on the same road. Turns under 2 minutes are all real ones: 1 at Fojtka (072, 18:26), 0 at Andělská Hora, Náhlov, Oldřichov na Hranicích, Rynoltice (075) and Hodkovice (081, 15:30), 1 at Jablonné (076), Heřmanice (273) and Srbská (670).
- `audit-step4`: the interval rows fail by design (bent minutes, a window of two hours); FEWER: 075 + 074, 100 and 640 Dětřichov, where the other trips are on the sister line or go home. `audit-branch`, `audit-path`, `audit-passing`: the ends and trips named on the cards.
