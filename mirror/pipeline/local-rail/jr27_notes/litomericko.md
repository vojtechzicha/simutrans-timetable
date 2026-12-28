### JR2027: Ústecký kraj trains, shared part and Litoměřicko (jr27_litomericko.py, 23 Dec 2026, review worked in 28 Dec)

`jr27_litomericko.py` holds the shared part of the four pages Litoměřicko, Lounsko · Chomutovsko, Teplicko · Mostecko, Děčínsko · Ústecko (copied from jr27_plk.py of 22 Dec 2026, nothing imported from it), and the cards of Litoměřicko.
JR2027, Mon–Fri 11–15 Jan 2027; the save of 28 Dec 2026, read from `full_export.json`. Since 22 Dec the owner has renumbered the tracks at Ústí nad Labem hl. n. (platform/track: 1/7, 2/5, 2/3, 3/1, 3/2, 1A/9 were 9, 5, 3, 1, 2 and the short 1) and at stations on the main line that no list here names.

**Build** (from `pipeline/local-rail`): `python3 jr27_<page>.py --write` writes `kraj/data/<page>_rail.json` in full (sections, changes, gone); without it only the checks. `--changes` prints the lists, `jr27_litomericko.py --inventory` every train of the kraj with its decision,
`jr27_litomericko.py --existing` the published cards of the kraj against the save.

#### Who has which trains
969 trains of Tuesday 12 January 2027 stop in the kraj: 965 that run on all five workdays, and four that the shared loader leaves out because their number doesn't run on every day (`tuesday()`): R 1099 (Monday to Thursday), Os 1481 and Os 6881 (Tuesday to Friday), night train 453 (Tuesday, Thursday, Saturday). `check_kraj()` stops on an undecided one and on one decided twice. A train is on a card here, on Trains: PID or Trains: long distance, left out with a reason, a pointer (`POINT`: L2, L4, L7, R22, R14 Liberec – Ústí with the Liberecký kraj, the trains to Karlovy Vary and Cheb with the Karlovarský,
P4 on Plzeň-sever), or `PENDING` (still to be designed; empty when the pages are done). Borders: `registers/ULK/borders.tsv`. Closures: `registers/ULK/2026-12-22/works.md`.

#### The published cards of the kraj against the save and reality (23 Dec 2026)
- **Trains per stretch, 12:00 – 20:00:** all as many as in reality or more, but Ústí nad Labem západ – Litoměřice město: 11 there, 10 back in reality, 8 typed (S32 and U32 Štětí). The missing ones are U32 trains only to Litoměřice (Ústí západ 13:38, 15:38, 17:38; Litoměřice 14:11, 16:11). They get a card.
- **Carriers:** S32 and U32 are RegioJet since 13 Dec 2026 (code 3246 in JR2027, ČD 1154 in JR2026). Their cards and the game have ČD sets.
- **U12 in the save:** entry 35, Louny towards Most, has no time and a minimum load of 100 % (card: every 60, offset 22). It was so on 2 Dec too. The four trains run all the same. Solopysky is not built.
- **S57 and the second unit of S4 Ústí** are as on their cards (lines 2188 and 2648, compared 28 Dec).
- **Small differences** between card and save (minutes): U14 Jirkov 62 / 61; U21 2 / 3 and 35 / 34; S32 Mělník 4 / 3; U32 Štětí 64 / 65. U22 and S4 are as on the card since the save of 28 Dec.
- **Sebuzín:** the cards are right, the save isn't. 12:00 – 20:00 two of four S32 to Ústí stop there (13:40, 17:40), no S32 to Lysá, two of the three trains of the U32 minute from Ústí (15:15, 17:15) and no U32 back. So the stop towards Ústí moves from U32 Štětí to S32 (`MOVED_CHANGES`).
- U1: Os130/1 is a placeholder without times (minimum load 100 %, no trains). R20, Ex5, R15, R23, U13, S40 Louny: as on the card.
- Carrier codes: 1154 ČD, 3246 RegioJet, 3752 RegioJet ÚK, 3736 Die Länderbahn, 3559 AŽD, 3288 GW Train Regio, 3189 ARRIVA.
- The track Ústí nad Labem západ – Most is laid in the save, without a station between; Lovosice – Louny is not.

#### Cards of Litoměřicko (step 2, 23 Dec 2026)
| Card | Every | Round | Trains | Your save |
|---|---|---|---|---|
| U10 Litoměřice horní nádraží – Most | 120 | 4 h | 2 | Os113/1 (2545) ends at Bělušice: nothing to type |
| U10 Třebívlice | 120 | 2 h | 1 | not built |
| U11 Postoloprty – Česká Lípa / Úštěk | 120 each | 12 h | 6 | not built |
| U11 (built part) Postoloprty – Louny | 60 | 1 h | 1 | new line |
| U32 Litoměřice, Ústí nad Labem západ – Litoměřice město | 120 | 2 h | 1 | new line, all built |

- **U11 is one circuit** of the two branches: 26 min at Postoloprty joins each train to the other branch. Two lines need 4 + 3 trains. All formations read are ČD 841.2.
- **U11 at Postoloprty** has track 2: track 1 is a track without a platform for passengers. U13 has 3, U52 has 4 and 3. At Březno u Postoloprt it has track 2 towards Louny and 1 back, as the owner's signs there say.
- **U11 and U52** cross at Čížkovice (S:43, L:10) and at Radonice nad Ohří (L:10, S:46), where neither stops: Radonice needs two tracks.
- **U10 has no built part:** only Most – Bělušice is built, and Bělušice is a request stop.
- **U54 has no card:** one pair between 12:00 and 20:00 (Ústí 12:42, Lovosice 13:04), the rest before 7:00 and after 21:00. Os090/1 stays without trains.
- **S32 and U32 Štětí:** ČD 162 / 362 with three coaches (250 seats) out, one RegioJet 650 (142 seats) in, and Sebuzín. Lists in `MOVED_CHANGES`.
- **U32 Litoměřice has RegioJet 654:** RegioJet ÚK (3752) runs it, as U5, U13 and U16, whose known units are 654; S32 and U32 Štětí are RegioJet's (3246, 650). No page names the type of this train itself.
- **The small differences** of the published cards above (1 to 5 minutes) are on no list: going by the minutes, no connection gets better.
- Closure on a card: U11 (6 August – 3 November 2027).
- **Lists:** `changes` in the JSON holds only what can be typed. A line that isn't built says so on its card. `<id>` and `<id>-built` become one card on the page (Built part and Full line).
- **Real workday trains** of a built part: the trains of the full card that stop at both ends of the part, the whole day, with the time at the station the list names (`part_of`, `at_station()`).
