## Trains ODIS (JR2027, 2 Dec 2026): jr27_odis_ostrava.py, jr27_odis_opava.py, jr27_odis_beskydy.py

New sheet, nothing built from a sheet before. Design by `../rail-design-rules.md` on JR2027, workdays Mon–Fri 11–15 Jan 2027.

- **Line numbers:** ODIS lines are CIS 80NN = S NN, 8061 = R61, 8066 = R66 (weekends only). The save's labels follow the
  same scheme; some changed meaning in JR2027 (save S9 Kunčice shuttle = 2027 S1; save R61 Návsí – Svinov = 2027 S9;
  2027 R61 = Ostrava-Svinov – Opava – Krnov; 2027 S2 runs through Opava – Ostrava – Český Těšín – Mosty u Jablunkova).
- **Bohumín – Chałupki:** MSK-ordered shuttle without a line number, modelled every 120 on Os 2958 / 2961 (approximate:
  real departures up to 16 min off). Listed for the owner to check.
- **S2 at Mosty u Jablunkova zastávka (owner, 10 Dec 2026):** one double-length line every 120 (10 h, 5 vehicles). The trains
  that reach Mosty in odd hours go on to the zastávka, the others turn at Mosty. No train stands at the zastávka: both
  tracks are the main line (Ex1 / R to Čadca there S:50, LE 15:59 every 8 h). As in the save's Os320/2 it drops everyone, waits
  on Mosty track 1 (120 / 60) and goes back to pick up (120 / 64). `load()` in jr27_odis_ostrava.py makes the two
  synthetic legs from Os 3419 and 3430; a stop's `note` is its Stay text. Untested: the RJ from Čadca passes the
  zastávka about 15:49 every 4 h, just before the train gets there.
- **Rep trains:** S1 12851/12854, S2 3421/3430, S4 3008/3002 (+ Karviná 3042/3045), S7 2918/2923 (reverses at Český
  Těšín), S9 2873/2874, S21 12866/12867, Chałupki 2958/2961, R61 1614/1617, S10 3468/3473, S11 13423/13422,
  S12 13473/13472, S13 23474/23475, S19 cut 3524/3525 at Valšov, S17 cut 13510/13515 at Nové Heřminovy, S3 3314/3317,
  S6 3124/3169 (every 30), S6 Valašské Meziříčí 13126/13129, S6 Frenštát 13128/13131, S5 12926/12927,
  S8 3370/3377, S31 23322/23323, S32 23362/23363, S33 13330/13331 (cross at Odry; 13328 would meet the back train
  on Odry – Odry-Loučky, check_track.py), S34 13374/13375.
- **Track ends (save of 2 Dec 2026, 16:47; no track graph):** a station that exists in the save is taken as reachable.
  Not in the save: Krnov – Jindřichov ve Slezsku – Jeseník (S15; only a waypoint past Krnov), Třemešná – Osoblaha
  (S16), Nové Heřminovy – Vrbno (S17 cut at Nové Heřminovy; the save's empty Os313 ends there), Valšov – Rýmařov (S19
  cut at Valšov; the save's Os310/1 also turns at Valšov), Bruntál – Malá Morávka (S18, weekends only anyway).
  The save's S11 line (Os317/1, no trains) ends at Kozmice plus waypoints though Hlučín station exists: S11 is
  designed to Hlučín. No Budišov line: the owner says the real trains end at Vítkov (2 Dec 2026); the S6 peak is Ostrava – Frýdlant with separate Frýdlant trains, as designed.
- **Works:** cz-k317-2027vyluka01: buses replace S11 and S12 for the whole JR2027 year (13 Dec 2026 – 11 Dec 2027, except
  22 – 25 Jul) → S11 NAD / S12 NAD synthetic bus legs (hourly, PDF minutes) and the train cards marked temporary
  "after the works". Short works listed only: cz-k271-2027vyluka01 and cz-k321-2027vyluka01 (14 – 15 Dec 2026),
  cz-k323-2027vyluka01 (14 – 18 Dec 2026). PDFs in data/raw/works/2026-12-02/.
- **Vehicles:** vagonweb could not be read (rate-limited in the owner's Chrome); types are those of the save's existing
  ODIS lines ("type as in the save"), operator from JR2027 ResponsibleRU.
- **Single track:** check_track.py: no real flags after the S33 fix. Remaining flags are different routes between the
  same two locations (S7 via Karviná vs S9 via Havířov; S1 via Vítkovice vs S2 via Ostrava hl. n.) and S6 × S8 near
  Ostrava hl. n. (assumed double track; to check).
