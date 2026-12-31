### JR2027: Břeclavsko · Hodonínsko trains (jr27_breclavsko-hodoninsko.py, 18 Dec 2026)

Sheet Břeclavsko · Hodonínsko, okresy Břeclav and Hodonín (Jihomoravský kraj). JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. Save export of
2 Dec 2026. Built like Svitavsko. Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/breclavsko-hodoninsko_rail.json python3
jr27_breclavsko-hodoninsko.py`. Not registered in `jr27_parts/`. Line names: CIS service 60NN = IDS JMK line S NN, as the save labels them.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| S8 (l8) | Břeclav – Valtice – Mikulov – Hrušovany nad Jevišovkou – Znojmo | 60 | 3 h | 3 | Os 4520 / 4521 | not built |
| S9 (l9) | Přerov – Hulín – Otrokovice – Staré Město – Hodonín – Břeclav | 60 | 4 h | 4 | Os 4214 / 4215 | Os330/1 (1148), 4 trains |
| S51 (l51) | Břeclav – Zaječí – Šakvice | 120 | 2 h | 1 | Os 14618 / 14619 | Os252/1 (1889), timetable, 0 trains |
| S52 (l52) | Zaječí – Velké Pavlovice – Kobylí na Moravě | 60 | 1 h | 1 | Os 14519 / 14520 | not built (Zaječí only) |
| S61 (l61) | Bzenec – Moravský Písek | 120 + Also at | 2 h | 1 | Os 24139 / 24140 and 3 more each way | Os342 (1906), 1 train |
| S91 Myjava (l91m) | Hodonín – Strážnice – Veselí nad Moravou – Velká nad Veličkou – Myjava | 120 | 4 h | 2 | Os 2715 / 2716 | part: Hodonín – Veselí (Os343/1) |
| S91 Myjava, Built part (l91m-built) | Hodonín – Veselí nad Moravou | 120 | 2 h | (1) | 2715 / 2716 cut | new line |
| S91 Velká (l91v) | Hodonín – Veselí nad Moravou – Velká nad Veličkou | 120 | 4 h | 2 | Os 2721 / 2718 | part, as above |
| S91 Velká, Built part (l91v-built) | Hodonín – Veselí nad Moravou | 120 | 2 h | (1) | 2721 / 2718 cut | Os343/1 (1909), no timetable |
| R13 Staré Město (l13s) | Brno hl. n. – Šakvice – Břeclav – Hodonín – Staré Město u Uherského Hradiště | 120 | 4 h | 2 | R 823 / 822 | Sp330/1 (708), 2 trains |
| ÖBB Hohenau (lhoh) | Břeclav – Bernhardsthal – Rabensburg – Hohenau | 60 | 2 h | 2 | 22347 / 22336 | not built |

Built parts use the same vehicles as their full line. Total 18 vehicles.
**Moving here as they are:** Ex4 Kraków, Ex4 Warszawa (Trains long distance: ld-ex4-krakow, ld-ex4-warszawa; not built) and **LE** (le-bratislava,
**built**; plan correction from Brno-venkov: LE stops in the kraj only at Hodonín and Břeclav).

#### Check of 19 Dec 2026 (vagonweb řazení 2027, owner's decisions of 19 Dec 2026)
All cards stay as they are. Confirmed on vagonweb 2027: S51 (one JMK 550 shuttling, 14613 → … → 14617), S61 (one ČD 810), R13 Staré Město
(ČD 660 InterPanter; R trains show no unit links, the 7-min turn at Staré Město is a timetable fit). No 2027 page yet for S8, S9, S91, S52 (and
S82 on Znojemsko): they rest on timetable fits (S9: ČD 640 in 2026); recheck when the pages appear. The IDS JMK GTFS through-trip blocks (S8 + S9,
S9 + S91, S52 + S91, R13 + S8 + S82, S6 ⇄ S61) are weekend or once-a-day runs: listed, not modelled. Vehicle lines on the cards updated.

#### The save, per card (not on any sheet: treated as built; change list on each card)
- **S9, Os330/1:** Staré Město u Uherského Hradiště towards Přerov 28 → 29. Nothing else; 4 trains = 4.
- **S51, Os252/1:** Břeclav 33 → 93 (the trains leave in even hours now, S:33); Šakvice 3 stays; trains 0 → 1.
- **S61, Os342:** Moravský Písek also at 51, 74, 111 → 52, 74, 111; Bzenec unchanged (1, also 39, 61, 95). The save's Moravský Písek has a broken
  bracket in its name ("[S9, R13, S61>"): mended in memory for the check.
- **S91 Velká Built part, Os343/1:** set Hodonín every 120 offset 17, Veselí nad Moravou offset 72; trains 0 → 1. The S91 Myjava Built part is a new line
  on the same stops. Os343/1 starts at a waypoint beyond Veselí (towards Velká): the track may go on, but no station there is in the save.
- **R13 Staré Město, Sp330/1:** set Šakvice towards Brno 65 (stop before Brno hl. n.); everything else unchanged (Brno L:36, Břeclav S:21 / L:44, Staré
  Město L:01, your sidings entry Brno - odstavné nádraží 25); 2 trains = 2.
- **Os330/2 [S9] Břeclav – Hodonín (1153):** empty placeholder: delete it (on the S9 card).
- **S8, S52, S91, ÖBB Hohenau:** each card lists the stations no save line calls at yet (Valtice … Znojmo, Velké Pavlovice … Kobylí, Blatnice … Velká nad
  Veličkou / Myjava, Bernhardsthal – Hohenau): they need building.

#### Design
- **S8:** Břeclav :41 (real :43 in even hours, 2 min approximate), Znojmo :59, real 5-min turn at Znojmo; crossings at Hrušovany nad Jevišovkou-Šanov
  (:25 – :29, timed both ways) and Mikulov na Moravě (the trains towards Břeclav wait 2 – 3 min, timed).
- **S9:** Přerov :34, Břeclav :35, every hour as the save. Hulín (13 / 12 min) and Staré Město (7 / 5 min) timed both ways. Approximate: Přerov 16:34
  really leaves 16:43 and ends at Staré Město, Břeclav 17:35 really ends at Hodonín (both real trains, shorter).
- **S51:** every 2 h Břeclav S:33, Šakvice L:03 (real 9-min turn); the extra Břeclav 13:36 / Šakvice 14:08 pair has no slot.
- **S52:** one unit every hour, Zaječí :06, Kobylí :33.
- **S61:** one unit, two trips an hour each way, as the save: Bzenec :01 and :39 / :35, Moravský Písek :14 and :52 / :51, typed as Offset and Also at.
- **S91:** from Hodonín :17 every hour, to Myjava in even hours and Velká nad Veličkou in odd hours; both reverse at Veselí nad Moravou (12 – 19 min,
  timed both ways). They cross at Sudoměřice nad Moravou. S91 Velká's card runs Os 2721 (Strážnice :42): the 13:17 (Os 2717) waits 4 min at Strážnice
  for the once-a-day Os 4173, so Strážnice is not timed. Myjava, Vrbovce, Brestovec (Slovakia) are not in the game.
- **R13 Staré Město:** the R13 trains Olomoucko leaves to this sheet (Brno – Staré Město / Hodonín, svc 13): Brno L:36, Staré Město L:01, reversing at
  Břeclav (7 / 9 min). Approximate: Brno 17:35 and 19:35 end at Hodonín in reality; Staré Město 13:01 and 19:01 have no real train.
- **ÖBB Hohenau:** ÖBB trains Wiener Neustadt – Wien – Hohenau – Břeclav; the data stops at Hohenau (the long-distance foreign end). Břeclav :29, Hohenau :15.
  At Břeclav the train in at :29 and the one out at :29 are different trains, so the line waits for the next :29: 2 trains (was 1). Needs Bernhardsthal, Rabensburg, Hohenau on the game's track to Wien.

#### Through vehicles, splits and joins (scan of JR2027)
- **Břeclav:** S9 from Přerov arrives :25 and ÖBB leaves :29 (and S8 :13 → Ex4 :15, Ex4 :40 → S8 :43): different carriers and units; connections.
- **Moravský Písek / Bzenec:** S61 shuttles turn on themselves (3 – 7 min). Moravský Písek 4:31 → 4:35 (S61 24101 → S9 4231): once, early.
- **Veselí nad Moravou:** S6 Kyjov shuttle :31 → S96 :34 (Uherskohradišťsko) and S91 / R18 at 6:57 / 7:00: connections of other sheets' lines.
- **Hodonín:** 20:03 → 20:07 (S9 4246 → 4266), once. Os 4531 (S8) runs Znojmo – Břeclav – Hodonín once a day: listed.
- No split or join found; no service change inside a train. CIS JŘ has no coupling notes.

#### Inventory: 503 workday trains stop in okres Břeclav or Hodonín
On this part's cards 232 (S8 29, S9 23, S51 22, S52 32, S61 56, S91 Myjava 12, S91 Velká 10, R13 Staré Město 8, ÖBB Hohenau 40); moving here 15 (Ex4 12,
LE 3, built); elsewhere 208 (S3 60, S6 / R56 57, Ex3 34 + 3, RJ 16, R13 Olomouc 16, S96 16, R18 2, EC Bad Schandau 2, Chałupki 2); not modelled 48.

#### Trains left out, and why
S9 short trains Hodonín ⇄ Břeclav (all stops on S9) and early / late Otrokovice, Hulín, Moravský Písek, Uherské Hradiště trains; S91 short and morning
trains; S8, S51, R13 early and late trains; Sp 834 / 835 Hodonín – Brno (once a day each way, svc 6013); S61 Moravský Písek – Veselí (once a day);
Ex 477 Břeclav – Kúty; EC 130 / 131 Warszawa – Budapest (once a day, the save's Ex4/3).

#### Border trains
- S9: Přerov (okres Přerov, Olomoucký kraj) and Hulín – Huštěnovice (Zlínský kraj); Zlínsko, Kroměřížsko, Slovácko, Přerovsko list it as this sheet's.
- R13 Staré Město ends in Staré Město u Uherského Hradiště (Zlínský kraj).
- S8 into okres Znojmo (Znojemsko lists it here). S91 into Slovakia (Myjava). ÖBB into Austria (Hohenau).

#### Plan corrections
- LE (le-bratislava) belongs here, not on Brno-venkov.
- R13 Brno – Staré Město / Hodonín (svc 13, keyed to Olomoucko): here, as Olomoucko's notes say.

#### Checks (RAIL_YEAR=2027)
- `check_track.py jr27_breclavsko-hodoninsko`: 143 game runs 12 – 21 h, 0 flags.
- `check_followers.py … all`: S9 Staré Město towards Přerov (:29) has R18 7 min behind; nothing closer at a timed entry.
- `jr27_audit.py`: built parts' SPLITs (expected), expected JOINs (ÖBB turns at Břeclav in 0 min, real).
- Schedule entries: at most 46 a line (S9), under 256.

#### Works
Not checked (no browser here). To check: ČD notices for 246, 248, 330, 340, 343; ÖBB for Hohenau; ŽSR for Myjava.

#### Vehicles to look up (vagonweb)
S8 Os 4520 / 4521; S9 Os 4214 / 4215; S51 Os 14618 / 14619; S52 Os 14519 / 14520; S61 Os 24139 / 24140; S91 Os 2715 / 2716, 2717 / 2718;
R13 823 / 822; ÖBB 22347 / 22336.

#### Added 28 Dec 2026
- **S51:** a train every hour: every 120, Břeclav 36 also 93, Podivín (towards Šakvice) 48 also 103, Šakvice 3 also 68; still 1 train. This is what the real unit does (12:33, 13:03, 13:36, 14:08, 14:35, 15:03). In odd hours RJ (Břeclav L:41) passes it at Podivín, where it has to stand on track 4 (the save has 2, the main track).
  Real / typed 12:00 – 20:00 at Ladná 11 / 16, before 8.
- **ÖBB Hohenau:** a start sentence. The train comes in at :29, in the minute of the departure: with both trains put in at Břeclav it settles as the card. Put in otherwise, both can end up standing 92 min at Hohenau on every round (my test: one at each end does so, the reviewer's: only both at Hohenau), so the card only says where to start.
