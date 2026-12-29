# Step 4 audit, ODIS regional sheets

Timed legs: 50; ok 20, EMPTY 27, MORE 0, FEWER 3; failing legs FIXABLE 24, IRREGULAR 6. (-) = window slot without a real departure within 3 min.

## tabor: 50 timed legs, 20 ok, 27 EMPTY, 0 MORE, 3 FEWER (0 auto, 50 hand); failing: 24 FIXABLE, 6 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 395041 | 41 | 30 | Tábor, Klokoty, točna → Kovosvit | EMPTY | hand | 13:45 14:15(-) 14:45 15:15 | 13:45 14:20 14:45 15:15 | FIXABLE: every 120 0:20 0:45 1:15 1:45 (11 exact over the day) |
| 395041 | 41 | 30 | Sezimovo Ústí, Kovosvit → točna | EMPTY | hand | 13:45(-) 14:15(-) 14:45(-) 15:15(-) | 13:50 14:00 14:30 15:11 15:35 | FIXABLE: every 120 0:00 0:30 1:11 1:35 1:50 (11 exact over the day) |
| 395042 | 42 | 480 | Planá nad Lužnicí, Masokombinát točna → sídliště Nad Lužnicí střed | EMPTY | hand | 13:47(-) |  | IRREGULAR |
| 395043 | 43 | 120 | Tábor, Klokoty, točna → náměstí | FEWER | hand | 16:35 | 15:35 16:35 17:20 | FIXABLE: every 180 0:35 1:35 2:20 (5 exact over the day) |
| 395043 | 43 | 120 | Planá nad Lužnicí, náměstí → točna | FEWER | hand | 17:20 | 16:00 16:22 17:20 | FIXABLE: every 80 0:00 0:22 (5 exact over the day) |
| 395044 | 44 | 60 | Tábor, Klokoty, točna → Kovosvit | EMPTY | hand | 15:40 16:40(-) | 15:40 16:30 17:25 | FIXABLE: every 180 0:40 1:30 2:25 (4 exact over the day) |
| 395044 | 44 | 60 | Sezimovo Ústí, Kovosvit → točna | EMPTY | hand | 16:13 17:13(-) | 15:35 16:10 16:55 | FIXABLE: every 80 0:10 0:55 (3 exact over the day) |
| 395044 | 44 Masokombinát | 60 | Tábor, Klokoty, točna → Masokombinát točna | EMPTY | hand | 16:10(-) 17:10(-) |  | IRREGULAR |
| 395044 | 44 Masokombinát | 60 | Planá nad Lužnicí, Masokombinát točna → točna | EMPTY | hand | 15:37(-) 16:37(-) |  | IRREGULAR |
| 395045 | 45 | 60 | Planá nad Lužnicí, náměstí → autobusové nádraží | FEWER | hand | 14:35 15:35 | 14:13 14:32 15:17 15:35 | FIXABLE: every 180 0:17 0:35 2:13 2:32 (5 exact over the day) |
| 395045 | 45 Strkov | 60 | Tábor, autobusové nádraží → Strkov | EMPTY | hand | 14:23(-) 15:23(-) | 14:48 | FIXABLE: every 480 6:48 (1 exact over the day) |
| 395045 | 45 Strkov | 60 | Planá nad Lužnicí, Strkov → autobusové nádraží | EMPTY | hand | 14:52(-) 15:52(-) | 14:10 15:14 | FIXABLE: every 480 6:10 7:14 (2 exact over the day) |
| 395046 | 46 | 60 | Sezimovo Ústí, II Průmyslová → točna | EMPTY | hand | 16:19(-) 17:19 | 16:15 17:16 | FIXABLE: every 160 0:15 1:16 (3 exact over the day) |
| 395047 | 47 | 30 | Tábor, Klokoty, točna → Kovosvit | EMPTY | hand | 15:55(-) 16:25 16:55 17:25(-) | 16:00 16:25 16:55 | FIXABLE: every 90 0:25 1:00 1:25 (8 exact over the day) |
| 395047 | 47 | 30 | Sezimovo Ústí, Kovosvit → točna | EMPTY | hand | 15:55(-) 16:25 16:55(-) 17:25(-) | 15:50 16:25 16:45 17:05 | FIXABLE: every 120 0:25 0:45 1:05 1:50 (8 exact over the day) |
| 395050 | 50 | 120 | Košín → točna | EMPTY | hand | 16:45(-) |  | IRREGULAR |
| 395050 | 50 | 120 | Tábor, Náchod, točna → Stoklasná Lhota | EMPTY | hand | 17:10(-) | 16:05 17:15 | FIXABLE: every 180 1:05 2:15 (4 exact over the day) |
| 395050 | 50 | 120 | Tábor, Stoklasná Lhota → točna | EMPTY | hand | 15:32(-) |  | IRREGULAR |
| 395051 | 51 | 60 | Tábor, Náchod, točna → točna | EMPTY | hand | 16:20(-) 17:20(-) | 15:35 | FIXABLE: every 120 1:35 (3 exact over the day) |
| 395051 | 51 Radimovice | 120 | Tábor, Čekanice, točna → točna | EMPTY | hand | 16:05(-) |  | IRREGULAR |
| 395052 | 52 | 480 | Tábor, autobusové nádraží → točna | EMPTY | hand | 13:45(-) 18:15 | 18:15 | FIXABLE: every 480 2:15 (1 exact over the day) |
| 395052 | 52 | 480 | Tábor, Měšice, točna → autobusové nádraží | EMPTY | hand | 13:54(-) 18:40 | 18:40 | FIXABLE: every 480 2:40 (1 exact over the day) |
| 395053 | 53 | 60 | Tábor, Zárybničná Lhota → Dražičky | EMPTY | hand | 14:30 15:30(-) | 14:30 15:40 16:25 | FIXABLE: every 480 0:25 6:30 7:40 (3 exact over the day) |
| 395053 | 53 | 60 | Dražičky → Zárybničná Lhota | EMPTY | hand | 15:13 16:13(-) | 15:13 16:28 | FIXABLE: every 480 0:28 7:13 (2 exact over the day) |
| 395053 | 53 | 60 | Tábor, Zárybničná Lhota → Radimovice u Želče | EMPTY | hand | 14:55(-) 15:55(-) | 14:30 15:40 16:25 | FIXABLE: every 180 0:40 1:25 2:30 (4 exact over the day) |
| 395053 | 53 | 60 | Radimovice u Želče → Zárybničná Lhota | EMPTY | hand | 14:52(-) 15:52(-) | 14:47 15:22 | FIXABLE: every 144 0:23 0:58 (3 exact over the day) |
| 395057 | 57 | 60 | Tábor, Maredova → Lužnická U Přibíků | EMPTY | hand | 16:00 17:00(-) | 16:00 | FIXABLE: every 120 0:00 (6 exact over the day) |
| 395057 | 57 | 60 | Tábor, Lužnická U Přibíků → Maredova | EMPTY | hand | 15:30 16:30(-) | 15:30 | FIXABLE: every 180 0:30 (2 exact over the day) |
| 395058 | 58 | 480 | Tábor, autobusové nádraží → Žižkovo náměstí | EMPTY | hand | 13:00 17:32(-) 18:47(-) 19:52(-) | 13:00 | FIXABLE: every 480 5:00 (1 exact over the day) |
| 395058 | 58 | 480 | Tábor, Žižkovo náměstí → autobusové nádraží | EMPTY | hand | 12:01 13:09 17:41(-) 18:56(-) | 12:01 13:09 | FIXABLE: every 480 4:01 5:09 (2 exact over the day) |
