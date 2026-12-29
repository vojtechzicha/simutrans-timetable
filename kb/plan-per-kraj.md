# Plan: one set of sheets per kraj

Dry run of 11 Dec 2026, approved by the owner the same day with three pilots first. The three pilots (Benešovsko, Olomouc,
Svitavsko) were approved on 11 Dec 2026 ("approve, start doing the full republic"): the rollout runs by the order of work below. Nothing is built or published from it. Every line and train with its sheet:
working folder `pipeline/cr-plan/data/dry-run-lines.tsv` (scripts in `cr-plan/scripts`).

91 sheets, about 3,900 lines: 30 sheets are designed, one partly, 60 are new with about 2,600 lines to design.

## Rules
- **Region:** an okres or two neighbouring ones; Žďár nad Sázavou and Šumperk are split. A line goes by its licence. In kraje not
  designed yet, a line with 60 % of its stops in another okres goes there.
- **City:** own sheet from 15 lines, trams, trolleybuses and buses together. Counted: lines with 4 or more workday trips, one of them in
  the afternoon. This keeps school lines out; with them counted, Jablonec (14, or 18) and Česká Lípa (14, or 16) would be cities too.
  Praha, Brno and Ostrava have two sheets: rails, buses.
- **Regional buses on a city sheet:** only by the Prague rules (through, pooled, interleaved), decided when that sheet is designed.
- **Trains:** on the regional sheet, one card each. A local train goes where most of its stops are, a Prague S or R line to its outer end,
  a long-distance train to its end away from Praha, or to the region it mainly serves on the way (R8 Přerovsko, R9 Havlíčkobrodsko, R19 Svitavsko).
- **Through vehicles:** trains that split or join, buses that change number and buses that switch lines are always modelled, up to 255
  schedule entries a line.
- **Coaches:** the sheet of the end away from Praha. One that crosses the border is in when it has more than one stop in Czechia (owner, 11 Dec), customs points not counted.

## The page
- One look for every sheet, the PID one: sticky line bar, one card per line, search for vehicles.
- The line bar is grouped: trams, trolleybuses, town buses, regional buses, coaches, trains.
- Every card says **built**, **changed** or **not built**, read from the register.
- A train card has two parts when the save has only some of its track: **Full line** (the real train, end to end) and **Built part**
  (the values for the track there is now). Its state is full, partly built or not built.
- The home page is a list of kraje with their sheets, and how much of each is built.

## The sheets
"Built" counts the cards ticked in the game. Train counts for new sheets are rough.


### Praha: 2 sheets

Published 18 Dec 2026 as per-kraj pages with their own built marks; the old sheets are retired (see `data/catalog.json`).

| Sheet | Lines | of them coaches | Trains | Cards now | Built | State |
|---|---:|---:|---:|---:|---|---|
| Praha: trams, trolleybuses, metro, ferries | 34 | – | 1 | 34 | 34 | designed |
| Praha: buses | 175 | – | 0 | 175 | 174 | designed |

### Středočeský: 12 sheets

Published 18 Dec 2026 as per-kraj pages (Mladá Boleslav new, its buses from the 17 Dec records); 589 and 649 are typed as legs of
389 Hořešovice and 631 u lípy and have no pointer card until the plan is regenerated.

| Sheet | Lines | of them coaches | Trains | Cards now | Built | State |
|---|---:|---:|---:|---:|---|---|
| Benešovsko | 63 | – | 10 | 73 | 68 | designed |
| Berounsko · Rakovnicko | 48 | – | 10 | 58 | 10 | designed |
| Kladensko | 47 | – | 6 | 52 | 5 | designed |
| Kolínsko | 32 | – | 8 | 40 | 4 | designed |
| Kutnohorsko | 33 | – | 6 | 38 | 5 | designed |
| Mělnicko | 36 | – | 6 | 42 | 6 | designed |
| Mladoboleslavsko | 45 | – | 5 | 48 | 3 | designed |
| Nymbursko | 31 | – | 3 | 32 | 1 | designed |
| Praha-východ | 50 | – | 2 | 52 | 1 | designed |
| Praha-západ | 36 | – | 4 | 40 | 18 | designed |
| Příbramsko | 58 | – | 3 | 61 | 3 | designed |
| Mladá Boleslav (city) | 21 | 0 | 0 | 0 | – | new |

### Jihočeský: 9 sheets
Published 28 Dec 2026 (České Budějovice) and 29 Dec 2026 (the other eight): a designer, an independent review and a confirmation per page and for the trains, the kraj-wide checks (`audit/kraj_check.py` and the checks in `registers/JHC/`), two last readers of the finished pages. Service day Tue 12 Jan 2027 from the export of 25 Dec. Files: `registers/JHC/` in the working folder.
511 of 567 vehicles were seen on their own line (live map of 28 and 29 Dec, a school holiday; the city also from its register of 15 Dec). The others are free buses of the same operator, first of the same garage (`registers/JHC/roster.py`). None is on two lines, other kraje included.

| Sheet | Cards | Simutrans lines (buses) | Vehicles | State |
|---|---:|---:|---|---|
| České Budějovice (city) | 20 | 28 | 95 vehicles, 94 seen on their line | published |
| Tábor (city) | 16 | 22 | 29 buses, 25 seen on their line | published |
| Českobudějovicko | 70 | 62 | 105 buses, 98 seen on their line; 13 coaches | published |
| Českokrumlovsko | 35 | 32 | 47 buses, 41 seen on their line; 6 coaches | published |
| Jindřichohradecko | 51 | 59 | 79 buses, 75 seen on their line; 1 coach | published |
| Písecko | 44 | 50 | 57 buses, 46 seen on their line | published |
| Prachaticko | 43 | 41 | 53 buses, 40 seen on their line; 4 coaches | published |
| Strakonicko | 42 | 44 | 52 buses, 46 seen on their line | published |
| Táborsko | 36 | 40 | 50 buses, 46 seen on their line | published |

- Coaches: 14 cards (`kraj/jhc_coaches.py`, second reading `registers/JHC/coach_check.py`). Four have recorded coaches whose type is not known; the other ten have a chosen white coach, because nobody has read their records.
- Trains stay on `local-rail/jr27_jhc.py` and its parts; S1, S2, S23, R17, Ex7 and R26 have built parts.
- Still open: a type for the two StiBus lines (148, 930); newer sightings after the January recordings.

### Plzeňský: 6 sheets
Published 28 Dec 2026: a designer, an independent review and a confirmation by a fresh reader per page and for the trains, the kraj-wide checks, two last readers of the finished pages, every typed value read back from the HTML. Service day Tue 12 Jan 2027 from the export of 22 Dec with the changes of 4 January; the city from PMDP's own feed. Files: `registers/PLK/` in the working folder.

| Sheet | Cards | Simutrans lines | Vehicles | Built | State |
|---|---:|---:|---|---|---|
| Plzeň (city) | 47 | 55 | 42 trams, 66 trolleybuses, 75 buses, 176 of the 183 recorded on their line; 12 coaches | – | published |
| Plzeň-sever · Rokycansko | 72 | 94 | 109 buses, 81 seen on their line; 2 coaches; 8 train cards | P21 Mirošov (no train) | published |
| Plzeň-jih | 51 | 55 | 61 buses, 50 seen on their line; 8 train cards | – | published |
| Domažlicko | 43 | 47 | 52 buses, 43 seen on their line; 5 train cards | Ex36 | published |
| Klatovsko | 62 | 73 | 85 buses, 59 seen on their line; 4 coaches; 5 train cards | R16 to Klatovy | published |
| Tachovsko | 39 | 53 | 59 buses, 45 seen on their line; 3 train cards | – | published |

- **Vehicles are map numbers, not plates**, on the five regional pages: the region's live map gives each bus a number and a type. 53 buses are chosen from the known fleet, 33 are extra, 10 have no known type (Klatovy, Tachov, 055 and 066).
- Still open: the school-day recording of 4 January 2027; whether 18 coaches to Ukraine and Romania still run (named under Left out); the replacement timetable of the railway Plzeň – Nýřany from 18 January.

### Karlovarský: 4 sheets
Published 28 Dec 2026: a designer, an independent review and a confirmation by a fresh reader per page and for the trains, the kraj-wide checks, two last readers of the finished pages, every typed value read back from the HTML. Service day Tue 12 Jan 2027 from the export of 25 Dec. Files: `registers/KVK/` in the working folder.

| Sheet | Cards | Simutrans lines (buses) | Vehicles | Built | State |
|---|---:|---:|---|---|---|
| Karlovy Vary (city) | 18 | 23 | 33 buses, 13 on record on their line | – | published |
| Karlovarsko | 43 | 57 | 64 buses | R15 to Chomutov, coach Praha – Chomutov | published |
| Chebsko | 40 | 50 | 54 buses, 5 trolleybuses, 4 of no known type | Ex6 to Rokycany | published |
| Sokolovsko | 32 | 42 | 53 buses, 2 of no known type | – | published |

- **No live map shows vehicles.** Types come from the operators' fleets, the small-bus marks in the timetable, the press and, for the city, the vehicle register. No type is known for Aš, two buses of Mariánské Lázně and line 304.
- Built parts of R15, Ex6 and the coach to Chomutov stay on their sheets; the cards here are the full lines.
- Still open: newer register records; the dates of 2027 in `workflow.md`.

### Ústecký: 7 sheets
Published 28 Dec 2026: designed 22–28 Dec from the real timetable with a designer, an independent review and a check of every fix per page and for the trains, the kraj-wide checks, three last readers of the finished pages, every typed value read back from the HTML. Service day Tue 12 Jan 2027 from the export of 22 Dec (bus 23 of Litvínov from the one of 25 Dec). Files: `registers/ULK/` in the working folder; handover `registers/_coordinate/resume/IDZK-DUK.md`.

| Sheet | Cards | of them trains | Simutrans lines (roads) | Vehicles | recorded on their line | Trains built | State |
|---|---:|---:|---:|---:|---:|---|---|
| Ústí nad Labem (city) | 20 | – | 26 | 85 | 52 | – | published |
| Most · Litvínov (city) | 22 | – | 29 | 59 | 0 | – | published |
| Chomutov · Jirkov (city) | 17 | – | 18 | 29 | 0 | – | published |
| Děčínsko · Ústecko | 48 | 6 | 49 | 98 | 94 | R20, Ex5 | published |
| Litoměřicko | 52 | 8 | 50 | 71 | 53 | R23, S32, U32 Štětí, U21 | published |
| Lounsko · Chomutovsko | 66 | 7 | 77 | 102 | 78 | U12 to Most, U13, U14 | published |
| Teplicko · Mostecko | 47 | 7 | 47 | 103 | 57 | – | published |

- **Vehicles:** plates and fleet numbers of the live maps of 22 and 23 Dec, types from the region's own vehicle list and open fleet lists (`registers/ULK/2026-12-22/fleet_open.md`). No source shows the vehicles of Chomutov, Teplice town and Most · Litvínov: chosen.
- Still open: S32 and U32 Štětí with RegioJet 650 instead of the ČD sets (the owner's answer); the recordings of 4 and 12 January; more trains than U1 and U51 on Ústí nad Labem západ – Most need the second track; coach 141100 Praha – Karlovy Vary by Chomutov (no page yet).

### Liberecký: 5 sheets
Published 28 Dec 2026, whole kraj in one day: designer, independent review and confirmation per page and for the trains, the kraj-wide checks (`audit/share_check.py`, `village_check.py`, `registers/LBK/settle_check.py`, `far_check.py`, `places_check.py`) and two fresh readers over the finished pages.
200 of the 396 vehicles were seen on their own line (IDOL live map of 28 Dec from 11:15, a school holiday; three coaches: vehicle records), the others are real buses of the operator that suit the line (`registers/LBK/roster.py`, `tools/vehicle_check.py`); none is on two lines, other kraje included. The city's vehicles are all chosen: no source says which runs where (`roster_city.py`).

| Sheet | Cards | Simutrans lines | Vehicles | Built | State |
|---|---:|---:|---|---|---|
| Liberec (city) | 29 | 40 | 19 trams, 69 buses | – | published |
| Liberecko · Frýdlantsko | 47 | 56 | 79 buses (7 of them foreign coaches) | – | published |
| Jablonecko | 41 | 50 | 69 buses | R21 to Turnov is a built part | published |
| Českolipsko | 51 | 62 | 84 buses | R22, L4, L2: built parts | published |
| Semilsko | 45 | 52 | 76 buses | – | published |

- Borders: ODIS, KHK has 370, 551, 513, 530, 535, 975, 406, 102, 457, V50, L5 and R14 Pardubice – Liberec; Mladoboleslavsko 345, 427, 700, 720 – 722, 730, 733, 405; Mělnicko 400, 410; the Ústecký kraj 402, 423, 633, 682. L2, L3, L4, L7 and R22 are here.

### Královéhradecký: 5 sheets
Published 22 Dec 2026 on the rules of that day: designer, independent review and two confirmations per page and for the trains, the kraj-wide checks, two last readers (sentences; every value recomputed). Service day Tue 12 Jan 2027 from the export of 22 Dec. Brief, rulings and reports: `registers/HKK/`.

| Sheet | Cards | Simutrans lines | Vehicles | Built | State |
|---|---:|---:|---|---|---|
| Hradec Králové (city) | 24 | 35 | 22 trolleybuses, 52 buses; 41 of the 74 seen on their line | – | published |
| Hradecko · Jičínsko | 55 | 59 | 83 buses, 55 recorded on their line; 10 train cards | 020, 031 Jaroměř, 031 Os, V41 | published |
| Náchodsko | 41 | 54 | 72 buses, 38 recorded on their line; 5 train cards | – | published |
| Rychnovsko | 44 | 61 | 79 buses, 50 recorded on their line; 6 train cards | – | published |
| Trutnovsko | 56 | 63 | 82 buses and 6 weekend coaches, 36 recorded on their line; 9 train cards | R10 (three cards), R14, 032 | published |

- **Vehicles are types, not plates** on the four regional pages: the vehicle register closed with a browser check after 73 of 258 licences (`registers/HKK/2026-12-22/raw_records.json`). `registers/HKK/roster_types.py` hands out each operator's fleet of October 2026 (counts in the pakset's `family.yaml`), no type more often than the operator has it. When the register can be read: `merge.py`, `roster.py`, delete `registers/HKK/TYPES_ONLY`.
- Still open: six coaches whose card waits for a record (000115, 000123, 000190, 000464; 169221, 790803); the city's afternoon log of 23 Dec (vehicles, and whether 10 + 11 share buses); L3 Liberec – Jaroměř has no page yet (Liberecký kraj).

### Pardubický: 5 sheets
First published 12 Dec 2026; redone 22 Dec 2026 on the rules of that day (plain intervals, never thinner per stretch and direction, run-ons, real vehicles): designer, independent review and confirmation per page and for the trains, then the kraj-wide checks. 262 of the 281 regional and town buses were recorded on their own line in the last months; none is on two lines (`registers/PAK/roster.py`).

| Sheet | Cards | Simutrans lines | Vehicles | Built | State |
|---|---:|---:|---|---|---|
| Pardubice (city) | 44 | 44 | 84 trolleybuses and buses, 71 of them recorded on 15 Dec | 0 | published |
| Pardubicko | 38 | 47 | 60 buses, 60 of them recorded on their line; 5 train cards | 010 and both 031 | published |
| Chrudimsko | 43 | 57 | 69 buses, 67 of them recorded on their line; 2 train cards | 238 | published |
| Svitavsko | 52 | 58 | 71 buses, 62 of them recorded on their line; 8 train cards | – | published |
| Orlickoústecko | 49 | 58 | 81 buses, 73 of them recorded on their line; 6 train cards | – | published |

- Lines over the border of the kraj: 600, 601 and 650 to Hradec Králové, 602 to Dobřenice, 607 to Chlumec nad Cidlinou. 910 stands on two pages, each with its own road: Svitavsko, and Orlickoústecko (with 870).
- Coaches 000174, 680075 and 721852 have cards; 000324 has no record at all and is left out; 000296 (last seen July 2025) too.

### Vysočina: 7 sheets
Published 28 Dec 2026, whole kraj in one go: designer, independent review and confirmation per page and for the trains, the kraj-wide checks (`audit/share_check.py`, `registers/PLK/settle_check.py`, `far_check.py`, `registers/VYS/places_check.py`) and two fresh readers over the finished pages.
355 of the 465 vehicles were seen on their own line on the live map of 22 and 23 Dec (three coaches: vehicle records); none is on two lines, other kraje included (`registers/VYS/roster.py`). The town fleets are chosen by number (`registers/VYS/town_build.py`). The old sheet MHD Pelhřimov left the site, its five built marks moved over.

| Sheet | Cards | Simutrans lines | Vehicles | Built | State |
|---|---:|---:|---|---|---|
| Jihlava (city) | 16 | 21 | 28 trolleybuses, 11 buses | – | published |
| Jihlavsko | 43 | 50 | 77 buses | 225 reads its card from Trains: PID | published |
| Havlíčkobrodsko | 65 | 71 | 80 buses | R9 cards read theirs from Trains: long distance, 212 from Trains: PID | published |
| Pelhřimovsko | 42 | 55 | 70 buses | 1 – 4, 350410 | published |
| Třebíčsko | 47 | 63 | 89 buses | – | published |
| Žďársko | 41 | 52 | 67 buses | – | published |
| Velkomeziříčsko · Bystřicko | 28 | 40 | 43 buses | – | published |

- **Coach 172101** (101 Praha – Třebíč) goes to Třebíčsko: the plan had it with Brno: buses, but it has no stop in Brno before 1 July 2027 (from then one coach a day each way Praha – Brno).
- 401, 406, 865 – 867 stay on Benešovsko, 471 is on Jihlavsko (joined with 470 and 472), the shuttle 256 Žďár – Nové Město is part of S31 on Brno-venkov, whose card Žďársko shows too (`page_card` in the page spec; the mark is read from Brno-venkov). 225 is a card of Trains: PID shown on Jihlavsko.
- Lines round Dačice, Slavonice, Jemnice, Pacov and Černovice that belong to the Jihočeský kraj have no card yet: some villages have no bus until that kraj is done (named under Left out).

### Jihomoravský: 7 sheets
Published 19 Dec 2026; the four old Brno sheets left the site (catalog `retired`, `supersededBy`), the 11 built tram marks moved over. Reviewed 22 Dec 2026: simplified cards, every line at
its real frequency, coaches added, real vehicles (624 of the 680 regional buses and coaches are recorded on their line; the same night 38 places with a bus one way only were closed: 20 new lines, 37 corrected). None of it is built yet: the save of 22 Dec has only older lines (600…, no timetable, 15 buses on eleven of them), listed on each page under "In the game".

| Sheet | Cards | Simutrans lines | Vehicles | Built | State |
|---|---:|---:|---:|---|---|
| Brno: trams, trolleybuses | 24 | 24 | 150 trams, 79 trolleybuses + 1 bus | 11 (nothing to type) | published |
| Brno: buses | 64 | 62 | 172 buses, 43 coaches | 0 | reviewed |
| Blanensko · Boskovicko | 46 | 90 | 128 buses; 5 train cards | – | reviewed |
| Brno-venkov | 70 | 102 | 172 buses, 3 coaches; 15 train cards | 0 | reviewed |
| Břeclavsko · Hodonínsko | 70 | 106 | 170 buses; 11 train cards | 0 | reviewed |
| Vyškovsko | 35 | 62 | 87 buses; 2 train cards | – | reviewed |
| Znojemsko | 40 | 77 | 118 buses, 2 coaches; 2 train cards | – | reviewed |

### Olomoucký: 6 sheets
Published 22 Dec 2026, whole kraj in one go: designer, independent review and confirmation per page and for the trains, then two fresh readers over all six pages, one for the texts, one for values, buses and trains.
350 of the 403 buses on the five regional pages were recorded on their own line; none is on two lines, other kraje included (`registers/OLK/roster.py`). The two old Olomouc sheets left the site.

| Sheet | Cards | Simutrans lines | Vehicles | Built | State |
|---|---:|---:|---|---|---|
| Olomouc (city) | 25 | 26 | 26 trams, 51 buses | 0 | published |
| Olomoucko | 64 | 81 | 100 buses, 8 of them coaches; 10 train cards | parts of M2 and M41 | published |
| Prostějovsko | 52 | 67 | 87 buses, 2 of them coaches; 2 train cards | – | published |
| Přerovsko | 56 | 74 | 84 buses, 3 of them coaches; 4 train cards | R8 reads its card from Trains: long distance | published |
| Šumpersko · Jesenicko | 46 | 58 | 74 buses, 8 of them coaches; 6 train cards | – | published |
| Zábřežsko · Mohelnicko | 36 | 49 | 58 buses; 3 train cards | part of R12 Jeseník | published |

- The save has about 100 old bus lines of this kraj, none with a timetable: each page lists its own under "In the game", to delete when the new cards are built.
- M2 is two lines, split at Přerov (M2 on Olomoucko, M2 Vyškov on Přerovsko). M5 is a circuit every 240 (owner, 22 Dec 2026): one round to Moravský Beroun, three to Hrubá Voda, three trains; the owner's Os310/3 and Os310/4 stay empty as a backup.
- 721308 is on Olomoucko as 308 Zlín (the rest of 308 is on Brno: buses), 940831 too. 000015 and 000277 (Ukraine coaches that sell Czech seats) are left out: no coach is recorded on them.
- MHD Hranice: the licences end on 31 December 2026 and no newer timetable was out on 22 December.

### Zlínský: 5 sheets
Published 22 Dec 2026, whole kraj in one go: designer, independent review and confirmation per page and for the trains, a kraj-wide check (`audit/kraj_check.py`, `village_check.py`, `spacing_check.py`, `double_check.py`) and one fresh reader over
all five pages. 403 of the 461 trolleybuses and buses were recorded or seen on their own line; none is on two lines (`registers/ZLK/roster.py`).

| Sheet | Cards | Simutrans lines | Vehicles | Built | State |
|---|---:|---:|---|---|---|
| Zlín · Otrokovice (city) | 25 | 29 | 52 trolleybuses, 26 buses | – | published |
| Zlínsko | 58 | 77 | 117 buses, 25 of them coaches; 1 train card | – | published |
| Kroměřížsko | 41 | 59 | 75 buses, 1 of them a coach; 3 train cards | – | published |
| Uherskohradišťsko | 56 | 66 | 87 buses, 4 of them coaches; 8 train cards | R18 and R18 Luhačovice | published |
| Vsetínsko · Valašsko | 61 | 79 | 104 buses; 8 train cards | Ex2 cards read theirs from Trains: long distance | published |

- **380 + 811** (Brno – Kroměříž – Zlín – Vsetín) stands on Zlínsko with its four coaches (7Z9 6869, 4Z3 1951, 4Z3 1950, 2Z6 1844); Brno: buses points there (version 5).
- Licences shared with Olomoucký: the 940s, 950 and 931 – 933 (each kraj types its own licence), 308 and coach 940831 on Olomoucko.

### Moravskoslezský: 11 sheets
Published 22 Dec 2026, whole kraj in one go: designer, independent review and confirmation per page, then a kraj-wide check of 10,011 trips and 2,800 stops (`registers/MSK/kraj_check.py`,
`audit/village_check.py`: no village thin) and one fresh reader over all eleven pages; versions 2 and 3 the same evening (shared roads, the reader's findings, run-ons by the owner's guideline, coaches). 743 of the 792 regional and town buses were seen on their own line; none is on two lines. The Ostrava, Havířov and five ODIS sheets and Trains ODIS left
the site; 77 built marks moved over, 38 with something to type.

| Sheet | Cards | Simutrans lines | Vehicles | Built | State |
|---|---:|---:|---:|---|---|
| Ostrava: trams, trolleybuses | 22 | 22 | 94 trams, 46 trolleybuses | 22 (9 to type) | published |
| Ostrava: buses | 48 | 65 | 184 buses, 3 coaches | 47 (21 to type) | published |
| Havířov (city) | 17 | 25 | 53 buses | 0 | published |
| Frýdek-Místek (city) | 16 | 22 | 42 buses | 0 | published |
| Třinec (city) | 16 | 24 | 30 buses | 0 | published |
| Opava (city) | 16 | 20 | 41 buses and trolleybuses | 0 | published |
| Karvinsko · Orlovsko · Havířovsko | 92 | 120 | 152 buses, 41 coaches on 16 lines; 13 train cards | 6 without times in the save | published |
| Frýdecko · Těšínsko | 68 | 89 | 131 buses; 6 train cards | 2 without times in the save | published |
| Novojičínsko | 82 | 107 | 144 buses; 9 train cards | – | published |
| Opavsko · Hlučínsko | 52 | 79 | 114 buses, 6 replacement buses for trains; 8 train cards | 075, 290, 292 not recorded | published |
| Bruntálsko | 51 | 72 | 85 buses; 7 train cards | – | published |

## Outside 35–60 lines
55 of the 67 regional sheets have 35–60 lines (33 have 40–50). The other twelve stay as they are for now:
- Designed already, so a new cut only moves cards: Benešovsko 63, Novojičínsko 63, Kolínsko 32, Kutnohorsko 33, Nymbursko 31.
- Large: Plzeň-sever · Rokycansko 67, Českobudějovicko 64. They shrink when Plzeň and České Budějovice take their regional lines.
- Small, with no small neighbour in the kraj: Sokolovsko 30, Velkomeziříčsko · Bystřicko 30, Zábřežsko · Mohelnicko 31, Vyškovsko 33,
  Pardubicko 34.

## What was checked
- All 1,407 existing cards have one new sheet. Of 456 built marks, only Prague bus 376 has no card, and its card was gone before.
- 8,551 of the 8,553 trains of an ordinary workday have a sheet (the other two are Praha-Radotín – Praha-Smíchov). Ten numbered regional
  lines sit in another kraj than the one that orders them; all ten cross the border.
- No licence is on two sheets.
- On the Moravian-Silesian sheets 82 timetable lines have no card. 70 are named somewhere on those sheets, mostly as not modelled (not read one by
  one); 12 are not named at all, eight of them in Ostrava. To look at when those sheets move.

## Known gaps
- About 220 lines have no timetable from 13 Dec in the national export of 9 Dec (Brno city, Jindřichův Hradec, part of Liberec). The old
  one was counted; design them from a newer export.
- Vehicles: live maps are known for PID, ODIS and Vysočina. The other kraje were not looked into yet, and the vehicle records site
  refuses scripts. New liveries need objects from the fleet desk.
- The 14–17 Dec vehicle poll and the 18 and 21 Dec changes write to the PID and Prague sheets, so those move after 21 Dec.

## Order of work
1. Three pilots for approval, one per type: **Benešovsko** (regional, mostly built: town buses, 10 trains), **Olomouc** (city),
   **Svitavsko** (new region with no vehicle source known: town buses, a coach, trains built only in part).
2. The kraj home page.
3. The designed sheets move to the new structure, built marks included.
4. New sheets, one kraj at a time. Pardubický kraj done 12 Dec 2026 and redone 22 Dec 2026 (Pardubice, Pardubicko, Chrudimsko, Svitavsko, Orlickoústecko).
   Decisions made while designing win over the counts: `TRAIN_SHEET` / `LINE_SHEET` in `cr-plan/scripts/07_structure.py`.
   Each kraj: a designer, a verifier per sheet, then a cross-verifier per kraj (a line on two sheets, a stop on none,
   a bus used twice, trains at the kraj border) and one at the end for the whole country.

