# Method check, Most · Litvínov (city page), 28 Dec 2026

The record of the design in `authoring/set_lines.py`. Timetable: CIS JŘ exports of 22 Dec 2026, one version per licence (13 Dec 2026 – 11 Dec 2027), only 576023 from the bus export of 25 Dec 2026 (6585.zip, 4 Jan – 26 Sep 2027); trips of Tue 12 Jan 2027; every trip runs Monday to Friday. 29 licences of DPmML, 1,298 trips, all in `scope.json`, none missing and none gone.
City rules (`kb/rules/city-fleet-sheets.md`): each line at its own busiest two hours of 13:00–18:00; 9 and 31 over 12:00–20:00 by the regional method; every terminus a loop (typed = real − 61, mod the interval).

## Totals

29 Simutrans lines on 22 cards, 52 timed rows, 53 typed values, 59 vehicles (11 trams and 48 buses), 1 line every 480.

## What the export does not know

- **Trams end at Litvínov, nádraží** until summer 2027. `scripts/02_timetable.py` cuts every trip of 1, 3, 4 and 40 there and keeps the rest of 1, 3 and 4 as the line NAD (172 trips), at the trams' minutes. The stop 9. května becomes náměstí Míru: the operator's notice of 1 March 2026 puts the replacement stop there (`most-litvinov-bus/data/raw/operator/2026-09-29/zvd2026001.html`, stop "obchodní dům").

**Bus 23** to Litvínov, nádraží is in the export of 25 December: by 9. května, 4 minutes from nádraží to poliklinika and 3 back, one road for the whole validity. The minutes at poliklinika are the same as before 4 January (:04 :19 :34 :49).

## Every row

| Simutrans line | Every | Entry → end | Real minutes of the slots | Typed (Offset, Also at) | Minutes | Vehicles |
|---|---|---|---|---|---|---|
| Tram 1 | 60 | Dopravní podnik → Litvínov, nádraží | :08 | 7 | 27 | 1 |
|  |  | Litvínov, nádraží → Dopravní podnik | :37 | 36 | 27 |  |
| Tram 2 | 15 | nádraží → Velebudická | :05 :20 :35 :50 | 4 | 16 | 3 |
|  |  | Velebudická → nádraží | :07 :22 :37 :52 | 6 | 16 |  |
| Tram 3 | 15 | nádraží → Litvínov, nádraží | :00 :15 :30 :45 | 14 | 20 | 3 |
|  |  | Litvínov, nádraží → nádraží | :07 :22 :37 :52 | 6 | 20 |  |
| Tram 4 | 15 | Dopravní podnik → Litvínov, nádraží | :02 :17 :32 :47 | 1 | 27 | 4 |
|  |  | Litvínov, nádraží → Dopravní podnik | :01 :16 :31 :46 | 0 | 27 |  |
| Tram bus Litvínov 4 | 15 | Litvínov, nádraží → Litvínov, Citadela | :01 :16 :31 :46 | 0 | 8 | 2 |
|  |  | Litvínov, Citadela → Litvínov, nádraží | :06 :21 :36 :51 | 5 | 8 |  |
| Tram bus Litvínov 1 | 60 | Litvínov, nádraží → Litvínov, Citadela | :37 | 36 | 8 | 1 |
|  |  | Litvínov, Citadela → Litvínov, nádraží | :27 | 26 | 8 |  |
| MHD Most 5 Okružní | 30 | nádraží → Okružní SHELL | :07 :37 | 6 | 25 | 2 |
|  |  | Okružní SHELL → nádraží | :10 :40 | 9 | 24 |  |
| MHD Most 5 Zázvorová | 30 | nádraží → Zázvorová | :22 :52 | 21 | 27 | 2 |
|  |  | Zázvorová → nádraží | :24 :54 | 23 | 25 |  |
| MHD Most 9 | 45 | Dopravní podnik → Dopravní podnik | 12:31 13:16 14:01 14:46 15:31 16:16 17:01 17:46 18:31 19:16 | 15 | 9 | 1 |
| MHD Most 10 Zlatníky | 60 | nádraží → Obrnice, sídliště | :26 | 25 | 16 | 1 |
|  |  | Obrnice, sídliště → nádraží | :48 | 47 | 15 |  |
| MHD Most 10 Rudolice | 30 | nádraží → Obrnice, sídliště | :11 :41 | 10 | 15 | 2 |
|  |  | Obrnice, sídliště → nádraží | :04 :34 | 3 | 14 |  |
| MHD Most 12 | 30 | nádraží → Litvínov, Záluží, CHEMOPETROL | :08 :38 | 7 | 40 | 3 |
|  |  | Litvínov, Záluží, CHEMOPETROL → nádraží | :21 :51 | 20 | 39 |  |
| MHD Most 16 | 60 | nádraží → nádraží | :11 | 10 | 29 | 1 |
| MHD Most 16 Jezero Most | 60 | Jezero Most → Jezero Most | :31 | 30 | 49 | 1 |
| MHD Most 17 | 15 | Dopravní podnik → Dopravní podnik | :13 :28 :43 :58 | 12 | 42 | 3 |
| MHD Most 20 | 30 | nádraží → Muzeum | :15 :45 | 14 | 21 | 2 |
|  |  | Muzeum → nádraží | :20 :50 | 19 | 21 |  |
| MHD Most 22 | 30 | nádraží → Souš, Matylda | :00 :30 | 29 | 21 | 2 |
|  |  | Souš, Matylda → nádraží | :04 :34 | 3 | 22 |  |
| MHD Most 25 | 30 | Báňská → Vtelno, Na Gruntě | :28 :58 | 27 | 20 | 2 |
|  |  | Vtelno, Na Gruntě → Báňská | :25 :55 | 24 | 20 |  |
| MHD Most 30 | 15 | nádraží → nádraží | :06 :13 :21 :28 :36 :43 :51 :58 | 5, 12 | 50 | 7 |
| MHD Most 31 | 120 | nádraží → Havraň, JOSEPH II | 13:05 15:05 17:05 19:05 | 4 | 36 | 1 |
|  |  | Havraň, JOSEPH II → nádraží | 12:18 14:18 16:18 18:18 | 77 | 34 |  |
| MHD Litvínov 13 Osek | 30 | Litvínov, Janov, otočka → Osek, Kolonie | :13 :43 | 12 | 45 | 3 |
|  |  | Osek, Kolonie → Litvínov, Janov, otočka | :00 :30 | 29 | 42 |  |
| MHD Litvínov 13 Lom | 60 | Litvínov, Janov, otočka → Lom, Československé armády | :28 | 27 | 41 | 2 |
|  |  | Lom, Československé armády → Litvínov, Janov, otočka | :14 | 13 | 44 |  |
| MHD Litvínov 13 Křížatky | 60 | Lom, Loučná, Libkovická → Litvínov, Křížatky | :57 | 56 | 42 | 2 |
|  |  | Litvínov, Křížatky → Lom, Loučná, Libkovická | :47 | 46 | 44 |  |
| MHD Litvínov 14 | 60 | Litvínov, nádraží → Horní Jiřetín, Mostecká | :01 | 0 | 24 | 1 |
|  |  | Horní Jiřetín, Mostecká → Litvínov, nádraží | :26 | 25 | 31 |  |
| MHD Litvínov 14 Černice | 60 | Litvínov, nádraží → Horní Jiřetín, Mostecká | :31 | 30 | 31 | 1 |
|  |  | Horní Jiřetín, Mostecká → Litvínov, nádraží | :03 | 2 | 24 |  |
| MHD Litvínov 15 | 15 | Litvínov, nádraží → Litvínov, nádraží | :05 :20 :35 :50 | 4 | 28 | 2 |
| MHD Litvínov 23 | 15 | Litvínov, nádraží → Litvínov, nádraží | :00 :15 :30 :45 | 14 | 25 | 2 |
| MHD Litvínov 27 | 60 | Litvínov, nádraží → Litvínov, Šumná, konečná | :52 | 51 | 9 | 1 |
|  |  | Litvínov, Šumná, konečná → Litvínov, nádraží | :02 | 1 | 9 |  |
| MHD Litvínov 28 | 480 | Litvínov, Záluží, CHEMOPETROL → Horní Jiřetín, Triola | 14:25 | 324 | 18 | 1 |
|  |  | Horní Jiřetín, Triola → Litvínov, Záluží, CHEMOPETROL | 14:43 | 342 | 16 |  |
|  |  | Litvínov, Záluží, CHEMOPETROL → Horní Jiřetín, rozcestí | 15:25 | 384 | 23 |  |

## Every public line

Trips counted on the piece of road named, there / back; a round passes it once.

| Line | Road | 12:00–20:00 real | typed | Busiest two hours | real | typed | What was decided |
|---|---|---|---|---|---|---|---|
| Tram 1 | Dopravní podnik – Litvínov, nádraží | 9 / 9 | 8 / 8 | 13:15–15:15 | 8 / 6 | 2 / 2 | The shift tram. Kept as on the tram sheet of September, where the owner chose one coupled pair every hour on the last minutes of the shift: Dopravní podnik :08 (13:08, 14:08, 15:08 are real), Litvínov, nádraží :35, typed :37 so that the pair has 2 minutes to turn. By its own busiest two hours it would be every 15 minutes with 4 pairs: that is the other way under To check. |
| Tram 2 | nádraží – Dopravní podnik | 31 / 31 | 32 / 32 | 15:00–17:00 | 8 / 8 | 8 / 8 | Every trip from 4:35 to 18:50 is on the slots. 1 minute at Velebudická as in the timetable; with 2 it would need a fourth tram. |
| Tram 3 | nádraží – Litvínov, nádraží | 0 / 0 | 32 / 32 | 5:00–7:00 | 7 / 5 | 8 / 8 | No trip after 6:58. Kept with its morning minutes, as on the tram sheet (rule for lines without an afternoon). From Litvínov +2 minutes: 3 trams instead of 4. |
| Tram 4 | Dopravní podnik – Litvínov, nádraží | 31 / 30 | 32 / 32 | 15:00–17:00 | 8 / 8 | 8 / 8 | All trips on the slots. From Litvínov, nádraží +2 minutes, because the cut line would come and leave in the same minute: 4 trams instead of 5. |
| Tram bus Litvínov | Litvínov, nádraží – Litvínov, Citadela | 40 / 40 | 40 / 40 | 13:50–15:50 | 16 / 15 | 10 / 10 | The bus of the tram trips, nádraží – Citadela. Two lines, one for tram 4 (every 15) and one for tram 1 (every 60), each 2 minutes after its tram; on the way back on the trams' minutes. The bus sheet of September had one line for tram 4 only, from the Chempark. Really 9 trips each way belong to tram 1; 8 are typed. |
| MHD Most 5 | nádraží – 18. základní škola | 25 / 24 | 32 / 32 | 15:00–17:00 | 8 / 8 | 8 / 8 | Exact. Two ends, two lines, each every 30. Left off: 13:42 from 18. základní škola, the evening, the end Vtelno, Na Gruntě (19:22, 20:11, back 20:00; 25 serves it). |
| MHD Most 9 | Dopravní podnik – Čepirohy, okály | 9 / 9 | 10 / 10 | 15:05–17:05 | 3 / 2 | 3 / 2 | Nine irregular rounds. Every 45 is the plainest interval that gives at least nine and stands on four of the real minutes; every 60 would give eight. |
| MHD Most 10 | nádraží – Obrnice, sídliště | 16 / 16 | 24 / 24 | 13:15–15:15 | 6 / 6 | 6 / 6 | Own busiest two hours 13:15–15:15: six each way, in four variants. Two lines, as the save has two for the two roads: by České Zlatníky every 60, by Rudolice, náměstí every 30, together three an hour (:11, :26, :41 from Most, on the minute of 12 of the 16 real ones). 24 typed each way for 16 real ones. One bus more than with both every 60, which gave four for six. Left off: the piece Velebudice, škola – nádraží of the school trip 13:30. |
| MHD Most 12 | nádraží – Litvínov, Záluží, CHEMOPETROL | 7 / 7 | 16 / 16 | 13:55–15:55 | 3 / 4 | 4 / 4 | Works line. Own busiest two hours 13:55–15:55: four from the Chempark, 25 to 30 minutes apart. Every 30 on the real 14:51, 15:21 and 15:51, 3 buses as really. All by Obránců míru and DUK, the road of the real 6:00 (40 minutes out and 39 back, the straight one 28): towards Most DUK has no other bus in the afternoon (565 stops there only towards Radonice). Left off: Dopravní podnik – nádraží (four trips one way, road of 17 and 30), the five trips that end or start in Komořany. |
| MHD Most 16 | nádraží – Městský hřbitov | 14 / 14 | 16 / 16 | 15:00–17:00 | 4 / 4 | 4 / 4 | Exact until 16:31. Two rounds, one bus each. |
| MHD Most 17 | Dopravní podnik – Zahražany | 29 / 31 | 32 / 32 | 13:40–15:40 | 8 / 9 | 8 / 8 | Exact. Left off: the school trip 13:40 from Československé armády. |
| MHD Most 20 | nádraží – Gymnázium | 14 / 14 | 16 / 16 | 15:45–17:45 | 4 / 5 | 4 / 4 | Exact from 13:45 to 17:45. Left off: 13:35 from Československé armády (school), the evening ends. |
| MHD Most 22 | nádraží – Souš, Matylda | 14 / 14 | 16 / 16 | 13:10–15:10 | 4 / 5 | 4 / 4 | Exact from 13:00 to 18:00. |
| MHD Most 25 | Báňská – Vtelno, Na Gruntě | 13 / 13 | 16 / 16 | 15:00–17:00 | 4 / 4 | 4 / 4 | Exact. |
| MHD Most 30 | nádraží – Nemocnice | 56 / 58 | 64 / 64 | 15:00–17:00 | 16 / 16 | 16 / 16 | Exact. Two departures in 15 minutes (7 and 8 apart), 7 buses with 2 or 3 minutes at nádraží. |
| MHD Most 31 | nádraží – Havraň, JOSEPH II | 4 / 4 | 4 / 4 | 13:05–15:05 | 2 / 2 | 1 / 1 | Regional method: four trips each way, every 120 with one bus. The four real roads (straight, by Saběnice, by ALTAMEX, by DOMES) are one here: out by ALTAMEX and Saběnice (36 minutes instead of 28), back by DOMES and ALTAMEX (34 instead of 28), so every stop with an afternoon bus keeps it in that direction. No real trip has all of them; the running times are the straight ones plus the real detours. |
| MHD Litvínov 13 | Litvínov, nádraží – Litvínov, Janov, škola | 31 / 31 | 32 / 32 | 14:25–16:25 | 8 / 8 | 8 / 8 | Every 15 on the trunk, really and here. Three lines by the end beyond Loučná: Osek :13 and :43 (own busiest two hours 13:13–14:43: every 30), Lom, Československé armády :28 (exact all day), Loučná :58. The bus of the last one comes to Janov at :28 and leaves at :58, and really goes to Křížatky in between; here every hour. Osek, Kolonie leaves 1 minute early, so there is 1 minute at Janov, otočka. |
| MHD Litvínov 14 | Litvínov, nádraží – Horní Jiřetín, Mostecká | 12 / 12 | 16 / 16 | 15:00–17:00 | 4 / 4 | 4 / 4 | Exact from 13:01 to 17:01. The bus of :01 comes back by Černice, the bus of :31 goes there by Černice: two lines, one bus each. As one line of four rows it would need three. |
| MHD Litvínov 15 | Litvínov, nádraží – Litvínov, Janov, nákupní centrum | 11 / 11 | 32 / 32 | 14:20–16:20 | 8 / 8 | 8 / 8 | Exact while it runs (13:35–16:05). |
| MHD Litvínov 23 | Litvínov, nádraží – Meziboří, městský úřad | 30 / 31 | 32 / 32 | 15:00–17:00 | 8 / 8 | 8 / 8 | Exact, 25 minutes round, 5 minutes at nádraží. Version of 4 January – 26 September 2027. |
| MHD Litvínov 27 | Litvínov, nádraží – Litvínov, Šumná, konečná | 4 / 4 | 8 / 8 | 14:50–16:50 | 2 / 2 | 2 / 2 | Four trips each way, two of them an hour apart. Every 60 on :52 and :02, the one bus has the time. |
| MHD Litvínov 28 | Litvínov, Záluží, CHEMOPETROL – Horní Jiřetín, náměstí 1. máje | 2 / 1 | 2 / 1 | 14:25–16:25 | 2 / 1 | 2 / 1 | Three trips with one bus, exact, every 480: shift trips. Four rows, the last one the empty way back. |

## Left out

- **Tram 40**: The night tram, four trips between 23:18 and 3:51. Every stop is on 2, 3 or 4 and the tram bus.
- **MHD Litvínov 8**: Single trips for the industrial zone, 3 minutes long: 14:40, 17:30 and 18:10 in the afternoon. The regional buses 501 and 524 stop there every hour both ways.
- **MHD Most 18**: Extra buses after school beside 30, only on school days and only one way: Obchodní dům PRIOR 14:08 to 15:38, every 15 minutes. Every stop is on 30.
- **MHD Litvínov 21**: Four works trips to the Chempark at 5:03 and 6:03 from Loučná and Janov.
- **MHD Most 50**: One school trip at 7:25.
- **MHD Most 51**: One school trip at 7:17.
- **MHD Most 53**: Two school trips at 7:15 and 7:24. The stop 10. základní škola has only 51 and 53, no bus in the afternoon.
- **MHD Litvínov 60**: The school line of Litvínov: in the afternoon 13:15 and 14:00 from základní škola Podkrušnohorská to Janov, and 13:19 and 14:04 from Hamr, škola to nádraží. Základní škola Ruská has school buses in the morning only. Every other stop is on 13, 14 or 15.

## Stops of 13:00–19:00 on no line

- **Litvínov, Jiráskova**: Bus 8 only, single trips. The regional buses 501 and 524 stop there every hour.
- **Litvínov, průmyslová zóna**: Bus 8 only, single trips. The regional buses 501 and 524 stop there every hour.
- **Litvínov, základní škola Podkrušnohorská**: School trips only, 13:15 and 14:00; Citadela is the next stop.

## Run-ons

None typed. The export has no `Navaznosti.txt` and no "pokračuje na lince" for DPmML, and the live map showed no vehicle. `through-links.tsv` lists the two pairs that fit by the minutes alone (1 → 4 at Dopravní podnik, 1 → 2 at Velebudická) and why they stay apart.

## Stop names

Names of the save of 22 Dec 2026 where the stop is on the owner's map (97 stops), the timetable's names in full for the others. Four tram stops have a newer name in the timetable; they are matched by their place in the line, not by a source: Zahradní = Severografia, Železničářů = sídliště ČD, Záluží, doprava = Důl Julius IV, Záluží, čerpací stanice = zdravotní středisko. Záluží, Chempark = CHEMOPETROL is certain (the operator's notice uses the old name).

The regional pages write some of these stops as the timetable does: Čepirohy, ZK and Hrabák (save: Most, Čepihory, …), Velebudice, rozcestí 0.5 (save: Most, Velebudice, …), Komořany … (save: Most, Komořany …), Litvínov, Záluží, Chempark (save: CHEMOPETROL), Most, 14. ZŠ (save: 14. základní škola), Třebušice, MUS-DTS Vrbenský (save: Most, Třebušice, …).
