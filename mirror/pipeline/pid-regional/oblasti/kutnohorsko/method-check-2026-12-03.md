# PID Kutnohorsko: method check for the 13 Dec 2026 timetable (service day Tue 15 Dec 2026)

Written 3 Dec 2026. Input: `update-2026-12-13.md` (groups A/B/C/D), the 15 Dec readings against the 2 Nov ones, the notices of
3 Dec (`data/raw/notices/2026-12-03/vyluky.json`). Only `lines.json` changed. `run_oblast.py kutnohorsko`: 86 timed legs, 86 ok;
no SLOT WITHOUT A REAL TRIP; coverage 0 uncovered; branch and path audits as on 2 Nov (481, 746 path notes unchanged, group C);
plates: no CHECK line.

Works on the service day touching the sheet: Loukonosy II (533, 536, until further notice, as on 2 Nov), Loket u dálnice (845,
as on 2 Nov), Svatý Mikuláš, Lišice (783, as on 2 Nov), Suchdol; Čerti (381, 5 Dec only: not on the service day). Ended since
2 Nov: Soutice bridge (402) and Zruč nad Sázavou, Vlašimská (402, 845), both on 12 Dec; the 15 Dec trips are the regular state.

## Group A

**533** Kutná Hora – Týnec nad Labem – Chlumec nad Cidlinou. Kutná Hora moved :56 → :02 (13:02, 15:02, then 17:22, was 12:56,
14:56, 17:16), arrivals :04 → :58; Chlumec :40 unchanged. Running time 84 → 78 min. One Simutrans line every 120, window 14:00–16:00
kept: Kutná Hora 15:02 (typed 1), Chlumec 14:40 (99). Step 4: Kutná Hora 1 real / 1 slot exact (4 of 6 exact over the day),
Chlumec 1 / 1 exact (5 of 6). Off the pattern: Kutná Hora 17:22, 19:02 (to Žiželice); the Žiželice – Chlumec shuttle (13:04, 15:04;
13:40, 15:40) and Chlumec 18:40 to Týnec. Need 2 (unchanged).

**786** Kutná Hora – Úmonín – Červené Janovice – Paběnice. Paběnice 13:19, 15:24 → 13:13, 15:18; running times 61 → 56 min
(59 via Perštejnec); Kutná Hora :15 unchanged. Slot 15:24 → 15:18 (typed 17). Step 4 (14:00–16:00): Kutná Hora 14:15 exact,
Paběnice 15:18 exact. Off the pattern: Paběnice 13:13 (5 min). Need 2 → 1: the bus now arrives at Kutná Hora 16:14 for the
16:15, a 1-minute turn the timetable has (the builder's rule: a wait shorter than 3 min where the timetable turns closer). The
real line runs these trips on two buses (2 Nov map: 7591 on 14:15/15:18, 7614 on 16:15); said on the card.

**788** Kutná Hora – Červené Janovice – Třebětín. Was Kutná Hora 11:10, 13:15, 15:10, 17:15 / Třebětín 12:12, 14:17, 16:12
(every 240, two slots each way). Now exactly every 2 h: Kutná Hora :10 of odd hours, Třebětín :13 of even hours, 56 min (was 61).
Every 120 with one slot each way replaces every 240 with two (fewest slots: same window count, simpler). Typed: Kutná Hora 9,
Třebětín 72. Step 4 (16:00 window): both exact; over the day 4/5 and 3/4 exact (off only the morning 5:30 and 4:23 / 6:33). Need 2 → 1
(1-minute turn at Kutná Hora, 15:09 in / 15:10 out, as the timetable; the real line alternates 7640 and 7641).

**771** Kácov – Soběšín – Uhlířské Janovice / Sázava. Soběšín → Sázava 13:40 → 13:35 and Soběšín → Uhlířské Janovice 15:50 → 15:25;
Uhlířské Janovice 13:00 and Sázava 14:30 unchanged. The round is now Uhlířské Janovice 13:00 → Soběšín 13:35 → (0 min) Sázava 14:13,
14:30 → Soběšín 15:25 → (0 min) Uhlířské Janovice 16:00: both Soběšín departures are 0-minute turns as in the timetable (the 2 Nov
map's 7549 runs exactly this round), so both get `lay: 0`. Circuit every 240 kept, typed 239 / 34 / 89 / 144. Step 4 (13:00–17:00):
each leg 1 real, 1 slot, exact. Off the pattern: Uhlířské Janovice 15:40, 17:40 → Soběšín (buses going home, as on 2 Nov). 771 Kácov
unchanged (Sázava 12:30 → Kácov 13:38, now 68 min; the 14:55 stands for the Kácov 6:55, named in the why; "no slot in the window"
explained). Need 1 + 1 (unchanged).

**773** Uhlířské Janovice – Úžice – Talmberk – Sázava. Both ends :10 → :05 (Uhlířské Janovice odd hours 13:05–17:05, Sázava even
hours 12:05–16:05); the route now runs through Úžice [KH], Úžice, Čekanov and Samopše, Talmberk (Úžice, Chrastná, rozcestí gone),
36/38 → 47 min. Typed 4 / 64. Step 4: both legs exact (3 of 4 over the day each). Off the pattern: Uhlířské Janovice 6:55 via Horní
Kruty, Sázava 6:15. Need 1 (13 min turns).

**787** Uhlířské Janovice – Čestín – Zruč nad Sázavou. Zruč 14:27, 16:37 → 14:30, 16:30; running time 53 → 50 min. Every 180 kept,
Uhlířské Janovice 15:30 (typed 149), Zruč 16:30 (29, was 36). Step 4 (anchor window): both exact; 18:30 from Uhlířské Janovice also on
the pattern. Off the pattern: Uhlířské Janovice 12:45, Zruč 14:30, the Čestín – Zruč shorts 14:42 and 17:45. Need 1.

**687** Uhlířské Janovice – Zbraslavice – Bohdaneč – Ledeč nad Sázavou. Ledeč, Husovo náměstí 12:58, 15:01, 17:01 → 13:03, 15:06
(from Podolí 15:04), 17:06; Ledeč 19:13 → 19:18; Uhlířské Janovice :38 unchanged, now 64 min (was 69); new stop Bohdaneč, Sáhy on every
trip. Slot 17:01 → 17:06 (typed 5). `stops_via` Obrvaň kept (the 13:03 trip via Habrek and Obrvaň, 79 min; those stops' only line).
Step 4: Uhlířské Janovice 15:38 exact (4 of 5 over the day); Ledeč window slot 15:06 exact, over the day 2 exact and 3 within
3 min of 6 (13:03 is 3 min off its slot). Off the pattern: Ledeč 19:18, the
morning Bohdaneč trip. Need 2.

## Group B
- **381**: note updated: in Kostelec nad Černými lesy the line now runs náměstí – u křížku – Trativody – na Skalce (not Dobrovského,
  Jevanská); no works notice, a route change. Minutes unchanged.
- **387**: the same Kostelec sentence; minutes unchanged.
- **402**: note updated: route via Tehov, Kostelík / Kladruby, rehabilitační ústav and Zruč nad Sázavou, Nesměřice (the works ended
  12 Dec); the Roztyly 12:20 now ends at Červené Janovice 14:09 and the Čáslav 14:33 goes on from Červené Janovice at 14:51 to Roztyly
  (a 14:51 Červené Janovice → Čáslav is the other half); slot passes Zruč at :21 (was :19); "going home" counts unchanged (3 out, 1 back
  at Zruč). Typed values and need unchanged. New passing flag ONE WAY at Zruč, průmyslová zóna Jih (a new stop on the path): it lists
  exactly the off-pattern trips the card names.
- **710**: Heřmanův Městec, náměstí is no longer served (every trip via nádraží): core, note and why rewritten, the two `stops_via`
  removed (the builder already took the nádraží path both ways; typed values, running times and need unchanged).
  Whether this is lasting is not known: no PID line serves the square on 15 Dec, and PID notices do not cover works in the
  Pardubický kraj. Open question.
- **741**: note and why updated: the 15:00 from Čáslav now runs via Adamov (53 min, was 46), Potěhy 15:27 → 15:28.
- **785**: text still true (the Kácov – Čestín short moved 17:40 → 17:30, the card names no minute).
- **805**: text still true (afternoon minutes unchanged; Kolín, místní nádraží is a rename, not quoted on the card); owner check 805
  re-read: its minutes are the 15 Dec ones.
- **845**: why: Křelovice → Zruč 63 → 62 min; otherwise true (Zruč, Domahoř, rozcestí and průmyslová zóna Jih on the path since the
  Vlašimská works ended).

## Group C, D and the sheet texts
- Group C lines changed: see the next section (the update list missed them).
- XS26–XS29 are gone: the four coverage exceptions for Černíny, Černíny, Zavadilka, Zruč nad Sázavou (railway station) and Hodkov
  zastávka removed (no trip serves them on 15 Dec), and the XS sentences dropped from `notes` and `sheet_good_to_know`. `notes` now
  names the 3 Dec feed and Tue 15 Dec.

## Lines the update list called unchanged whose real minutes moved (treated as group A)
The update list compares typed values only; a hand-set slot whose real trips moved 1–3 min still passes Step 4 and was filed
as B or C. Found by comparing each leg's exact hits (2 Nov schedule against 15 Dec). Structure, intervals and legs kept;
the slot moved to the 15 Dec minute; quoted minutes updated; Step 4 clean after the change.
- **801** (C): poliklinika → hlavní nádraží :29, :59 and :14 of even hours → :01, :31 and :16 (typed 28, 58, 73, 88, 118 →
  0, 30, 60, 75, 90); the turns at poliklinika are now 2 min, not 0, so `lay: 0` removed; exact over the day 31 → 35 of 43.
  Need 4 (unchanged). **801 Starý Kolín**: poliklinika :44 → :46 (typed 43 → 45), need 2. **801 Vrchlice**: V Cihelně :11 → :13
  (typed 10 → 12), need 1. Note: the evening Malín trip 18:46 → 18:50; the trunk bus's wait at hlavní nádraží 117 → 115 min.
- **802** (C): poliklinika :10 → :09, Čechova :36 → :34 (typed 9 / 35 → 8 / 33), both exact again (11 and 9 of the day). Need 1.
- **481** (C): Uhlířské Janovice 14:30, 16:29 → 14:32, 16:32 (typed 89, 208 → 91, 211); note: 12:39, 19:30, 15:28 → 12:42, 19:32,
  15:30. Need 2. The path audit's 16:32 slot note (via Onomyšl, Křečovice, Nepoměřice, Košice) is the same trip as before.
- **746** (C): Uhlířské Janovice 13:08, 15:16 → 13:10, 15:18 (typed 7, 135 → 9, 137); the school start 15:14 → 15:16; running
  times 77 / 69 → 75 / 67. Need 2.
- **784** (C): Čáslav 14:47 → 14:46 (typed 106 → 105). The timetable now leaves Čáslav at 14:45 while the Horka 14:20 arrives
  at 14:46, so one bus cannot run it on the minute; the game leaves on arrival (1 min after the real 14:45, within Step 4), with
  `rt` 26 on the Horka leg (the 14:20 trip's own time; the 15:25 to the railway station takes 28). Need 1 (unchanged; with the
  real 14:45 it would be 2).
- **781 Potěhy** (C): slot kept at Potěhy :27 (13:27 and 17:27 exact, 15:28 one minute late, the best exact fit); why rewritten
  (the 15:28 no longer runs via Adamov, 25 min), note: Okřesaneč 13:45, 15:45 → 13:47, 15:47, the 741 leaves "within 2 min".
- **782** (C): slot :41 kept (16:41 exact); only Kutná Hora 18:41 → 18:46 moved, added to the off-pattern list on the note.
- **770** (C): slots kept; only the morning 6:12 / 6:28 moved (6:02 / 6:18), off the pattern before as now; text still true.
- **402** (B), **773** (A): one exact hit fewer only because the 12:20 Roztyly now ends at Červené Janovice and the 6:55 Uhlířské
  Janovice runs via Horní Kruty; slots unchanged.

## Table (old 2 Nov → new 15 Dec; every, typed slots, need)
| Line | Old | New |
|---|---|---|
| 533 | 120, Kutná Hora 115 / Chlumec 99, 2 | 120, 1 / 99, 2 |
| 786 | 120, Kutná Hora 74 / Paběnice 23, 2 | 120, 74 / 17, 1 |
| 788 | 240, Kutná Hora 14, 129 / Třebětín 76, 191, 2 | 120, 9 / 72, 1 |
| 771 | 240, 239 / 39 / 89 / 169, 1 | 240, 239 / 34 (lay 0) / 89 / 144 (lay 0), 1 |
| 773 | 120, 9 / 69, 1 | 120, 4 / 64, 1 |
| 787 | 180, 149 / 36, 1 | 180, 149 / 29, 1 |
| 687 | 120, 37 / 0, 2 | 120, 37 / 5, 2 |
| 801 | 120, 4, 19, 34, 64, 79 / 28, 58, 73, 88, 118 (lay 0), 4 | 120, same / 0, 30, 60, 75, 90, 4 |
| 801 Starý Kolín | 60, 43 / knot 40, 2 | 60, 45 / knot 40, 2 |
| 801 Vrchlice | 120, 94 / 10, 1 | 120, 94 / 12, 1 |
| 802 | 60, 9 / 35, 1 | 60, 8 / 33, 1 |
| 481 | 240, 68, 193 / 89, 208, 2 | 240, 68, 193 / 91, 211, 2 |
| 746 | 240, 7, 135 / 64, 154, 2 | 240, 9, 137 / 64, 154, 2 |
| 784 | 180, 79, 144 / 19, 106, 1 | 180, 79, 144 / 19, 105, 1 |

Totals: 42 Simutrans lines (unchanged), need 70 → 68 (786 and 788 one bus each).

## Open questions
- 786 and 788 now count one bus each on the timetable's 1-minute turn at Kutná Hora (the method allows the real turn, never under
  1 min). The two buses seen on 2 Nov ran the old timetable, which had no such turn. Put on owner_checks (added by the
  coordinating designer): a 3-minute minimum makes each 2 buses again (+2).
- 784: the real Čáslav 14:45 leaves a minute before its bus arrives; modelled at 14:46 on one bus (the real minute needs 2): on owner_checks (added by the coordinating designer).

## Review of 3 Dec applied (`review-2026-12-03.md`)
- 773 (FIX): note now says Úžice, Chrastná, rozcestí left the line (387 serves it); Úžice, Chrastná is on every 773 trip.
- 784 (ASK, coordinator chose option b): Čáslav typed at the real 14:45 (Offset 19, Also at 104 for 16:20; was 19 / 105 with
  `lay: 0`), 2 buses as on the 2 Nov live map (7642, 7645); note and why no longer claim one bus or a 14:46 departure. Owner
  check removed. Step 4: Čáslav 2 of 2 exact.
- 786 / 788: owner check removed (coordinator: no owner check for a 1–2 minute turn on any sheet; the 14–17 Dec poll settles
  them). Each why keeps one sentence: the bus turns in 1 minute at Kutná Hora as in the timetable. Still 1 bus each.
- Group C text (minutes only): 740 (Okřesaneč → 781 after 3 min, 13:44 → 13:47, 15:44 → 15:47), 776 (Pertoltice 17:09; the
  14:15 loop back at 15:04, 49 min), 780 (Třemošnice 14:45), 783 (Kutná Hora 18:11; off 16:06 10 min, 18:11 5 min).
- Not applied: none. The open questions above on 784 and 786 / 788 are settled by these decisions.
- Totals: 42 Simutrans lines, need 68 → 69 (784 1 → 2).
