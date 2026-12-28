# Havlíčkobrodsko: method check, 22 Dec 2026

Timetable of Tue 12 Jan 2027, export of 22 Dec 2026. 58 public lines, 71 Simutrans lines, 156 rows (2 of them empty runs), 21 lines every 480, 80 buses.
There / back = odd / even trip numbers of the timetable; a trip counts where it starts.

# Hand decisions

**Versions.** 603193 and 603241 stand in the export twice with the same dates, trips, stops and minutes; only the train in one waiting note of a Saturday bus differs. Read: the versions that name R 1439 (4278, 7337), because R 1439 runs on the days of that bus and R 1421 on workdays only. No typed value depends on it. 603221: the closure version 3718 (to 31 Jul 2027), by the rule for long closures. 603162: 16 trips read for 17 in scope.json, the 11:00 from Slavíkov runs on 2 of 10 workdays.

**Intervals.** 4 or more trips each way: the interval nearest to the real number (7 – 8 real: every 60; 6: every 80; 5: every 90; 4: every 120). 210, 211, 220 and 170 have hourly minutes with one or two gaps: every 60 would type 8 for 5 – 6 and needs 2 buses each, every 80 gives 6 with 1 bus.
166 is every 120 (12:43 and 14:43 from Chotěboř, 13:32 and 15:32 from Seč are real; the other two each way are an hour off). 172 and MHD 6 are every 90; every 60 at the real minutes needs the same bus but types 8 for 4 – 5 (under To check).

**Two or three trips that already run every two hours** (191, 193, 229, 232, 233, 248, 251, 173 + 171, MHD 4) are every 120 with one minute a row instead of every 480 with three: the real departures stay within a few minutes, one bus either way, at most one more departure each way than the pattern really has. 222 (2 and 3 trips) is every 120, because its real minutes need 2 buses. The other lines with 1 – 3 trips are every 480 at the real minutes.

**One bus over two lines.** Typed: 193 + 195, 230 + 231 (marked in the timetable, `through-links.tsv`). Switching, without a mark, because fewer buses are needed with every real trip typed: 214 + 215 and 215 + 214 (2 buses, 4 apart), 165 + 174 (2 with 165, 3 apart), 173 + 171 (1, 2 apart), 229 + 224 (1, 2 apart), MHD 1 + 12 and 12 + 1 (2 at the usual minutes, 4 apart). Dropped: 247 with 240 and with 233 (one link each, and with two different lines), 255 with 260. 221 + 221 is the same line: the bus turns at Havlíčkův Brod in the pattern.
230 + 231 has six rows every 240, not three every 120: the real buses to Leština go by Tunochody and Dobrnice or by Vrbice in turn, and each place needs its own.

**The 15:44 round of 224** (Tis, Kněž, Zboží, Bačkov) runs in the stand of the 229 bus at Habry: 229 + 224 every 120, two rows, one bus, no line every 480. It types 4 rounds for one real one. The exact form with the same bus is 229 + 224 every 480 with four rows of one time, three of them the same round to Chrtníč.

**165 + 174** is every 240 with four rows, one bus: from Chotěboř by Libice (12:40, 16:40) and by Zastrání and Bezlejov (14:40, 18:40) in turn. **162** calls at Kladruby on every trip from Chotěboř.

**160 Radostín** (13:24 from Ždírec by Radostín to Žďár, 14:17 back) stays a line of its own. Looked at: one bus with 161 Radostín needs six rows every 480 or a turn of 1 minute at Ždírec; the way back of 160 Ždírec by Radostín would leave Ždírec at :52, 18 minutes behind 160, and make every bus 10 minutes longer.

**255.** The 12:45 from Ledeč ends at Humpolec (13:30), 260 of Jihlavsko goes on at 13:35; no bus is typed twice. The round is planned again so that only real trips are typed: 255 (12:45 / 17:30), 255 Háj (12:55, 14:00, 14:15; it has the real stands at Ledeč and at the hospital), 255 Jihlava (14:18 and 15:18 from Jihlava, 16:25 and 18:25 from Ledeč, 12:10 and 14:10 from Humpolec to Jihlava by the motorway; the 12:10 runs on Fridays only). 4 buses. The invented 15:25 from Humpolec is gone.
The hospital as part of an existing line was looked at: 248 back by the hospital keeps its one bus, but no real bus runs from the hospital towards Mstislavice, and the 14:15 would be 40 minutes off.

**Two roads of one line.** 241 to Ledeč is two lines every 240 with one bus each (Křemen; Volichov) instead of one every 120 with two: Křemen and Svitálka keep 6 buses out for 5 real ones and Volichov its bus back. 221 has four rows every 120 with one bus: every second bus goes to Údolí.
160: one line to Chotěboř, one to Ždírec, one round by Radostín, 4 buses. **240:** 5 buses; the station in Světlá has all its five real departures to Havlíčkův Brod at the real minutes. With 240 Ledeč at :45 from Ledeč 4 buses would do, but Ledeč then has :45 and :05 in turn and two real trips 40 minutes off.

**Town line 5** is two lines every 480 with two rows and one bus each: 5 (to Mírovka and back by Barum: 14:32, 18:03 / 14:45, 18:46) and 5 Průmyslová (to Futaba, back by Průmyslová and Nový Svět: 13:57, 15:10, 17:07 / 14:06, 15:20, 17:16). Three differences from the real trips, all on the card: the 13:57 turns at Barum, the 17:16 goes back by Barum, the 18:03 turns at Futaba.

**Kept with a sentence on the card:** 246 (the 17:05 runs the round the other way; a line for it costs a bus, and in the round everybody gets everywhere by staying on), 164 (the 15:43 by Předboř and Lány, 13 minutes longer than the real one; exact it needs four rows with four stop lists; both its departures are at the real minutes and Předboř has its bus back).

**Roads joined from two real trips.** 215 + 214 out: 215 trip 11 by Pohled as far as Oudoleň, křižovatka, then trip 7 by Oudoleň, dolní; back: 214 trip 12 by Kojetín as far as Jilemník, then trip 10 by the village of Ždírec. 248 to Ledeč: trip 5 by Mstislavice, then trip 7 by the hospital at Háj. 247 back: trip 4, then 240 trip 58 from the station to Komenského. 193 Lípa back: trip 54, then 191 trip 9 from Lípa, ZŠ to Lípa.

**Turns under 2 minutes, all real ones:** 193 + 195 at Smilov (0: 16:00, 16:00), 221 at Údolí (1: 15:04, 15:05), 163 at Slavíkov (1: 13:45, 13:46), 227 Pukšice (1: 16:27, 16:28), 244 at Olešnice (1: 15:41, 15:42). check_design.py lists 221 under RUN, because the morning trip of 7:06 needs 39 minutes where the afternoon ones need 24 – 26; in the afternoon every departure has its bus. The same for 228 (the 6:42 goes by Leškovice, the 14:45 does not).

**Spacing.** 211 and 212 are half an interval apart in both directions (a bus to Přibyslav every 40 minutes). From Perknov the town lines leave at :11 (2), :30 (12) and :51 (1), from Dopravní terminál at :10 (2), :32 (12) and :52 (1). 193 and 194, 232 and 233, 214 + 215 and 215 + 214 alternate every hour, as in reality. 242 from Světlá at :09 instead of :14 (less mean wait beside 240).

**Real trips left out, all named on their cards:** 162 14:35 from Chotěboř and 13:37 from Ždírec (counts equal, an hour from a bus), 166 13:43 and 17:43 from Chotěboř, 12:32 from Seč and 14:46 from Klokočov (counts equal, an hour), 169 14:35 (doubles the round of the same minute), 191 12:04 from Herálec, 255 13:55 Humpolec - Jiřice, MHD 2 14:50.


# Every line in short

| Line | Simutrans lines | Minutes (12:00-20:00) | Buses | Real / typed there | Real / typed back |
|---|---|---|---|---|---|
| 160 | 160 e120, 160 Ždírec e120, 160 Radostín e480 | 160 every 120: Žďár nad Sázavou 12:45 14:45 16:45 18:45 / Chotěboř 12:15 14:15 16:15 18:15; 160 Ždírec every 120: Žďár nad Sázavou 13:45 15:45 17:45 19:45 / Ždírec nad Doubravou 13:02 15:02 17:02 19:02; 160 Radostín every 480: Ždírec nad Doubravou 13:24 / Žďár nad Sázavou 14:17 | 4 | 8 / 9 | 7 / 9 |
| 161 | 161 e120, 161 Radostín e480 | 161 every 120: Ždírec nad Doubravou 13:24 15:24 17:24 19:24 / Přibyslav [HB] 12:11 14:11 16:11 18:11; 161 Radostín every 480: Ždírec nad Doubravou 15:00 16:46 / Radostín [ZR] 15:22 17:24 | 2 | 4 / 6 | 6 / 6 |
| 162 | 162 e120 | 162 every 120: Chotěboř 13:35 15:35 17:35 19:35 / Ždírec nad Doubravou 12:45 14:45 16:45 18:45 | 1 | 4 / 4 | 3 / 4 |
| 163 | 163 e480 | 163 every 480: Ždírec nad Doubravou 13:27 / Slavíkov 13:46 / Ždírec nad Doubravou 14:55 / Trhová Kamenice 15:44 | 1 | 2 / 2 | 2 / 2 |
| 164 | 164 e480 | 164 every 480: Chotěboř 14:40 17:40 / Horní Bradlo 12:32 15:43 | 1 | 2 / 2 | 2 / 2 |
| 165 | 165 e120, 165 + 174 e240 | 165 every 120: Chotěboř 13:40 15:40 17:40 19:40 / Třemošnice 12:33 14:33 16:33 18:33; 165 + 174 every 240: Chotěboř 12:40 16:40 / Třemošnice 13:33 17:33 / Chotěboř 14:40 18:40 / Třemošnice 15:33 19:33 | 2 | 6 / 8 | 4 / 4 |
| 166 | 166 e120 | 166 every 120: Chotěboř 12:43 14:43 16:43 18:43 / Seč 13:32 15:32 17:32 19:32 | 1 | 4 / 4 | 4 / 4 |
| MHD Chotěboř 169 | MHD Chotěboř 169 e60, MHD Chotěboř 169 ACHP e480 | MHD Chotěboř 169 every 60: Chotěboř :35; MHD Chotěboř 169 ACHP every 480: Chotěboř 13:20 / Chotěboř 14:07 | 2 | 11 / 10 | 0 / 0 |
| 170 | 170 e80 | 170 every 80: Chotěboř 12:33 13:53 15:13 16:33 17:53 19:13 / Golčův Jeníkov 13:15 14:35 15:55 17:15 18:35 19:55 | 1 | 5 / 6 | 6 / 6 |
| 171 | 173 + 171 e120 | 173 + 171 every 120: Golčův Jeníkov 13:00 15:00 17:00 19:00 / Golčův Jeníkov 13:27 15:27 17:27 19:27 / Třemošnice 12:11 14:11 16:11 18:11 | 1 | 3 / 4 | 2 / 4 |
| 172 | 172 e90 | 172 every 90: Habry 13:17 14:47 16:17 17:47 19:17 / Golčův Jeníkov 12:30 14:00 15:30 17:00 18:30 | 1 | 4 / 5 | 5 / 5 |
| 173 | on 173 + 171 | – | – | 2 / 4 | 0 / 0 |
| 174 | on 165 + 174 | – | – | 0 / 0 | 2 / 4 |
| 190 | 190 e60 | 190 every 60: Havlíčkův Brod :13 / Jihlava :43 | 3 | 6 / 8 | 7 / 8 |
| 191 | 191 e120 | 191 every 120: Lípa 12:32 14:32 16:32 18:32 / Boňkov 13:06 15:06 17:06 19:06 | 1 | 3 / 4 | 3 / 4 |
| 192 | 192 e90 | 192 every 90: Havlíčkův Brod 12:13 13:43 15:13 16:43 18:13 19:43 / Větrný Jeníkov 13:01 14:31 16:01 17:31 19:01 | 1 | 5 / 6 | 5 / 5 |
| 193 | 193 e120, 193 Lípa e480, 193 + 195 e480 | 193 every 120: Havlíčkův Brod 12:10 14:10 16:10 18:10 / Šlapanov 13:10 15:10 17:10 19:10; 193 Lípa every 480: Lípa [HB] 13:30 15:30 / Štoky 13:58 15:58; 193 + 195 every 480: Jihlava 15:34 / Štoky 16:00 | 3 | 7 / 7 | 6 / 7 |
| 194 | 194 e120 | 194 every 120: Havlíčkův Brod 13:10 15:10 17:10 19:10 / Jihlava 12:05 14:05 16:05 18:05 | 1 | 4 / 4 | 4 / 4 |
| 210 | 210 e80 | 210 every 80: Havlíčkův Brod 12:01 13:21 14:41 16:01 17:21 18:41 / Polná 12:46 14:06 15:26 16:46 18:06 19:26 | 1 | 6 / 6 | 6 / 6 |
| 211 | 211 e80 | 211 every 80: Havlíčkův Brod 12:12 13:32 14:52 16:12 17:32 18:52 / Přibyslav [HB] 12:58 14:18 15:38 16:58 18:18 19:38 | 1 | 6 / 6 | 5 / 6 |
| 212 | 212 e80 | 212 every 80: Havlíčkův Brod 12:56 14:16 15:36 16:56 18:16 19:36 / Přibyslav [HB] 12:16 13:36 14:56 16:16 17:36 18:56 | 1 | 4 / 6 | 5 / 6 |
| 213 | 213 e90 | 213 every 90: Chotěboř 12:33 14:03 15:33 17:03 18:33 / Havlíčkova Borová 13:22 14:52 16:22 17:52 19:22 | 1 | 4 / 5 | 4 / 5 |
| 214 | 214 + 215 e120 | 214 + 215 every 120: Havlíčkův Brod 12:12 14:12 16:12 18:12 / Havlíčkova Borová 13:10 15:10 17:10 19:10 | 1 | 4 / 4 | 2 / 4 |
| 215 | 215 + 214 e120 | 215 + 214 every 120: Havlíčkův Brod 13:12 15:12 17:12 19:12 / Havlíčkova Borová 12:00 14:00 16:00 18:00 | 1 | 4 / 4 | 3 / 4 |
| 216 | 216 e480 | 216 every 480: Přibyslav 12:42 15:17 / Šlapanov 13:01 15:36 | 1 | 2 / 2 | 2 / 2 |
| 220 | 220 e80 | 220 every 80: Havlíčkův Brod 12:52 14:12 15:32 16:52 18:12 19:32 / Chotěboř 12:12 13:32 14:52 16:12 17:32 18:52 | 1 | 5 / 6 | 6 / 6 |
| 221 | 221 e120 | 221 every 120: Havlíčkův Brod 12:32 14:32 16:32 18:32 / Horní Krupá 13:05 15:05 17:05 19:05 / Havlíčkův Brod 13:32 15:32 17:32 19:32 / Horní Krupá 12:01 14:01 16:01 18:01 | 1 | 7 / 8 | 6 / 8 |
| 222 | 222 e120 | 222 every 120: Havlíčkův Brod 12:45 14:45 16:45 18:45 / Chotěboř 13:40 15:40 17:40 19:40 | 1 | 2 / 4 | 3 / 4 |
| 223 | 223 e90 | 223 every 90: Chotěboř 13:05 14:35 16:05 17:35 19:05 / Přibyslav [HB] 12:22 13:52 15:22 16:52 18:22 19:52 | 1 | 4 / 5 | 4 / 6 |
| 224 | 224 e120 | 224 every 120: Chotěboř 12:15 14:15 16:15 18:15 / Habry 13:08 15:08 17:08 19:08 | 1 | 5 / 4 | 3 / 8 |
| 225 | 225 e60, 225 Jilem e480 | 225 every 60: Havlíčkův Brod :13 / Habry :11; 225 Jilem every 480: Havlíčkův Brod 13:33 15:33 / Jilem [HB] 14:16 16:16 | 3 | 9 / 10 | 8 / 10 |
| 226 | 226 e480 | 226 every 480: Vilémov 13:48 16:03 / Uhelná Příbram 14:06 16:26 | 1 | 2 / 2 | 2 / 2 |
| 227 | 227 e480, 227 Pukšice e480 | 227 every 480: Chotěboř 14:40 17:40 / Habry 12:32 15:22; 227 Pukšice every 480: Chotěboř 13:40 16:00 / Uhelná Příbram 14:09 16:28 | 2 | 4 / 4 | 4 / 4 |
| 228 | 228 e480 | 228 every 480: Vilémov 12:39 / Habry 13:00 / Vilémov 14:45 / Habry 15:00 | 1 | 2 / 2 | 2 / 2 |
| 229 | 229 + 224 e120 | 229 + 224 every 120: Habry 12:51 14:51 16:51 18:51 / Habry 13:44 15:44 17:44 19:44 | 1 | 3 / 4 | 0 / 0 |
| 230 | 230 + 231 e240 | 230 + 231 every 240: Ledeč nad Sázavou 14:20 18:20 / Ledeč nad Sázavou 14:45 18:45 / Leština u Světlé 15:42 19:42 / Ledeč nad Sázavou 12:20 16:20 / Ledeč nad Sázavou 12:45 16:45 / Leština u Světlé 13:42 17:42 | 1 | 4 / 4 | 4 / 4 |
| 231 | on 230 + 231 | – | – | 2 / 4 | 0 / 0 |
| 232 | 232 e120 | 232 every 120: Světlá nad Sázavou 12:50 14:50 16:50 18:50 / Číhošť 13:35 15:35 17:35 19:35 | 1 | 3 / 4 | 2 / 4 |
| 233 | 233 e120 | 233 every 120: Světlá nad Sázavou 13:50 15:50 17:50 19:50 / Ledeč nad Sázavou 12:32 14:32 16:32 18:32 | 1 | 3 / 4 | 3 / 4 |
| 240 | 240 e120, 240 Světlá e120, 240 Ledeč e120 | 240 every 120: Havlíčkův Brod 13:12 15:12 17:12 19:12 / Ledeč nad Sázavou 13:05 15:05 17:05 19:05 / Světlá nad Sázavou 12:11 14:11 16:11 18:11; 240 Světlá every 120: Havlíčkův Brod 12:12 14:12 16:12 18:12 / Světlá nad Sázavou 13:11 15:11 17:11 19:11; 240 Ledeč every 120: Světlá nad Sázavou 12:04 14:04 16:04 18:04 / Ledeč nad Sázavou 12:05 14:05 16:05 18:05 | 5 | 11 / 16 | 10 / 12 |
| 241 | 241 e240, 241 Volichov e240, 241 Dolní Město e120 | 241 every 240: Havlíčkův Brod 12:15 16:15 / Ledeč nad Sázavou 14:32 18:32; 241 Volichov every 240: Havlíčkův Brod 14:15 18:15 / Ledeč nad Sázavou 12:32 16:32; 241 Dolní Město every 120: Havlíčkův Brod 13:15 15:15 17:15 19:15 / Dolní Město 12:06 14:06 16:06 18:06 | 3 | 7 / 8 | 7 / 8 |
| 242 | 242 e60 | 242 every 60: Havlíčkův Brod :10 / Světlá nad Sázavou :09 | 2 | 5 / 8 | 7 / 8 |
| 243 | 243 e120 | 243 every 120: Světlá nad Sázavou 12:06 14:06 16:06 18:06 / Habry 13:11 15:11 17:11 19:11 | 1 | 4 / 4 | 3 / 4 |
| 244 | 244 e480 | 244 every 480: Lučice 12:42 15:23 / Okrouhlice 13:02 15:42 | 1 | 2 / 2 | 2 / 2 |
| 246 | 246 e80 | 246 every 80: Světlá nad Sázavou 12:58 14:18 15:38 16:58 18:18 19:38 | 1 | 4 / 6 | 1 / 0 |
| 247 | 247 e480 | 247 every 480: Světlá nad Sázavou 13:42 15:25 / Pohleď 13:54 15:40 | 1 | 2 / 2 | 2 / 2 |
| 248 | 248 e120 | 248 every 120: Světlá nad Sázavou 12:50 14:50 16:50 18:50 / Ledeč nad Sázavou 13:44 15:44 17:44 19:44 | 1 | 3 / 4 | 3 / 4 |
| 251 | 251 e120 | 251 every 120: Humpolec 12:24 14:24 16:24 18:24 / Herálec 13:09 15:09 17:09 19:09 | 1 | 3 / 4 | 2 / 4 |
| 255 | 255 e480, 255 Háj e480, 255 Jihlava e480 | 255 every 480: Ledeč nad Sázavou 12:45 / Humpolec 17:30; 255 Háj every 480: Humpolec 12:55 / Ledeč nad Sázavou 14:00 / Ledeč nad Sázavou 14:15; 255 Jihlava every 480: Jihlava 14:18 15:18 / Ledeč nad Sázavou 16:25 18:25 / Humpolec 12:10 14:10 | 4 | 5 / 6 | 6 / 5 |
| MHD Havlíčkův Brod 1 | MHD Havlíčkův Brod 1 + 12 e60 | MHD Havlíčkův Brod 1 + 12 every 60: Havlíčkův Brod :52 / Havlíčkův Brod :30 | 1 | 8 / 8 | 8 / 8 |
| MHD Havlíčkův Brod 2 | MHD Havlíčkův Brod 2 e60 | MHD Havlíčkův Brod 2 every 60: Havlíčkův Brod :10 / Havlíčkův Brod :11 | 2 | 9 / 8 | 8 / 8 |
| MHD Havlíčkův Brod 3 | MHD Havlíčkův Brod 3 e80 | MHD Havlíčkův Brod 3 every 80: Havlíčkův Brod 12:17 13:37 14:57 16:17 17:37 18:57 / Havlíčkův Brod 12:33 13:53 15:13 16:33 17:53 19:13 | 1 | 5 / 6 | 5 / 6 |
| MHD Havlíčkův Brod 4 | MHD Havlíčkův Brod 4 e120 | MHD Havlíčkův Brod 4 every 120: Havlíčkův Brod 12:18 14:18 16:18 18:18 | 1 | 3 / 4 | 3 / 0 |
| MHD Havlíčkův Brod 5 | MHD Havlíčkův Brod 5 e480, MHD Havlíčkův Brod 5 Průmyslová e480 | MHD Havlíčkův Brod 5 every 480: Havlíčkův Brod 14:32 18:03 / Havlíčkův Brod 14:45 18:46; MHD Havlíčkův Brod 5 Průmyslová every 480: Havlíčkův Brod 13:57 15:10 17:07 / Havlíčkův Brod 14:06 15:20 17:16 | 2 | 5 / 5 | 5 / 5 |
| MHD Havlíčkův Brod 6 | MHD Havlíčkův Brod 6 e90 | MHD Havlíčkův Brod 6 every 90: Havlíčkův Brod 12:47 14:17 15:47 17:17 18:47 / Havlíčkův Brod 12:56 14:26 15:56 17:26 18:56 | 1 | 5 / 5 | 5 / 5 |
| MHD Havlíčkův Brod 12 | MHD Havlíčkův Brod 12 + 1 e60 | MHD Havlíčkův Brod 12 + 1 every 60: Havlíčkův Brod :32 / Havlíčkův Brod :51 | 1 | 8 / 8 | 7 / 8 |
| MHD Havlíčkův Brod 22 | MHD Havlíčkův Brod 22 e480 | MHD Havlíčkův Brod 22 every 480: Havlíčkův Brod 15:44 16:44 17:44 | 1 | 3 / 3 | 0 / 0 |
| 757 | 757 e120 | 757 every 120: Hlinsko 12:32 14:32 16:32 18:32 / Krucemburk 13:17 15:17 17:17 19:17 | 1 | 4 / 4 | 3 / 4 |

# Line by line

## 160 – Žďár nad Sázavou - Vojnův Městec - Ždírec nad Doubravou - Chotěboř

- Real there (8): 12:45 Žďár nad Sázavou, autobusové nádraží > Chotěboř, náměstí TGM 13:47 [11]; 13:45 Žďár nad Sázavou, autobusové nádraží > Chotěboř, železniční stanice 14:38 [13]; 14:15 Žďár nad Sázavou, autobusové nádraží > Ždírec nad Doubravou, železniční stanice 14:57 [15]; 14:45 Žďár nad Sázavou, autobusové nádraží > Chotěboř, náměstí TGM 15:45 [17]; 15:45 Žďár nad Sázavou, autobusové nádraží > Ždírec nad Doubravou, železniční stanice 16:27 [19]; 16:45 Žďár nad Sázavou, autobusové nádraží > Chotěboř, náměstí TGM 17:45 [21]; 17:45 Žďár nad Sázavou, autobusové nádraží > Ždírec nad Doubravou, železniční stanice 18:27 [23]; 19:45 Žďár nad Sázavou, autobusové nádraží > Ždírec nad Doubravou, železniční stanice 20:27 [25]
- Typed there (9): 12:45 160, 13:45 160 Ždírec, 14:17 160 Radostín, 14:45 160, 15:45 160 Ždírec, 16:45 160, 17:45 160 Ždírec, 18:45 160, 19:45 160 Ždírec
- Real back (7): 12:15 Chotěboř, náměstí TGM > Žďár nad Sázavou, autobusové nádraží 13:15 [16]; 13:24 Ždírec nad Doubravou, železniční stanice > Žďár nad Sázavou, autobusové nádraží 14:15 [18]; 14:15 Chotěboř, náměstí TGM > Žďár nad Sázavou, autobusové nádraží 15:15 [20]; 16:15 Chotěboř, náměstí TGM > Žďár nad Sázavou, autobusové nádraží 17:15 [24]; 17:24 Ždírec nad Doubravou, železniční stanice > Vojnův Městec, pošta 17:37 [56]; 18:10 Chotěboř, náměstí TGM > Ždírec nad Doubravou, železniční stanice 18:29 [58]; 18:34 Ždírec nad Doubravou, železniční stanice > Žďár nad Sázavou, autobusové nádraží 19:15 [26]
- Typed back (9): 12:15 160, 13:02 160 Ždírec, 13:24 160 Radostín, 14:15 160, 15:02 160 Ždírec, 16:15 160, 17:02 160 Ždírec, 18:15 160, 19:02 160 Ždírec
- **160**, every 120, 2 bus(es): Every 120, 2 buses: Žďár nad Sázavou, bus station :45 in even hours – Vojnův Městec – Ždírec – Chotěboř, náměstí TGM, 60 minutes; Chotěboř :15 in even hours – Ždírec – Vojnův Městec – Žďár nad Sázavou, 60 minutes.
- **160 Ždírec**, every 120, 1 bus(es): Every 120, 1 bus: Žďár nad Sázavou, bus station :45 in odd hours – Vojnův Městec – Ždírec, railway station, 42 minutes; Ždírec :02 in odd hours – Vojnův Městec – Žďár nad Sázavou, 41 minutes. The bus turns at Žďár in 2 minutes.
- **160 Radostín**, every 480, 1 bus(es): Every 480, 1 bus: Ždírec, railway station 13:24 – Krucemburk – Radostín – Vojnův Městec – Žďár nad Sázavou, bus station, 51 minutes; Žďár nad Sázavou 14:17 – Polnička – Vojnův Městec – Ždírec, 42 minutes. The bus turns at Žďár in 2 minutes; the real one leaves at once.
- Žďár nad Sázavou – Vojnův Městec – Ždírec nad Doubravou, from Žďár every hour at the real minutes, and every second bus on to Chotěboř. From Ždírec to Žďár the buses leave at :34 in even hours and at :02 in odd hours. One more round stands for two real trips: the 13:24 from Ždírec, which goes by Radostín (13:42), and the 14:15 from Žďár, here at 14:17. Simplified: the 13:45 from Žďár really goes on to Chotěboř (Sobíňov 14:28); here Sobíňov has buses at 13:30 and 15:30. The 17:02 from Ždírec is really the 17:24 and ends at Vojnův Městec, and the 18:15 from Chotěboř is really the 18:10 and ends at Ždírec. The 18:45 from Žďár and the 13:02, 15:02 and 19:02 from Ždírec have no real bus. The buses to Chotěboř go by Stržanov, the others by Polnička, u mostku, as most real ones do.
- To check: From Žďár every hour at the real minutes, from Ždírec at :34 in even hours and at :02 in odd ones. The real 17:24 from Ždírec is 22 minutes from a bus here. No real bus leaves Žďár at 18:45 or Ždírec at 13:02, 15:02 or 19:02. Other way: a line of its own for the 17:24, every 480, 1 bus more.

## 161 – Radostín - Ždírec nad Doubravou - Havlíčkova Borová - Přibyslav

- Real there (4): 13:24 Ždírec nad Doubravou, železniční stanice > Přibyslav [HB], železniční stanice 13:59 [7]; 15:00 Vojnův Městec, pošta > Přibyslav [HB], železniční stanice 16:01 [9]; 15:22 Radostín [ZR] > Ždírec nad Doubravou, železniční stanice 15:38 [55]; 17:24 Ždírec nad Doubravou, železniční stanice > Přibyslav [HB], železniční stanice 17:59 [11]
- Typed there (6): 13:24 161, 15:22 161 Radostín, 15:24 161, 17:24 161, 17:24 161 Radostín, 19:24 161
- Real back (6): 12:50 Přibyslav [HB], železniční stanice > Ždírec nad Doubravou, železniční stanice 13:21 [8]; 14:11 Přibyslav [HB], železniční stanice > Vojnův Městec, pošta 14:58 [10]; 15:00 Ždírec nad Doubravou, železniční stanice > Radostín [ZR] 15:17 [56]; 16:05 Přibyslav [HB], železniční stanice > Ždírec nad Doubravou, železniční stanice 16:36 [12]; 16:46 Ždírec nad Doubravou, železniční stanice > Radostín [ZR] 17:22 [58]; 18:01 Přibyslav [HB], železniční stanice > Havlíčkova Borová 18:13 [14]
- Typed back (6): 12:11 161, 14:11 161, 15:00 161 Radostín, 16:11 161, 16:46 161 Radostín, 18:11 161
- **161**, every 120, 1 bus(es): Every 120, 1 bus: Ždírec, railway station :24 in odd hours – Oudoleň – Havlíčkova Borová – Přibyslav, railway station, 35 minutes; Přibyslav :11 in even hours – Havlíčkova Borová – Oudoleň – Ždírec, 35 minutes.
- **161 Radostín**, every 480, 1 bus(es): Every 480, 1 bus: Ždírec, railway station 15:00 and 16:46 – Krucemburk – Vojnův Městec – Radostín, 17 minutes; Radostín 15:22 and 17:24 – Vojnův Městec – Krucemburk – Ždírec, 16 minutes. The 17:24 from Radostín has no real bus, it brings the bus back.
- Ždírec nad Doubravou – Oudoleň – Havlíčkova Borová – Přibyslav every two hours, and two rounds from Ždírec to Krucemburk, Vojnův Městec and Radostín. Of these the 15:00 and the 16:46 from Ždírec and the 15:22 from Radostín are real. Simplified: the 12:50 from Přibyslav is typed at 12:11 and 14:11, and the 18:01, here 18:11, really ends at Havlíčkova Borová; the 19:24 from Ždírec has no real bus. The 14:11 from Přibyslav really goes on to Vojnův Městec, and the 15:26 from Ždírec comes from there (15:00). Here people change at Ždírec: to Vojnův Městec there are buses at 15:00 and 15:02, from Vojnův Městec at 14:48 (160).
- To check: Typed every 120 and every 480. Real trips more than 15 minutes from a departure here: Přibyslav 12:50. Departures here with no real bus within 15 minutes: Ždírec 19:24; Přibyslav 12:11, 18:11; Radostín 17:24. Other way: the real minutes, every 480, with a time for every trip: 2 buses, as here.

## 162 – Chotěboř - Bezděkov - Slavíkov - Podmoklany - Ždírec nad Doubravou

- Real there (4): 13:35 Chotěboř, náměstí TGM > Ždírec nad Doubravou, železniční stanice 14:24 [9]; 14:35 Chotěboř, náměstí TGM > Ždírec nad Doubravou, železniční stanice 15:27 [11]; 15:35 Chotěboř, náměstí TGM > Ždírec nad Doubravou, železniční stanice 16:24 [13]; 17:35 Chotěboř, náměstí TGM > Ždírec nad Doubravou, železniční stanice 18:24 [15]
- Typed there (4): 13:35 162, 15:35 162, 17:35 162, 19:35 162
- Real back (3): 13:37 Ždírec nad Doubravou, železniční stanice > Chotěboř, náměstí TGM 14:25 [10]; 14:57 Ždírec nad Doubravou, železniční stanice > Chotěboř, náměstí TGM 15:30 [12]; 16:37 Ždírec nad Doubravou, železniční stanice > Chotěboř, náměstí TGM 17:25 [14]
- Typed back (4): 12:45 162, 14:45 162, 16:45 162, 18:45 162
- **162**, every 120, 1 bus(es): Every 120, 1 bus: Chotěboř, náměstí TGM :35 in odd hours – Kladruby – Slavíkov – Podmoklany – Ždírec, railway station, 52 minutes; Ždírec :45 in even hours – Podmoklany – Slavíkov – Chotěboř, 48 minutes. The bus turns at Chotěboř in 2 minutes.
- Chotěboř – Bezděkov – Slavíkov – Podmoklany – Ždírec nad Doubravou, every two hours; the 13:35, 15:35 and 17:35 from Chotěboř are real. Simplified: every bus from Chotěboř calls at Kladruby, really the 14:35. The 14:35 from Chotěboř (Slavíkov 15:01) and the 13:37 from Ždírec (Slavíkov 14:02) have no bus of their own, the next ones are an hour away. The 14:57 from Ždírec really does not go through Slavíkov.
- To check: Typed every 120. Real trips more than 15 minutes from a departure here: Chotěboř 14:35; Ždírec 13:37. Departures here with no real bus within 15 minutes: Chotěboř 19:35; Ždírec 12:45, 18:45. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## 163 – Ždírec nad Doubravou - Slavíkov - Trhová Kamenice

- Real there (2): 13:27 Ždírec nad Doubravou, železniční stanice > Slavíkov 13:45 [3]; 14:55 Ždírec nad Doubravou, železniční stanice > Trhová Kamenice, náměstí 15:34 [5]
- Typed there (2): 13:27 163, 14:55 163
- Real back (2): 13:46 Slavíkov > Ždírec nad Doubravou, železniční stanice 14:00 [4]; 15:44 Trhová Kamenice, náměstí > Ždírec nad Doubravou, železniční stanice 16:14 [6]
- Typed back (2): 13:46 163, 15:44 163
- **163**, every 480, 1 bus(es): Every 480, 1 bus: Ždírec, railway station 13:27 – Slavíkov, 18 minutes; Slavíkov 13:46 – Údavy – Ždírec, 14 minutes; Ždírec 14:55 – Slavíkov – Trhová Kamenice, 39 minutes; Trhová Kamenice 15:44 – Slavíkov – Ždírec, 30 minutes. Four rows, one bus. It turns at Slavíkov in 1 minute, as the real one does.
- Ždírec nad Doubravou – Slavíkov and Ždírec – Slavíkov – Trhová Kamenice, one round each at the real minutes.

## 164 – Chotěboř - Libice nad Doubravou - Horní Bradlo

- Real there (2): 14:40 Chotěboř, železniční stanice > Horní Bradlo, autobusová stanice 15:27 [5]; 17:40 Chotěboř, železniční stanice > Horní Bradlo, autobusová stanice 18:27 [7]
- Typed there (2): 14:40 164, 17:40 164
- Real back (2): 12:32 Horní Bradlo, autobusová stanice > Chotěboř, železniční stanice 13:20 [6]; 15:43 Horní Bradlo, autobusová stanice > Chotěboř, železniční stanice 16:18 [8]
- Typed back (2): 12:32 164, 15:43 164
- **164**, every 480, 1 bus(es): Every 480, 1 bus: Chotěboř, railway station 14:40 and 17:40 – Libice – Lány – Horní Bradlo, bus station, 47 minutes; Horní Bradlo 12:32 and 15:43 – Lány – Libice – Chotěboř, 48 minutes.
- Chotěboř – Libice nad Doubravou – Horní Bradlo, two buses each way at the real minutes. Simplified: the 15:43 from Horní Bradlo goes round by Předboř and Lány as the 12:32 does; the real one takes the straight road and is 13 minutes quicker.

## 165 – Chotěboř - Libice nad Doubravou - Maleč - Běstvina - Třemošnice

- Real there (6): 12:40 Chotěboř, železniční stanice > Třemošnice, autobusová stanice 13:27 [11]; 13:40 Chotěboř, železniční stanice > Třemošnice, autobusová stanice 14:27 [13]; 14:40 Chotěboř, železniční stanice > Třemošnice, autobusová stanice 15:22 [15]; 15:40 Chotěboř, železniční stanice > Třemošnice, autobusová stanice 16:27 [17]; 16:40 Chotěboř, železniční stanice > Třemošnice, autobusová stanice 17:27 [19]; 18:40 Chotěboř, železniční stanice > Jeřišno, Chuchel, Strakov 19:14 [21]
- Typed there (8): 12:40 165 + 174, 13:40 165, 14:40 165 + 174, 15:40 165, 16:40 165 + 174, 17:40 165, 18:40 165 + 174, 19:40 165
- Real back (4): 12:33 Třemošnice, autobusová stanice > Chotěboř, železniční stanice 13:20 [14]; 14:33 Třemošnice, autobusová stanice > Chotěboř, železniční stanice 15:20 [18]; 16:33 Třemošnice, autobusová stanice > Chotěboř, železniční stanice 17:20 [20]; 17:33 Třemošnice, autobusová stanice > Chotěboř, železniční stanice 18:20 [22]
- Typed back (4): 12:33 165, 14:33 165, 16:33 165, 18:33 165
- **165**, every 120, 1 bus(es): Every 120, 1 bus: Chotěboř, railway station :40 in odd hours – Libice – Maleč – Běstvina – Třemošnice, bus station, 47 minutes; Třemošnice :33 in even hours – Běstvina – Maleč – Libice – Chotěboř, 47 minutes.
- **165 + 174**, every 240, 1 bus(es): Every 240, 1 bus: Chotěboř, railway station 12:40 and 16:40 – Libice – Maleč – Běstvina – Třemošnice, bus station (165), 47 minutes; Třemošnice 13:33 and 17:33 – Běstvina – Borek – Nová Ves – Chotěboř (174), 47 minutes; Chotěboř 14:40 and 18:40 – Nová Ves, Zastrání – Bezlejov – Maleč – Běstvina – Třemošnice (165), 42 minutes; Třemošnice 15:33 and 19:33 – Běstvina – Borek – Nová Ves – Chotěboř (174), 47 minutes. Four rows, one bus. The number changes at Třemošnice, where everyone gets off: 165 out, 174 back.
- Chotěboř – Libice nad Doubravou – Maleč – Běstvina – Třemošnice, every hour at the real minutes. Every second bus comes back by Borek as 174, as the real one does; two lines apart need 3 buses instead of 2. Every fourth bus from Chotěboř goes by Nová Ves u Chotěboře, Zastrání and Bezlejov instead of Libice, as the real 14:40 does. Simplified: the 18:40 goes that way too, really by Libice and only as far as Chuchel. The 17:33 from Třemošnice really runs by Čečkovice as 165; here it goes by Borek, and 165 leaves at 16:33 and 18:33. The 17:40 and the 19:40 from Chotěboř and the 18:33 and the 19:33 from Třemošnice have no real bus.
- To check: Typed every 120 and every 240. Real trips more than 15 minutes from a departure here: Třemošnice 17:33. Departures here with no real bus within 15 minutes: Chotěboř 17:40, 19:40; Třemošnice 18:33. Other way: the real minutes, every 480, with a time for every trip: 2 buses, as here.

## 166 – Chotěboř - Víska - Maleč - Klokočov - Seč

- Real there (4): 12:43 Chotěboř, železniční stanice > Seč, náměstí 13:27 [7]; 13:43 Chotěboř, železniční stanice > Klokočov 14:12 [9]; 14:43 Chotěboř, železniční stanice > Seč, náměstí 15:25 [11]; 17:43 Chotěboř, železniční stanice > Seč, náměstí 18:25 [13]
- Typed there (4): 12:43 166, 14:43 166, 16:43 166, 18:43 166
- Real back (4): 12:32 Seč, náměstí > Chotěboř, železniční stanice 13:16 [8]; 13:32 Seč, náměstí > Chotěboř, železniční stanice 14:16 [10]; 14:46 Klokočov > Chotěboř, náměstí TGM 15:11 [12]; 15:32 Seč, náměstí > Chotěboř, železniční stanice 16:15 [14]
- Typed back (4): 13:32 166, 15:32 166, 17:32 166, 19:32 166
- **166**, every 120, 1 bus(es): Every 120, 1 bus: Chotěboř, railway station :43 in even hours – Maleč – Klokočov – Seč, náměstí, 44 minutes; Seč :32 in odd hours – Klokočov – Maleč – Chotěboř, 44 minutes. The bus turns at Seč in 5 minutes.
- Chotěboř – Víska – Maleč – Klokočov – Seč, every two hours; the 12:43 and the 14:43 from Chotěboř and the 13:32 and the 15:32 from Seč are real. Simplified: the other two real buses each way are an hour from a bus here: from Chotěboř the 13:43, which ends at Klokočov, and the 17:43; to Chotěboř the 12:32 from Seč and the 14:46 from Klokočov.
- To check: Typed every 120. Real trips more than 15 minutes from a departure here: Chotěboř 13:43, 17:43; Seč 12:32. Departures here with no real bus within 15 minutes: Chotěboř 16:43, 18:43; Seč 17:32, 19:32. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## MHD Chotěboř 169 – 169 ACHP-žel.st.-Havlíčkova-nám.TGM-rehabilitační ústav-nám.TGM-Havlíčkova-žel.st.-ACHP

- Real there (11): 12:35 Chotěboř, železniční stanice > Chotěboř, železniční stanice 13:18 [27]; 13:20 Chotěboř, železniční stanice > Chotěboř, ACHP 13:46 [29]; 13:35 Chotěboř, železniční stanice > Chotěboř, železniční stanice 14:18 [31]; 14:07 Chotěboř, ACHP > Chotěboř, železniční stanice 14:33 [33]; 14:35 Chotěboř, železniční stanice > Chotěboř, náměstí TGM 14:44 [35]; 14:35 Chotěboř, železniční stanice > Chotěboř, železniční stanice 15:18 [37]; 15:35 Chotěboř, železniční stanice > Chotěboř, železniční stanice 16:18 [39]; 16:35 Chotěboř, železniční stanice > Chotěboř, železniční stanice 17:18 [41]; 17:35 Chotěboř, železniční stanice > Chotěboř, železniční stanice 18:18 [43]; 18:35 Chotěboř, železniční stanice > Chotěboř, železniční stanice 19:18 [45]; 19:35 Chotěboř, železniční stanice > Chotěboř, železniční stanice 20:18 [47]
- Typed there (10): 12:35 MHD Chotěboř 169, 13:20 MHD Chotěboř 169 ACHP, 13:35 MHD Chotěboř 169, 14:07 MHD Chotěboř 169 ACHP, 14:35 MHD Chotěboř 169, 15:35 MHD Chotěboř 169, 16:35 MHD Chotěboř 169, 17:35 MHD Chotěboř 169, 18:35 MHD Chotěboř 169, 19:35 MHD Chotěboř 169
- **MHD Chotěboř 169**, every 60, 1 bus(es): Every 60, 1 bus: Chotěboř, railway station :35 – náměstí TGM – rehabilitační ústav – railway station, 43 minutes.
- **MHD Chotěboř 169 ACHP**, every 480, 1 bus(es): Every 480, 1 bus: Railway station 13:20 – rehabilitační ústav – náměstí TGM – ACHP, 26 minutes; ACHP 14:07 – náměstí TGM – railway station, 26 minutes.
- Town line of Chotěboř: a round from the railway station through the square to the rehabilitation institute and back, every hour at the real minutes, and one round to and from the works ACHP. Left out: a second bus at 14:35 that runs only to the square; its stops are on the round of the same minute.

## 170 – Chotěboř - Vilémov - Golčův Jeníkov

- Real there (5): 13:53 Chotěboř, železniční stanice > Golčův Jeníkov, železniční zastávka 14:28 [13]; 14:53 Chotěboř, železniční stanice > Golčův Jeníkov, železniční zastávka 15:28 [15]; 15:53 Chotěboř, železniční stanice > Golčův Jeníkov, železniční zastávka 16:28 [17]; 16:53 Chotěboř, železniční stanice > Golčův Jeníkov, železniční zastávka 17:28 [19]; 17:53 Chotěboř, železniční stanice > Golčův Jeníkov, železniční zastávka 18:28 [21]
- Typed there (6): 12:33 170, 13:53 170, 15:13 170, 16:33 170, 17:53 170, 19:13 170
- Real back (6): 13:30 Golčův Jeníkov, železniční zastávka > Chotěboř, železniční stanice 14:05 [12]; 14:30 Golčův Jeníkov, železniční zastávka > Chotěboř, železniční stanice 15:05 [14]; 15:30 Golčův Jeníkov, železniční zastávka > Chotěboř, železniční stanice 16:05 [16]; 16:30 Golčův Jeníkov, železniční zastávka > Chotěboř, železniční stanice 17:05 [18]; 17:30 Golčův Jeníkov, železniční zastávka > Chotěboř, železniční stanice 18:05 [20]; 18:35 Golčův Jeníkov, železniční zastávka > Chotěboř, železniční stanice 19:10 [22]
- Typed back (6): 13:15 170, 14:35 170, 15:55 170, 17:15 170, 18:35 170, 19:55 170
- **170**, every 80, 1 bus(es): Every 80, 1 bus: Chotěboř, railway station 12:33, 13:53, 15:13, 16:33, 17:53 and 19:13 – Borek – Vilémov – Golčův Jeníkov, železniční zastávka, 35 minutes; Golčův Jeníkov 13:15, 14:35, 15:55, 17:15, 18:35 and 19:55 – Vilémov – Borek – Chotěboř, 35 minutes.
- Chotěboř – Borek – Vilémov – Golčův Jeníkov, every 80 minutes. Simplified: the real buses leave Chotěboř at :53 and Golčův Jeníkov at :30, five and six of them between 12:00 and 20:00.
- To check: Typed every 80. Real trips more than 15 minutes from a departure here: Chotěboř 14:53, 15:53, 16:53; Golčův Jeníkov 15:30, 16:30. Departures here with no real bus within 15 minutes: Chotěboř 12:33, 15:13, 16:33, 19:13; Golčův Jeníkov 15:55, 19:55. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## 171 – Golčův Jeníkov - Skryje,Hostačov - Zvěstovice - Třemošnice

- Real there (3): 13:27 Golčův Jeníkov, náměstí TGM > Třemošnice, autobusová stanice 13:59 [9]; 15:27 Golčův Jeníkov, náměstí TGM > Třemošnice, autobusová stanice 15:59 [11]; 17:32 Golčův Jeníkov, náměstí TGM > Vilémov, Spytice, odbočka 17:51 [13]
- Typed there (4): 13:27 173 + 171, 15:27 173 + 171, 17:27 173 + 171, 19:27 173 + 171
- Real back (2): 14:21 Třemošnice, autobusová stanice > Golčův Jeníkov, náměstí TGM 14:53 [10]; 16:01 Třemošnice, autobusová stanice > Golčův Jeníkov, náměstí TGM 16:33 [12]
- Typed back (4): 12:11 173 + 171, 14:11 173 + 171, 16:11 173 + 171, 18:11 173 + 171
- **173 + 171**, every 120, 1 bus(es): Every 120, 1 bus: Golčův Jeníkov, náměstí TGM :00 in odd hours – Kobylí Hlava – Golčův Jeníkov, 25 minutes; Golčův Jeníkov :27 in odd hours – Skryje – Zvěstovice – Třemošnice, bus station, 32 minutes; Třemošnice :11 in even hours – Zvěstovice – Skryje – Golčův Jeníkov, 32 minutes. The number changes at Golčův Jeníkov, where everyone gets off: 173 on the first row, 171 on the other two.
- Golčův Jeníkov – Skryje – Zvěstovice – Třemošnice, every two hours, with the round of 173 to Kobylí Hlava before each trip. One bus really runs both; apart they need 2 buses. Simplified: the 14:21 and the 16:01 from Třemošnice are typed at 14:11 and 16:11. The 17:32 from Golčův Jeníkov really ends at Vilémov, Spytice, odbočka; the 12:11 from Třemošnice and the buses from 17:00 on, except this one, have no real bus.

## 172 – Habry - Golčův Jeníkov

- Real there (4): 13:17 Habry, autobusová stanice > Golčův Jeníkov, železniční zastávka 13:28 [9]; 15:17 Habry, autobusová stanice > Golčův Jeníkov, železniční zastávka 15:28 [11]; 16:17 Habry, autobusová stanice > Golčův Jeníkov, železniční zastávka 16:28 [13]; 17:17 Habry, autobusová stanice > Golčův Jeníkov, železniční zastávka 17:28 [15]
- Typed there (5): 13:17 172, 14:47 172, 16:17 172, 17:47 172, 19:17 172
- Real back (5): 12:30 Golčův Jeníkov, železniční zastávka > Habry, autobusová stanice 12:41 [8]; 14:30 Golčův Jeníkov, železniční zastávka > Habry, autobusová stanice 14:41 [10]; 15:30 Golčův Jeníkov, železniční zastávka > Habry, autobusová stanice 15:41 [12]; 16:30 Golčův Jeníkov, železniční zastávka > Habry, autobusová stanice 16:41 [14]; 18:30 Golčův Jeníkov, železniční zastávka > Habry, autobusová stanice 18:41 [16]
- Typed back (5): 12:30 172, 14:00 172, 15:30 172, 17:00 172, 18:30 172
- **172**, every 90, 1 bus(es): Every 90, 1 bus: Habry, bus station 13:17, 14:47, 16:17, 17:47 and 19:17 – Golčův Jeníkov, železniční zastávka, 11 minutes; Golčův Jeníkov 12:30, 14:00, 15:30, 17:00 and 18:30 – Habry, 11 minutes.
- Habry – Golčův Jeníkov, every 90 minutes; the 13:17 and the 16:17 from Habry and the 12:30, 15:30 and 18:30 from Golčův Jeníkov are real. Simplified: the other real buses are 30 minutes away.
- To check: Typed every 90. The real 15:17 and 17:17 from Habry and the 14:30 and 16:30 from Golčův Jeníkov are 30 minutes from a bus here. Other way: every 60 at the real minutes (:17 and :30): also 1 bus, but eight buses each way for four and five real ones.

## 173 – Golčův Jeníkov - Golčův Jeníkov,Kobylí Hlava  -  Golčův Jeníkov

- Real there (2): 13:00 Golčův Jeníkov, náměstí TGM > Golčův Jeníkov, náměstí TGM 13:25 [3]; 15:00 Golčův Jeníkov, náměstí TGM > Golčův Jeníkov, náměstí TGM 15:25 [5]
- Typed there (4): 13:00 173 + 171, 15:00 173 + 171, 17:00 173 + 171, 19:00 173 + 171
- Golčův Jeníkov – Nasavrky – Kobylí Hlava – Golčův Jeníkov, a round of 25 minutes, really at 13:00 and 15:00. Its buses are on card 171, line 173 + 171.

## 174 – Chotěboř - Borek - Běstvina - Třemošnice

- Real back (2): 13:33 Třemošnice, autobusová stanice > Chotěboř, železniční stanice 14:20 [2]; 15:33 Třemošnice, autobusová stanice > Chotěboř, železniční stanice 16:20 [4]
- Typed back (4): 13:33 165 + 174, 15:33 165 + 174, 17:33 165 + 174, 19:33 165 + 174
- Třemošnice – Běstvina – Borek – Nová Ves u Chotěboře – Chotěboř, really at 13:33 and 15:33 and only this way in the afternoon. Its buses are on card 165, line 165 + 174.

## 190 – Jihlava - Úsobí - Lípa - Havlíčkův Brod

- Real there (6): 13:16 Úsobí, náměstí > Lípa [HB] 13:29 [13]; 13:43 Jihlava, autobusové nádraží > Havlíčkův Brod, Dopravní terminál 14:47 [15]; 14:43 Jihlava, autobusové nádraží > Lípa [HB] 15:29 [17]; 15:43 Jihlava, autobusové nádraží > Havlíčkův Brod, Dopravní terminál 16:47 [19]; 16:43 Jihlava, autobusové nádraží > Havlíčkův Brod, Dopravní terminál 17:47 [21]; 18:43 Jihlava, autobusové nádraží > Lípa [HB] 19:26 [23]
- Typed there (8): 12:43 190, 13:43 190, 14:43 190, 15:43 190, 16:43 190, 17:43 190, 18:43 190, 19:43 190
- Real back (7): 12:13 Havlíčkův Brod, Dopravní terminál > Úsobí, náměstí 12:44 [12]; 13:13 Havlíčkův Brod, Dopravní terminál > Jihlava, autobusové nádraží 14:17 [14]; 14:13 Havlíčkův Brod, Dopravní terminál > Jihlava, autobusové nádraží 15:17 [16]; 15:13 Havlíčkův Brod, Dopravní terminál > Jihlava, autobusové nádraží 16:17 [18]; 16:13 Havlíčkův Brod, Dopravní terminál > Jihlava, autobusové nádraží 17:17 [20]; 17:13 Havlíčkův Brod, Dopravní terminál > Úsobí, rozcestí Skorkov 17:49 [22]; 19:13 Havlíčkův Brod, Dopravní terminál > Jihlava, autobusové nádraží 20:17 [24]
- Typed back (8): 12:13 190, 13:13 190, 14:13 190, 15:13 190, 16:13 190, 17:13 190, 18:13 190, 19:13 190
- **190**, every 60, 3 bus(es): Every 60, 3 buses: Havlíčkův Brod, Dopravní terminál :13 – Lípa – Úsobí – Jihlava, bus station, 64 minutes; Jihlava :43 – Úsobí – Lípa – Havlíčkův Brod, 64 minutes.
- Havlíčkův Brod – Lípa – Úsobí – Smrčná – Jihlava, every hour at the real minutes. Simplified: every bus runs the whole way. Really the 12:13 and the 17:13 from Havlíčkův Brod end at Úsobí, the 14:43 and the 18:43 from Jihlava at Lípa, a bus at 13:16 runs only from Úsobí to Lípa, and at 18:13 from Havlíčkův Brod and at 12:43, 17:43 and 19:43 from Jihlava there is no bus. The real buses that end at Lípa at 13:29 and 15:29 go on as 193 to Štoky.

## 191 – Havlíčkův Brod - Lípa - Úsobí - Herálec - Boňkov

- Real there (3): 12:32 Lípa, ZŠ > Boňkov 13:00 [7]; 14:32 Lípa, ZŠ > Boňkov 15:00 [9]; 16:32 Lípa, ZŠ > Úsobí, náměstí 16:44 [11]
- Typed there (4): 12:32 191, 14:32 191, 16:32 191, 18:32 191
- Real back (3): 12:04 Herálec [HB] > Lípa, ZŠ 12:28 [10]; 13:06 Boňkov > Havlíčkův Brod, Dopravní terminál 13:55 [6]; 15:06 Boňkov > Havlíčkův Brod, Dopravní terminál 15:55 [8]
- Typed back (4): 13:06 191, 15:06 191, 17:06 191, 19:06 191
- **191**, every 120, 1 bus(es): Every 120, 1 bus: Lípa, ZŠ :32 in even hours – Úsobí – Herálec – Boňkov, 28 minutes; Boňkov :06 in odd hours – Herálec – Úsobí – Lípa – Květinov – Havlíčkův Brod, Dopravní terminál, 49 minutes; then 15 minutes empty to the start.
- Lípa – Úsobí – Herálec – Boňkov and back through Květinov to Havlíčkův Brod, every two hours at the real minutes. From Havlíčkův Brod to Lípa people take 190 (:13), as in reality. Simplified: the 16:32 really ends at Úsobí, the 18:32 from Lípa and the 17:06 and 19:06 from Boňkov have no real bus. Left out: the 12:04 from Herálec to Lípa (the 11:13 from Havlíčkův Brod coming back); the next bus from Herálec to Lípa leaves at 13:09.

## 192 – Havlíčkův Brod - Herálec - Větrný Jeníkov

- Real there (5): 12:13 Havlíčkův Brod, Dopravní terminál > Větrný Jeníkov, náměstí 12:55 [9]; 14:13 Havlíčkův Brod, Dopravní terminál > Větrný Jeníkov, náměstí 14:55 [13]; 15:13 Havlíčkův Brod, Dopravní terminál > Větrný Jeníkov, náměstí 15:55 [15]; 16:13 Havlíčkův Brod, Dopravní terminál > Větrný Jeníkov, náměstí 16:55 [17]; 18:13 Havlíčkův Brod, Dopravní terminál > Větrný Jeníkov, náměstí 18:55 [19]
- Typed there (6): 12:13 192, 13:43 192, 15:13 192, 16:43 192, 18:13 192, 19:43 192
- Real back (5): 13:05 Větrný Jeníkov, náměstí > Havlíčkův Brod, Dopravní terminál 13:45 [12]; 15:05 Větrný Jeníkov, náměstí > Havlíčkův Brod, Dopravní terminál 15:45 [16]; 16:05 Větrný Jeníkov, náměstí > Herálec, křižovatka 16:19 [18]; 17:05 Větrný Jeníkov, náměstí > Havlíčkův Brod, Dopravní terminál 17:45 [20]; 19:05 Větrný Jeníkov, náměstí > Herálec, křižovatka 19:19 [22]
- Typed back (5): 13:01 192, 14:31 192, 16:01 192, 17:31 192, 19:01 192
- **192**, every 90, 1 bus(es): Every 90, 1 bus: Havlíčkův Brod, Dopravní terminál 12:13, 13:43, 15:13, 16:43, 18:13 and 19:43 – Herálec – Větrný Jeníkov, 42 minutes; Větrný Jeníkov 13:01, 14:31, 16:01, 17:31 and 19:01 – Herálec – Havlíčkův Brod, 40 minutes.
- Havlíčkův Brod – Michalovice – Květinov – Herálec – Větrný Jeníkov, every 90 minutes; the 12:13, 15:13 and 18:13 from Havlíčkův Brod are real. Simplified: two real buses are up to 34 minutes away each way, and the 16:05 and the 19:05 from Větrný Jeníkov really end at Herálec.
- To check: Typed every 90. Real trips more than 15 minutes from a departure here: Havlíčkův Brod 14:13, 16:13; Větrný Jeníkov 15:05, 17:05. Departures here with no real bus within 15 minutes: Havlíčkův Brod 13:43, 16:43, 19:43; Větrný Jeníkov 14:31, 17:31. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## 193 – Havlíčkův Brod - Okrouhlička - Štoky - Šlapanov

- Real there (7): 12:10 Havlíčkův Brod, Dopravní terminál > Šlapanov, náměstí 12:51 [11]; 13:30 Lípa [HB] > Štoky, náměstí 13:53 [53]; 14:10 Havlíčkův Brod, Dopravní terminál > Šlapanov, náměstí 14:51 [13]; 15:30 Lípa [HB] > Štoky, náměstí 15:53 [55]; 15:52 Štoky, náměstí > Štoky, Smilov 16:00 [15]; 16:10 Havlíčkův Brod, Dopravní terminál > Šlapanov, náměstí 16:51 [17]; 18:10 Havlíčkův Brod, Dopravní terminál > Štoky, náměstí 18:36 [19]
- Typed there (7): 12:10 193, 13:30 193 Lípa, 14:10 193, 15:30 193 Lípa, 15:34 193 + 195, 16:10 193, 18:10 193
- Real back (6): 13:05 Šlapanov, náměstí > Havlíčkův Brod, Dopravní terminál 13:50 [12]; 13:58 Štoky, náměstí > Lípa, ZŠ 14:18 [54]; 15:10 Šlapanov, náměstí > Havlíčkův Brod, Dopravní terminál 15:50 [14]; 15:58 Štoky, náměstí > Lípa, ZŠ 16:18 [56]; 16:00 Štoky, Smilov > Štoky, náměstí 16:08 [16]; 17:10 Šlapanov, náměstí > Havlíčkův Brod, Dopravní terminál 17:50 [18]
- Typed back (7): 13:10 193, 13:58 193 Lípa, 15:10 193, 15:58 193 Lípa, 16:00 193 + 195, 17:10 193, 19:10 193
- **193**, every 120, 1 bus(es): Every 120, 1 bus: Havlíčkův Brod, Dopravní terminál :10 in even hours – Štoky – Smilov – Šlapanov, 41 minutes; Šlapanov :10 in odd hours – Štoky – Havlíčkův Brod, 40 minutes.
- **193 Lípa**, every 480, 1 bus(es): Every 480, 1 bus: Lípa 13:30 and 15:30 – Suchá – Okrouhlička – Štoky, 23 minutes; Štoky 13:58 and 15:58 – Okrouhlička – Suchá – Lípa, 21 minutes. The real minutes; the way back really ends at Lípa, ZŠ. The real bus comes to Lípa as 190 (13:29 and 15:29); here that is another bus.
- **193 + 195**, every 480, 1 bus(es): Every 480, 1 bus: Jihlava, bus station 15:34 – Štoky – Smilov, 26 minutes; Smilov 16:00 – Štoky – Jihlava, 25 minutes. The number changes at Štoky, náměstí both ways: 195 between Jihlava and Štoky, 193 between Štoky and Smilov. Nobody has to change. The bus turns at Smilov at once, as the real one does. These two trips of 195 are typed only here.
- Havlíčkův Brod – Okrouhlička – Štoky – Smilov – Šlapanov every two hours at the real minutes, two rounds between Lípa and Štoky, and one bus from Jihlava to Smilov and back that is 195 as far as Štoky. Between Havlíčkův Brod and Štoky there is a bus every hour together with 194. Simplified: the 18:10 really ends at Štoky, the 13:10 from Šlapanov is the real 13:05, and the 19:10 has no real bus.

## 194 – Havlíčkův Brod - Okrouhlička,Skřivánek - Štoky - Jihlava

- Real there (4): 13:00 Havlíčkův Brod, Dopravní terminál > Jihlava, autobusové nádraží 13:50 [7]; 15:10 Havlíčkův Brod, Dopravní terminál > Jihlava, autobusové nádraží 15:52 [9]; 17:10 Havlíčkův Brod, Dopravní terminál > Jihlava, autobusové nádraží 17:55 [11]; 19:10 Havlíčkův Brod, Dopravní terminál > Jihlava, autobusové nádraží 19:52 [13]
- Typed there (4): 13:10 194, 15:10 194, 17:10 194, 19:10 194
- Real back (4): 12:05 Jihlava, autobusové nádraží > Havlíčkův Brod, Dopravní terminál 12:50 [8]; 14:00 Jihlava, autobusové nádraží > Havlíčkův Brod, Dopravní terminál 14:50 [10]; 16:05 Jihlava, autobusové nádraží > Havlíčkův Brod, Dopravní terminál 16:50 [12]; 18:05 Jihlava, autobusové nádraží > Havlíčkův Brod, Dopravní terminál 18:50 [14]
- Typed back (4): 12:05 194, 14:05 194, 16:05 194, 18:05 194
- **194**, every 120, 1 bus(es): Every 120, 1 bus: Havlíčkův Brod, Dopravní terminál :10 in odd hours – Skřivánek – BOSCH Pávov – Jihlava, bus station, 45 minutes; Jihlava :05 in even hours – BOSCH Pávov – Skřivánek – Havlíčkův Brod, 45 minutes.
- Havlíčkův Brod – Skřivánek – Štoky, Zvonějov – Pávov – Jihlava, the quick road, every two hours. Simplified: every bus calls at BOSCH Pávov, really every second one; the 13:10 from Havlíčkův Brod is the real 13:00 and the 14:05 from Jihlava the real 14:00.

## 210 – Polná-Šlapanov-Havlíčkův Brod

- Real there (6): 12:16 Polná, autobusová stanice > Havlíčkův Brod, Dopravní terminál 12:49 [11]; 13:16 Polná, autobusová stanice > Havlíčkův Brod, Dopravní terminál 13:49 [13]; 14:16 Polná, autobusová stanice > Havlíčkův Brod, Dopravní terminál 14:49 [15]; 15:16 Polná, autobusová stanice > Havlíčkův Brod, Dopravní terminál 15:49 [17]; 16:16 Polná, autobusová stanice > Havlíčkův Brod, Dopravní terminál 16:49 [19]; 18:16 Polná, autobusová stanice > Havlíčkův Brod, Dopravní terminál 18:49 [21]
- Typed there (6): 12:46 210, 14:06 210, 15:26 210, 16:46 210, 18:06 210, 19:26 210
- Real back (6): 13:11 Havlíčkův Brod, Dopravní terminál > Polná, autobusová stanice 13:44 [12]; 14:11 Havlíčkův Brod, Dopravní terminál > Polná, autobusová stanice 14:44 [14]; 15:11 Havlíčkův Brod, Dopravní terminál > Polná, autobusová stanice 15:44 [16]; 16:11 Havlíčkův Brod, Dopravní terminál > Polná, autobusová stanice 16:44 [18]; 17:11 Havlíčkův Brod, Dopravní terminál > Polná, autobusová stanice 17:44 [20]; 19:11 Havlíčkův Brod, Dopravní terminál > Polná, autobusová stanice 19:44 [22]
- Typed back (6): 12:01 210, 13:21 210, 14:41 210, 16:01 210, 17:21 210, 18:41 210
- **210**, every 80, 1 bus(es): Every 80, 1 bus: Havlíčkův Brod, Dopravní terminál 12:01, 13:21, 14:41, 16:01, 17:21 and 18:41 – Šlapanov – Polná, bus station, 33 minutes; Polná 12:46, 14:06, 15:26, 16:46, 18:06 and 19:26 – Šlapanov – Havlíčkův Brod, 33 minutes.
- Havlíčkův Brod – Šlapanov – Věžnice – Polná, every 80 minutes, six buses each way between 12:00 and 20:00 as in reality. Simplified: the real buses leave Havlíčkův Brod at :11 and Polná at :16, every hour with a gap in the evening.
- To check: Typed every 80. Real trips more than 15 minutes from a departure here: Havlíčkův Brod 14:11, 15:11, 19:11; Polná 12:16, 13:16, 16:16. Departures here with no real bus within 15 minutes: Havlíčkův Brod 12:01, 14:41, 18:41; Polná 12:46, 16:46, 19:26. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## 211 – Havlíčkův Brod - Dlouhá Ves - Přibyslav

- Real there (6): 13:08 Havlíčkův Brod, Stavební škola > Přibyslav [HB], železniční stanice 13:38 [11]; 14:08 Havlíčkův Brod, Stavební škola > Přibyslav [HB], železniční stanice 14:38 [13]; 15:08 Havlíčkův Brod, Stavební škola > Přibyslav [HB], železniční stanice 15:38 [15]; 16:08 Havlíčkův Brod, Stavební škola > Přibyslav [HB], železniční stanice 16:38 [17]; 17:08 Havlíčkův Brod, Stavební škola > Přibyslav [HB], železniční stanice 17:38 [19]; 19:08 Havlíčkův Brod, Stavební škola > Přibyslav, Bechyňovo náměstí 19:39 [21]
- Typed there (6): 12:12 211, 13:32 211, 14:52 211, 16:12 211, 17:32 211, 18:52 211
- Real back (5): 13:22 Přibyslav, Bechyňovo náměstí > Havlíčkův Brod, Stavební škola 13:50 [12]; 14:18 Přibyslav [HB], železniční stanice > Havlíčkův Brod, Stavební škola 14:50 [14]; 15:18 Přibyslav [HB], železniční stanice > Havlíčkův Brod, Stavební škola 15:50 [16]; 16:22 Přibyslav, Bechyňovo náměstí > Havlíčkův Brod, Stavební škola 16:50 [18]; 18:18 Přibyslav [HB], železniční stanice > Havlíčkův Brod, Stavební škola 18:50 [20]
- Typed back (6): 12:58 211, 14:18 211, 15:38 211, 16:58 211, 18:18 211, 19:38 211
- **211**, every 80, 1 bus(es): Every 80, 1 bus: Havlíčkův Brod, Stavební škola 12:12, 13:32, 14:52, 16:12, 17:32 and 18:52 – Dopravní terminál (4 minutes later) – Dlouhá Ves – Přibyslav, railway station, 30 minutes; Přibyslav 12:58, 14:18, 15:38, 16:58, 18:18 and 19:38 – Dlouhá Ves – Havlíčkův Brod, Stavební škola, 32 minutes.
- Havlíčkův Brod – Dlouhá Ves – Přibyslav, every 80 minutes from Stavební škola, halfway between the buses of 212, so there is a bus to Přibyslav every 40 minutes. Simplified: the real buses leave Havlíčkův Brod at :08 and Přibyslav at :18 or :22, some of them from and to the square there, and the 19:08 goes round by Stříbrné Hory, where 212 runs.
- To check: Typed every 80. Real trips more than 15 minutes from a departure here: Havlíčkův Brod 13:08, 14:08, 15:08, 17:08, 19:08; Přibyslav 15:18. Departures here with no real bus within 15 minutes: Havlíčkův Brod 12:12, 13:32, 14:52, 17:32, 18:52; Přibyslav 12:58, 15:38, 16:58, 19:38. Other way: the real minutes, every 480: at least 3 buses instead of 1.

## 212 – Havlíčkův Brod - Pohled - Přibyslav

- Real there (4): 13:32 Havlíčkův Brod, Dopravní terminál > Přibyslav [HB], železniční stanice 14:06 [9]; 14:32 Havlíčkův Brod, Dopravní terminál > Přibyslav [HB], železniční stanice 15:06 [11]; 15:32 Havlíčkův Brod, Dopravní terminál > Přibyslav [HB], železniční stanice 16:06 [13]; 16:32 Havlíčkův Brod, Dopravní terminál > Přibyslav [HB], železniční stanice 17:06 [15]
- Typed there (6): 12:56 212, 14:16 212, 15:36 212, 16:56 212, 18:16 212, 19:36 212
- Real back (5): 12:52 Přibyslav [HB], železniční stanice > Havlíčkův Brod, Dopravní terminál 13:25 [10]; 13:52 Přibyslav [HB], železniční stanice > Havlíčkův Brod, Dopravní terminál 14:25 [12]; 14:52 Přibyslav [HB], železniční stanice > Havlíčkův Brod, Dopravní terminál 15:25 [14]; 15:52 Přibyslav [HB], železniční stanice > Havlíčkův Brod, Dopravní terminál 16:25 [16]; 17:52 Přibyslav [HB], železniční stanice > Havlíčkův Brod, Dopravní terminál 18:25 [18]
- Typed back (6): 12:16 212, 13:36 212, 14:56 212, 16:16 212, 17:36 212, 18:56 212
- **212**, every 80, 1 bus(es): Every 80, 1 bus: Havlíčkův Brod, Dopravní terminál 12:56, 14:16, 15:36, 16:56, 18:16 and 19:36 – Pohled – Přibyslav, railway station, 34 minutes; Přibyslav 12:16, 13:36, 14:56, 16:16, 17:36 and 18:56 – Pohled – Havlíčkův Brod, 33 minutes.
- Havlíčkův Brod – Pohled – Stříbrné Hory – Přibyslav, every 80 minutes. Simplified: the real buses leave Havlíčkův Brod at :32 and Přibyslav at :52, four and five of them between 12:00 and 20:00; here there are six each way.
- To check: Typed every 80. Real trips more than 15 minutes from a departure here: Havlíčkův Brod 13:32, 14:32, 16:32; Přibyslav 12:52, 13:52, 15:52, 17:52. Departures here with no real bus within 15 minutes: Havlíčkův Brod 12:56, 14:16, 16:56, 18:16, 19:36; Přibyslav 12:16, 13:36, 16:16, 17:36, 18:56. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## 213 – Chotěboř - Oudoleň - Havlíčkova Borová

- Real there (4): 12:33 Chotěboř, náměstí TGM > Havlíčkova Borová 13:09 [7]; 14:33 Chotěboř, náměstí TGM > Havlíčkova Borová 15:09 [11]; 15:33 Chotěboř, náměstí TGM > Havlíčkova Borová 16:09 [13]; 17:33 Chotěboř, náměstí TGM > Havlíčkova Borová 18:09 [15]
- Typed there (5): 12:33 213, 14:03 213, 15:33 213, 17:03 213, 18:33 213
- Real back (4): 12:52 Havlíčkova Borová > Chotěboř, náměstí TGM 13:27 [10]; 13:52 Havlíčkova Borová > Jitkov 14:09 [12]; 14:52 Havlíčkova Borová > Chotěboř, náměstí TGM 15:27 [14]; 16:52 Havlíčkova Borová > Chotěboř, náměstí TGM 17:27 [16]
- Typed back (5): 13:22 213, 14:52 213, 16:22 213, 17:52 213, 19:22 213
- **213**, every 90, 1 bus(es): Every 90, 1 bus: Chotěboř, náměstí TGM 12:33, 14:03, 15:33, 17:03 and 18:33 – Jitkov – Oudoleň – Havlíčkova Borová, 36 minutes; Havlíčkova Borová 13:22, 14:52, 16:22, 17:52 and 19:22 – Oudoleň – Jitkov – Chotěboř, 35 minutes.
- Chotěboř – Jitkov – Oudoleň – Havlíčkova Borová, every 90 minutes; the 12:33 and the 15:33 from Chotěboř and the 14:52 from Havlíčkova Borová are real. Simplified: the other real buses are 30 minutes away. The 13:52 from Havlíčkova Borová really turns at Jitkov and goes to Havlíčkův Brod as 214.
- To check: Typed every 90. Real trips more than 15 minutes from a departure here: Chotěboř 14:33, 17:33; Havlíčkova Borová 12:52, 13:52, 16:52. Departures here with no real bus within 15 minutes: Chotěboř 14:03, 17:03, 18:33; Havlíčkova Borová 13:22, 16:22, 17:52, 19:22. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## 214 – Havlíčkův Brod - Ždírec - Česká Bělá - Havlíčkova Borová

- Real there (4): 12:12 Havlíčkův Brod, Dopravní terminál > Havlíčkova Borová 12:50 [5]; 14:12 Havlíčkův Brod, Dopravní terminál > Havlíčkova Borová 14:50 [7]; 16:12 Havlíčkův Brod, Dopravní terminál > Havlíčkova Borová 16:48 [9]; 18:12 Havlíčkův Brod, Dopravní terminál > Česká Bělá 18:36 [11]
- Typed there (4): 12:12 214 + 215, 14:12 214 + 215, 16:12 214 + 215, 18:12 214 + 215
- Real back (2): 14:10 Jitkov > Havlíčkův Brod, Dopravní terminál 14:55 [10]; 16:00 Havlíčkova Borová > Havlíčkův Brod, Dopravní terminál 16:48 [12]
- Typed back (4): 12:00 215 + 214, 14:00 215 + 214, 16:00 215 + 214, 18:00 215 + 214
- **214 + 215**, every 120, 1 bus(es): Every 120, 1 bus: Havlíčkův Brod, Dopravní terminál :12 in even hours – Ždírec – Česká Bělá – Havlíčkova Borová, 38 minutes; Havlíčkova Borová :10 in odd hours – Česká Bělá – Krátká Ves – Havlíčkův Brod, 39 minutes. The number changes at Havlíčkova Borová, where everyone gets off: 214 out, 215 back.
- Havlíčkův Brod – Ždírec – Česká Bělá – Havlíčkova Borová as 214 and back through Krátká Ves as 215, every two hours. The bus really changes its number at Havlíčkova Borová; at these minutes two lines apart would need 4 buses instead of 2. The other half, out as 215 and back as 214, is on card 215. Together there is a bus every hour each way. Simplified: every bus calls in the village of Ždírec, really the 12:12 and the 14:12, and the 18:12 really ends at Česká Bělá. The 18:10 from Havlíčkova Borová by Krátká Ves is typed at 17:10 and 19:10; at 18:00 a bus runs by Kojetín.
- To check: Typed every 120. Real trips more than 15 minutes from a departure here: Havlíčkova Borová 18:10. Departures here with no real bus within 15 minutes: Havlíčkova Borová 17:10, 19:10. Other way: the real minutes, every 480: at least 4 buses instead of 2.

## 215 – Havlíčkův Brod - Krátká Ves  - Česká Bělá - Havlíčkova Borová

- Real there (4): 13:12 Havlíčkův Brod, Dopravní terminál > Havlíčkova Borová 13:48 [7]; 15:12 Havlíčkův Brod, Dopravní terminál > Havlíčkova Borová 15:48 [9]; 17:12 Havlíčkův Brod, Dopravní terminál > Havlíčkova Borová 17:49 [11]; 19:15 Havlíčkův Brod, Dopravní terminál > Havlíčkova Borová 19:48 [13]
- Typed there (4): 13:12 215 + 214, 15:12 215 + 214, 17:12 215 + 214, 19:12 215 + 214
- Real back (3): 13:10 Havlíčkova Borová > Havlíčkův Brod, Dopravní terminál 13:49 [10]; 15:10 Havlíčkova Borová > Havlíčkův Brod, Dopravní terminál 15:49 [12]; 18:10 Havlíčkova Borová > Havlíčkův Brod, Dopravní terminál 18:44 [14]
- Typed back (4): 13:10 214 + 215, 15:10 214 + 215, 17:10 214 + 215, 19:10 214 + 215
- **215 + 214**, every 120, 1 bus(es): Every 120, 1 bus: Havlíčkův Brod, Dopravní terminál :12 in odd hours – Pohled – Krátká Ves – Česká Bělá – Havlíčkova Borová, 41 minutes; Havlíčkova Borová :00 in even hours – Česká Bělá – Kojetín – Ždírec – Havlíčkův Brod, 52 minutes. The number changes at Havlíčkova Borová, where everyone gets off: 215 out, 214 back.
- Havlíčkův Brod – Pohled – Krátká Ves – Česká Bělá – Havlíčkova Borová as 215 and back through Kojetín as 214, every two hours; the other half is on card 214. Simplified: every bus out calls in the village of Pohled, really the 17:12 and the 19:15. The 14:00 from Havlíčkova Borová stands for the real 14:10 from Jitkov (Česká Bělá 14:17); at Jitkov the buses to Havlíčkův Brod are at 13:17 and 15:17. Every bus back calls at Kojetín and in the village of Ždírec, as the 14:10 does; the real 16:00 only calls at Kojetín. The 12:00 and the 18:00 from Havlíčkova Borová have no real bus.

## 216 – Přibyslav - Šlapanov,Kněžská

- Real there (2): 12:42 Přibyslav, Bechyňovo náměstí > Šlapanov, Kněžská 12:59 [3]; 15:17 Přibyslav, Bechyňovo náměstí > Šlapanov, Kněžská 15:34 [5]
- Typed there (2): 12:42 216, 15:17 216
- Real back (2): 13:01 Šlapanov, Kněžská > Přibyslav, Bechyňovo náměstí 13:17 [4]; 15:36 Šlapanov, Kněžská > Přibyslav, Bechyňovo náměstí 15:52 [6]
- Typed back (2): 13:01 216, 15:36 216
- **216**, every 480, 1 bus(es): Every 480, 1 bus: Přibyslav, Bechyňovo náměstí 12:42 and 15:17 – Kněžská, 17 minutes; Kněžská 13:01 and 15:36 – Přibyslav, 16 minutes.
- Přibyslav – Šachotín – Šlapanov, Kněžská, two rounds at the real minutes.

## 220 – Chotěboř - Dolní Krupá - Havlíčkův Brod

- Real there (5): 12:12 Chotěboř, železniční stanice > Havlíčkův Brod, Dopravní terminál 12:50 [11]; 14:12 Chotěboř, železniční stanice > Havlíčkův Brod, Dopravní terminál 14:50 [13]; 15:12 Chotěboř, železniční stanice > Havlíčkův Brod, Dopravní terminál 15:50 [15]; 16:12 Chotěboř, železniční stanice > Havlíčkův Brod, Dopravní terminál 16:50 [17]; 17:12 Chotěboř, železniční stanice > Havlíčkův Brod, Dopravní terminál 17:50 [19]
- Typed there (6): 12:12 220, 13:32 220, 14:52 220, 16:12 220, 17:32 220, 18:52 220
- Real back (6): 13:10 Havlíčkův Brod, Dopravní terminál > Chotěboř, železniční stanice 13:45 [14]; 14:10 Havlíčkův Brod, Dopravní terminál > Chotěboř, železniční stanice 14:45 [16]; 15:10 Havlíčkův Brod, Dopravní terminál > Chotěboř, železniční stanice 15:45 [18]; 16:10 Havlíčkův Brod, Dopravní terminál > Chotěboř, železniční stanice 16:45 [20]; 17:10 Havlíčkův Brod, Dopravní terminál > Chotěboř, železniční stanice 17:45 [22]; 18:10 Havlíčkův Brod, Dopravní terminál > Chotěboř, železniční stanice 18:45 [24]
- Typed back (6): 12:52 220, 14:12 220, 15:32 220, 16:52 220, 18:12 220, 19:32 220
- **220**, every 80, 1 bus(es): Every 80, 1 bus: Havlíčkův Brod, Dopravní terminál 12:52, 14:12, 15:32, 16:52, 18:12 and 19:32 – Dolní Krupá – Chotěboř, railway station, 35 minutes; Chotěboř 12:12, 13:32, 14:52, 16:12, 17:32 and 18:52 – Dolní Krupá – Havlíčkův Brod, 38 minutes. The bus turns in 5 minutes at Chotěboř and in 2 minutes at Havlíčkův Brod.
- Havlíčkův Brod – Dolní Krupá – Rozsochatec – Chotěboř, every 80 minutes. Simplified: the real buses leave Havlíčkův Brod at :10 and Chotěboř at :12, six and five of them between 12:00 and 20:00.
- To check: Typed every 80. Real trips more than 15 minutes from a departure here: Havlíčkův Brod 13:10, 15:10, 16:10, 17:10; Chotěboř 14:12, 15:12, 17:12. Departures here with no real bus within 15 minutes: Havlíčkův Brod 12:52, 15:32, 16:52, 19:32; Chotěboř 13:32, 14:52, 17:32, 18:52. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## 221 – Havlíčkův Brod - Horní Krupá

- Real there (7): 12:15 Havlíčkův Brod, Dopravní terminál > Horní Krupá, Údolí 12:47 [9]; 13:32 Havlíčkův Brod, Dopravní terminál > Horní Krupá 13:59 [11]; 14:32 Havlíčkův Brod, Dopravní terminál > Horní Krupá, Údolí 15:04 [13]; 15:32 Havlíčkův Brod, Dopravní terminál > Horní Krupá 15:59 [15]; 16:32 Havlíčkův Brod, Dopravní terminál > Horní Krupá, Údolí 17:04 [17]; 17:32 Havlíčkův Brod, Dopravní terminál > Horní Krupá 17:59 [19]; 19:15 Havlíčkův Brod, Dopravní terminál > Horní Krupá 19:42 [21]
- Typed there (8): 12:32 221, 13:32 221, 14:32 221, 15:32 221, 16:32 221, 17:32 221, 18:32 221, 19:32 221
- Real back (6): 12:55 Horní Krupá, Údolí > Havlíčkův Brod, Dopravní terminál 13:25 [12]; 14:00 Horní Krupá > Havlíčkův Brod, Dopravní terminál 14:19 [14]; 15:05 Horní Krupá, Údolí > Havlíčkův Brod, Dopravní terminál 15:31 [16]; 16:00 Horní Krupá > Havlíčkův Brod, Dopravní terminál 16:21 [18]; 17:05 Horní Krupá, Údolí > Havlíčkův Brod, Dopravní terminál 17:29 [20]; 19:45 Horní Krupá > Havlíčkův Brod, Dopravní terminál 20:04 [22]
- Typed back (8): 12:01 221, 13:05 221, 14:01 221, 15:05 221, 16:01 221, 17:05 221, 18:01 221, 19:05 221
- **221**, every 120, 1 bus(es): Every 120, 1 bus: Havlíčkův Brod, Dopravní terminál :32 in even hours – Knyk – Horní Krupá – Údolí, 32 minutes; Údolí :05 in odd hours – Horní Krupá – Havlíčkův Brod, 24 minutes; Havlíčkův Brod :32 in odd hours – Horní Krupá, 27 minutes; Horní Krupá :01 in even hours – Havlíčkův Brod, 19 minutes. Four rows, one bus: a long round to Údolí, then a short one to Horní Krupá. The bus turns at Údolí in 1 minute, as the real one does (15:04, 15:05).
- Havlíčkův Brod – Knyk – Horní Krupá, every hour with one bus; every second one goes on to Horní Krupá, Údolí. The bus back from Údolí at 15:05 runs through at Havlíčkův Brod and goes back to Horní Krupá at 15:32, as the real one does. Simplified: the 12:15 and the 19:15 from Havlíčkův Brod are 17 minutes away. Really the 12:55 from Údolí goes back by Dolní Krupá, where 220 runs. The road works in Masarykova are under To check.
- To check: Typed every 120. Real trips more than 15 minutes from a departure here: Havlíčkův Brod 12:15, 19:15; Horní Krupá 19:45. Departures here with no real bus within 15 minutes: Havlíčkův Brod 12:32, 18:32, 19:32; Horní Krupá, Údolí 19:05; Horní Krupá 12:01, 18:01. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## 222 – Havlíčkův Brod - Břevnice - Čachotín - Chotěboř

- Real there (2): 14:45 Havlíčkův Brod, Dopravní terminál > Chotěboř, železniční stanice 15:35 [9]; 16:45 Havlíčkův Brod, Dopravní terminál > Chotěboř, železniční stanice 17:35 [11]
- Typed there (4): 12:45 222, 14:45 222, 16:45 222, 18:45 222
- Real back (3): 13:40 Chotěboř, železniční stanice > Havlíčkův Brod, Dopravní terminál 14:30 [12]; 15:20 Chotěboř, náměstí TGM > Havlíčkův Brod, Dopravní terminál 16:12 [14]; 17:15 Chotěboř, železniční stanice > Havlíčkův Brod, Dopravní terminál 18:10 [16]
- Typed back (4): 13:40 222, 15:40 222, 17:40 222, 19:40 222
- **222**, every 120, 1 bus(es): Every 120, 1 bus: Havlíčkův Brod, Dopravní terminál :45 in even hours – Břevnice – Čachotín – Chotěboř, railway station, 50 minutes; Chotěboř :40 in odd hours – Jilem – Sedletín – Čachotín – Břevnice – Havlíčkův Brod, 55 minutes.
- Havlíčkův Brod – Břevnice – Čachotín – Chotěboř, every two hours; the 14:45 and the 16:45 from Havlíčkův Brod and the 13:40 from Chotěboř are real. Simplified: every bus back goes round by Jilem and Sedletín, really the 15:20 and the 17:20 from the square in Chotěboř, here 15:45 and 17:45. The real 11:45 from Havlíčkův Brod is typed at 12:45.
- To check: Typed every 120. Real trips more than 15 minutes from a departure here: Chotěboř 17:15. Departures here with no real bus within 15 minutes: Havlíčkův Brod 12:45, 18:45; Chotěboř 15:40, 17:40, 19:40. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## 223 – Chotěboř - Česká Bělá - Přibyslav

- Real there (4): 13:35 Chotěboř, náměstí TGM > Přibyslav [HB], železniční stanice 14:17 [11]; 14:35 Chotěboř, náměstí TGM > Přibyslav, Bechyňovo náměstí 15:14 [13]; 15:35 Chotěboř, náměstí TGM > Přibyslav [HB], železniční stanice 16:17 [15]; 17:35 Chotěboř, náměstí TGM > Přibyslav [HB], železniční stanice 18:17 [17]
- Typed there (5): 13:05 223, 14:35 223, 16:05 223, 17:35 223, 19:05 223
- Real back (4): 13:52 Přibyslav [HB], železniční stanice > Chotěboř, náměstí TGM 14:30 [10]; 14:52 Přibyslav [HB], železniční stanice > Chotěboř, náměstí TGM 15:30 [12]; 16:52 Přibyslav [HB], železniční stanice > Chotěboř, náměstí TGM 17:30 [14]; 18:22 Přibyslav [HB], železniční stanice > Česká Bělá 18:43 [16]
- Typed back (6): 12:22 223, 13:52 223, 15:22 223, 16:52 223, 18:22 223, 19:52 223
- **223**, every 90, 1 bus(es): Every 90, 1 bus: Chotěboř, náměstí TGM 13:05, 14:35, 16:05, 17:35 and 19:05 – Česká Bělá – Přibyslav, railway station, 42 minutes; Přibyslav 12:22, 13:52, 15:22, 16:52, 18:22 and 19:52 – Česká Bělá – Chotěboř, 38 minutes. The bus turns in 5 minutes at both ends.
- Chotěboř – Česká Bělá – Žižkovo Pole – Přibyslav, every 90 minutes; the 14:35 and the 17:35 from Chotěboř and the 13:52, 16:52 and 18:22 from Přibyslav are real. Simplified: the other real buses are 30 minutes away, and the 18:22 really ends at Česká Bělá.
- To check: Typed every 90. Real trips more than 15 minutes from a departure here: Chotěboř 13:35, 15:35; Přibyslav 14:52. Departures here with no real bus within 15 minutes: Chotěboř 13:05, 16:05, 19:05; Přibyslav 12:22, 15:22, 19:52. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## 224 – Chotěboř - Kámen - Tis - Habry

- Real there (5): 12:15 Chotěboř, železniční stanice > Habry, autobusová stanice 13:06 [5]; 14:15 Chotěboř, železniční stanice > Habry, autobusová stanice 15:06 [7]; 15:44 Habry, autobusová stanice > Habry, autobusová stanice 16:11 [51]; 16:15 Chotěboř, železniční stanice > Habry, autobusová stanice 17:06 [9]; 18:15 Chotěboř, železniční stanice > Habry, autobusová stanice 19:06 [11]
- Typed there (4): 12:15 224, 14:15 224, 16:15 224, 18:15 224
- Real back (3): 12:52 Habry, autobusová stanice > Chotěboř, železniční stanice 13:45 [8]; 14:52 Habry, autobusová stanice > Chotěboř, železniční stanice 15:45 [10]; 16:52 Habry, autobusová stanice > Chotěboř, železniční stanice 17:45 [12]
- Typed back (8): 13:08 224, 13:44 229 + 224, 15:08 224, 15:44 229 + 224, 17:08 224, 17:44 229 + 224, 19:08 224, 19:44 229 + 224
- **224**, every 120, 1 bus(es): Every 120, 1 bus: Chotěboř, railway station :15 in even hours – Kámen – Tis – Habry, bus station, 51 minutes; Habry :08 in odd hours – Tis – Kámen – Chotěboř, 53 minutes. The bus turns at Habry in 2 minutes.
- Chotěboř – Jilem – Kámen – Tis – Habry, every two hours; all buses from Chotěboř are real. Simplified: the buses from Habry leave 16 minutes later than the real ones, so that one bus can run the line. The short round Habry 15:44 – Kámen – Tis – Habry is on card 229, line 229 + 224.
- To check: Typed every 120. Real trips more than 15 minutes from a departure here: Habry 12:52, 14:52, 16:52. Departures here with no real bus within 15 minutes: Habry 13:08, 15:08, 17:08, 19:08. Other way: the real minutes, every 480: at least 2 buses instead of 1.

## 225 – Havlíčkův Brod  - Kámen - Habry

- Real there (9): 12:13 Havlíčkův Brod, Dopravní terminál > Habry, autobusová stanice 12:49 [11]; 13:13 Havlíčkův Brod, Dopravní terminál > Habry, autobusová stanice 13:49 [13]; 13:33 Havlíčkův Brod, Dopravní terminál > Jilem [HB] 14:13 [15]; 14:13 Havlíčkův Brod, Dopravní terminál > Habry, autobusová stanice 14:49 [17]; 15:13 Havlíčkův Brod, Dopravní terminál > Habry, autobusová stanice 15:54 [19]; 16:13 Havlíčkův Brod, Dopravní terminál > Habry, autobusová stanice 16:49 [21]; 17:13 Havlíčkův Brod, Dopravní terminál > Habry, autobusová stanice 17:49 [23]; 18:13 Havlíčkův Brod, Dopravní terminál > Habry, autobusová stanice 18:49 [25]; 19:15 Havlíčkův Brod, Dopravní terminál > Habry, autobusová stanice 19:49 [27]
- Typed there (10): 12:13 225, 13:13 225, 13:33 225 Jilem, 14:13 225, 15:13 225, 15:33 225 Jilem, 16:13 225, 17:13 225, 18:13 225, 19:13 225
- Real back (8): 12:11 Habry, autobusová stanice > Havlíčkův Brod, Dopravní terminál 12:45 [14]; 13:11 Habry, autobusová stanice > Havlíčkův Brod, Dopravní terminál 13:45 [16]; 13:51 Habry, autobusová stanice > Havlíčkův Brod, Dopravní terminál 14:25 [18]; 14:16 Jilem [HB] > Havlíčkův Brod, Dopravní terminál 14:50 [20]; 15:11 Habry, autobusová stanice > Havlíčkův Brod, Dopravní terminál 15:45 [22]; 16:11 Habry, autobusová stanice > Havlíčkův Brod, Dopravní terminál 16:45 [24]; 17:11 Habry, autobusová stanice > Havlíčkův Brod, Dopravní terminál 17:45 [26]; 18:11 Habry, autobusová stanice > Havlíčkův Brod, Dopravní terminál 18:45 [28]
- Typed back (10): 12:11 225, 13:11 225, 14:11 225, 14:16 225 Jilem, 15:11 225, 16:11 225, 16:16 225 Jilem, 17:11 225, 18:11 225, 19:11 225
- **225**, every 60, 2 bus(es): Every 60, 2 buses: Havlíčkův Brod, Dopravní terminál :13 – Radostín – Kámen – Habry, bus station, 36 minutes; Habry :11 – Kámen – Radostín – Havlíčkův Brod, 34 minutes.
- **225 Jilem**, every 480, 1 bus(es): Every 480, 1 bus: Havlíčkův Brod, Dopravní terminál 13:33 and 15:33 – Zbožice – Kámen – Sedletín – Jilem, 40 minutes; Jilem 14:16 and 16:16 – Sedletín – Kámen – Havlíčkův Brod, 34 minutes.
- Havlíčkův Brod – Radostín – Kámen – Habry, every hour at the real minutes, and a bus by Zbožice and Kámen to Jilem and back. Simplified: the 13:51 from Habry is typed at 14:11. Zbožice really has a bus at 13:50 and at 15:30 (the 15:13 to Habry goes round by it); here both come with the Jilem bus, and beyond Zbožice its second round, 15:33 and 16:16, has no real bus.
- To check: Typed every 60 and every 480. Real trips more than 15 minutes from a departure here: Habry 13:51. Departures here with no real bus within 15 minutes: Habry 14:11, 19:11; Havlíčkův Brod 15:33; Jilem 16:16. Other way: the real minutes, every 480, with a time for every trip: 3 buses, as here.

## 226 – Vilémov - Uhelná Příbram

- Real there (2): 13:48 Vilémov, ZŠ > Uhelná Příbram, ZŠ 14:01 [5]; 16:03 Vilémov, ZŠ > Uhelná Příbram, ZŠ 16:16 [7]
- Typed there (2): 13:48 226, 16:03 226
- Real back (2): 14:06 Uhelná Příbram, ZŠ > Vilémov, ZŠ 14:27 [8]; 16:26 Uhelná Příbram, ZŠ > Vilémov, náměstí 16:38 [12]
- Typed back (2): 14:06 226, 16:26 226
- **226**, every 480, 1 bus(es): Every 480, 1 bus: Vilémov, ZŠ 13:48 and 16:03 – Uhelná Příbram, ZŠ, 13 minutes; Uhelná Příbram 14:06 and 16:26 – Vilémov – Heřmanice – Vilémov, ZŠ, 21 minutes.
- Vilémov – Uhelná Příbram, two rounds at the real minutes. Simplified: both buses back go by Heřmanice to the school, the real 16:26 ends at the square in Vilémov.

## 227 – Chotěboř - Uhelná Příbram - Vepříkov - Habry

- Real there (4): 13:40 Chotěboř, železniční stanice > Uhelná Příbram, Pukšice 14:07 [9]; 14:40 Chotěboř, železniční stanice > Habry, autobusová stanice 15:19 [11]; 16:00 Chotěboř, železniční stanice > Uhelná Příbram, Pukšice 16:27 [13]; 17:40 Chotěboř, železniční stanice > Habry, autobusová stanice 18:19 [15]
- Typed there (4): 13:40 227 Pukšice, 14:40 227, 16:00 227 Pukšice, 17:40 227
- Real back (4): 12:32 Habry, autobusová stanice > Chotěboř, železniční stanice 13:20 [10]; 14:09 Uhelná Příbram, Pukšice > Chotěboř, železniční stanice 14:36 [12]; 15:22 Habry, autobusová stanice > Chotěboř, železniční stanice 16:10 [14]; 16:28 Uhelná Příbram, Pukšice > Chotěboř, náměstí TGM 16:50 [16]
- Typed back (4): 12:32 227, 14:09 227 Pukšice, 15:22 227, 16:28 227 Pukšice
- **227**, every 480, 1 bus(es): Every 480, 1 bus: Chotěboř, railway station 14:40 and 17:40 – Uhelná Příbram – Vepříkov – Habry, bus station, 39 minutes; Habry 12:32 and 15:22 – Vepříkov – Uhelná Příbram – Chotěboř, 48 minutes. The bus turns at Habry in 3 minutes, as the real one does.
- **227 Pukšice**, every 480, 1 bus(es): Every 480, 1 bus: Chotěboř, railway station 13:40 and 16:00 – Uhelná Příbram – Pukšice, 27 minutes; Pukšice 14:09 and 16:28 – Uhelná Příbram – Chotěboř, 27 minutes. The bus turns at Pukšice in 1 or 2 minutes, as the real one does.
- Chotěboř – Uhelná Příbram – Vepříkov – Habry, two buses each way, and two rounds from Chotěboř to Uhelná Příbram, Pukšice, all at the real minutes. The 16:28 from Pukšice really ends at the square in Chotěboř.

## 228 – Habry - Leškovice - Vilémov

- Real there (2): 13:00 Habry, autobusová stanice > Vilémov, ZŠ 13:19 [3]; 15:00 Habry, autobusová stanice > Vilémov, ZŠ 15:19 [5]
- Typed there (2): 13:00 228, 15:00 228
- Real back (2): 12:39 Vilémov, ZŠ > Habry, autobusová stanice 12:58 [4]; 14:43 Vilémov, náměstí > Habry, autobusová stanice 14:58 [6]
- Typed back (2): 12:39 228, 14:45 228
- **228**, every 480, 1 bus(es): Every 480, 1 bus: Vilémov, ZŠ 12:39 – Leškovice – Habry, bus station, 19 minutes; Habry 13:00 – Leškovice – Vilémov, ZŠ, 19 minutes; Vilémov, ZŠ 14:45 – Rybníček – Habry, 13 minutes; Habry 15:00 – Leškovice – Vilémov, ZŠ, 19 minutes. Four rows, one bus. It turns at Habry in 2 minutes, as the real one does.
- Habry – Rybníček – Leškovice – Vilémov, two rounds at the real minutes. The 14:45 from Vilémov, ZŠ does not call at Leškovice; really it starts at the square at 14:43.

## 229 – Habry - Habry,Lubno - Chrtníč - Habry

- Real there (3): 12:51 Habry, autobusová stanice > Habry, autobusová stanice 13:09 [3]; 14:51 Habry, autobusová stanice > Habry, autobusová stanice 15:09 [5]; 16:51 Habry, autobusová stanice > Habry, autobusová stanice 17:09 [7]
- Typed there (4): 12:51 229 + 224, 14:51 229 + 224, 16:51 229 + 224, 18:51 229 + 224
- **229 + 224**, every 120, 1 bus(es): Every 120, 1 bus: Habry, bus station :51 in even hours – Chrtníč – Habry (229), 18 minutes; Habry :44 in odd hours – Kámen – Tis – Zboží – Habry (224), 27 minutes. The number changes at Habry, where everyone gets off.
- Two rounds from Habry with one bus, each every two hours: Habry – Kysibl – Chrtníč – Habry as 229, and Habry – Kámen – Tis – Habry as 224. The 12:51, 14:51 and 16:51 of 229 are real. Of 224 only the 15:44 is real; the other three only come because the bus stands at Habry anyway.
- To check: Of the four afternoon rounds of 224 here only the 15:44 is real. They need no bus, the bus of 229 has the time. Other way: 229 every 120 alone and the 15:44 as a line of its own, 1 bus more, or one bus every 480 with four rows of one time (12:51, 14:51, 15:44, 16:51).

## 230 – Ledeč nad Sázavou - Číhošť - Leština u Světlé

- Real there (4): 13:00 Ledeč nad Sázavou, Husovo náměstí > Leština u Světlé, železniční zastávka 13:31 [9]; 14:40 Ledeč nad Sázavou, Podolí > Leština u Světlé, železniční zastávka 15:16 [11]; 16:45 Ledeč nad Sázavou, Husovo náměstí > Leština u Světlé, železniční zastávka 17:10 [13]; 18:15 Ledeč nad Sázavou, Husovo náměstí > Leština u Světlé, železniční zastávka 18:40 [15]
- Typed there (4): 12:45 230 + 231, 14:45 230 + 231, 16:45 230 + 231, 18:45 230 + 231
- Real back (4): 12:30 Leština u Světlé, železniční zastávka > Ledeč nad Sázavou, Husovo náměstí 12:55 [10]; 13:42 Leština u Světlé, železniční zastávka > Ledeč nad Sázavou, Husovo náměstí 14:07 [12]; 15:42 Leština u Světlé, železniční zastávka > Ledeč nad Sázavou, Husovo náměstí 16:07 [14]; 17:42 Leština u Světlé, železniční zastávka > Ledeč nad Sázavou, Husovo náměstí 18:07 [16]
- Typed back (4): 13:42 230 + 231, 15:42 230 + 231, 17:42 230 + 231, 19:42 230 + 231
- **230 + 231**, every 240, 1 bus(es): Every 240, 1 bus: Ledeč, Husovo náměstí 14:20 and 18:20 – Kožlí, Sechov – Ledeč (231), 20 minutes; Ledeč 14:45 and 18:45 – Číhošť – Dobrnice – Leština, železniční zastávka (230), 31 minutes; Leština 15:42 and 19:42 – Vrbice – Číhošť – Ledeč (230), 25 minutes; Ledeč 12:20 and 16:20 – Sechov – Ledeč (231), 20 minutes; Ledeč 12:45 and 16:45 – Číhošť – Vrbice – Leština (230), 25 minutes; Leština 13:42 and 17:42 – Vrbice – Číhošť – Ledeč (230), 25 minutes. Six rows, one bus. The number changes at Ledeč, Husovo náměstí; the bus stands there 5 minutes and nobody has to get off.
- One bus around Ledeč all afternoon, as in reality: a round by Kožlí, Sechov as 231, then to Číhošť and Leština u Světlé as 230 and back. People from Sechov to Číhošť stay on the bus. Every second bus to Leština goes by Tunochody and Dobrnice, the other by Vrbice, as the real ones do. Simplified: the 13:00 from Ledeč is typed at 12:45 and goes by Vrbice, the 18:15 at 18:45 by Dobrnice, and the 12:30 from Leština at 13:42. The 12:20 and the 18:20 to Sechov have no real bus.
- To check: Typed every 240. Real trips more than 15 minutes from a departure here: Ledeč 18:15; Leština u Světlé 12:30. Departures here with no real bus within 15 minutes: Ledeč 18:20, 18:45; Leština u Světlé 19:42. Other way: the real minutes, every 480, with a time for every trip: 1 bus, as here.

## 231 – Ledeč nad Sázavou - Kožlí,Sechov - Ledeč nad Sázavou

- Real there (2): 14:20 Ledeč nad Sázavou, Husovo náměstí > Ledeč nad Sázavou, Podolí 14:38 [1]; 16:20 Ledeč nad Sázavou, Husovo náměstí > Ledeč nad Sázavou, Husovo náměstí 16:40 [3]
- Typed there (4): 12:20 230 + 231, 14:20 230 + 231, 16:20 230 + 231, 18:20 230 + 231
- Ledeč nad Sázavou – Kožlí, Bohumilice – Sechov – Ledeč, a round of 20 minutes, really at 14:20 and 16:20. Its buses are on card 230, line 230 + 231.

## 232 – Světlá nad Sázavou - Vlkanov - Číhošť

- Real there (3): 12:50 Světlá nad Sázavou, železniční stanice > Číhošť 13:21 [5]; 14:50 Světlá nad Sázavou, železniční stanice > Číhošť 15:21 [7]; 16:50 Světlá nad Sázavou, železniční stanice > Číhošť 17:21 [9]
- Typed there (4): 12:50 232, 14:50 232, 16:50 232, 18:50 232
- Real back (2): 13:35 Číhošť > Světlá nad Sázavou, železniční stanice 14:07 [8]; 15:40 Číhošť > Světlá nad Sázavou, železniční stanice 16:07 [10]
- Typed back (4): 13:35 232, 15:35 232, 17:35 232, 19:35 232
- **232**, every 120, 1 bus(es): Every 120, 1 bus: Světlá, railway station :50 in even hours – Vlkanov – Kynice – Číhošť, 31 minutes; Číhošť :35 in odd hours – Kynice – Vlkanov – Světlá, 32 minutes.
- Světlá nad Sázavou – Vlkanov – Číhošť, every two hours; the buses from Světlá at 12:50, 14:50 and 16:50 and the 13:35 from Číhošť are real, the 15:40 is typed at 15:35. As far as Vlkanov there is a bus every hour together with 233. The evening buses have no real one.

## 233 – Světlá nad Sázavou - Vlkanov - Ledeč nad Sázavou

- Real there (3): 13:50 Světlá nad Sázavou, železniční stanice > Ledeč nad Sázavou, Husovo náměstí 14:26 [7]; 15:50 Světlá nad Sázavou, železniční stanice > Ledeč nad Sázavou, Husovo náměstí 16:26 [9]; 17:50 Světlá nad Sázavou, železniční stanice > Pavlov [HB] 18:16 [11]
- Typed there (4): 13:50 233, 15:50 233, 17:50 233, 19:50 233
- Real back (3): 12:32 Ledeč nad Sázavou, Husovo náměstí > Světlá nad Sázavou, železniční stanice 13:08 [8]; 14:32 Ledeč nad Sázavou, Husovo náměstí > Světlá nad Sázavou, železniční stanice 15:08 [10]; 16:32 Ledeč nad Sázavou, Husovo náměstí > Světlá nad Sázavou, železniční stanice 17:08 [12]
- Typed back (4): 12:32 233, 14:32 233, 16:32 233, 18:32 233
- **233**, every 120, 1 bus(es): Every 120, 1 bus: Světlá, railway station :50 in odd hours – Vlkanov – Pavlov – Ledeč, Husovo náměstí, 36 minutes; Ledeč :32 in even hours – Pavlov – Vlkanov – Světlá, 36 minutes.
- Světlá nad Sázavou – Vlkanov – Pavlov – Ledeč nad Sázavou, every two hours at the real minutes. The 17:50 really ends at Pavlov; the 19:50 from Světlá and the 18:32 from Ledeč have no real bus. To the 15:50 the real bus comes from Pohleď as 247 (15:48); here that is another bus.

## 240 – Ledeč nad Sázavou - Světlá nad Sázavou - Okrouhlice - Havlíčkův Brod

- Real there (11): 12:11 Světlá nad Sázavou, železniční stanice > Havlíčkův Brod, Dopravní terminál 12:48 [13]; 13:05 Ledeč nad Sázavou, sídliště Plácky > Světlá nad Sázavou, železniční stanice 13:36 [55]; 13:11 Světlá nad Sázavou, železniční stanice > Havlíčkův Brod, Dopravní terminál 13:48 [15]; 14:05 Ledeč nad Sázavou, sídliště Plácky > Světlá nad Sázavou, železniční stanice 14:36 [57]; 14:11 Světlá nad Sázavou, železniční stanice > Havlíčkův Brod, Dopravní terminál 14:48 [17]; 14:45 Ledeč nad Sázavou, sídliště Plácky > Havlíčkův Brod, Dopravní terminál 15:48 [19]; 16:05 Ledeč nad Sázavou, sídliště Plácky > Světlá nad Sázavou, železniční stanice 16:36 [59]; 16:11 Světlá nad Sázavou, železniční stanice > Havlíčkův Brod, Dopravní terminál 16:48 [21]; 17:15 Ledeč nad Sázavou, sídliště Plácky > Světlá nad Sázavou, železniční stanice 17:49 [61]; 18:11 Světlá nad Sázavou, železniční stanice > Havlíčkův Brod, Dopravní terminál 18:48 [23]; 18:15 Ledeč nad Sázavou, sídliště Plácky > Světlá nad Sázavou, železniční stanice 18:46 [63]
- Typed there (16): 12:05 240 Ledeč, 12:11 240, 13:05 240, 13:11 240 Světlá, 14:05 240 Ledeč, 14:11 240, 15:05 240, 15:11 240 Světlá, 16:05 240 Ledeč, 16:11 240, 17:05 240, 17:11 240 Světlá, 18:05 240 Ledeč, 18:11 240, 19:05 240, 19:11 240 Světlá
- Real back (10): 12:12 Havlíčkův Brod, Dopravní terminál > Světlá nad Sázavou, železniční stanice 12:48 [12]; 13:12 Havlíčkův Brod, Dopravní terminál > Ledeč nad Sázavou, sídliště Plácky 14:12 [14]; 14:04 Světlá nad Sázavou, železniční stanice > Ledeč nad Sázavou, sídliště Plácky 14:37 [58]; 14:12 Havlíčkův Brod, Dopravní terminál > Světlá nad Sázavou, železniční stanice 14:48 [16]; 15:12 Havlíčkův Brod, Dopravní terminál > Ledeč nad Sázavou, sídliště Plácky 16:12 [18]; 16:12 Havlíčkův Brod, Dopravní terminál > Světlá nad Sázavou, železniční stanice 16:48 [20]; 16:26 Světlá nad Sázavou, železniční stanice > Ledeč nad Sázavou, sídliště Plácky 16:57 [60]; 17:12 Havlíčkův Brod, Dopravní terminál > Ledeč nad Sázavou, sídliště Plácky 18:12 [22]; 18:04 Světlá nad Sázavou, železniční stanice > Ledeč nad Sázavou, sídliště Plácky 18:37 [62]; 19:12 Havlíčkův Brod, Dopravní terminál > Ledeč nad Sázavou, sídliště Plácky 20:12 [24]
- Typed back (12): 12:04 240 Ledeč, 12:12 240 Světlá, 13:12 240, 14:04 240 Ledeč, 14:12 240 Světlá, 15:12 240, 16:04 240 Ledeč, 16:12 240 Světlá, 17:12 240, 18:04 240 Ledeč, 18:12 240 Světlá, 19:12 240
- **240**, every 120, 2 bus(es): Every 120, 2 buses: Havlíčkův Brod, Dopravní terminál :12 in odd hours – Světlá, Komenského – Ledeč, sídliště Plácky, 60 minutes; Ledeč :05 in odd hours – Vilémovice – Světlá, railway station, 31 minutes; Světlá, railway station :11 in even hours – Okrouhlice – Havlíčkův Brod, 37 minutes. Three rows. On the way back the bus stands 35 minutes at the railway station in Světlá.
- **240 Světlá**, every 120, 1 bus(es): Every 120, 1 bus: Havlíčkův Brod, Dopravní terminál :12 in even hours – Okrouhlice – Světlá, railway station, 36 minutes; Světlá :11 in odd hours – Okrouhlice – Havlíčkův Brod, 37 minutes.
- **240 Ledeč**, every 120, 2 bus(es): Every 120, 2 buses: Světlá, railway station :04 in even hours – Vilémovice – Ledeč, sídliště Plácky, 33 minutes; Ledeč :05 in even hours – Vilémovice – Světlá, railway station, 31 minutes.
- Havlíčkův Brod – Okrouhlice – Světlá nad Sázavou – Ledeč nad Sázavou. Between Havlíčkův Brod and Světlá a bus every hour at the real minutes; every second one from Havlíčkův Brod runs on to Ledeč, without the railway station in Světlá. From Ledeč to Světlá a bus every hour at :05, really at 13:05, 14:05, 14:45, 16:05, 17:15 and 18:15. Simplified: the 14:45 from Ledeč really runs through to Havlíčkův Brod; here people change at the station in Světlá, or wait there with the bus. The 14:45 and the 17:15 also call at Bohemia in Světlá; here the buses to and from Havlíčkův Brod stop there. The 16:26 from Světlá to Ledeč is typed at 16:04. The 18:12 from Havlíčkův Brod has no real bus. To the 14:04 from Světlá the real bus comes from Pohleď as 247 (14:02); here that is another bus.
- To check: Every bus from Ledeč ends at the railway station in Světlá. The real 14:45 runs through to Havlíčkův Brod (15:48); here the nearest ones leave at 14:05, with a change to the 15:11, and at 15:05, with the bus that goes on at 16:11. Other way: the buses from Ledeč through by Komenského, 1 bus less; then the station in Světlá loses one of its five buses to Havlíčkův Brod and one of its five from Ledeč.

## 241 – Havlíčkův Brod - Lipnice nad Sázavou - Dolní Město - Ledeč nad Sázavou

- Real there (7): 12:15 Havlíčkův Brod, Dopravní terminál > Ledeč nad Sázavou, Husovo náměstí 13:28 [11]; 13:15 Havlíčkův Brod, Dopravní terminál > Dolní Město, pošta 13:59 [13]; 14:15 Havlíčkův Brod, Dopravní terminál > Ledeč nad Sázavou, Husovo náměstí 15:33 [15]; 15:15 Havlíčkův Brod, Dopravní terminál > Dolní Město, pošta 15:59 [17]; 16:15 Havlíčkův Brod, Dopravní terminál > Ledeč nad Sázavou, Husovo náměstí 17:33 [19]; 17:15 Havlíčkův Brod, Dopravní terminál > Dolní Město, pošta 17:54 [21]; 19:15 Havlíčkův Brod, Dopravní terminál > Dolní Město, pošta 19:54 [23]
- Typed there (8): 12:15 241, 13:15 241 Dolní Město, 14:15 241 Volichov, 15:15 241 Dolní Město, 16:15 241, 17:15 241 Dolní Město, 18:15 241 Volichov, 19:15 241 Dolní Město
- Real back (7): 12:06 Dolní Město, pošta > Havlíčkův Brod, Dopravní terminál 12:45 [12]; 12:27 Ledeč nad Sázavou, Husovo náměstí > Havlíčkův Brod, Dopravní terminál 13:45 [14]; 14:06 Dolní Město, pošta > Havlíčkův Brod, Dopravní terminál 14:45 [16]; 14:27 Ledeč nad Sázavou, Podolí > Havlíčkův Brod, Dopravní terminál 15:45 [18]; 16:06 Dolní Město, pošta > Havlíčkův Brod, Dopravní terminál 16:45 [20]; 16:32 Ledeč nad Sázavou, Husovo náměstí > Havlíčkův Brod, Dopravní terminál 17:45 [22]; 18:32 Ledeč nad Sázavou, Husovo náměstí > Lipnice nad Sázavou, Lipnické náměstí 19:13 [24]
- Typed back (8): 12:06 241 Dolní Město, 12:32 241 Volichov, 14:06 241 Dolní Město, 14:32 241, 16:06 241 Dolní Město, 16:32 241 Volichov, 18:06 241 Dolní Město, 18:32 241
- **241**, every 240, 1 bus(es): Every 240, 1 bus: Havlíčkův Brod, Dopravní terminál 12:15 and 16:15 – Křemen – Lipnice – Dolní Město – Ledeč, Husovo náměstí, 73 minutes; Ledeč 14:32 and 18:32 – Dolní Město – Lipnice – Křemen – Havlíčkův Brod, 73 minutes.
- **241 Volichov**, every 240, 1 bus(es): Every 240, 1 bus: Havlíčkův Brod, Dopravní terminál 14:15 and 18:15 – Volichov – Lipnice – Dolní Město – Ledeč, Husovo náměstí, 78 minutes; Ledeč 12:32 and 16:32 – Dolní Město – Lipnice – Volichov – Havlíčkův Brod, 78 minutes.
- **241 Dolní Město**, every 120, 1 bus(es): Every 120, 1 bus: Havlíčkův Brod, Dopravní terminál :15 in odd hours – Bezděkov – Křemen – Lipnice – Dolní Město, pošta, 44 minutes; Dolní Město :06 in even hours – Lipnice – Křemen – Havlíčkův Brod, 39 minutes. The 17:15 and the 19:15 really do not go by Bezděkov.
- Havlíčkův Brod – Lipnice nad Sázavou – Dolní Město every hour at the real minutes, every second bus on to Ledeč nad Sázavou. Two roads lead through Krásná Hora: by Svitálka and Křemen, or by Volichov and Vilémovec. Simplified: of the buses to and from Ledeč every second one goes by Volichov; really the 14:15 and the 16:15 from Havlíčkův Brod and the 12:27 from Ledeč. So the 16:15 goes by Křemen and the 16:32 from Ledeč by Volichov. The 18:32 from Ledeč really ends at Lipnice; the 18:15 from Havlíčkův Brod and the 18:06 from Dolní Město have no real bus.
- To check: The buses to and from Ledeč go by Křemen and by Volichov in turn. The 16:15 from Havlíčkův Brod really goes by Volichov (Vilémovec 16:43), the 16:32 from Ledeč by Křemen (17:19). Other way: all of them by Volichov, 2 rows less; then Křemen and Svitálka lose one bus each way.

## 242 – Světlá nad Sázavou - Lučice - Havlíčkův Brod

- Real there (5): 12:09 Světlá nad Sázavou, Komenského > Havlíčkův Brod, Dopravní terminál 12:50 [11]; 14:16 Světlá nad Sázavou, Bohemia > Havlíčkův Brod, Dopravní terminál 15:00 [13]; 15:04 Světlá nad Sázavou, Komenského > Lučice, I 15:23 [15]; 16:09 Světlá nad Sázavou, Komenského > Havlíčkův Brod, Dopravní terminál 16:50 [17]; 18:16 Světlá nad Sázavou, Bohemia > Havlíčkův Brod, Dopravní terminál 19:00 [19]
- Typed there (8): 12:09 242, 13:09 242, 14:09 242, 15:09 242, 16:09 242, 17:09 242, 18:09 242, 19:09 242
- Real back (7): 12:10 Havlíčkův Brod, Dopravní terminál > Lučice, II 12:33 [10]; 13:10 Havlíčkův Brod, Dopravní terminál > Světlá nad Sázavou, Bohemia 13:54 [12]; 14:10 Havlíčkův Brod, Dopravní terminál > Světlá nad Sázavou, Komenského 14:51 [14]; 15:10 Havlíčkův Brod, Dopravní terminál > Světlá nad Sázavou, Komenského 15:51 [16]; 16:10 Havlíčkův Brod, Dopravní terminál > Světlá nad Sázavou, pila 16:48 [18]; 17:10 Havlíčkův Brod, Dopravní terminál > Světlá nad Sázavou, Bohemia 17:54 [20]; 19:10 Havlíčkův Brod, Dopravní terminál > Malčín 19:40 [22]
- Typed back (8): 12:10 242, 13:10 242, 14:10 242, 15:10 242, 16:10 242, 17:10 242, 18:10 242, 19:10 242
- **242**, every 60, 2 bus(es): Every 60, 2 buses: Havlíčkův Brod, Dopravní terminál :10 – Lučice – Malčín – Světlá, Komenského, 41 minutes; Světlá :09 – Malčín – Lučice – Havlíčkův Brod, 41 minutes.
- Havlíčkův Brod – Lučice – Malčín – Světlá nad Sázavou, every hour at the real minutes. Simplified: every bus runs the whole way. Really the 12:10 from Havlíčkův Brod ends at Lučice and the 19:10 at Malčín, the 15:04 from Světlá ends at Lučice, two each way run on to or start at Bohemia in Světlá, where 240 stops, and there are fewer buses back: four to Havlíčkův Brod between 12:00 and 20:00. The 18:10 from Havlíčkův Brod has no real bus. At Lučice the real buses of the 12:10 and the 15:04 go on as 244 to Olešnice.

## 243 – Světlá nad Sázavou - Sázavka - Habry

- Real there (4): 12:17 Světlá nad Sázavou, Komenského > Habry, autobusová stanice 12:49 [7]; 14:06 Světlá nad Sázavou, Benetice > Habry, autobusová stanice 14:49 [9]; 16:06 Světlá nad Sázavou, Benetice > Habry, autobusová stanice 16:49 [11]; 18:27 Světlá nad Sázavou, Komenského > Habry, autobusová stanice 18:59 [13]
- Typed there (4): 12:06 243, 14:06 243, 16:06 243, 18:06 243
- Real back (3): 13:11 Habry, autobusová stanice > Světlá nad Sázavou, Benetice 13:53 [10]; 15:11 Habry, autobusová stanice > Světlá nad Sázavou, Benetice 15:53 [12]; 17:11 Habry, autobusová stanice > Světlá nad Sázavou, Komenského 17:45 [14]
- Typed back (4): 13:11 243, 15:11 243, 17:11 243, 19:11 243
- **243**, every 120, 1 bus(es): Every 120, 1 bus: Benetice :06 in even hours – Světlá, Komenského (11 minutes later) – Sázavka – Habry, bus station, 43 minutes; Habry :11 in odd hours – Sázavka – Světlá – Benetice, 42 minutes.
- Světlá nad Sázavou, Benetice – Světlá – Sázavka – Habry, every two hours at the real minutes. Simplified: every bus runs from and to Benetice, really two each way; the 18:27 from Komenského is typed at 18:17, and the 19:11 from Habry has no real bus.

## 244 – Havlíčkův Brod - Okrouhlice - Okrouhlice,Olešnice

- Real there (2): 12:42 Lučice, II > Okrouhlice, Olešnice 13:00 [3]; 15:24 Lučice, I > Okrouhlice, Olešnice 15:41 [5]
- Typed there (2): 12:42 244, 15:23 244
- Real back (2): 13:02 Okrouhlice, Olešnice > Havlíčkův Brod, Dopravní terminál 13:27 [4]; 15:42 Okrouhlice, Olešnice > Havlíčkův Brod, Dopravní terminál 16:07 [6]
- Typed back (2): 13:02 244, 15:42 244
- **244**, every 480, 1 bus(es): Every 480, 1 bus: Lučice, II 12:42 and 15:23 – Olešnice, 18 minutes; Olešnice 13:02 and 15:42 – Okrouhlice – Havlíčkův Brod, Dopravní terminál, 25 minutes; then 23 minutes empty to the start. The bus turns at Olešnice in 1 minute, as the real one does (15:41, 15:42).
- Lučice – Okrouhlice, Olešnice – Havlíčkův Brod, two buses at the real minutes. The real bus comes to Lučice as 242 (the 12:10 from Havlíčkův Brod and the 15:04 from Světlá); here it drives there empty. The 15:23 really starts at Lučice, I, at 15:24.

## 246 – Světlá nad Sázavou - Dolní Město - Lipnice nad Sázavou - Světlá nad Sázavou

- Real there (4): 12:50 Světlá nad Sázavou, železniční stanice > Světlá nad Sázavou, železniční stanice 13:32 [5]; 14:24 Světlá nad Sázavou, železniční stanice > Světlá nad Sázavou, železniční stanice 15:10 [9]; 15:55 Světlá nad Sázavou, železniční stanice > Světlá nad Sázavou, železniční stanice 16:37 [11]; 18:03 Světlá nad Sázavou, železniční stanice > Lipnice nad Sázavou, Lipnické náměstí 18:26 [13]
- Typed there (6): 12:58 246, 14:18 246, 15:38 246, 16:58 246, 18:18 246, 19:38 246
- Real back (1): 17:05 Světlá nad Sázavou, železniční stanice > Světlá nad Sázavou, železniční stanice 17:53 [8]
- **246**, every 80, 1 bus(es): Every 80, 1 bus: Světlá, railway station 12:58, 14:18, 15:38, 16:58, 18:18 and 19:38 – Dolní Město – Lipnice – Broumova Lhota – Světlá, 46 minutes.
- A one-way round Světlá nad Sázavou – Dolní Město – Lipnice – Broumova Lhota – Světlá, every 80 minutes. Simplified: the real buses leave at 12:50, 14:24, 15:55, 17:05 and 18:03; the 17:05 goes round the other way, and the 18:03 ends at Lipnice.
- To check: Typed every 80. Real trips more than 15 minutes from a departure here: Světlá 15:55. Departures here with no real bus within 15 minutes: Světlá 15:38, 19:38. Other way: the real minutes, every 480, with a time for every trip: 1 bus, as here.

## 247 – Světlá nad Sázavou - Pohleď

- Real there (2): 13:42 Světlá nad Sázavou, Komenského > Pohleď 13:52 [3]; 15:25 Světlá nad Sázavou, Komenského > Pohleď 15:38 [5]
- Typed there (2): 13:42 247, 15:25 247
- Real back (2): 13:54 Pohleď > Světlá nad Sázavou, železniční stanice 14:02 [4]; 15:40 Pohleď > Světlá nad Sázavou, železniční stanice 15:48 [6]
- Typed back (2): 13:54 247, 15:40 247
- **247**, every 480, 1 bus(es): Every 480, 1 bus: Světlá, Komenského 13:42 and 15:25 – Pohleď, 10 minutes; Pohleď 13:54 and 15:40 – Světlá, railway station – Komenského, 12 minutes. The bus turns at Pohleď in 2 minutes, as the real one does. It really ends at the railway station.
- Světlá nad Sázavou – Příseka – Pohleď, two rounds at the real minutes. The real bus runs on from the railway station in Světlá, at 14:04 as 240 and at 15:50 as 233, both to Ledeč; here people change. The 15:25 really calls at the railway station on the way out too.

## 248 – Světlá nad Sázavou - Dolní Město - Trpišovice - Ledeč nad Sázavou

- Real there (3): 12:50 Světlá nad Sázavou, železniční stanice > Ledeč nad Sázavou, Husovo náměstí 13:37 [5]; 14:50 Světlá nad Sázavou, železniční stanice > Ledeč nad Sázavou, Husovo náměstí 15:38 [7]; 16:50 Světlá nad Sázavou, železniční stanice > Ledeč nad Sázavou, Husovo náměstí 17:33 [9]
- Typed there (4): 12:50 248, 14:50 248, 16:50 248, 18:50 248
- Real back (3): 13:33 Ledeč nad Sázavou, Husovo náměstí > Světlá nad Sázavou, železniční stanice 14:22 [8]; 15:36 Ledeč nad Sázavou, Husovo náměstí > Světlá nad Sázavou, železniční stanice 16:25 [10]; 17:36 Ledeč nad Sázavou, Husovo náměstí > Dolní Město, pošta 18:03 [12]
- Typed back (4): 13:44 248, 15:44 248, 17:44 248, 19:44 248
- **248**, every 120, 1 bus(es): Every 120, 1 bus: Světlá, railway station :50 in even hours – Dolní Město – Trpišovice – Mstislavice – Háj hospital – Ledeč, Husovo náměstí, 52 minutes; Ledeč :44 in odd hours – Mstislavice – Trpišovice – Dolní Město – Světlá, 49 minutes.
- Světlá nad Sázavou – Dolní Město – Trpišovice – Ledeč nad Sázavou, every two hours; the buses from Světlá at 12:50, 14:50 and 16:50 are real, those from Ledeč leave 8 to 11 minutes later than the real ones. Simplified: every bus to Ledeč goes by Mstislavice and by the hospital at Háj, really the 12:50 by the first and the 14:50 by the second. The 17:36 from Ledeč really ends at Dolní Město; the 18:50 from Světlá and the 19:44 from Ledeč have no real bus.

## 251 – Humpolec-Herálec-Herálec,Mikulášov

- Real there (3): 12:29 Humpolec, autobusové nádraží > Herálec, Mikulášov 13:07 [5]; 14:24 Humpolec, autobusové nádraží > Herálec, Mikulášov 15:07 [7]; 16:13 Humpolec, autobusové nádraží > Herálec, Mikulášov 16:51 [9]
- Typed there (4): 12:24 251, 14:24 251, 16:24 251, 18:24 251
- Real back (2): 13:09 Herálec, Mikulášov > Humpolec, autobusové nádraží 13:50 [8]; 15:09 Herálec, Mikulášov > Humpolec, autobusové nádraží 15:46 [10]
- Typed back (4): 13:09 251, 15:09 251, 17:09 251, 19:09 251
- **251**, every 120, 1 bus(es): Every 120, 1 bus: Humpolec, bus station :24 in even hours – Slavníč – Mikulášov, 43 minutes; Mikulášov :09 in odd hours – Slavníč – Humpolec, 41 minutes. The bus turns at Mikulášov in 2 minutes, as the real one does.
- Humpolec – Slavníč – Herálec, Mikulášov, every two hours. Simplified: the 12:29 from Humpolec is typed at 12:24 and the 16:13 at 16:24, and every bus calls at Humpolec, dálnice, really the 14:24 and the 13:09 back. The 17:09 from Mikulášov and the evening buses have no real one.

## 255 – Ledeč nad Sázavou-Koberovice-Humpolec-Jihlava

- Real there (5): 12:45 Ledeč nad Sázavou, Husovo náměstí > Humpolec, autobusové nádraží 13:30 [11]; 14:05 Humpolec, pošta > Jihlava, autobusové nádraží 14:36 [13]; 14:15 Ledeč nad Sázavou, nemocnice Háj > Humpolec, autobusové nádraží 15:20 [15]; 16:25 Ledeč nad Sázavou, Husovo náměstí > Humpolec, autobusové nádraží 17:10 [17]; 18:25 Ledeč nad Sázavou, Husovo náměstí > Humpolec, autobusové nádraží 19:07 [19]
- Typed there (6): 12:10 255 Jihlava, 12:45 255, 14:10 255 Jihlava, 14:15 255 Háj, 16:25 255 Jihlava, 18:25 255 Jihlava
- Real back (6): 12:55 Humpolec, autobusové nádraží > Ledeč nad Sázavou, Husovo náměstí 13:47 [10]; 13:55 Humpolec, autobusové nádraží > Jiřice 14:05 [14]; 14:00 Ledeč nad Sázavou, Husovo náměstí > Ledeč nad Sázavou, nemocnice Háj 14:09 [52]; 14:18 Jihlava, autobusové nádraží > Ledeč nad Sázavou, Husovo náměstí 15:47 [16]; 15:18 Jihlava, autobusové nádraží > Ledeč nad Sázavou, Husovo náměstí 16:38 [18]; 17:30 Humpolec, autobusové nádraží > Ledeč nad Sázavou, Husovo náměstí 18:22 [20]
- Typed back (5): 12:55 255 Háj, 14:00 255 Háj, 14:18 255 Jihlava, 15:18 255 Jihlava, 17:30 255
- **255**, every 480, 1 bus(es): Every 480, 1 bus: Ledeč, Husovo náměstí 12:45 – Koberovice – Humpolec, bus station, 45 minutes; Humpolec 17:30 – Koberovice – Vojslavice – Ledeč, 52 minutes.
- **255 Háj**, every 480, 1 bus(es): Every 480, 1 bus: Humpolec, bus station 12:55 – Koberovice – Vojslavice – Ledeč, Husovo náměstí, 52 minutes; Ledeč, Husovo náměstí 14:00 – nemocnice Háj, 9 minutes; Nemocnice Háj 14:15 – Ledeč – Podolí – Ledeč – Koberovice – Humpolec, 65 minutes. Three rows, one bus. It passes Husovo náměstí twice on the way back, at 14:24 and, after Podolí, at 14:35.
- **255 Jihlava**, every 480, 2 bus(es): Every 480, 2 buses: Jihlava, bus station 14:18 and 15:18 – Humpolec – Vojslavice – Ledeč, Husovo náměstí, 89 minutes; Ledeč 16:25 and 18:25 – Koberovice – Humpolec, bus station, 45 minutes; Humpolec, bus station 12:10 and 14:10 – Jihlava, bus station, 26 minutes. Three rows. The 15:18 from Jihlava really does not go by Vojslavice.
- Ledeč nad Sázavou – Koberovice – Humpolec, with a bus to the hospital at Háj and two buses to and from Jihlava by the motorway, all at the real minutes. The bus that reaches Humpolec at 13:30 as 255 runs on at 13:35 as 260 to Jihlava in reality; here passengers change. From Jihlava the 14:18 and the 15:18 run through to Ledeč. To Jihlava 260 runs from Humpolec every hour at :35 (Jihlavsko); 255 itself goes there by the motorway at 12:10 and 14:10. The 14:10 runs every workday, the 12:10 really only on Fridays; here it brings the bus for the 14:18. Left out: the 13:55 from Humpolec to Jiřice, where buses stop at 13:05 and 15:05.

## MHD Havlíčkův Brod 1 – Dopravní terminál - Havlíčkovo náměstí - Nemocnice - Ledečská - Perknov a zpět

- Real there (8): 12:52 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 13:09 [15]; 13:32 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 13:49 [17]; 14:12 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 14:29 [19]; 15:12 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 15:29 [21]; 15:52 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 16:09 [23]; 16:32 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 16:47 [25]; 16:52 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 17:07 [27]; 18:32 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 18:45 [29]
- Typed there (8): 12:52 MHD Havlíčkův Brod 1 + 12, 13:52 MHD Havlíčkův Brod 1 + 12, 14:52 MHD Havlíčkův Brod 1 + 12, 15:52 MHD Havlíčkův Brod 1 + 12, 16:52 MHD Havlíčkův Brod 1 + 12, 17:52 MHD Havlíčkův Brod 1 + 12, 18:52 MHD Havlíčkův Brod 1 + 12, 19:52 MHD Havlíčkův Brod 1 + 12
- Real back (8): 12:50 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 13:06 [18]; 13:30 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 13:46 [20]; 13:50 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 14:06 [22]; 14:15 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 14:31 [24]; 14:50 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 15:06 [26]; 15:50 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 16:06 [28]; 16:15 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 16:31 [30]; 16:50 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 17:06 [32]
- Typed back (8): 12:51 MHD Havlíčkův Brod 12 + 1, 13:51 MHD Havlíčkův Brod 12 + 1, 14:51 MHD Havlíčkův Brod 12 + 1, 15:51 MHD Havlíčkův Brod 12 + 1, 16:51 MHD Havlíčkův Brod 12 + 1, 17:51 MHD Havlíčkův Brod 12 + 1, 18:51 MHD Havlíčkův Brod 12 + 1, 19:51 MHD Havlíčkův Brod 12 + 1
- **MHD Havlíčkův Brod 1 + 12**, every 60, 1 bus(es): Every 60, 1 bus: Dopravní terminál :52 – Nemocnice – Ledečská – Perknov (1), 17 minutes; Perknov :30 – Psychiatrická nemocnice – Nemocnice – Dopravní terminál (12), 17 minutes. The number changes at Perknov, where everyone gets off.
- Town line 1 of Havlíčkův Brod: Dopravní terminál – hospital – Ledečská – Perknov. Two buses run lines 1 and 12 together: a bus that comes to Perknov as one goes back as the other, as many real ones do. So each line has a bus every hour each way at its usual minutes, and with line 2 there is a town bus to and from Perknov about every 20 minutes. The way back of line 1 is on card 12. Simplified: some real buses of line 1 leave the terminal at :12 or :32 and Perknov at :15 or :30.
- To check: Typed every 60. Real trips more than 15 minutes from a departure here: Havlíčkův Brod 13:32, 14:12, 15:12, 16:32, 18:32; Perknov 18:50, 19:50. Departures here with no real bus within 15 minutes: Havlíčkův Brod 13:52, 14:52, 17:52, 18:52, 19:52; Perknov 12:30, 13:30, 18:30, 19:30. Other way: the real minutes, every 480: at least 3 buses instead of 2.

## MHD Havlíčkův Brod 2 – Dopravní terminál - Žižkov II - Havlíčkovo náměstí - Penny market - Nový hřbitov - Perknov a zpět

- Real there (9): 12:10 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 12:43 [19]; 13:10 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 13:43 [21]; 14:10 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 14:43 [23]; 14:50 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 15:23 [25]; 15:10 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 15:43 [27]; 16:10 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 16:39 [29]; 17:08 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 17:37 [31]; 18:08 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 18:34 [33]; 19:08 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 19:34 [35]
- Typed there (8): 12:10 MHD Havlíčkův Brod 2, 13:10 MHD Havlíčkův Brod 2, 14:10 MHD Havlíčkův Brod 2, 15:10 MHD Havlíčkův Brod 2, 16:10 MHD Havlíčkův Brod 2, 17:10 MHD Havlíčkův Brod 2, 18:10 MHD Havlíčkův Brod 2, 19:10 MHD Havlíčkův Brod 2
- Real back (8): 12:11 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 12:42 [22]; 13:11 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 13:42 [24]; 14:11 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 14:46 [26]; 15:11 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 15:42 [28]; 16:11 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 16:42 [30]; 17:11 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 17:41 [32]; 18:22 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 18:47 [34]; 19:24 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 19:49 [36]
- Typed back (8): 12:11 MHD Havlíčkův Brod 2, 13:11 MHD Havlíčkův Brod 2, 14:11 MHD Havlíčkův Brod 2, 15:11 MHD Havlíčkův Brod 2, 16:11 MHD Havlíčkův Brod 2, 17:11 MHD Havlíčkův Brod 2, 18:11 MHD Havlíčkův Brod 2, 19:11 MHD Havlíčkův Brod 2
- **MHD Havlíčkův Brod 2**, every 60, 2 bus(es): Every 60, 2 buses: Dopravní terminál :10 – Žižkov II – Zahradnického – Perknov, 33 minutes; Perknov :11 – Nový hřbitov – Žižkov II – Dopravní terminál, 35 minutes.
- Town line 2: Dopravní terminál – Žižkov II – Penny market – Perknov, every hour at the real minutes. Simplified: the extra bus at 14:50 is left out, there are buses at 14:10 and 15:10. Every bus out goes by Zahradnického and every bus back by Nový hřbitov; really four and one of them do, and the 15:10 also calls at Nový hřbitov on the way out.
- To check: Typed every 60. Real trips more than 15 minutes from a departure here: Havlíčkův Brod 14:50. Other way: the real minutes, every 480: at least 3 buses instead of 2.

## MHD Havlíčkův Brod 3 – Dopravní terminál - Havlíčkovo náměstí - Penny market - Reynkova TS - Vršovice a zpět

- Real there (5): 12:30 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, PENNY market 12:38 [19]; 14:57 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Vršovice 15:11 [21]; 15:47 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Reynkova TS 15:58 [23]; 16:50 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Reynkova TS 16:59 [25]; 18:57 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Reynkova TS 19:06 [27]
- Typed there (6): 12:17 MHD Havlíčkův Brod 3, 13:37 MHD Havlíčkův Brod 3, 14:57 MHD Havlíčkův Brod 3, 16:17 MHD Havlíčkův Brod 3, 17:37 MHD Havlíčkův Brod 3, 18:57 MHD Havlíčkův Brod 3
- Real back (5): 12:53 Havlíčkův Brod, PENNY market > Havlíčkův Brod, Dopravní terminál 13:02 [24]; 14:03 Havlíčkův Brod, Reynkova TS > Havlíčkův Brod, Dopravní terminál 14:17 [26]; 15:13 Havlíčkův Brod, Vršovice > Havlíčkův Brod, Dopravní terminál 15:29 [28]; 16:03 Havlíčkův Brod, Reynkova TS > Havlíčkův Brod, Dopravní terminál 16:17 [30]; 17:03 Havlíčkův Brod, Reynkova TS > Havlíčkův Brod, Dopravní terminál 17:17 [32]
- Typed back (6): 12:33 MHD Havlíčkův Brod 3, 13:53 MHD Havlíčkův Brod 3, 15:13 MHD Havlíčkův Brod 3, 16:33 MHD Havlíčkův Brod 3, 17:53 MHD Havlíčkův Brod 3, 19:13 MHD Havlíčkův Brod 3
- **MHD Havlíčkův Brod 3**, every 80, 1 bus(es): Every 80, 1 bus: Dopravní terminál 12:17, 13:37, 14:57, 16:17, 17:37 and 18:57 – Penny market – Reynkova – Vršovice, 14 minutes; Vršovice 12:33, 13:53, 15:13, 16:33, 17:53 and 19:13 – Penny market – Dopravní terminál, 16 minutes. The bus turns at Vršovice in 2 minutes, as the real one does.
- Town line 3: Dopravní terminál – Penny market – Reynkova – Vršovice, every 80 minutes; the round at 14:57 and the 18:57 are real. Simplified: every bus runs to Vršovice, really one in the afternoon does; the others turn at Penny market or at Reynkova, up to 33 minutes from a bus here.
- To check: Typed every 80. Real trips more than 15 minutes from a departure here: Havlíčkův Brod 15:47, 16:50. Departures here with no real bus within 15 minutes: Havlíčkův Brod 13:37, 16:17, 17:37; Vršovice 12:33, 13:53, 16:33, 17:53, 19:13. Other way: the real minutes, every 480, with a time for every trip: 1 bus, as here.

## MHD Havlíčkův Brod 4 – Dopravní terminál - Humpolecká - Čechova - Šmolovy a zpět

- Real there (3): 12:03 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Čechova 12:13 [7]; 14:18 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Čechova 14:28 [9]; 16:18 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Čechova 16:28 [11]
- Typed there (4): 12:18 MHD Havlíčkův Brod 4, 14:18 MHD Havlíčkův Brod 4, 16:18 MHD Havlíčkův Brod 4, 18:18 MHD Havlíčkův Brod 4
- Real back (3): 12:13 Havlíčkův Brod, Čechova > Havlíčkův Brod, Dopravní terminál 12:20 [8]; 14:28 Havlíčkův Brod, Čechova > Havlíčkův Brod, Dopravní terminál 14:35 [10]; 16:28 Havlíčkův Brod, Čechova > Havlíčkův Brod, Dopravní terminál 16:35 [12]
- **MHD Havlíčkův Brod 4**, every 120, 1 bus(es): Every 120, 1 bus: Dopravní terminál :18 in even hours – Humpolecká – Čechova – Dopravní terminál, 17 minutes.
- Town line 4: a round Dopravní terminál – Čechova – Dopravní terminál, every two hours. The 14:18 and the 16:18 are real, the 12:18 is really the 12:03, and the 18:18 has no real bus. In the morning one bus also goes to Šmolovy; there 191 and 192 stop at Šmolovy, Lipka.

## MHD Havlíčkův Brod 5 – Dopravní terminál - Futaba - Mírovka - Průmyslová - Nový svět - Dopravní terminál

- Real there (5): 13:57 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Barum 14:01 [19]; 14:32 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Mírovka 14:43 [21]; 15:10 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Futaba 15:17 [23]; 17:07 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Futaba 17:14 [25]; 18:03 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Futaba 18:10 [27]
- Typed there (5): 13:57 MHD Havlíčkův Brod 5 Průmyslová, 14:32 MHD Havlíčkův Brod 5, 15:10 MHD Havlíčkův Brod 5 Průmyslová, 17:07 MHD Havlíčkův Brod 5 Průmyslová, 18:03 MHD Havlíčkův Brod 5
- Real back (5): 14:01 Havlíčkův Brod, Barum > Havlíčkův Brod, Dopravní terminál 14:09 [22]; 14:45 Havlíčkův Brod, Mírovka > Havlíčkův Brod, Dopravní terminál 14:55 [24]; 15:20 Havlíčkův Brod, Futaba > Havlíčkův Brod, Dopravní terminál 15:30 [26]; 17:16 Havlíčkův Brod, Futaba > Havlíčkův Brod, Dopravní terminál 17:22 [28]; 18:50 Havlíčkův Brod, Futaba > Havlíčkův Brod, Dopravní terminál 18:56 [30]
- Typed back (5): 14:06 MHD Havlíčkův Brod 5 Průmyslová, 14:45 MHD Havlíčkův Brod 5, 15:20 MHD Havlíčkův Brod 5 Průmyslová, 17:16 MHD Havlíčkův Brod 5 Průmyslová, 18:46 MHD Havlíčkův Brod 5
- **MHD Havlíčkův Brod 5**, every 480, 1 bus(es): Every 480, 1 bus: Dopravní terminál 14:32 and 18:03 – Barum – Futaba – Mírovka, 11 minutes; Mírovka 14:45 and 18:46 – Futaba – Barum – Dopravní terminál, 10 minutes. The bus turns at Mírovka in 2 minutes at 14:45, as the real one does.
- **MHD Havlíčkův Brod 5 Průmyslová**, every 480, 1 bus(es): Every 480, 1 bus: Dopravní terminál 13:57, 15:10 and 17:07 – Barum – Futaba, 7 minutes; Futaba 14:06, 15:20 and 17:16 – Průmyslová – Nový Svět – Dopravní terminál, 10 minutes. The bus turns at Futaba in 2 minutes, as the real one does at 17:16.
- Town line 5 to the factories in the south of the town, at the real minutes for the shifts: two buses to Mírovka and back by Barum, and three to Futaba that come back by Průmyslová and Nový Svět. Simplified: the 13:57 really turns at Barum, so it is at Průmyslová at 14:02, here at 14:09, and at the terminal at 14:09, here at 14:16. The 17:16 from Futaba really goes back by Barum and is at the terminal at 17:22, here at 17:26. The 18:03 really turns at Futaba; it leaves there at 18:50 here too.

## MHD Havlíčkův Brod 6 – Dopravní terminál - Vysočany - Termesivy a zpět

- Real there (5): 12:45 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Termesivy 12:52 [9]; 13:47 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Termesivy 13:54 [11]; 14:49 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Termesivy 14:56 [13]; 15:50 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Termesivy 15:57 [15]; 17:47 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Termesivy 17:54 [17]
- Typed there (5): 12:47 MHD Havlíčkův Brod 6, 14:17 MHD Havlíčkův Brod 6, 15:47 MHD Havlíčkův Brod 6, 17:17 MHD Havlíčkův Brod 6, 18:47 MHD Havlíčkův Brod 6
- Real back (5): 12:54 Havlíčkův Brod, Termesivy > Havlíčkův Brod, Dopravní terminál 13:01 [10]; 13:55 Havlíčkův Brod, Termesivy > Havlíčkův Brod, Dopravní terminál 14:02 [12]; 14:58 Havlíčkův Brod, Termesivy > Havlíčkův Brod, Dopravní terminál 15:05 [14]; 15:59 Havlíčkův Brod, Termesivy > Havlíčkův Brod, Dopravní terminál 16:06 [16]; 17:54 Havlíčkův Brod, Termesivy > Havlíčkův Brod, Dopravní terminál 18:01 [18]
- Typed back (5): 12:56 MHD Havlíčkův Brod 6, 14:26 MHD Havlíčkův Brod 6, 15:56 MHD Havlíčkův Brod 6, 17:26 MHD Havlíčkův Brod 6, 18:56 MHD Havlíčkův Brod 6
- **MHD Havlíčkův Brod 6**, every 90, 1 bus(es): Every 90, 1 bus: Dopravní terminál 12:47, 14:17, 15:47, 17:17 and 18:47 – Vysočany – Termesivy, 7 minutes; Termesivy 12:56, 14:26, 15:56, 17:26 and 18:56 – Vysočany – Dopravní terminál, 7 minutes.
- Town line 6: Dopravní terminál – Vysočany – Termesivy, every 90 minutes; the 12:47 and the 15:47 are really 12:45 and 15:50. Simplified: the other real buses are about 30 minutes away.
- To check: Typed every 90. The real 13:47, 14:49 and 17:47 from Dopravní terminál are 28 to 32 minutes from a bus here. Other way: every 60 at the real minutes (:47 and :56): also 1 bus, but eight buses each way for five real ones.

## MHD Havlíčkův Brod 12 – Dopravní terminál - Havlíčkovo náměstí - Penny market - Nemocnice - Psychiatrická nemocnice - Perknov a zpět

- Real there (8): 13:12 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, PENNY market 13:19 [15]; 13:19 Havlíčkův Brod, PENNY market > Havlíčkův Brod, Perknov 13:29 [17]; 13:52 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 14:09 [19]; 14:32 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 14:49 [21]; 15:32 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 15:49 [23]; 16:12 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 16:29 [25]; 17:32 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 17:49 [27]; 19:32 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Perknov 19:47 [29]
- Typed there (8): 12:32 MHD Havlíčkův Brod 12 + 1, 13:32 MHD Havlíčkův Brod 12 + 1, 14:32 MHD Havlíčkův Brod 12 + 1, 15:32 MHD Havlíčkův Brod 12 + 1, 16:32 MHD Havlíčkův Brod 12 + 1, 17:32 MHD Havlíčkův Brod 12 + 1, 18:32 MHD Havlíčkův Brod 12 + 1, 19:32 MHD Havlíčkův Brod 12 + 1
- Real back (7): 13:48 Havlíčkův Brod, PENNY market > Havlíčkův Brod, Dopravní terminál 13:55 [10]; 14:30 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 14:48 [12]; 15:30 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 15:48 [14]; 16:30 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 16:47 [16]; 17:30 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 17:47 [18]; 18:50 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 19:04 [20]; 19:50 Havlíčkův Brod, Perknov > Havlíčkův Brod, Dopravní terminál 20:04 [22]
- Typed back (8): 12:30 MHD Havlíčkův Brod 1 + 12, 13:30 MHD Havlíčkův Brod 1 + 12, 14:30 MHD Havlíčkův Brod 1 + 12, 15:30 MHD Havlíčkův Brod 1 + 12, 16:30 MHD Havlíčkův Brod 1 + 12, 17:30 MHD Havlíčkův Brod 1 + 12, 18:30 MHD Havlíčkův Brod 1 + 12, 19:30 MHD Havlíčkův Brod 1 + 12
- **MHD Havlíčkův Brod 12 + 1**, every 60, 1 bus(es): Every 60, 1 bus: Dopravní terminál :32 – Nemocnice – Psychiatrická nemocnice – Perknov (12), 17 minutes; Perknov :51 – Ledečská – Nemocnice – Dopravní terminál (1), 16 minutes. The number changes at Perknov, where everyone gets off. The bus turns there in 2 minutes.
- Town line 12: Dopravní terminál – Penny market – hospital – Psychiatrická nemocnice – Perknov, every hour at its usual minutes. The buses go back as line 1; the way back of line 12 is on card 1. Simplified: some real buses of line 12 leave the terminal at :12 or :52, and the 18:50 and the 19:50 from Perknov run 20 minutes from a bus here. Two real trips run only to or from Penny market.
- To check: Typed every 60. Real trips more than 15 minutes from a departure here: Havlíčkův Brod 13:12, 13:52, 16:12; Perknov 13:30, 14:15, 16:15. Departures here with no real bus within 15 minutes: Havlíčkův Brod 12:32, 13:32, 16:32, 18:32; Perknov 17:51, 18:51, 19:51. Other way: the real minutes, every 480: at least 3 buses instead of 2.

## MHD Havlíčkův Brod 22 – Dopravní terminál - Pekárny - Žižkov II - Dopravní terminál

- Real there (3): 15:44 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Dopravní terminál 16:03 [7]; 16:44 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Dopravní terminál 17:01 [9]; 17:44 Havlíčkův Brod, Dopravní terminál > Havlíčkův Brod, Dopravní terminál 18:01 [11]
- Typed there (3): 15:44 MHD Havlíčkův Brod 22, 16:44 MHD Havlíčkův Brod 22, 17:44 MHD Havlíčkův Brod 22
- **MHD Havlíčkův Brod 22**, every 480, 1 bus(es): Every 480, 1 bus: Dopravní terminál 15:44, 16:44 and 17:44 – Pekárny – Žižkov II – Dopravní terminál, 19 minutes.
- Town line 22: a round Dopravní terminál – Pekárny – Žižkov II – Dopravní terminál, three times in the afternoon at the real minutes.

## 757 – Hlinsko-Ždírec nad Doubravou-Krucemburk

- Real there (4): 12:15 Hlinsko, nádraží > Krucemburk, Hluboká 12:58 [7]; 14:05 Hlinsko, nádraží > Ždírec nad Doubravou, Benátky 14:23 [13]; 14:50 Hlinsko, nádraží > Krucemburk, Hluboká 15:25 [21]; 16:55 Hlinsko, nádraží > Ždírec nad Doubravou, železniční stanice 17:12 [25]
- Typed there (4): 12:32 757, 14:32 757, 16:32 757, 18:32 757
- Real back (3): 13:10 Krucemburk, Hluboká > Hlinsko, nádraží 13:47 [2]; 14:25 Ždírec nad Doubravou, Benátky > Hlinsko, nádraží 14:37 [16]; 15:25 Krucemburk, Hluboká > Hlinsko, nádraží 15:55 [20]
- Typed back (4): 13:17 757, 15:17 757, 17:17 757, 19:17 757
- **757**, every 120, 1 bus(es): Every 120, 1 bus: Hlinsko, railway station :32 in even hours – Ždírec – Krucemburk, Hluboká, 35 minutes; Hluboká :17 in odd hours – Krucemburk – Ždírec – Hlinsko, 37 minutes.
- Hlinsko – Ždírec nad Doubravou – Krucemburk, Hluboká, every two hours. Simplified: the real buses leave up to 27 minutes from the ones here. The 14:05 from Hlinsko, which starts by the school and the post office, turns at Benátky and comes back from there at 14:25, 43 minutes after a bus here; the 16:55 ends at Ždírec.
- To check: Typed every 120. Real trips more than 15 minutes from a departure here: Hlinsko, nádraží 12:15, 14:05, 14:50, 16:55. Departures here with no real bus within 15 minutes: Hlinsko, nádraží 12:32, 14:32, 16:32, 18:32; Krucemburk, Hluboká 17:17, 19:17. Other way: the real minutes, every 480, with a time for every trip: 1 bus, as here.
