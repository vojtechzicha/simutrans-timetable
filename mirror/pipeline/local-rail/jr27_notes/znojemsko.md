### JR2027: Znojemsko trains (jr27_znojemsko.py, 18 Dec 2026; checked against vagonweb 2027 on 19 Dec 2026)

Sheet Znojemsko, okres Znojmo (Jihomoravský kraj). JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. Save export of 2 Dec 2026.
Built like Svitavsko. Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/znojemsko_rail.json python3 jr27_znojemsko.py`.
Not registered in `jr27_parts/`. `--inventory` prints every train of the okres with its decision.
Line names: CIS service 60NN = IDS JMK line S NN, as the save labels its JMK lines.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| S81 (l81) | Znojmo – Moravské Budějovice – Okříšky | 120 | 4 h | 2 | Os 24818 / 24823 | not built |
| S82 (l82) | Znojmo – Šatov – Retz | 120 | 2 h | 1 | Os 2249 / 2238 | not built |

No built card moves here (the plan lists none). No save line calls at any station of okres Znojmo, at Okříšky or at Retz
(rail_line_entries.tsv searched for Znojmo, Šatov, Retz, Okříšky, Moravské Budějovice, Hrušovany, Krumlov): both cards are full lines, not built, and each
card lists the stations to build (S81: Znojmo … Okříšky; S82: Znojmo, Znojmo-Nový Šaldorf, Šatov, Unterretzbach, Retz).

#### Design
- **S81:** Znojmo L:38 (13:38, 15:38, 17:38), Okříšky L:02 (13:02, 15:02, 17:02), every 2 h all afternoon. Real 4-min turn at Okříšky
  (Os 24818 in 16:58, Os 24823 out 17:02), 1 h 16 min at Znojmo. Single track: the two trains cross at Šumná (both there :59 – :00), timed
  both ways as a crossing. The 18:21 – 18:30 stay at Moravské Budějovice of Os 24822 is that train's only; the line runs the :38 pattern.
- **S82:** Znojmo S:57 (12:57, 14:57, 16:57, 18:57, 20:57), Retz S:17 (12:17 … 22:17). The real line is hourly only 14:57 – 16:57 (Znojmo
  15:57, Retz 15:17 extra); every 60 would type Znojmo 13:57, 17:57, 19:57 that do not run. 1 h 03 min at Retz, 21 min at Znojmo.
  Retz is the real terminus, the second station beyond the border (Unterretzbach is the first). Neither is in the game: the card says so.
  Carriers ČD (1154) and ÖBB (1181) on the same numbers.

#### Check of 19 Dec 2026 (vagonweb řazení 2027, owner's decisions of 19 Dec 2026)
- **S81 (ČD 814):** 4-min turn at Okříšky confirmed (24814 → 24819, 24818 → 24823). The Moravské Budějovice short trains are run by the Okříšky
  units in their Znojmo stand (24815 → 24834 → 24837 → 24822; 24819 → 24836, which stays the night): two out (14:38, 16:38) and one back (16:38),
  no regular afternoon pattern, so they stay named (card note and Not modelled), and the line keeps 2 trains. (A circuit with them needs 3 and
  made-up trips at 12:38 and 18:38.)
- **S82:** no 2027 page yet (timetable fit). In the hourly hour the real trains turn at Retz in 3 min (15:14 → 15:17, 16:14 → 16:17): named on the card.

#### Through vehicles, splits and joins (scan of JR2027: trains ending where another starts 0 – 4 min later, service changes inside a train)
- Znojmo: no S8, S81 or S82 train starts within 4 min of another's arrival. Os 4531 (S8, Znojmo 21:06) runs through Břeclav to Hodonín once a day
  (Břeclavsko · Hodonínsko lists it).
- Okříšky: S81 turns there in 4 min (its own unit); the Sp 1930 / 1933 Jihlava – Znojmo are separate trains, once a day.
- No service changes inside any train of the okres. CIS JŘ has no coupling notes. None found; vagonweb not read (no browser here).

#### Inventory: 125 workday trains stop in okres Znojmo
On this part's cards 34 (S81 14, S82 20); elsewhere 83; not modelled 8.
- Elsewhere: S41 Brno – Moravský Krumlov – Bohutice / Miroslav / Hrušovany nad Jevišovkou (49, Brno-venkov; incl. Os 4481 Moravský Krumlov –
  Moravské Bránice, keyed to this sheet by the plan: a short S41 train, on Brno-venkov's Not modelled list); S8 Břeclav – Znojmo (34,
  Břeclavsko · Hodonínsko).
- Not modelled: S81 short trains Znojmo – Moravské Budějovice (Os 24831 – 24834, 24836, 24837: all stops on S81); Sp 1930 / 1933 Jihlava – Znojmo,
  once a day each way. Outside the okres: Os 24804 / 24825 Moravské Budějovice – Okříšky (okres Třebíč; Třébíčsko's notes give them to this sheet).

#### Border trains
- S81 runs into okres Třebíč (Kraj Vysočina, paused design jr27_trebicsko.py) to Okříšky; Třebíčsko lists the Znojmo line as Znojemsko's.
- Sp 1930 / 1933 run to Jihlava (Jihlavsko's notes say Znojemsko); not modelled here.
- S82 runs into Austria (Unterretzbach, Retz).

#### Plan corrections
- "Jihomoravský kraj: Moravské Bránice – Moravský Krumlov" (Os 4481, 1 train) is keyed here; it is an S41 short train: Brno-venkov.

#### Checks (RAIL_YEAR=2027)
- `check_track.py jr27_znojemsko`: 18 game runs 12 – 21 h, 0 flags.
- `check_followers.py jr27_znojemsko all`: nothing within 8 min behind any stop.
- `jr27_audit.py`: JOIN 24818 → 24823 at Okříšky (4 min, real), RUNON 1933 (Jihlava – Znojmo, once a day).
- Schedule entries: at most 30 a line (S81), under 256.

#### Works
Not checked (no browser here). To check before publishing: ČD notices for 241 (Znojmo – Okříšky) and 247 (Znojmo – Retz), ÖBB for Retz.

#### Vehicles
S81: ČD 814 RegioNova (vagonweb 2027). S82: Os 2249 / 2238 (Znojmo 14:57, Retz 16:17), ČD or ÖBB unit: no 2027 page yet.

#### Added 28 Dec 2026: S81 Moravské Budějovice (l81b). Older lines above that call the short trains "not modelled" are out of date
- Every 240, Znojmo 14:38 (98), Moravské Budějovice 16:38 (218); 4 h, 1 train. Os 24834 / 24837, both exact; Os 24836 (16:38 out) has no slot. Real / typed 12:00 – 20:00: Citonice 11 / 12, Šumná 13 / 12 (with the Sp), before 8. Every 120 would take 2 trains and give 16.
- No meet on single track (`check_track.py`: 0 flags). At Moravské Budějovice it stands while S81 passes both ways: two tracks.
