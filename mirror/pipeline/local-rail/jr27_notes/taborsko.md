### JR2027: Táborsko trains (jr27_taborsko.py, 28 Dec 2026)

Shared module and sources: see `ceskobudejovicko.md`.

| Card | Every | Trains | Real trains | In the save of 28 Dec |
|---|---|---|---|---|
| S2 (js2) and its built part Tábor – Veselí nad Lužnicí | 120 | 2 (built part 1) | 8215 / 8214 | empty Os220/2 (1654): change list |
| S23 (js23) | 120 | 2 | 8314 / 8315 | empty Os225/2 (2221): change list, **the whole line today** |
| S10 (js10) | 60 | 2 | 28422 / 28425 | empty Os202/1 (1652) |

- **S2 (built part) and S23 can be typed today:** Tábor – Veselí every hour with all stops, Jindřichův Hradec every 2 h. Track and wire stand the whole way (789 and 1890 tiles walked in the export).
- **S23 every 2 h,** in reality one pair in the afternoon runs the whole way and three more between Chotoviny and Veselí. Until S3 is there it is the only train of six stations. Later S3 and S23 could be one line (Českokrumlovsko, To check).
- **Tracks at Tábor:** the two at the edges for S2, S23 and S9, so that Ex7, R17, R49 and 220 keep 3, 4 and 5. At Chotoviny S23 turns on the side track.
- **S2 leaves České Budějovice at L:22;** the real trains use :22 and :28 in turn and wait 8 or 2 min at Chotýčany for the Ex7.
- **S10:** Bechyně 12:02 runs under two numbers (28467 Mon–Thu, 28417 Fri): counted as one workday train in `jr27_jhc.load()`. The coach Btn 753 of the pakset (object 043) couples only to an 843, so Bd264 behind the 113 until that is changed.
- **Os202/2** (1653) is empty: delete.
- **Os224/2** (1656) is empty: delete, as Pelhřimovsko says; Os224/1 (1655) is for 224.
