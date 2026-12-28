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
