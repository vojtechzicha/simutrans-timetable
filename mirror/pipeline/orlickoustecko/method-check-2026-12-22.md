# Method check, Orlickoústecko, 22 Dec 2026

Timetable: CIS JŘ export of 9 Dec 2026 on Tue 15 Dec 2026. Real trips are those of 12:00–20:00. Written by `authoring/write_method_check.py`; the 12 Dec design and its method check are in `_snapshots/pak-2026-12-22/orlickoustecko/`.

## Summary

- Simutrans lines 59 → 58, rows 158 → 145, typed values 188 → 161, every-480 lines 20 → 13, buses 87 → 81. Both designs hold the fast 910 by Rudoltice (910 + 870).
- Lines with more than two timed rows: 910 + 870 (4, every 120), 904 + 907 (4, every 60), 950 + 980 (4, every 60), 964 Výprachtice (4, every 480), 953 (3, every 160), 963 + 960 (4, every 60), 962 (3, every 120), 243 (4, every 480), 931 (3, every 480), 943 (4, every 240), 922 (4, every 160), 925 (4, every 120), 926 (4, every 180). All have one time a row.
- Minutes chosen together: fewest buses first, then the distance of the real trips from the slots and the mean wait on every road two or more lines share, both ways, then set by hand to the minutes most real trips keep. Lines that keep their real minutes were not moved.
- Trips on fewer than four workdays: 915 (Monday, Tuesday, Thursday). 947 (licence 701947) runs only at weekends.

## Every line

Real trips of the number and typed departures of the rows that carry it, on the stretch named, there / back.

| Line | Now | Stretch | Real | Typed | Buses 12 Dec → now |
|---|---|---|---|---|---|
| 243 | 243 e480 1b | Kunvald, Kampelička – Bartošovice v Orlických horách, obecní úřad | 2 / 2 | 2 / 2 | 1 → 1 |
| 860 | 860 e120 1b; 860 Rychnov horní e120 1b | Lanškroun, AN – Rychnov na Moravě, kostel | 6 / 7 | 8 / 8 | 3 → 2 |
| 870 | 910 + 870 e120 2b; 870 e120 1b; 870 + 871 e90 2b | Lanškroun, AN – Tatenice, točna | 10 / 9 | 14 / 13 | 5 → 5 |
| 871 | on 870 | Tatenice, točna – Cotkytle, obecní úřad | 5 / 4 | 6 / 6 | 0 → 0 |
| 900 | 900 e30 3b | Česká Třebová – Ústí, AN | 13 / 12 | 16 / 16 | 3 → 3 |
| 902 | 902 e60 3b | Ústí, AN – Žamberk, AN | 7 / 7 | 8 / 8 | 3 → 3 |
| 903 | 903 e120 2b; 903 + 940 e120 2b | Ústí, AN – Orlické Podhůří, Rviště | 6 / 5 | 8 / 8 | 2 → 4 |
| 904 | 904 + 907 e60 3b | Dolní Čermná, nám. – Ústí, AN | 5 / 7 | 8 / 8 | 3 → 3 |
| 905 | 905 e120 1b | Ústí, AN – Brandýs, splav | 2 / 3 | 4 / 4 | 1 → 1 |
| 906 | 906 e120 1b | Ústí, AN – Dolní Houžovec | 4 / 2 | 4 / 4 | 1 → 1 |
| 907 | on 904 | Lanškroun, AN – Ústí, AN | 5 / 4 | 8 / 8 | 0 → 0 |
| 910 | on 870 | Rudoltice, hlavní silnice – Opatov, dolní konec | 5 / 4 | 4 / 4 | 0 → 0 |
| 911 | 911 e60 2b | Lanškroun, AN – Letohrad, AN | 6 / 6 | 8 / 8 | 2 → 2 |
| 912 | 912 e60 2b | Lanškroun, AN – Jablonné, AS | 7 / 6 | 8 / 8 | 3 → 2 |
| 913 | 913 e60 2b; 913 Dolní Čermná e120 1b | Lanškroun, AN – Dolní Čermná, nám. | 9 / 9 | 12 / 12 | 3 → 3 |
| 920 | 920 e480 2b | Vysoké Mýto, AN – Ústí, AN | 3 / 3 | 3 / 3 | 2 → 2 |
| 922 | 922 e160 1b | Vysoké Mýto, AN – Bučina, náves | 4 / 2 | 6 / 6 | 1 → 1 |
| 923 | 923 e80 2b; 923 Javorník e160 1b | Nové Hrady, nám. – Proseč, nám. | 6 / 5 | 9 / 9 | 3 → 3 |
| 924 | 924 e480 1b | Vysoké Mýto, AN – Luže, Košumberk | 3 / 2 | 3 / 3 | 1 → 1 |
| 925 | 925 e120 1b | Vysoké Mýto, AN – Řepníky, kulturní dům | 4 / 2 | 4 / 4 | 1 → 1 |
| 926 | 926 e180 1b | Vysoké Mýto, AN – Sruby, střed | 5 / 4 | 5 / 6 | 2 → 1 |
| 927 | 927 e120 1b | Vysoké Mýto, AN – Jenišovice, obecní úřad | 4 / 3 | 4 / 4 | 1 → 1 |
| 930 | 930 e80 1b; 930 Svinná e80 1b | Česká Třebová – Litomyšl, AN | 11 / 10 | 12 / 12 | 4 → 2 |
| 931 | 931 e480 1b; 931 Česká Třebová e480 1b | Ústí, AN – Vamberk, nám. | 3 / 4 | 3 / 4 | 2 → 2 |
| 932 | 932 e80 2b | Česká Třebová – Řetůvka, křižovatka | 6 / 5 | 6 / 6 | 4 → 2 |
| 933 | 933 e120 1b | Litomyšl, AN – Česká Třebová | 4 / 4 | 4 / 4 | 1 → 1 |
| 934 | 934 e60 2b | Lanškroun, AN – Česká Třebová | 6 / 6 | 8 / 8 | 2 → 2 |
| 935 | 935 e120 1b | Česká Třebová – Ostrov, pošta | 4 / 3 | 4 / 4 | 1 → 1 |
| 940 | 940 e120 1b | Vysoké Mýto, AN – Choceň, kino | 3 / 2 | 4 / 4 | 3 → 1 |
| 943 | 943 e240 1b | Choceň, žst – Skořenice, náves | 3 / 3 | 4 / 4 | 1 → 1 |
| 950 | 950 + 980 e60 4b; 950 Štíty e480 1b; 950 Albrechtice e480 1b | Lanškroun, AN – Králíky, AS | 5 / 5 | 8 / 8 | 6 → 6 |
| 951 | 951 e120 1b | Králíky, AS – Hanušovice, žst | 1 / 2 | 4 / 4 | 1 → 1 |
| 953 | 953 e160 1b | Králíky, AS – Horní Lipka, konečná | 3 / 3 | 3 / 3 | 1 → 1 |
| 954 | 954 e120 1b | Králíky, AS – Králíky, Boříkovice, kostel | 2 / 1 | 4 / 4 | 1 → 1 |
| 960 | on 963 | Jablonné, AS – Letohrad, AN | 5 / 6 | 8 / 8 | 0 → 0 |
| 961 | 961 e90 1b | Jablonné, AS – Na brodě | 4 / 4 | 6 / 5 | 1 → 1 |
| 962 | 962 e120 1b | Jablonné, AS – Sobkovice, kostel | 4 / 4 | 4 / 4 | 1 → 1 |
| 963 | 963 + 960 e60 2b | Žamberk, AN – Jablonné, AS | 7 / 6 | 8 / 8 | 2 → 2 |
| 964 | 964 e120 1b; 964 Horní Heřmanice e480 1b; 964 Výprachtice e480 1b | Lanškroun, AN – Výprachtice, škola | 6 / 6 | 7 / 7 | 2 → 3 |
| 970 | 970 e30 2b; 970 OEZ e480 1b | Letohrad, AN – Žamberk, AN | 12 / 12 | 16 / 16 | 2 → 3 |
| 971 | 971 e80 2b | Letohrad, OEZ – Nekoř, nám.čko | 6 / 4 | 6 / 6 | 2 → 2 |
| 972 | 972 e120 1b; 972 Žampach e120 1b | Ústí, AN – Letohrad, AN | 7 / 7 | 8 / 8 | 2 → 2 |
| 973 | 973 e480 1b | Ústí, AN – Letohrad, AN | 3 / 2 | 3 / 3 | 2 → 1 |
| 980 | 980 Dolní Morava e90 1b | Žamberk, AN – Králíky, AS | 7 / 6 | 8 / 8 | 1 → 1 |
| 982 | 982 e480 1b | Žamberk, AN – Česká Rybná, dolní točna | 3 / 3 | 3 / 3 | 1 → 1 |
| 991 | 991 e480 1b | Vamberk, nám. – Hradec Králové, Terminál HD | 1 / 1 | 1 / 1 | 1 → 1 |
| MHD Ústí nad Orlicí | bus station first e80 1b; Hylváty first e80 1b | Ústí, AN – Hylváty, Dukla | 10 / 11 | 12 / 12 | 2 → 2 |

## Joined lines

| Line | Kind | Joined | Apart, each on its own nearest interval |
|---|---|---|---|
| 904 + 907 | through, nine links | 3 | 904 every 60 with 2, 907 every 90 with 1: 3 |
| 950 + 980 | through, seven links | 4 | 950 every 80 with 2, 980 every 60 with 2: 4 |
| 910 + 870 | through, three links | 2 and 870 alone 1 | 910 by Rudoltice every 120 with 1, 870 every 60 with 2: 3 |
| 870 + 871 | through, three links | 2 | 871 every 90 with 1, the short 870 every 480 with 1: 2 |
| 903 + 940 | through, two links | 2 and 903 alone 2 | 903 every 80 with 3, 940 Sloupnice every 120 with 1: 4 |
| 963 + 960 | switching | 2 | 963 every 60 with 2, 960 every 60 with 1: 3 |

991 and the 17:40 of 931 stay apart: 2 buses either way.

## Run-ons

Every link of `registers/PAK/through.tsv` whose second trip leaves 12:00–20:00 is in `through-links.tsv`, typed or dropped.

## Line by line

### 860 Lanškroun – Rychnov – Moravská Třebová

Two lines every 120 instead of seven slots every 480 and one more line: one value a row, every real minute but the 15:45 (15:40) and the 18:35 (18:40) kept. Rychnov, horní gets every second bus.

- **860**, every 120: Lanškroun, AN → Moravská Třebová, AN, 35 min: 13:40 15:40 17:40 19:40
- **860**, every 120: Moravská Třebová, AN → Lanškroun, AN, 40 min: 12:45 14:45 16:45 18:45
- **860 Rychnov horní**, every 120: Lanškroun, AN → Moravská Třebová, AN, 40 min: 12:40 14:40 16:40 18:40
- **860 Rychnov horní**, every 120: Moravská Třebová, AN → Lanškroun, AN, 40 min: 13:40 15:40 17:40 19:40
- Real trips 13. More than 15 minutes from a slot: 14:21 Třebařov, škola → Lanškroun, AN.

### 870 Lanškroun – Tatenice – Třebařov – Moravská Třebová

910 → 870 at Lanškroun three times (15:40 → 15:45, 16:40 → 16:45, 18:40 → 18:45): through line every 120, Svitavy in even hours, which hits three of the four real fast 910 (14:05, 16:05, 18:05) and the only 870 out by Koruna (18:45). 870 fills the other hours. 870 → 871 at Tatenice twice, back once: every 90 at 12:00 and 15:00 from Lanškroun and 13:44 from Herbortice, all three links at their minutes; every 120 with 1 bus would leave Strážná and Cotkytle one bus short. The stretch counted includes the buses of 870 + 871. Třebařov – Lanškroun: eight of nine, the ninth is the 14:21 of 860.

- **910 + 870**, every 120: Svitavy, AN → Lanškroun, AN, 35 min: 12:05 14:05 16:05 18:05
- **910 + 870**, every 120: Lanškroun, AN → Moravská Třebová, AN, 52 min: 12:45 14:45 16:45 18:45
- **910 + 870**, every 120: Moravská Třebová, AN → Lanškroun, AN, 55 min: 13:39 15:39 17:39 19:39
- **910 + 870**, every 120: Lanškroun, AN → Svitavy, AN, 35 min: 13:20 15:20 17:20 19:20
- **870**, every 120: Lanškroun, AN → Moravská Třebová, AN, 42 min: 13:45 15:45 17:45 19:45
- **870**, every 120: Moravská Třebová, AN → Lanškroun, AN, 55 min: 12:35 14:35 16:35 18:35
- **870 + 871**, every 90: Lanškroun, AN → Tatenice, točna, 13 min: 12:00 13:30 15:00 16:30 18:00 19:30
- **870 + 871**, every 90: Tatenice, točna → Cotkytle, Herbortice, točna, 29 min, straight on: 12:13 13:43 15:13 16:43 18:13 19:43
- **870 + 871**, every 90: Cotkytle, Herbortice, točna → Tatenice, točna, 34 min: 12:14 13:44 15:14 16:44 18:14 19:44
- **870 + 871**, every 90: Tatenice, točna → Lanškroun, AN, 16 min, straight on: 12:48 14:18 15:48 17:18 18:48
- Real trips 18. More than 15 minutes from a slot: 15:10 Lanškroun, AN → Moravská Třebová, AN; 12:39 Cotkytle, Herbortice, točna → Tatenice, točna; 13:19 Tatenice, točna → Cotkytle, Herbortice, točna; 15:49 Cotkytle, Herbortice, točna → Tatenice, točna; 16:14 Tatenice, točna → Cotkytle, obecní úřad; 14:20 Lanškroun, AN → Svitavy, AN; 15:05 Svitavy, AN → Lanškroun, AN.

### 904 Ústí n.Orl. – Dolní Dobrouč – Dolní Čermná

907 → 904 six times, 904 → 907 three times: one through line every 60 at the real minutes, 3 buses. The Rudoltice variant (17:36 and 17:38) is folded in: Rudoltice loses its one evening bus each way to Ústí nad Orlicí; a line of its own would need a bus for it.

- **904 + 907**, every 60: Dolní Čermná, nám. → Ústí, AN, 32 min: 12:01 13:01 14:01 15:01 16:01 17:01 18:01 19:01
- **904 + 907**, every 60: Ústí, AN → Lanškroun, AN, 34 min: 12:38 13:38 14:38 15:38 16:38 17:38 18:38 19:38
- **904 + 907**, every 60: Lanškroun, AN → Ústí, AN, 33 min: 12:46 13:46 14:46 15:46 16:46 17:46 18:46 19:46
- **904 + 907**, every 60: Ústí, AN → Dolní Čermná, nám., 30 min: 12:25 13:25 14:25 15:25 16:25 17:25 18:25 19:25
- Real trips 12. All within 15 minutes of a slot.

### 906 Ústí n.Orl. – Knapovec – Dolní Dobrouč – Ostrov – Lanškroun

Four out, two back; every 120 with one bus covers both and reaches the real far end, Lanškroun. The exact form needs 2 buses. Out by Hylváty as the 12:50 and the 14:30, back from Dolní Houžovec as the 13:20.

- **906**, every 120: Ústí, AN → Lanškroun, AN, 48 min: 12:30 14:30 16:30 18:30
- **906**, every 120: Lanškroun, AN → Ústí, AN, 42 min: 13:20 15:20 17:20 19:20
- Real trips 6. More than 15 minutes from a slot: 12:50 Ústí, AN → Ústí, Dolní Houžovec; 13:20 Ústí, Dolní Houžovec → Ústí, AN; 15:00 Ústí, Dolní Houžovec → Ústí, AN; 15:40 Ústí, AN → Lanškroun, AN.

### 911 Lanškroun – Rudoltice – Ostrov – Dolní Dobrouč – Letohrad

Kept. OEZ (one trip each way) is on 913, 960 and 971.

- **911**, every 60: Lanškroun, AN → Letohrad, AN, 46 min: 12:36 13:36 14:36 15:36 16:36 17:36 18:36 19:36
- **911**, every 60: Letohrad, AN → Lanškroun, AN, 46 min: 12:36 13:36 14:36 15:36 16:36 17:36 18:36 19:36
- Real trips 12. All within 15 minutes of a slot.

### 912 Lanškroun – Horní Čermná – Bystřec – Jablonné n.Orl.

Three minutes earlier from Jablonné closes the round with 2 buses instead of 3.

- **912**, every 60: Lanškroun, AN → Jablonné, AS, 36 min: 12:29 13:29 14:29 15:29 16:29 17:29 18:29 19:29
- **912**, every 60: Jablonné, AS → Lanškroun, AN, 38 min: 12:49 13:49 14:49 15:49 16:49 17:49 18:49 19:49
- Real trips 13. All within 15 minutes of a slot.

### 913 Lanškroun – Dolní Čermná – Verměřovice – Letohrad

All buses on to OEZ, the end of the real 12:36 and 13:36, at no extra bus. OEZ has 13 real buses in and 11 out, now 22 each way with 960 and 971. The 15:59 to Jablonné and the 17:41 by Horní Třešňovec are single trips: Dolní Čermná, Petrovice, Verměřovice – Jablonné and Horní Třešňovec – Dolní Čermná lose their only bus of the afternoon; every village keeps its buses to Lanškroun and Letohrad.

- **913**, every 60: Lanškroun, AN → Letohrad, OEZ, 44 min: 12:36 13:36 14:36 15:36 16:36 17:36 18:36 19:36
- **913**, every 60: Letohrad, OEZ → Lanškroun, AN, 42 min: 12:38 13:38 14:38 15:38 16:38 17:38 18:38 19:38
- **913 Dolní Čermná**, every 120: Lanškroun, AN → Dolní Čermná, nám., 17 min: 12:36 14:36 16:36 18:36
- **913 Dolní Čermná**, every 120: Dolní Čermná, nám. → Lanškroun, AN, 15 min: 13:05 15:05 17:05 19:05
- Real trips 18. More than 15 minutes from a slot: 15:59 Lanškroun, AN → Jablonné, AS.

### 934 Lanškroun – Luková – Třebovice – Česká Třebová

One value a row instead of two; every 80 would be one short at Třebovice and Rybník.

- **934**, every 60: Lanškroun, AN → Česká Třebová, 38 min: 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40
- **934**, every 60: Česká Třebová → Lanškroun, AN, 38 min: 12:37 13:37 14:37 15:37 16:37 17:37 18:37 19:37
- Real trips 14. All within 15 minutes of a slot.

### 935 Česká Třebová – Skuhrov – Ostrov – Lanškroun

Every 120 to Lanškroun, the end of the real 18:33; the same bus as to Ostrov only.

- **935**, every 120: Česká Třebová → Lanškroun, AN, 29 min: 12:33 14:33 16:33 18:33
- **935**, every 120: Lanškroun, AN → Česká Třebová, 30 min: 13:04 15:04 17:04 19:04
- Real trips 7. More than 15 minutes from a slot: 13:33 Česká Třebová → Ostrov, pošta; 14:06 Ostrov, pošta → Česká Třebová.

### 950 Lanškroun – Štíty – Králíky

950 → 980 three times, 980 → 950 four times: through line every 60 at the real minutes, 4 buses; apart also 4 (950 every 80 with 2, 980 every 60 with 2). The short trips Králíky – Červená Voda and Moravský Karlov are folded in: on the straight road eight real buses each way, eight typed and the shift bus.

- **950 + 980**, every 60: Lanškroun, AN → Králíky, AS, 58 min: 12:37 13:37 14:37 15:37 16:37 17:37 18:37 19:37
- **950 + 980**, every 60: Králíky, AS → Žamberk, AN, 48 min: 12:38 13:38 14:38 15:38 16:38 17:38 18:38 19:38
- **950 + 980**, every 60: Žamberk, AN → Králíky, AS, 46 min: 12:32 13:32 14:32 15:32 16:32 17:32 18:32 19:32
- **950 + 980**, every 60: Králíky, AS → Lanškroun, AN, 60 min: 12:22 13:22 14:22 15:22 16:22 17:22 18:22 19:22
- **950 Štíty**, every 480: Králíky, AS → Štíty, závod, 29 min: 12:57
- **950 Štíty**, every 480: Štíty, závod → Králíky, AS, 32 min: 14:03
- **950 Albrechtice**, every 480: Lanškroun, AN → Albrechtice, horní konec, 11 min: 13:47
- **950 Albrechtice**, every 480: Albrechtice, horní konec → Lanškroun, AN, 12 min: 14:00
- Real trips 18. More than 15 minutes from a slot: 13:04 Červená Voda, obecní úřad → Králíky, AS.

### 954 Králíky – Boříkovice – Červená Voda,Moravský Karlov

One two-row line instead of six rows of 954 and 950. Links: 954 → 950 at Červená Voda (12:41 on as 13:04) dropped, it would need a line every 480 beside this one; 954 → 954 at Dolní Lipka, horní (13:46 / 14:03) is one round whose stops are all on this line.

- **954**, every 120: Králíky, AS → Červená Voda, Moravský Karlov, točna, 42 min: 13:16 15:16 17:16 19:16
- **954**, every 120: Červená Voda, Moravský Karlov, točna → Králíky, AS, 28 min: 12:31 14:31 16:31 18:31
- Real trips 5. More than 15 minutes from a slot: 12:41 Králíky, AS → Červená Voda, obecní úřad; 13:46 Králíky, AS → Králíky, Dolní Lipka, horní; 14:03 Králíky, Dolní Lipka, horní → Králíky, AS.

### 964 Lanškroun – Výprachtice – Horní Heřmanice – Orličky – Bystřec – Jablonné n.Orl.

Lanškroun – Jablonné every 120 keeps the through trips (15:46, 18:21, 15:30); Horní Heřmanice exact, three each way; 964 Výprachtice is the own afternoon of one real bus, 12:20 to 15:15, four rows: the two rounds by Bystřec (964 → 964 at Výprachtice, 12:39 → 12:41 and 14:49 → 14:51) at their minutes and the 13:10 and 14:01 by Orličky. With 964 every 120: Orličky five from Jablonné and seven to it for five and six, Výprachtice and Bystřec as really or more.

- **964**, every 120: Lanškroun, AN → Jablonné, AS, 44 min: 13:36 15:36 17:36 19:36
- **964**, every 120: Jablonné, AS → Lanškroun, AN, 44 min: 12:25 14:25 16:25 18:25
- **964 Horní Heřmanice**, every 480: Lanškroun, AN → Horní Heřmanice, křižovatka, 32 min: 12:21 14:31 16:21
- **964 Horní Heřmanice**, every 480: Horní Heřmanice, křižovatka → Lanškroun, AN, 33 min: 12:56 15:06 17:01
- **964 Výprachtice**, every 480: Jablonné, AS → Jablonné, AS, 43 min: 12:20
- **964 Výprachtice**, every 480: Jablonné, AS → Výprachtice, škola, 24 min: 13:10
- **964 Výprachtice**, every 480: Výprachtice, škola → Jablonné, AS, 24 min: 14:01
- **964 Výprachtice**, every 480: Jablonné, AS → Jablonné, AS, 43 min: 14:30
- Real trips 22. More than 15 minutes from a slot: 14:06 Výprachtice, škola → Lanškroun, AN; 14:38 Orličky, obecní úřad → Jablonné, AS; 15:30 Jablonné, AS → Lanškroun, AN; 17:30 Jablonné, AS → Výprachtice, škola; 18:21 Lanškroun, AN → Jablonné, AS.

### 951 Králíky – Hanušovice

930227 has one trip on this road in the afternoon (Králíky 13:55 to Hanušovice, none back) and it is typed on no page: real two each way with it. Every 240 would give two each way at the real 951 minutes and leave the bus idle for hours; every 120 is the same bus and puts one at 13:19.

- **951**, every 120: Králíky, žst → Hanušovice, žst, 33 min: 13:19 15:19 17:19 19:19
- **951**, every 120: Hanušovice, žst → Králíky, žst, 32 min: 12:06 14:06 16:06 18:06
- Real trips 3. All within 15 minutes of a slot.

### 953 Králíky,Horní Lipka – Králíky – Králíky,Dolní Hedeč

Every 160 is the spacing of the two real rounds to Dolní Hedeč (13:43, 16:23).

- **953**, every 160: Králíky, AS → Králíky, Dolní Hedeč, klášter, 9 min: 13:43 16:23 19:03
- **953**, every 160: Králíky, Dolní Hedeč, klášter → Králíky, Horní Lipka, konečná, 25 min: 13:53 16:33 19:13
- **953**, every 160: Králíky, Horní Lipka, konečná → Králíky, AS, 13 min: 14:21 17:01 19:41
- Real trips 9. More than 15 minutes from a slot: 12:06 Králíky, AS → Králíky, Horní Lipka, konečná; 12:21 Králíky, Horní Lipka, konečná → Králíky, AS; 16:21 Králíky, AS → Králíky, Horní Lipka, konečná; 16:36 Králíky, Horní Lipka, konečná → Králíky, AS.

### 980 Dolní Morava – Králíky – Pastviny – Klášterec n.Orl. – Žamberk

Dolní Morava: every 90 hits two of the four rounds, every 120 none. The 18:18 on to Žamberk is one trip.

- **980 Dolní Morava**, every 90: Králíky, žst → Dolní Morava, Velká Morava, konečná, 18 min: 12:49 14:19 15:49 17:19 18:49
- **980 Dolní Morava**, every 90: Dolní Morava, Velká Morava, konečná → Králíky, žst, 20 min: 13:18 14:48 16:18 17:48 19:18
- Real trips 20. More than 15 minutes from a slot: 15:23 Králíky, AS → Dolní Morava, Velká Morava, konečná; 15:48 Dolní Morava, Velká Morava, konečná → Králíky, žst; 17:49 Králíky, žst → Dolní Morava, Velká Morava, konečná.

### 963 Jablonné n.Orl. – Nekoř – Líšnice – Žamberk

No through mark in the export: a switching pair. Joined 2 buses, apart 3 (963 every 60 needs 2: 27 + 30 minutes and the turns are more than an hour). 960 runs on to OEZ as the real 14:10 and 14:30 do: the turn of 2 minutes there is the real one.

- **963 + 960**, every 60: Žamberk, AN → Jablonné, AS, 27 min: 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35
- **963 + 960**, every 60: Jablonné, AS → Letohrad, OEZ, 18 min: 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10
- **963 + 960**, every 60: Letohrad, OEZ → Jablonné, AS, 18 min: 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30
- **963 + 960**, every 60: Jablonné, AS → Žamberk, AN, 30 min: 12:56 13:56 14:56 15:56 16:56 17:56 18:56 19:56
- Real trips 13. All within 15 minutes of a slot.

### 961 Jablonné n.Orl. – Jamné n.Orl.

Kept.

- **961**, every 90: Jablonné, AS → Jamné, Na brodě, 14 min: 12:20 13:50 15:20 16:50 18:20 19:50
- **961**, every 90: Jamné, Na brodě → Jablonné, AS, 15 min: 12:35 14:05 15:35 17:05 18:35
- Real trips 8. More than 15 minutes from a slot: 13:20 Jablonné, AS → Jamné, Na brodě; 13:35 Jamné, Na brodě → Jablonné, AS.

### 962 Jablonné n.Orl. – Těchonín – Sobkovice – Jablonné n.Orl.

Kept.

- **962**, every 120: Jablonné, AS → Sobkovice, kostel, 9 min: 13:25 15:25 17:25 19:25
- **962**, every 120: Sobkovice, kostel → Jablonné, AS, 10 min: 13:35 15:35 17:35 19:35
- **962**, every 120: Jablonné, AS → Jablonné, AS, 30 min: 12:50 14:50 16:50 18:50
- Real trips 12. More than 15 minutes from a slot: 14:20 Jablonné, AS → Sobkovice, kostel; 14:30 Sobkovice, kostel → Jablonné, AS; 15:50 Jablonné, AS → Jablonné, AS; 18:25 Jablonné, AS → Jablonné, AS.

### 970 Letohrad – Žamberk

The main line kept; every 40 with one bus would be one short. 970 OEZ: 970/32 and 970/33 run only for the works. The other two trips by OEZ, 13:05 from Žamberk and 14:31 from Letohrad, go on to the other town and are typed as slots of 970; typed here too they would run twice in the same minute and need a second bus (the 13:05 is at OEZ at 13:22, too late for the 13:30).

- **970**, every 30: Letohrad, AN → Žamberk, AN, 17 min: 12:06 12:36 13:06 13:36 14:06 14:36 15:06 15:36 16:06 16:36 17:06 17:36 18:06 18:36 19:06 19:36
- **970**, every 30: Žamberk, AN → Letohrad, AN, 17 min: 12:05 12:35 13:05 13:35 14:05 14:35 15:05 15:35 16:05 16:35 17:05 17:35 18:05 18:35 19:05 19:35
- **970 OEZ**, every 480: Žamberk, AN → Letohrad, OEZ, 17 min: 13:30
- **970 OEZ**, every 480: Letohrad, OEZ → Žamberk, AN, 19 min: 14:08
- Real trips 26. All within 15 minutes of a slot.

### 971 Letohrad – Nekoř – Pastviny – Klášterec n.Orl. – České Petrovice

Six buses out as far as Nekoř: every 80 to the real far end. Two buses as before (971 and 971 Nekoř).

- **971**, every 80: Letohrad, kulturní dům → České Petrovice, křižovatka na Adam, 52 min: 12:35 13:55 15:15 16:35 17:55 19:15
- **971**, every 80: České Petrovice, křižovatka na Adam → Letohrad, kulturní dům, 49 min: 12:27 13:47 15:07 16:27 17:47 19:07
- Real trips 12. More than 15 minutes from a slot: 12:10 Letohrad, AN → České Petrovice, křižovatka na Adam; 12:59 České Petrovice, křižovatka na Adam → Letohrad, AN; 14:13 Klášterec, škola → České Petrovice, křižovatka na Adam; 14:34 České Petrovice, křižovatka na Adam → Letohrad, kulturní dům; 14:35 Letohrad, AN → Klášterec, škola.

### 972 Letohrad – Písečná – Hnátnice – Ústí n.Orl.

Kept.

- **972**, every 120: Ústí, AN → Letohrad, AN, 33 min: 12:51 14:51 16:51 18:51
- **972**, every 120: Letohrad, AN → Ústí, AN, 35 min: 13:32 15:32 17:32 19:32
- **972 Žampach**, every 120: Ústí, AN → Letohrad, AN, 48 min: 13:36 15:36 17:36 19:36
- **972 Žampach**, every 120: Letohrad, AN → Ústí, AN, 35 min: 12:32 14:32 16:32 18:32
- Real trips 14. All within 15 minutes of a slot.

### 973 Letohrad – Lanšperk – Ústí n.Orl.

Three out, two back: exact, the way back 4 minutes later, 1 bus instead of 2 every 60.

- **973**, every 480: Ústí, AN → Letohrad, AN, 20 min: 13:41 14:41 15:41
- **973**, every 480: Letohrad, AN → Ústí, AN, 23 min: 14:03 15:03 16:03
- Real trips 5. All within 15 minutes of a slot.

### 982 Žamberk – Dlouhoňovice – Česká Rybná – Rybná n.Zdob. – Slatina n.Zdob.

Three rounds of three lengths; the exact way back of the 12:25 and the 18:35 would start at other stops, which one two-row line cannot type. All run to Slatina.

- **982**, every 480: Žamberk, AN → Slatina nad Zdobnicí, škola, 40 min: 12:25 15:00 18:35
- **982**, every 480: Slatina nad Zdobnicí, škola → Žamberk, AN, 41 min: 13:07 15:47 19:17
- Real trips 6. More than 15 minutes from a slot: 12:50 Záchlumí, Bohousová, železniční zastávka → Žamberk, AN; 19:00 Česká Rybná, dolní točna → Žamberk, AN.

### 243 243 Bartošovice v Orl.h. – Kunvald – Žamberk

Kept, exact: one bus, four real trips.

- **243**, every 480: Bartošovice v Orlických horách, obecní úřad → Kunvald, Kampelička, 10 min: 13:34
- **243**, every 480: Kunvald, Kampelička → Bartošovice v Orlických horách, Neratov, 21 min: 13:49
- **243**, every 480: Bartošovice v Orlických horách, Neratov → Žamberk, divadlo, 39 min: 14:15
- **243**, every 480: Žamberk, divadlo → Bartošovice v Orlických horách, obecní úřad, 22 min: 15:07
- Real trips 4. All within 15 minutes of a slot.

### 902 Ústí n.Orl. – Libchavy – Žamberk – Rokytnice v Orl.h. – Říčky v Orl.h.

Kept. Out by the road of the 11:41, back by that of the 15:00: both have every stop of the straight road, Česká Rybná and the railway crossing, and the way out takes the same 71 minutes. Česká Rybná: one real bus from Ústí nad Orlicí, eight typed.

- **902**, every 60: Ústí, žst → Rokytnice v Orlických horách, žst, 71 min: 12:41 13:41 14:41 15:41 16:41 17:41 18:41 19:41
- **902**, every 60: Rokytnice v Orlických horách, žst → Ústí, žst, 77 min: 12:00 13:00 14:00 15:00 16:00 17:00 18:00 19:00
- Real trips 16. More than 15 minutes from a slot: 17:50 Kunvald, Kampelička → Žamberk, AN.

### 900 Česká Třebová – Dlouhá Třebová – Ústí n.Orl.

Kept.

- **900**, every 30: Česká Třebová → Ústí, AN, 41 min: 12:02 12:32 13:02 13:32 14:02 14:32 15:02 15:32 16:02 16:32 17:02 17:32 18:02 18:32 19:02 19:32
- **900**, every 30: Ústí, AN → Česká Třebová, 39 min: 12:18 12:48 13:18 13:48 14:18 14:48 15:18 15:48 16:18 16:48 17:18 17:48 18:18 18:48 19:18 19:48
- Real trips 25. All within 15 minutes of a slot.

### 903 Ústí n.Orl. – Sudslava – Brandýs n.Orl. – Choceň – Vysoké Mýto

903 → 940 and 940 → 903 at Choceň, once each: clean, the through line takes the odd hours at the real minutes of all five 940 Sloupnice trips, 903 the even hours at its own. 4 buses, as many as apart.

- **903**, every 120: Vysoké Mýto, AN → Ústí, AN, 91 min: 12:15 14:15 16:15 18:15
- **903**, every 120: Ústí, AN → Vysoké Mýto, AN, 90 min: 12:17 14:17 16:17 18:17
- **903 + 940**, every 120: Ústí, AN → Choceň, žst, 72 min: 13:17 15:17 17:17 19:17
- **903 + 940**, every 120: Choceň, žst → Sloupnice, AS, 26 min, straight on: 12:29 14:29 16:29 18:29
- **903 + 940**, every 120: Sloupnice, AS → Choceň, žst, 26 min: 13:04 15:04 17:04 19:04
- **903 + 940**, every 120: Choceň, žst → Ústí, AN, 74 min, straight on: 13:30 15:30 17:30 19:30
- Real trips 12. More than 15 minutes from a slot: 18:37 Ústí, AN → Orlické Podhůří, Rviště; 18:52 Orlické Podhůří, Rviště → Ústí, AN.

### 905 Ústí n.Orl. – Svatý Jiří – Brandýs n.Orl.

Kept.

- **905**, every 120: Ústí, AN → Brandýs, splav, 40 min: 12:16 14:16 16:16 18:16
- **905**, every 120: Brandýs, splav → Ústí, AN, 39 min: 13:04 15:04 17:04 19:04
- Real trips 5. All within 15 minutes of a slot.

### 920 Vysoké Mýto – Zálší – Svatý Jiří – Ústí n.Orl.

Kept, exact.

- **920**, every 480: Vysoké Mýto, AN → Ústí, AN, 44 min: 12:20 14:20 16:20
- **920**, every 480: Ústí, AN → Vysoké Mýto, AN, 41 min: 12:56 14:51 16:16
- Real trips 6. All within 15 minutes of a slot.

### 930 Česká Třebová – Němčice – Litomyšl

Every 40 on two lines of one bus each; Svinná on every second one, with buses both ways (really one, out). 4 buses → 2.

- **930**, every 80: Česká Třebová → Litomyšl, AN, 22 min: 13:00 14:20 15:40 17:00 18:20 19:40
- **930**, every 80: Litomyšl, AN → Česká Třebová, 23 min: 12:30 13:50 15:10 16:30 17:50 19:10
- **930 Svinná**, every 80: Česká Třebová → Litomyšl, AN, 30 min: 12:19 13:39 14:59 16:19 17:39 18:59
- **930 Svinná**, every 80: Litomyšl, AN → Česká Třebová, 29 min: 13:08 14:28 15:48 17:08 18:28 19:48
- Real trips 21. More than 15 minutes from a slot: 15:28 Litomyšl, AN → Česká Třebová.

### 931 Litomyšl – Česká Třebová – Ústí n.Orl. – Rychnov n.Kněž. – Kvasiny

Exact. The bus from Kvasiny has five hours at Ústí nad Orlicí (15:35 to 20:26) and takes the 17:40 from Vamberk, with an empty run there: 58 + 58 + 73 + 35 + 90 + 35 + 131 = 480 minutes. The six afternoon trips of licence 661931 (Transdev) are on Rychnovsko.

- **931**, every 480: Ústí, AN → Kvasiny, Škoda Auto, 58 min: 12:26
- **931**, every 480: Kvasiny, Škoda Auto → Ústí, AN, 73 min: 14:22
- **931**, every 480: Vamberk, nám. → Ústí, AN, 35 min: 17:40
- **931 Česká Třebová**, every 480: Česká Třebová → Rychnov nad Kněžnou, nemocnice, 71 min: 13:22 17:22
- **931 Česká Třebová**, every 480: Rychnov nad Kněžnou, nemocnice → Česká Třebová, 83 min: 15:14 18:44
- Real trips 7. All within 15 minutes of a slot.

### 932 Česká Třebová – Sloupnice – Vysoké Mýto

Every 80 the whole way instead of three lines: 4 buses → 2.

- **932**, every 80: Česká Třebová → Vysoké Mýto, AN, 67 min: 12:21 13:41 15:01 16:21 17:41 19:01
- **932**, every 80: Vysoké Mýto, AN → Česká Třebová, 66 min: 12:33 13:53 15:13 16:33 17:53 19:13
- Real trips 16. More than 15 minutes from a slot: 13:20 Česká Třebová → Řetůvka, křižovatka; 13:33 Vysoké Mýto, AN → Sloupnice, AS; 13:50 Řetůvka, křižovatka → Česká Třebová; 14:03 Sloupnice, AS → Vysoké Mýto, AN; 14:21 Česká Třebová → Vysoké Mýto, AN; 14:33 Vysoké Mýto, AN → Česká Třebová; 15:20 Česká Třebová → Řetůvka, křižovatka; 15:33 Vysoké Mýto, AN → Sloupnice, AS; 16:03 Sloupnice, AS → Vysoké Mýto, AN; 18:29 Česká Třebová → Sloupnice, AS; 18:35 Vysoké Mýto, AN → Sloupnice, AS.

### 933 Česká Třebová – Semanín – Litomyšl

Kept.

- **933**, every 120: Litomyšl, AN → Česká Třebová, 38 min: 12:20 14:20 16:20 18:20
- **933**, every 120: Česká Třebová → Litomyšl, AN, 36 min: 13:10 15:10 17:10 19:10
- Real trips 8. All within 15 minutes of a slot.

### 991 Ústí n.Orl. – Rychnov n.Kněž. – Kostelec n.Orl. – Hradec Králové

Exact, two real trips and an empty run back to Rychnov. Joined with the 17:40 of 931 it saves no bus (2 either way) and has no through mark: apart.

- **991**, every 480: Rychnov nad Kněžnou, nemocnice → Hradec Králové, Terminál HD, 85 min: 13:15
- **991**, every 480: Hradec Králové, Terminál HD → Vamberk, nám., 68 min: 15:05
- Real trips 2. All within 15 minutes of a slot.

### MHD Ústí nad Orlicí

Two rings, each with a Kerhartice end, every 80: ten rows of a day copied out → four rows, the same 2 buses. Measured by hand: a round leaves the railway station every 38 and 42 minutes in one direction and every 34 and 46 in the other.

- **MHD Ústí nad Orlicí, bus station first**, every 80: Ústí, Kerhartice, splav → Ústí, žst, 36 min: 12:23 13:43 15:03 16:23 17:43 19:03
- **MHD Ústí nad Orlicí, bus station first**, every 80: Ústí, žst → Ústí, Kerhartice, splav, 36 min: 13:05 14:25 15:45 17:05 18:25 19:45
- **MHD Ústí nad Orlicí, Hylváty first**, every 80: Ústí, Kerhartice, splav → Ústí, žst, 36 min: 12:53 14:13 15:33 16:53 18:13 19:33
- **MHD Ústí nad Orlicí, Hylváty first**, every 80: Ústí, žst → Ústí, Kerhartice, splav, 35 min: 12:12 13:32 14:52 16:12 17:32 18:52
- Real trips 21. More than 15 minutes from a slot: 12:50 Ústí, Kerhartice, splav → Ústí, Kerhartice, splav; 13:38 Ústí, Kerhartice, splav → Ústí, žst; 16:41 Ústí, Kerhartice, splav → Ústí, Kerhartice, splav; 18:47 Ústí, žst → Ústí, žst.

### 940 Vysoké Mýto – Choceň – Svatý Jiří – Ústí n.Orl.

The real minutes from Vysoké Mýto would leave Ústí nad Orlicí together with 905 (:16 in even hours).

- **940**, every 120: Vysoké Mýto, AN → Ústí, AN, 49 min: 12:49 14:49 16:49 18:49
- **940**, every 120: Ústí, AN → Vysoké Mýto, AN, 51 min: 13:40 15:40 17:40 19:40
- Real trips 11. More than 15 minutes from a slot: 13:15 Vysoké Mýto, AN → Ústí, AN; 15:15 Vysoké Mýto, AN → Ústí, AN; 18:15 Vysoké Mýto, AN → Ústí, AN; 18:46 Ústí, AN → Vysoké Mýto, AN.

### 943 Choceň – Skořenice – Kostelecké Horky – Borohrádek

Kept, exact: four rows, one time each.

- **943**, every 240: Choceň, žst → Kostelecké Horky, 24 min: 12:40 16:40
- **943**, every 240: Kostelecké Horky → Choceň, žst, 15 min: 13:05 17:05
- **943**, every 240: Choceň, žst → Borohrádek, AS, 43 min: 15:00 19:00
- **943**, every 240: Borohrádek, AS → Choceň, žst, 35 min: 15:45 19:45
- Real trips 6. All within 15 minutes of a slot.

### 922 Nové Hrady – Příluka – Cerekvice n. Loučnou – Vysoké Mýto

Two roads out, one bus, one minute a row. Every 80 matches the five real departures within 12 minutes.

- **922**, every 160: Vysoké Mýto, AN → Nové Hrady, nám., 48 min: 12:20 15:00 17:40
- **922**, every 160: Nové Hrady, nám. → Vysoké Mýto, AN, 25 min: 13:10 15:50 18:30
- **922**, every 160: Vysoké Mýto, AN → Nové Hrady, nám., 38 min: 13:39 16:19 18:59
- **922**, every 160: Nové Hrady, nám. → Vysoké Mýto, AN, 25 min: 14:31 17:11 19:51
- Real trips 7. All within 15 minutes of a slot.

### 923 Vysoké Mýto – Zádolí – Nové Hrady – Proseč

Zádolí every 80 (Leština, Libecina and Nové Hrady – Proseč as often as really), Javorník every 160. The three roads of the Javorník trips: out and back by Pustinky and Podhořany, as the 14:45 and the 16:50.

- **923**, every 80: Vysoké Mýto, AN → Proseč, nám., 44 min: 12:44 14:04 15:24 16:44 18:04 19:24
- **923**, every 80: Proseč, nám. → Vysoké Mýto, AN, 45 min: 12:50 14:10 15:30 16:50 18:10 19:30
- **923 Javorník**, every 160: Vysoké Mýto, AN → Proseč, nám., 37 min: 13:15 15:55 18:35
- **923 Javorník**, every 160: Proseč, nám. → Vysoké Mýto, AN, 38 min: 13:54 16:34 19:14
- Real trips 14. More than 15 minutes from a slot: 14:45 Proseč, nám. → Vysoké Mýto, AN; 14:45 Vysoké Mýto, AN → Proseč, nám.; 17:15 Vysoké Mýto, AN → Proseč, nám..

### 924 Vysoké Mýto – Střemošice – Luže – Skuteč

Three out, two back and one more back to balance.

- **924**, every 480: Vysoké Mýto, AN → Skuteč, nám., 46 min: 12:30 14:30 17:15
- **924**, every 480: Skuteč, nám. → Vysoké Mýto, AN, 50 min: 13:20 15:30 18:10
- Real trips 5. All within 15 minutes of a slot.

### 925 Vysoké Mýto – Luže

The bus of the timetable as four rows every 120. The round to Popovec goes out by Vraclav, which keeps Vraclav as frequent as really.

- **925**, every 120: Vysoké Mýto, AN → Luže, AS, 34 min: 13:30 15:30 17:30 19:30
- **925**, every 120: Luže, AS → Vysoké Mýto, AN, 33 min: 12:17 14:17 16:17 18:17
- **925**, every 120: Vysoké Mýto, AN → Řepníky, Popovec, 20 min: 12:52 14:52 16:52 18:52
- **925**, every 120: Řepníky, Popovec → Vysoké Mýto, AN, 16 min: 13:12 15:12 17:12 19:12
- Real trips 8. More than 15 minutes from a slot: 14:55 Vysoké Mýto, AN → Řepníky, Popovec; 16:45 Vysoké Mýto, AN → Luže, AS.

### 926 Vysoké Mýto – Týnišťko – Sruby – Choceň

Five out, four back on two roads each way: every 180, four rows, 1 bus instead of 2.

- **926**, every 180: Vysoké Mýto, AN → Choceň, kino, 17 min: 14:40 17:40
- **926**, every 180: Choceň, kino → Vysoké Mýto, AN, 39 min: 12:00 15:00 18:00
- **926**, every 180: Vysoké Mýto, AN → Choceň, kino, 39 min: 12:41 15:41 18:41
- **926**, every 180: Choceň, kino → Vysoké Mýto, AN, 18 min: 13:25 16:25 19:25
- Real trips 9. More than 15 minutes from a slot: 16:00 Choceň, kino → Vysoké Mýto, AN; 16:15 Vysoké Mýto, AN → Choceň, kino.

### 927 Vysoké Mýto – Vinary – Jenišovice – Luže

One pair of ends; back by Stradouň as the 12:45, so Vraclav, náves and Stradouň keep a bus each way. Vinary, obecní úřad is off the road, zvonička stays.

- **927**, every 120: Vysoké Mýto, AN → Luže, AS, 42 min: 12:20 14:20 16:20 18:20
- **927**, every 120: Luže, AS → Vysoké Mýto, AN, 46 min: 13:30 15:30 17:30 19:30
- Real trips 9. More than 15 minutes from a slot: 12:45 Jenišovice, obecní úřad → Vysoké Mýto, AN; 14:15 Vraclav, náves → Vysoké Mýto, AN; 14:45 Vysoké Mýto, AN → Luže, AS; 16:38 Jenišovice, obecní úřad → Vysoké Mýto, AN.

## Checks

- Coverage: 753 stops served 13:00–19:00, 734 on a line here, 17 on the Svitavsko page (910 by Luková, 830), 2 left with a reason: Vinary, obecní úřad, Nekoř, rozcestí U Lehků.
- `audit-step4.md`: Timed legs: 139; ok 85, EMPTY 50, MORE 0, FEWER 4; failing legs FIXABLE 39, IRREGULAR 15. EMPTY is the interval form: a slot with no real bus within 3 minutes. FEWER: rows whose other real trips belong to a second line.
- `audit-path.txt`: 3 slots whose real trip leaves the typed road (913 at 16:36 by Jakubovice, 924 by Knířov and to Luže, AS). `audit-branch.txt`: 1 leg with a branch (924, the 17:15 ends at Luže).
- `audit-passing.txt`: real trips more than 3 minutes from a slot, which an interval has by design.
- `audit-simplify.txt`: LIMIT 0. SWITCH 6: five through lines and the switching pair that saves a bus (963 + 960). STOPS: Nekoř, rozcestí U Lehků and Vinary, obecní úřad (coverage exceptions); it also names Cotkytle, odbočka Janoušov, which is on the row of 870 + 871 without a time (the check skips such rows), and the old broken spelling of Vysoké Mýto, náměstí Jablonského. LOST counts real trips more than 10 minutes from a slot: the interval form.
- `thin_both.py`: 910 between Opatov and Anenská Studánka is the Svitavsko half. With the gap set to 1 also: 907 by Rudoltice, 911, 970 and 972 at OEZ, 913 by Horní Třešňovec, 923 Libecina, Javorníček – kaple, 927 at Vinary, obecní úřad, 950 at Červená Voda, pila (954 stops there), 953 to the Králíky railway station, MHD by Letohradská: one trip each way, a second road between stops that keep their buses.
- `oneway_check.py`: 47 stretches, every one of these kinds: (1) the 910 by Luková of the Svitavsko page (Svitavy, Opatov, Anenská Studánka, Luková, Damníkov); (2) Letohrad, OEZ reached from other stops than the bus station (970 at 13:05 and 14:31, 972, 911; the stop itself has enough); (3) neighbouring stops that are no longer next to each other because the typed road calls at one more between them (Cotkytle by Janoušov, 902 by Žamberk, železniční přejezd, Popovec, Domoradice, Dolní Lipka, horní); (4) single trips by a second road, named on the cards: 913 at 15:59, 915, 923 at 13:53, 16:05 and 18:20, 924 at 14:30 and 17:15, 925 at 16:45 and 17:35, 927 by Vinary, obecní úřad, 870 at 15:10 by Žichlínek, 906 at 15:00 by the town railway stop, 905 at 17:02, 971 at 14:16, 922 at 13:45; (5) Třebařov, horní – Staré Město: nine real with the 14:21 of 860, eight typed.
- `village_check.py` over the four pages: no village of this page.
- `settle_check.py --min 1` over the four pages: 43 rows with trips of this page, no village thin. 24 are the 15:59 of 913 to Jablonné and the 17:41 by Horní Třešňovec, with 915 (three days a week): single trips that link places no other bus links (Dolní Čermná, Petrovice, Verměřovice, Horní Třešňovec with Jablonné, Mistrovice or each other); all these places keep every bus to Lanškroun and Letohrad. 6 are the 18:20 of 923 from Luže to Nové Hrady (one evening trip; 830 of Svitavsko runs the road in the afternoon). 3 the 18:18 of 980 from Dolní Morava on to Žamberk (change at Králíky). 3 the 14:21 of 860 (Třebařov – Lanškroun eight of nine). 2 the 17:36 and 17:38 of 907 by Rudoltice (911 and 910 + 870 serve Rudoltice). 5 the 14:30 of 924 by Lhůta, Knířov and Vanice, náves and the 16:45 of 925 by Svařeň: the typed way out is the road of the 12:30 and the 17:15; Lhůta has 923, Vanice, náves the way back.
- `double_check.py`: 904 + 907 with 911 between Dolní Dobrouč, Na Rychtě and Šejv. Both leave on their real minutes, 5 minutes apart there (911 at :08, 904 at :13); the check spreads the stops evenly.
- `spacing_check.py` with Svitavsko, Chrudimsko and Pardubicko: 860 Rychnov horní and 910 + 870 leave Moravská Třebová together (:40 and :39 in odd hours, really 13:40 and 13:35) for Lanškroun on two different roads; the wait is not longer than really (24 against 26 minutes). Rings (MHD, 962) and through lines were measured by hand: no road of three real buses or more waits longer than really, except the ones that lose one of their two roads (Sruby, střed; Hejnice, horní; Žampach, park) and Svitavy – Opatov, where the Svitavsko page has the rest.
- Every row has at most 8 times; the longest line has 99 stop entries.
