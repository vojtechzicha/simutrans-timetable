### JR2027: Vsetínsko · Valašsko trains (jr27_valassko.py, 22 Dec 2026)

Shared part, how to build and the checks: zlinsko.md. Ex2 and Ex2 until 8 April (jr27_ld_ostrava.py, Trains: long distance) are shown here as they are, not built.

| Card | Route | Every | Round | Trains | Real trains | Save |
|---|---|---|---|---|---|---|
| S2 (z-s2) | Bylnice – Vsetín – Střelná – Bylnice – Vsetín – Valašské Meziříčí – Bylnice | 120 | 6 h | 3 | Os 23232, 23227, 23233, 23228, 14365, 23229 | Os283/2 (2354); Os283/1 (2353) and Os280/3 (2352) go: 4 → 3 trains |
| S23 (z-s23) | Vsetín – Velké Karlovice | 120, also +54 | 2 h | 2 | Os 13269, 13272 and 13271, 13274 | Os282 (1924), only Vsetín – Ústí |
| S42 (z-s42) | Valašské Meziříčí – Rožnov p. R. | 120 | 2 h | 1 | Os 13225, 13222 | Os281 (1373), 0 → 1 |

- **S2 is one circuit of 3 trains.** The 12 Dec draft had two 4-hour circuits with 65 min at Bylnice each. With S5 and Sp5 that puts four trains at Bylnice at :56 – :01, and it has three passenger tracks (2, 3, 4; 1 and 5 are goods ramps).
  In reality an S2 train leaves Bylnice 3 – 5 min after one came in, all afternoon (12:58 → 13:02, 13:56 → 14:01, 14:56 → 15:01, 15:56 → 16:01, 16:58 → 17:01, 17:55 → 17:59, 18:56 → 19:01), and at Vsetín 13:51 → 14:04 (Střelná) and 14:50 → 15:30
  (Valašské Meziříčí). Joined, that is the 6 h round; the real afternoon has three units on the line at 14:30. A swap with S5 at Bylnice is out: S5 and Sp5 run 848, S2 832 and 846. The planned sets agree along the round: 23227 and 23234 are 832, 23228 and 14365 are 832, 23232 and 23239 are 846; so two trains 832 and one 846.
- The part left at Horní Lideč: Os 14367 starts there at 17:11 with no train ending there before it. Os 23234 (Bylnice 16:01) stands 3 min at Horní Lideč instead of 1. Probably two units that part. vagonweb plans it as an 846. Once a day, not modelled.
- **Horní Lideč:** a train Střelná – Bylnice reverses (both lines leave to the south), so it is timed. Tracks by the owner's signs: Bylnice 1s, Vsetín 4, Střelná 3. Middle of the hour S:28 – S:31: three S2 trains at once, four platform tracks.
- **Střelná:** the two tracks are the main line. S2 stands S:35 – L:22; Ex2 to Praha passes at S:32, Ex2 to Púchov at L:27: it blocks nobody.
- **Vsetín:** S23 on 1 (a stub to the east), M7 2, Ex2 3, S2 4: S2 to Valašské Meziříčí cannot leave from 1.
- **Lidečko** has no train in JR2027 on any day, only Lidečko ves: the entry goes. Jablůnka, Bystřička, Brňov: M7 every hour (Os280/1 and Os280/2, Přerovsko).
- **Works** (`registers/ZLK/2026-12-22/works.md`): no train Vsetín – Horní Lideč – Střelná 16 Feb 2026 – 8 Apr 2027, then one track, full service from August 2027; buses 100 and 101 for S2 until 12 June 2027; buses 592 Horní Lideč – Bylnice 13 Dec 2026 – 8 Feb 2027. The card keeps the regular timetable. Read 100, 101, 502 again on 12 June 2027.
- **Order:** S2 before M7 and M7 Přerov (Přerovsko), which are typed together. Os280/3 stands on Vsetín track 2 (S:20 – L:30); M7 Přerov needs it S:47 – L:08, M7 L:55 – S:00. So the S2 list starts with deleting Os280/3 (its 832 goes to Os283/2); nothing in the list reads a value of it.
- **Ex2 until 8 April:** Ex2/3 is a placeholder (no times, minimum load 100 %, no depot, Kolín - odstavné koleje sever instead of Kolín). Its list copies the Praha end from Ex2/1, which runs. Nothing is typed on Ex2/1 before 9 April. Olomouc towards Vsetín goes from track 3 to 2, as on Ex2/1: at the game's speed the train is there from about L:24, and 3 has M1 until L:33 and M7 from about L:43.
- **S23:** the track ends at 5820,3181, five tiles beyond Ústí u Vsetína zastávka. No Built part: a shuttle of one stop is no line.
- **S42:** the loop Střítež nad Bečvou (5871–5877, 2964/2965) is in the save (the 12 Dec draft said it was to be built).
- Not modelled: S2 to and from Rožnov (4), S2 short trains (4), Bylnice – Střelná (2), S22, S23 5:37 to Valašské Meziříčí, Sp 2446 / 2447, Ex2 520.
