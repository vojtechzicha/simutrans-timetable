# Method check, Bruntálsko, 12 Dec 2026 (bus schedule method v4)

The ODIS Bruntálsko / Krnovsko / Rýmařovsko sheet (timetable and buses of Tue 20 Oct 2026, `../odis-regional-bruntalsko`) moved to the
timetable of Tue 15 Dec 2026: CIS JŘ bus export of 11 Dec 2026 (`../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip`). Written by
`authoring/write_method_check.py` from `data/derived`. A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least
80 % of them have a real departure within 3 min; "exact/within 3/all" counts its real trips 5:00–23:00.

## Timetable versions
- Every licence read on 15 Dec has a version valid from 13 Dec 2026 to 11 Dec 2027, except 853861 (861), whose diversion version runs 13–20 Dec:
  the regular version from 13 Dec is read (`regular_not_diversion`; a closure that ends five days after the day).
- Versions used: 2026-12-13 – 2027-12-11.
- No version valid on 15 Dec: 856806 (806; last version to 12 Dec: withdrawn, its ends are on the new 801 and 802) and 850151 (151; to 12 Dec,
  Olomouc – Brno only): both left out. 850152 (coach 152) has a version from 13 Dec but runs Mon, Thu, Fri only: read on Thu 17 Dec.
- Every trip that runs on Tue 15 Dec runs on each workday 14–18 Dec (checked for every licence): no day-specific trip is read as every-workday.

## Summary
- 40 cards (41 lines; 866 is on the card of 865) as 50 Simutrans lines, 62 buses (the old sheet: 40 cards, 51 Simutrans lines, 63 buses).
- 109 timed legs: 109 pass Step 4. `audit-step4.md` (shared step4_regional.py) agrees.
- Coverage: 485 stops served 13:00–19:00, each on a line of this sheet or of the Opavsko sheet (Horní Životice, rozcestí, Malá Štáhle, restaurace) except 3, listed with their one afternoon bus: Slezské Rudoltice, Víno; Vysoká, náves; Lichnov, Dubnice, pohostinství.
  Lines left out were checked over the whole day: every stop of 803, 815, 852 and 876 is on a modelled line; 914's Horní Loděnice, Nové Dvorce is not (no afternoon trip).
- Typed departures 12:00–19:30 with no real bus within 3 min: 140, all listed on the page under To check (the repeating pattern outside each line's window).
- Real trips on two Simutrans lines (within 3 min of a slot on both): 10: 801/9: 801 at nemocnice 5:15, 801 PZ at Petrův důl 5:32; 801/49: 801 at nemocnice 14:15, 801 PZ at Petrův důl 14:41; 801/57: 801 at nemocnice 15:45, 801 PZ at Petrův důl 16:02; 801/69: 801 at nemocnice 17:15, 801 PZ at Petrův důl 17:32; 801/44: 801 at Petrův důl 13:10, 801 CLO at nemocnice 13:30; 801/46: 801 at Petrův důl 13:45, 801 PZ at průmyslová zóna IV 13:40; 801/54: 801 at Petrův důl 15:42, 801 PZ at průmyslová zóna IV 15:37; 801/56: 801 at Petrův důl 16:15, 801 PZ at průmyslová zóna IV 16:10; 801/64: 801 at Petrův důl 17:10, 801 CLO at nemocnice 17:29; 801/45: 801 PZ at Petrův důl 14:07, 801 CLO at st.hranice CLO 13:43. All on 801: a zone or border
  trip that runs on from the trunk is split at Petrův důl or at nemocnice between 801 and 801 PZ / 801 CLO, so no stop is served twice, but in
  the game a second bus takes over there (on To check, as the old sheet's 801 PZ check). The old sheet's 833 / 833 Osoblaha double (trip 22) is gone: one line.
- Longest stop list: 73 entries (921); the limit is 255.

## Lines and legs

| Simutrans line | Every | Buses | Window | Legs: exact/within 3/all, window |
|---|---|---|---|---|
| 822 | 80 | 1 | 14:20–16:20 | autobusová stanice: 4/4/9, window 2 slots / 2 real; točna: 2/2/8, window 2 slots / 2 real |
| 831 | 240 | 1 | 14:00–16:00 | autobusová stanice: 1/1/4, window 1 slots / 1 real; Slezské Pavlovice: 2/2/4, window 0 slots / 0 real |
| 832 | 180 | 2 | 15:30–17:30 | autobusová stanice: 1/1/7, window 1 slots / 1 real; autobusová stanice: 1/1/5, window 1 slots / 1 real |
| 833 | 240 | 1 | 14:00–18:00 | autobusová stanice: 2/2/7, window 1 slots / 2 real; železniční stanice: 1/1/4, window 1 slots / 1 real; autobusová stanice: 1/1/2, window 1 slots / 1 real |
| 824 | 480 | 1 | 15:30–17:30 | autobusová stanice: 1/1/1, window 0 slots / 0 real; zámeček: 1/1/2, window 0 slots / 0 real |
| 913 | 480 | 1 | 15:30–17:30 | autobusová stanice: 0/0/1, window 0 slots / 0 real; autobusové nádraží: 1/1/1, window 0 slots / 0 real |
| 901 | 120 | 2 | 15:30–17:30 | autobusová stanice: 2/2/5, window 1 slots / 1 real; autobusová stanice: 4/4/6, window 1 slots / 1 real |
| 902 | 120 | 1 | 15:30–17:30 | železniční stanice: 4/4/6, window 1 slots / 1 real; restaurace U hájenky: 4/4/6, window 1 slots / 1 real |
| 902 Zlaté Hory | 480 | 1 | 15:30–17:30 | železniční stanice: 1/1/1, window 0 slots / 0 real; autobusová stanice: 1/1/2, window 0 slots / 0 real |
| 811 | 90 | 1 | 14:10–16:10 | autobusová stanice: 1/1/8, window 1 slots / 1 real; autobusová stanice: 3/3/8, window 2 slots / 2 real |
| 811 Sosnová | 90 | 1 | 14:10–16:10 | autobusová stanice: 2/2/4, window 2 slots / 2 real; Obecní úřad: 2/2/4, window 1 slots / 1 real |
| 814 | 180 | 1 | 15:30–17:30 | autobusová stanice: 0/1/7, window 0 slots / 0 real; konečná: 1/1/7, window 1 slots / 1 real |
| 814 Zátor | 480 | 1 | 15:30–17:30 | autobusová stanice: 1/1/4, window 0 slots / 0 real |
| 816 | 180 | 1 | 15:30–17:30 | železniční stanice: 1/1/7, window 0 slots / 0 real; točna: 1/1/5, window 1 slots / 1 real |
| 817 | 90 | 1 | 15:30–17:30 | autobusová stanice: 1/1/8, window 1 slots / 1 real |
| 818 | 240 | 1 | 14:10–16:10 | autobusová stanice: 1/1/3, window 0 slots / 1 real; točna: 1/1/4, window 1 slots / 1 real |
| 818 Skrochovice | 240 | 1 | 14:10–16:10 | točna: 2/3/6, window 2 slots / 2 real; most: 3/3/6, window 2 slots / 2 real |
| 818 Neplachovice | 480 | 1 | 14:10–16:10 | točna: 2/2/3, window 0 slots / 0 real; škola: 2/2/2, window 1 slots / 1 real |
| 819 | 160 | 2 | 14:20–16:20 | autobusová stanice: 4/4/12, window 2 slots / 3 real; autobusová stanice: 4/4/13, window 2 slots / 3 real |
| 861 | 60 | 3 | 15:30–17:30 | železniční stanice: 4/4/9, window 2 slots / 2 real; Hvězda autobusová stanice: 3/3/11, window 2 slots / 2 real |
| 862 | 240 | 2 | 15:30–17:30 | železniční stanice: 3/3/12, window 1 slots / 1 real; dolní parkoviště: 2/2/11, window 2 slots / 2 real |
| 863 | 120 | 2 | 13:10–15:10 | autobusová stanice: 2/2/12, window 1 slots / 2 real; rozcestí Ludvíkov: 4/4/12, window 1 slots / 2 real |
| 865 + 866 | 480 | 1 | 13:00–17:30 | autobusová stanice: 1/1/2, window 1 slots / 1 real; točna: 1/1/2, window 1 slots / 1 real; autobusová stanice: 1/1/1, window 1 slots / 1 real; Podlesí: 1/1/2, window 1 slots / 1 real; autobusová stanice: 1/1/1, window 1 slots / 1 real; autobusová stanice: 1/1/1, window 1 slots / 1 real; autobusová stanice: 1/1/3, window 1 slots / 1 real; Podlesí: 1/1/2, window 1 slots / 1 real; železniční stanice: 1/1/2, window 1 slots / 1 real; točna: 1/1/3, window 1 slots / 1 real; autobusová stanice: 1/1/2, window 1 slots / 1 real; autobusová stanice: 1/1/3, window 1 slots / 2 real |
| 872 | 480 | 1 | 13:50–15:50 | autobusová stanice: 2/2/3, window 2 slots / 2 real; škola: 2/2/5, window 2 slots / 2 real |
| 874 | 180 | 1 | 14:20–16:20 | autobusová stanice: 1/1/6, window 1 slots / 2 real; střed: 1/1/6, window 1 slots / 2 real |
| 885 | 120 | 1 | 15:30–17:30 | železniční stanice: 2/2/5, window 1 slots / 1 real; Ovčárna točna: 3/3/5, window 1 slots / 1 real |
| 907 | 480 | 1 | 15:30–17:30 | železniční stanice: 3/3/4, window 0 slots / 0 real; autobusová stanice: 3/3/4, window 1 slots / 1 real |
| 873 | 240 | 1 | 13:30–15:30 | železniční stanice: 1/1/2, window 1 slots / 1 real; dolní: 1/1/2, window 1 slots / 1 real |
| 877 | 120 | 2 | 15:30–17:30 | autobusová stanice: 2/2/12, window 1 slots / 2 real; železniční stanice: 3/3/9, window 1 slots / 2 real |
| 877 KARLA | 480 | 1 | 15:30–17:30 | autobusová stanice: 2/2/2, window 0 slots / 0 real; KARLA: 3/3/3, window 0 slots / 0 real |
| 878 | 480 | 1 | 15:30–17:30 | autobusová stanice: 2/2/3, window 1 slots / 1 real; garáž: 2/2/3, window 1 slots / 1 real |
| 879 | 240 | 1 | 13:50–15:50 | autobusová stanice: 1/1/3, window 1 slots / 1 real; konečná: 1/1/3, window 1 slots / 1 real |
| 880 | 180 | 1 | 14:20–16:20 | autobusová stanice: 2/3/8, window 3 slots / 3 real; Anenská Huť: 5/5/8, window 3 slots / 3 real |
| 909 | 120 | 2 | 13:30–15:30 | železniční stanice: 1/1/4, window 1 slots / 1 real; náměstí: 1/1/6, window 1 slots / 2 real |
| 909 Leskovec | 180 | 1 | 13:30–15:30 | železniční stanice: 1/1/6, window 1 slots / 1 real; rozcestí Bohdanovice: 1/1/5, window 0 slots / 0 real |
| 910 | 120 | 2 | 15:40–17:40 | železniční stanice: 2/3/6, window 1 slots / 1 real; železniční stanice: 2/2/7, window 1 slots / 2 real |
| 911 | 240 | 1 | 15:30–17:30 | železniční stanice: 2/3/3, window 1 slots / 1 real; Granitol: 4/4/4, window 0 slots / 0 real |
| 912 | 240 | 1 | 15:30–17:30 | autobusová stanice: 1/1/1, window 0 slots / 0 real; Dvorská: 1/1/2, window 0 slots / 0 real |
| 921 | 480 | 1 | 15:30–17:30 | autobusová stanice: 1/1/2, window 0 slots / 0 real; autobusové nádraží: 2/2/2, window 1 slots / 1 real |
| 922 | 480 | 1 | 13:50–15:50 | železniční stanice: 3/3/5, window 2 slots / 2 real; restaurace: 3/3/5, window 1 slots / 1 real |
| 922 Uničov | 480 | 1 | 13:50–15:50 | autobusová stanice: 2/2/2, window 0 slots / 0 real; autobusová stanice: 1/1/1, window 1 slots / 1 real |
| 801 | 30 | 2 | 15:30–17:30 | nemocnice: 14/15/28, window 4 slots / 4 real; Petrův důl: 1/8/30, window 4 slots / 4 real |
| 801 PZ | 480 | 1 | 15:30–17:30 | Petrův důl: 6/8/14, window 1 slots / 1 real; průmyslová zóna IV: 6/8/14, window 2 slots / 2 real |
| 801 CLO | 240 | 1 | 15:30–17:30 | nemocnice: 1/2/4, window 0 slots / 1 real; st.hranice CLO: 0/2/4, window 0 slots / 0 real |
| 802 | 160 | 1 | 14:00–16:00 | Cvilín točna: 2/2/4, window 1 slots / 1 real; točna: 2/2/3, window 2 slots / 2 real |
| 805 | 480 | 1 | 15:30–17:30 | Hlubčická točna: 3/3/5, window 1 slots / 1 real; točna: 3/3/4, window 1 slots / 1 real |
| 807 | 480 | 1 | 14:10–16:10 | Albert: 1/1/3, window 1 slots / 1 real; Guntramovice: 1/1/3, window 1 slots / 1 real |
| 851 | 480 | 1 | 15:30–17:30 | železniční stanice: 2/2/4, window 1 slots / 1 real; KARLA: 3/3/3, window 1 slots / 1 real |
| 891 | 60 | 1 | 15:30–17:30 | Ovčárna točna: 10/10/10, window 2 slots / 2 real; dolní parkoviště: 10/10/10, window 2 slots / 2 real |
| 152 | 480 | 2 | 15:30–17:30 | Opavská sídliště: 1/1/1, window 0 slots / 0 real; ÚAN Zvonařka: 1/1/1, window 0 slots / 0 real |

## What changed and why (lines with a change list on the page)
- **152**: A line to build: 152.
- **801**: Simutrans line 801: Simutrans line 801 PZ: Simutrans line 801 CLO (typed into the old 806 CLO line): Krnov, nemocnice → Krnov, Petrův důl: every 30, Offset 4 (real :05) → every 30, Offset 14 (real :15). Krnov, Petrův důl → Krnov, nemocnice: every 30, Offset 4 (real :05) → every 30, Offset 11 (real :12). Krnov, Petrův důl → Krnov, průmyslová zóna IV: every 480, Offset 244, Also at 269 304 333 381 411 (real 13:05, 13:30, 14:05, 14:34, 15:22, 15:52) → every 480, Offset 31, Also at 269 306 340 388 421 (real 17:32, 13:30, 14:07, 14:41, 15:29, 16:02). Krnov, průmyslová zóna IV → Krnov, Petrův důl: every 480, Offset 253, Also at 280 314 341 392 424 (real 13:14, 13:41, 14:15, 14:42, 15:33, 16:05) → every 480, Offset 72, Also at 279 315 349 396 429 (real 18:13, 13:40, 14:16, 14:50, 15:37, 16:10). New entry Krnov, nemocnice → Krnov, st.hranice CLO: every 240, Offset 29 (real 13:30/17:30). Krnov, st.hranice CLO → Krnov, nemocnice (was → Krnov, Cvilín točna): every 480, Offset 63 (real 18:04) → every 240, Offset 39 (real 13:40/17:40). Stops Krnov, st.hranice CLO → Krnov, nemocnice (was → Krnov, Cvilín točna): add Krnov, Rooseveltova, Krnov, nemocnice; remove Krnov, Aut.stanoviště, Krnov, Kaufland, Krnov, Opavská škola, Krnov, Dům mládeže, Krnov, Nová Cvilínská, Krnov, U zahrádek, Krnov, Cvilín statek, Krnov, Cvilín restaurace, Krnov, Cvilín točna. Delete entry Krnov, Albert → Krnov, st.hranice CLO. Delete entry Krnov, Cvilín točna → Krnov, Albert.
- **802**: Simutrans line 802: New entry Krnov, Cvilín točna → Krnov, Ježník, točna: every 160, Offset 34, Also at 110 (real 12:15/14:55/17:35, 13:31/16:11/18:51). Krnov, Ježník, točna → Krnov, Cvilín točna (was → Krnov, Albert): every 160, Offset 58, Also at 109 154 (real 12:39/15:19/17:59, 13:30/16:10/18:50, 14:15/16:55/19:35) → every 160, Offset 71, Also at 154 (real 12:52/15:32/18:12, 14:15/16:55/19:35). Stops Krnov, Ježník, točna → Krnov, Cvilín točna (was → Krnov, Albert): add Krnov, Lázně, Krnov, Čsl.armády, Krnov, Chářovská garáže, Krnov, Chářovská restaurace, Krnov, Sokolovská ul., Krnov, Kaufland, Krnov, Opavská škola, Krnov, Střelecký dům, Krnov, Nová Cvilínská, Krnov, Cvilín zahrádky, Krnov, Cvilín rozcestí Šelenburk, Krnov, Cvilín Výletní, Krnov, Cvilín točna. Delete entry Krnov, Albert → Krnov, Ježník, točna.
- **805**: Simutrans line 805: Stops Krnov, Hlubčická točna → Krnov, Chomýž, točna: add Krnov, Chomýž, rozcestí; remove Krnov, Rooseveltova, Krnov, M.Gorkého. Krnov, Chomýž, točna → Krnov, Hlubčická točna: every 480, Offset 89, Also at 302 394 (real 18:30, 14:03, 15:35) → every 480, Offset 104, Also at 299 394 (real 18:45, 14:00, 15:35). Stops Krnov, Chomýž, točna → Krnov, Hlubčická točna: add Krnov, Chomýž, rozcestí.
- **806**: Delete Simutrans line 806 (1 bus): no timetable from 13 Dec 2026. Its bus 81-1003 is not needed (park it).
- **807**: Simutrans line 807: Krnov, Albert → Krnov, Guntramovice (was → Krnov, nemocnice): no timetable → every 480, Offset 316 (real 14:17). Stops Krnov, Albert → Krnov, Guntramovice (was → Krnov, nemocnice): add Krnov, Lázně, Krnov, Čsl.armády, Krnov, mlékárna, Krnov, Brantická statek, Krnov, Pastýřská, Krnov, Kaprasova, Krnov, Guntramovice; remove Krnov, Nemocnice hl.brána. Krnov, Guntramovice → Krnov, Albert: every 480, Offset 332 (real 14:33) → every 480, Offset 327 (real 14:28). Delete entry Krnov, nemocnice → Krnov, Guntramovice.
- **811**: Simutrans line 811: Stops Horní Benešov, autobusová stanice → Krnov, autobusová stanice: remove Lichnov, Dubnice, pohostinství.
- **817**: Simutrans line 817: Stops Krnov, autobusová stanice → Krnov, autobusová stanice: add Krnov, Opavská kotelna, Krnov, Kaufland; remove Krnov, 9.května škola; new stop order: type them as the card lists them.
- **818**: Simutrans line 818: Stops Krnov, autobusová stanice → Brumovice, Úblo, točna: add Krnov, Opavská kotelna, Úvalno, Dolní rozcestí, Úvalno, Kostel, Úvalno, K Pochni, Úvalno, Kostel, Úvalno, Dolní rozcestí; remove Úvalno, Kulturní dům. Stops Brumovice, Úblo, točna → Krnov, autobusová stanice: add Krnov, Opavská kotelna.
- **832**: Simutrans line 832: Osoblaha, autobusová stanice → Krnov, autobusová stanice: every 180, Offset 160 (real 12:41/15:41/18:41) → every 180, Offset 164 (real 12:45/15:45/18:45). Stops Osoblaha, autobusová stanice → Krnov, autobusová stanice: remove Slezské Rudoltice, Víno; new stop order: type them as the card lists them.
- **833**: Simutrans line 833 (typed into the old 833 Osoblaha line): Delete the old Simutrans line 833 (Krnov, autobusová stanice – Jindřichov, železniční stanice): its trips are on 833 now; its bus 83-1205 is not needed (park it). New entry Krnov, autobusová stanice → Jindřichov, železniční stanice: every 240, Offset 84 (real 14:25/18:25). Jindřichov, železniční stanice → Osoblaha, autobusová stanice: every 180, Offset 158 (real 12:39/15:39/18:39) → every 240, Offset 158 (real 15:39/19:39). Stops Jindřichov, železniční stanice → Osoblaha, autobusová stanice: remove Jindřichov, škola, Vysoká, náves; new stop order: type them as the card lists them. New entry Osoblaha, autobusová stanice → Krnov, autobusová stanice: every 240, Offset 223 (real 12:44/16:44). Delete entry Osoblaha, autobusová stanice → Jindřichov, železniční stanice.
- **861**: Simutrans line 861: Bruntál, železniční stanice → Karlova Studánka, Hvězda autobusová stanice (was → Vrbno p.Prad., zámeček): every 160, Offset 79, Also at 139 (real 13:00/15:40/18:20, 14:00/16:40/19:20) → every 60, Offset 39 (real :40). Stops Bruntál, železniční stanice → Karlova Studánka, Hvězda autobusová stanice (was → Vrbno p.Prad., zámeček): add Andělská Hora, Pustá Rudná, samota, Karlovice, rozcestí; new stop order: type them as the card lists them. New entry Karlova Studánka, Hvězda autobusová stanice → Bruntál, železniční stanice: every 60, Offset 49 (real :50). Delete entry Vrbno p.Prad., zámeček → Bruntál, železniční stanice.
- **865**: Simutrans line 865 + 866 (typed into the old 865 line): New entry Andělská Hora, autobusová stanice → Světlá Hora, Dětřichovice, točna: every 480, Offset 249 (real 13:10). Světlá Hora, Dětřichovice, točna → Světlá Hora, autobusová stanice: every 480, Offset 396 (real 15:37) → every 480, Offset 261 (real 13:22). New entry Světlá Hora, autobusová stanice → Světlá Hora, Podlesí: every 480, Offset 279 (real 13:40). New entry Světlá Hora, Podlesí → Světlá Hora, autobusová stanice: every 480, Offset 293 (real 13:54). New entry Světlá Hora, autobusová stanice → Andělská Hora, autobusová stanice: every 480, Offset 301 (real 14:02). New entry Andělská Hora, autobusová stanice → Světlá Hora, autobusová stanice: every 480, Offset 314 (real 14:15). New entry Světlá Hora, autobusová stanice → Světlá Hora, Podlesí: every 480, Offset 319 (real 14:20). New entry Světlá Hora, Podlesí → Bruntál, železniční stanice: every 480, Offset 334 (real 14:35). New entry Světlá Hora, Dětřichovice, točna → Světlá Hora, autobusová stanice: every 480, Offset 396 (real 15:37). New entry Světlá Hora, autobusová stanice → Andělská Hora, autobusová stanice: every 480, Offset 409 (real 15:50). New entry Andělská Hora, autobusová stanice → Bruntál, železniční stanice: every 480, Offset 474 (real 16:55). New entry Bruntál, železniční stanice → Andělská Hora, autobusová stanice: no timetable (Departure every 0). Delete entry Světlá Hora, autobusová stanice → Bruntál, železniční stanice.
- **866**: 866 is on the card of 865 now: one Simutrans line 865 + 866. Delete the Simutrans line 866; its buses 83-2002, 83-2003 are not needed (park them).
- **874**: Simutrans line 874: Stops Horní Benešov, autobusová stanice → Horní Životice, střed: add Horní Benešov, Leskovecká, Horní Benešov, RD závod, Horní Benešov, Bělidlo, Staré Heřminovy, obecní úřad, Svobodné Heřmanice, železniční stanice, Svobodné Heřmanice, rozcestí, Svobodné Heřmanice, obecní úřad, Svobodné Heřmanice, rozcestí, Horní Životice, statek; remove Horní Životice, rozcestí.
- **880**: Simutrans line 880: Stops Rýmařov, autobusová stanice → Stará Ves, Anenská Huť: add Stará Ves, pila. Stops Stará Ves, Anenská Huť → Rýmařov, autobusová stanice: add Stará Ves, pila.
- **891**: A line to build: 891.
- **901**: Simutrans line 901: Stops Krnov, autobusová stanice → Zlaté Hory, autobusová stanice: add Heřmanovice, hřeben, Zlaté Hory, poutní kostel, Zlaté Hory, RD, Zlaté Hory, rozcestí k areálu BOHEMA, Zlaté Hory, Jednota. Stops Zlaté Hory, autobusová stanice → Krnov, autobusová stanice: add Zlaté Hory, Jednota, Zlaté Hory, rozcestí k areálu BOHEMA, Zlaté Hory, RD, Zlaté Hory, poutní kostel, Heřmanovice, hřeben.
- **907**: Simutrans line 907: Stops Vrbno p.Prad., železniční stanice → Zlaté Hory, autobusová stanice: add Vrbno p.Prad., rozcestí Ludvíkov, Vrbno p.Prad., Železná, rozcestí, Heřmanovice, hřeben, Zlaté Hory, poutní kostel, Zlaté Hory, RD, Zlaté Hory, rozcestí k areálu BOHEMA, Zlaté Hory, Jednota. Stops Zlaté Hory, autobusová stanice → Vrbno p.Prad., železniční stanice: add Zlaté Hory, Jednota, Zlaté Hory, rozcestí k areálu BOHEMA, Zlaté Hory, RD, Zlaté Hory, poutní kostel, Heřmanovice, hřeben, Vrbno p.Prad., Železná, rozcestí, Vrbno p.Prad., rozcestí Ludvíkov.
- **909**: Simutrans line 909: Simutrans line 909 Leskovec: Stops Moravský Beroun, náměstí → Bruntál, železniční stanice: add Mezina, kostel, Mezina, mateřská škola. Stops Leskovec n.Moravicí, rozcestí Bohdanovice → Bruntál, železniční stanice: add Mezina, kostel, Mezina, mateřská škola.
- **913**: Simutrans line 913: Krnov, autobusová stanice → Olomouc, autobusové nádraží: every 480, Offset 186 (real 12:07) → every 480, Offset 179 (real 12:00). Stops Krnov, autobusová stanice → Olomouc, autobusové nádraží: add Šternberk, Aleš, Olomouc, Týneček, Olomouc, Chválkovická-Epava, Olomouc, Na Špici, Olomouc, Fibichova. Stops Olomouc, autobusové nádraží → Krnov, autobusová stanice: add Olomouc, Fibichova, Olomouc, Na Špici, Olomouc, Chválkovická-Epava, Olomouc, Týneček, Šternberk, Aleš.
- **921**: Simutrans line 921: Stops Rýmařov, autobusová stanice → Olomouc, autobusové nádraží: add Šternberk, Aleš, Olomouc, Týneček, Olomouc, Chválkovická-Epava, Olomouc, Na Špici, Olomouc, Fibichova. Stops Olomouc, autobusové nádraží → Rýmařov, autobusová stanice: add Olomouc, Fibichova, Olomouc, Na Špici, Olomouc, Chválkovická-Epava, Olomouc, Týneček, Šternberk, Aleš.

Hand decisions (set in `authoring/set_lines.py`):
- **Unchanged lines** keep the values the old sheet typed (frozen, not refitted); every one still passes Step 4 on the new trips.
- **832**: Osoblaha 15:41 is 15:45 from 13 Dec; only that entry moves.
- **913**: the run to Olomouc takes 127 min (Šternberk, Aleš; Olomouc, Týneček …): Krnov 12:07 would miss the 14:10 back, so 12:00 (one bus, owner check kept).
- **861**: regular timetable again, hourly Bruntál :40 / Hvězda :50 (Step 4: 2 = 2 slots each way in 15:30–17:30, all exact); 3 buses, as before.
- **833**: on 20 Oct bus 82-1005 ran Krnov 14:25 → Jindřichov 15:08, the school trip of 902 (15:33 → 15:37), Jindřichov 15:39 → Osoblaha
  16:25, Osoblaha 16:44 → Krnov 17:56 (trip 22, through Jindřichov at 17:20); the old sheet typed trip 22 on 833 and on 833 Osoblaha. One
  line every 240 (window set by hand to 14:00–18:00, so all three slots are tested), one bus instead of two; it takes 82-1005 from 833
  Osoblaha, and 83-1205 (on the old 833, seen only on the Krnov 15:45, which ends at Jindřichov and stays there) is parked. The other Krnov
  departures: 12:35 (82-2005, on to Osoblaha and the 902 shuttles, ends at Jindřichov), 15:45 (83-1205, ends at Jindřichov), 18:05 (82-1202, to
  Vysoká and back to Krnov 19:07).
- **865 + 866**: one bus works both lines in turn (0–1 min at Světlá Hora / Andělská Hora; "bez přestupu" 13:39 → 13:40 and 14:19 → 14:20;
  on 20 Oct 83-2002 13:10–14:59 and 84-1010 15:05–17:16, three changes each way). One Simutrans line every 480 with every real afternoon trip
  of both on its minute (window set by hand to 13:00–17:30), one bus instead of three, empty back from Bruntál to Andělská Hora; legs keep to
  their own trips with `notvia` / `starts` (the 14:35 to Bruntál and the 15:50 round pass the shorter legs' stops). The round Bruntál 13:50 –
  Andělská Hora 14:15 – Bruntál of a second bus (83-2011) is off the pattern.
- **801**: nemocnice :15 / :45, Petrův důl :12 / :42 read at 16:00 (the shift-change zone trips make 13:40–15:40 the busiest, as the old
  sheet's 801 PZ); 801 PZ on the six afternoon zone rounds (the 13:00 / 13:05 pair runs on to the border: on 801 CLO); 801 CLO every 240
  (nemocnice 13:30 / 17:29, border 13:43 / 17:38) in place of 806 CLO.
- **802**: the new Cvilín – Albert – Ježník line, one bus through both ends; every 160 on the two rounds (Cvilín 14:55, 16:11; Ježník 14:15, 15:32).
- **805**, **807**: as before on the new minutes (Chomýž 14:00, third slot 10:45; Albert 14:17 / Guntramovice 14:28).
- **891** (new): hourly, both ends exact all day, one bus. **152** (new): exact both ways, two coaches (owner check: one coach).
- **Stop lists** follow the typed minutes (`scripts/fix_paths.py`; a list that is already the road of a typed minute stays): 811 back,
  817, 818 out, 832 back, 833 Jindřichov – Osoblaha and 874 out (the typed trip runs another road than the old list), 909 and 909 Leskovec
  (via Mezina, kostel); 851 takes the road of its typed 12:50 (via nový hřbitov, which keeps its line). Where a row's minutes run two roads
  the card names the other (822 16:15 via Chomýž, 862 16:05 via Karlov, 819 15:40 via Zátor and Brantice). Three stops lose their line this
  way and are listed with their one afternoon bus: Lichnov, Dubnice, pohostinství (811 12:45), Slezské Rudoltice, Víno (832 14:23) and
  Vysoká, náves (833 13:19); the old sheet ran its stop lists through them.

## Through and switching buses
Evidence: Navaznosti "M" rows marked "bez přestupu" (the same bus), and the live map of 20 Oct 2026 (`data/derived/chains.json`; the trip
numbers of the regional lines are unchanged since then). **865 + 866** run through regularly (three each way in the afternoon) and are one
line now. No other pair does: 833 → 831 at Osoblaha (14:12 → 14:17, one trip), 902 → 833 at Jindřichov (15:37 → 15:39, one), 811 ⇄ 818 at
Krnov (15:00 → 15:10 and 15:34 → 15:40; the other two after 62 and 84 min), 909 → 910 once each at Bruntál (18:06 → 18:25), Dvorce,
náměstí (17:11 → 17:35, a Dvorce short out as 909 and back as 910) and Moravský Beroun, náměstí (15:21 → 16:30), 910 → 909 at Moravský
Beroun (15:08 → 15:10). The Bruntál town bus (83-2001) runs 851 and the two afternoon trips of 852 (KARLA 15:12 and 18:27, three changes);
852 has no line of its own (all its stops are on 851 and the regional lines), so this stays a sentence: to settle with the coordinator.
Across sheets: 910145 → 891 at Malá Morávka (one morning trip, "bez přestupu"); 902248 → 874 at Svobodné Heřmanice is a guaranteed connection
(no "bez přestupu"; 902248 is an Opavsko line whose buses were not followed here); 854920 → 853260 at Bruntál (6:02, both on the Opavsko
cards). No partner line to report.

## Audits (shared, `../audit`)
- branch_check (`audit-branch.txt`): every leg read at a midpoint ok.
- path_check (`audit-path.txt`): 2 slot(s) whose trip leaves the modelled road: named on the card as the other road.
- passing_check (`audit-passing.txt`): EACH WAY on 801, 877, 910. 877, 874 and 910 are unchanged
  since the old sheet (their notes give the reasons: Rýmařov's extra outbound buses return on 920 and 877 KARLA; the Heřmanice shorts; the
  Dvorce shorts); 801's are the zone trips of the shift change, on 801 PZ.
