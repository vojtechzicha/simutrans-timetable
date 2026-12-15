### JR2027: Hradecko · Jičínsko trains (jr27_hradecko-jicinsko.py, 12 Dec 2026)

**15 Dec 2026:** 020, 031 Jaroměř, 031 Os and V41 (040) are published on Trutnovsko until this sheet is done (notes in `trutnovsko.md`). The track to Jaroměř
exists in the save `Hradec-Jaromer`, so 031 Jaroměř's built part runs Pardubice hl. n. – Jaroměř and 031 Os runs in full. Vehicles from vagonweb 2026: 020
640.2, 031 640.1, 040 847.

Sheet Hradecko · Jičínsko, okresy Hradec Králové and Jičín. JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. Save export of 2 Dec 2026.
Built like Orlickoústecko. Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/hradecko-jicinsko_rail.json python3 jr27_hradecko-jicinsko.py`.
Not registered in `jr27_parts/`. `--inventory` prints every train of the two okresy with its decision. Hradec Králové (city) has no trains.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| 020 (l020) | Hradec Králové hl. n. – Chlumec nad Cidlinou | 60 | 2 h | 2 | Os 5220 / 5225 | **full, with trains** (Os020/1, line 602) |
| 031 Jaroměř (l031j) | Pardubice centrum – Hradec Králové – Jaroměř | 120 | 2 h | 1 | Sp 2830 / Os 2835 | part: Pardubice hl. n. – Hradec Králové (Sp031, 606, empty) |
| 031 Os (l031h) | Hradec Králové – Jaroměř | 120 | 2 h | 1 | Os 6272 / 6277 | not built (Hradec Králové only) |
| 041 Turnov (l041t) | Hradec Králové – Hořice – Jičín – Turnov | 120 | 6 h | 3 | Os 5516 / 5519 | not built (Os041/1, 607, empty) |
| 041 Jičín (l041j) | Hradec Králové – Hořice – Jičín | 120 | 4 h | 2 | Os 5518 / 5521 | not built (Os041/2, 668, empty) |
| 040 (l040) | Kolín – Chlumec – Nový Bydžov – Stará Paka – Kunčice – Trutnov hl. n. | 120 | 8 h | 4 | Sp 1811 / 1818 | part: Kolín – Chlumec (Sp040, 290, empty) |
| 028 (l028) | Městec Králové – Chlumec nad Cidlinou | 120 | 2 h | 1 | Os 15657 / 15662 | **full, with a train** (Os028, line 1649) |
| 028 Lomnice (l028l) | Městec Králové – Chlumec – Stará Paka – Lomnice nad Popelkou | 120 | 4 h | 2 | Os 5715 / 5718 | part: Městec Králové – Chlumec (028's track) |
| 064 Lomnice (l064l) | Stará Paka – Lomnice nad Popelkou | 120 | 2 h | 1 | Os 5761 / 5764 | not built |

17 vehicles. Built parts (own ids, `temporary: built part`, same vehicles, not counted): l031j-built Pardubice hl. n. – Hradec Králové (1 vehicle,
59 min at Hradec), l040-built Kolín – Chlumec (2 vehicles, 1 h 03 min at Chlumec), l028l-built Městec Králové – Chlumec (1 vehicle, 1 h 10 min at
Chlumec). None is recommended: the first doubles 031 Stéblová / Pohřebačka (Pardubicko), the others are shuttles no real train runs.

No card of Trains PID / long distance / ODIS or of a per-kraj sheet moves here. Cards that run in these okresy but stay where the plan puts them:
**l064, l064n** (Trains PID, Mladá Boleslav / Nymburk – Sobotka – Mladějov v Čechách: Libošovice, Sobotka and Mladějov v Čechách are in okres
Jičín; plan sheet Mladoboleslavsko), **l031s, l031p** (Pardubicko, end at Hradec Králové hl. n.).

#### The save: what changes for 2027
- **020, Os020/1 (602), 2 trains.** Stops unchanged. Hradec Králové every 60 offset 35 and Chlumec 50 stay. New: Káranice timed both ways
  (offset 59 towards Chlumec, 0 towards Hradec Králové): the trains cross there every hour (single track; the game's all-stops trains run faster).
  Trains 2 = 2.
- **028, Os028 (1649), 1 train.** Stops unchanged. Městec Králové every 120 offset 5 → 4. Chlumec 93 stays. Trains 1 = 1.
- **Sp040 (290), Sp031 (606):** stops only; the built parts' values are on their cards (not recommended). **Os041/1 (607), Os041/2 (668)**: empty
  placeholders. **Os061/1, Os061/2** (Nymburk – Jičín, with trains) are on no card; the plan puts 061 on Nymbursko.

#### Design
- **020:** Hradec Králové :35, Chlumec :50, hourly, as the save. The real Hradec departures are :35 in odd and :32 in even hours (3 min off); Chlumec has
  no 13:50 and 17:50. Units cross at Káranice (:58 – :00 both ways).
- **031 Jaroměř** (Sp out, Os back): Pardubice centrum S:05, Jaroměř L:02, 5-min turn at Jaroměř, one unit; stands 10 / 7 min at Hradec Králové.
  **031 Os:** Hradec L:33, Jaroměř S:03. Together Hradec – Jaroměř hourly both ways. Smiřice timed both ways on both lines: the real trains wait
  3 – 4 min there for 032 (to Hradec) and R10 (to Trutnov), which pass without stopping. Same minute at Hradec L:33 (031 Os out, 031 Jaroměř back):
  opposite directions, real.
- **041:** Hradec :02 every hour, odd hours to Turnov (S:45 back, 1 h 30 min at Turnov), even hours to Jičín (S:33 back, 1 h 13 min there). The real
  14:02 runs to Turnov (24 min at Jičín) and Turnov 15:28 runs back in the Jičín hour: in the game these hours are 041 Jičín. Timed: Hněvčeves and
  Ostroměř both ways (crossings), Hrubá Skála both ways on 041 Turnov.
- **040:** Sp Kolín S:48, Trutnov S:21. 1 h 40 min at Kolín is the real stay (no empty run in the data). Timed: Velký Osek towards Trutnov (end of the
  double track), Chlumec and Stará Paka (10 – 14 min), Ostroměř both ways and Martinice v Krkonoších (crossings).
- **028:** the save's shuttle, Městec Králové L:04 / Chlumec S:33. **028 Lomnice:** Městec Králové S:04 – Lomnice nad Popelkou, back S:10, so
  Městec – Chlumec is hourly. The real 16:04 and 18:04 end at Stará Paka (and 12:29, 18:29 start there); in the game all run to Lomnice, as in
  14:04 – 17:51. With 040 (odd hours) Chlumec – Stará Paka is hourly. Timed: Chlumec (9 min), Ostroměř and Stará Paka both ways (crossings).
- **064 Lomnice:** Stará Paka S:30, Lomnice L:10; with 028 Lomnice Stará Paka – Lomnice hourly. Name: Stará Paka – Lomnice is KJŘ 064 (Mladá
  Boleslav – Stará Paka); Mladějov v Čechách – Lomnice has no workday trains.
- Card names follow the KJŘ tables in the save's station names (<020,028,040>, <041,061>).

#### Through vehicles, splits and joins (evidence in JR2027; confirm on vagonweb)
No parallel-running pair (two trains on the same minutes over two stops) and no coupling note in CIS JŘ. Candidates, none on the cards:
1. **Hradec Králové, 020 ⇄ 031 Os:** 020 arrives L:28, 031 Os leaves for Jaroměř L:33 (15:28/15:33, 17:28/17:33, 19:28/19:33); 031 Os arrives
   S:27, 020 leaves S:32 (16:27/16:32, 18:26/18:32). A unit could run Chlumec – Hradec – Jaroměř through, but the 020 L:35 departures fit the same
   arrivals (7 min), so the units are not determined. Verdict: vagonweb.
2. **Hradec Králové, 032 ⇄ 041 Turnov:** Sp 032 from Svoboda arrives L:56, 041 Turnov leaves L:02 (5 of 5 rounds, 8:56/9:02 – 16:56/17:02); 041
   Turnov arrives S:50, 032 leaves L:04 (13 min). Both ways at a constant wait, but Hradec is a hub where every line arrives :50 – :58 and leaves
   :02 – :08 (021 → 041 Jičín, 021 → 031 Pardubice, 022 → 031 Pardubice … all fit too). Verdict: vagonweb; until then, connections.
3. **Stará Paka, 028 Lomnice ⇄ 064 Lomnice:** both units stand at Stará Paka L:26 – S:30; which leaves to Městec Králové and which to Lomnice is not
   in the data. Same vehicle count either way.
4. **Chlumec nad Cidlinou:** 028, 028 Lomnice, 040, 020 and R10 meet at :21 – :34: connections (each turns or goes its own way).

#### Inventory: 422 workday trains stop in okres Hradec Králové or Jičín
On this part's cards 144 (020 24, 031 Jaroměř 17, 031 Os 14, 041 Turnov 17, 041 Jičín 13, 040 12, 028 13, 028 Lomnice 16, 064 Lomnice 18);
elsewhere 252; not modelled 26.
- Elsewhere: 031 Stéblová / Pohřebačka (Pardubicko), R10 and Sp 032 (Trutnovsko), Sp 026 Hradec – Meziměstí (Náchodsko, not modelled), 021, 022,
  023 (Rychnovsko), 040 Vrchlabí early pair (Trutnovsko), R14 (Liberecko), 030 (Semilsko), 061 (Nymbursko), 064 Mladějov (Trains PID l064 / l064n,
  Mladoboleslavsko).
- Not modelled: 020 Hradec – Týniště nad Orlicí (– Borohrádek), 10 trains (3 out and 1 back in the afternoon: units going out for their next
  trains; 021 and 023 serve every station); 040 single Sp Chlumec / Velký Osek – Trutnov and Os Chlumec – Velký Osek – Dobšice; 041 short trains to
  Hněvčeves and Hořice; 028 Městec – Nový Bydžov pair; Sp Pardubice centrum – Hradec only (2004, 2820, 2834).
- Kopidlno – Libáň – Dolní Bousov (Os063/2 in the save, empty): no workday trains.

#### Plan corrections
- 5220 (Hradec – Týniště) is a train key of this sheet in the plan: not modelled (see above).
- Sp 2004 Pardubice centrum 7:35 – Hradec Králové: Pardubicko files it under Trutnovsko; it is here, not modelled.
- 064 Mladějov (l064, l064n) runs in okres Jičín; the plan keeps it on Mladoboleslavsko (more stops there). Left as is.
- 061 Nymburk – Jičín: in the save with 2 lines and trains, on no card; plan Nymbursko.

#### Checks (RAIL_YEAR=2027)
- `check_track.py` on the four parts of the kraj with Pardubicko and Orlickoústecko (scratch module): 444 runs, 2 flags, both 040 × R10 Trutnov
  "Chlumec – Trutnov": false (different routes, via Stará Paka and via Hradec / Jaroměř, share only their ends).
- Meetings at stations (scratch, all parts): every crossing with a stay under 5 min is timed (Káranice, Hněvčeves, Hrubá Skála, Ostroměř,
  Velký Osek, Martinice, Stará Paka, Smiřice).
- `check_followers.py … all`: the only followers within 2 min are the line's own trains of the other hour. `jr27_audit.py`: the built parts' SPLIT and
  THIN, the expected JOINs, RUNON of 041 Turnov on 041 Jičín and 028 Lomnice on 028.
- Schedule entries: at most about 70 (041 Turnov), under 256.

#### Works
Not checked (no browser here). To check before publishing: ČD notices for 020, 028, 031, 040, 041, 064.

#### Vehicles to look up (vagonweb)
All ČD, type not known yet. Os 5220 / 5225 (020), Sp 2830 / Os 2835 and Os 6272 / 6277 (031), Os 5516 / 5519 and 5518 / 5521 (041), Sp 1811 / 1818
(040), Os 15657 / 15662 and 5715 / 5718 (028), Os 5761 / 5764 (064). Also: whether 020 runs on to Jaroměř at Hradec (Os 5221 → 6272, 6277 → 5222),
whether Sp 032 runs on as 041 Turnov (Sp 2091 → Os 5516), and which unit goes where at Stará Paka (Os 5719 / 5764 → 5722 / 5765).
