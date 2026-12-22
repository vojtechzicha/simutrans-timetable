### JR2027: Novojičínsko trains (jr27_msk_novojicinsko.py, 22 Dec 2026)

Shared part `jr27_msk.py`; how to build and the checks: msk_frydecko-tesinsko.md.

| Card | Route | Every | Round | Trains | Real trains | Save |
|---|---|---|---|---|---|---|
| S3/S4 Hranice (o-s34h) | Petrovice – Bohumín – Suchdol – Hranice | 240 | 4 h | 1 | Os 3316, 3319 + the minutes of Os 3311 from Bohumín | Os271/1 (2612) |
| S3 (o-s3) | Studénka – Hranice na Moravě | 120 | 2 h | 1 | Os 3314, 3317 | Os271/2 (2493) |
| S8 (o-s8) | Ostrava střed – Veřovice | 60 | 3 h | 3 | Sp 3370, 3377 | Sp271/1 (808) |
| S31 (o-s31) | Studénka – Bílovec | 60 | 1 h | 1 | Os 23324, 23325 | Os279 (1309), nothing to type |
| S32 (o-s32) | Suchdol – Fulnek | 60 | 1 h | 1 | Os 23364, 23365 | Os277 (1272) |
| S33 Budišov (o-s33) | Suchdol – Budišov | 240, also +120 | 4 h | 2 | Os 13312, 13313 | Os276/1 (1345) |
| S33 Budišov II (o-s33b) | Suchdol – Budišov | 240 | 4 h | 1 | Os 13310, 13311 | new line |
| S33 Vítkov (o-s33v) | Suchdol – Vítkov, two rounds, coupled on three of four trips | 240 | 4 h | 1 | Os 13310, 13331, 13330, 13313 | new line |
| S34 (o-s34) | Suchdol – Nový Jičín město | 60 | 1 h | 1 | Os 13376, 13377 | Os278 (1291) |

#### S33: 3 : 1 with the coupling (owner, 2 Dec 2026: "3:1 yes"; coordinator, 22 Dec)
Real units on a workday afternoon: 13328 → 13329 → 13312 → 13313; 13347 → 13310 → 13311 → 13314; 13310 (second 811 + BDtax 782, to Vítkov) → 13331 → 13330 → 13313 (from Vítkov).
- Both hold, with 4 units: three trains of four to Budišov, and S33 Vítkov rides with a Budišov train wherever it has one in its slot.
- **S33 Vítkov is the joining line** and carries every "Couple with", wait up to 1 min: Suchdol 75 (S33 Budišov II), Vítkov 121 and 1 (S33 Budišov). Neither Budišov line ever leaves a coupling
  station for the same next stop without it (`expects_partner`), so nobody waits for a partner that is not coming, and every real stop is typed (Klokočov, Mankovice).
- **All three lines are every 240** (S33 Budišov with Also at +120), so the slots at the coupled timing points are the same: Odry 90 and 39 / 159, Vítkov 121 and 1.
- **They part where the next stops differ** (`next_stop_halt`): at Vítkov by themselves; at Suchdol S33 Vítkov has a second entry of its own right after the first (all off on 1, then track 2 with
  the timetable). Two entries in a row at one station: the save's Os322/2 has them at Český Těšín. Track 2, not 1 again: S33 Budišov stands in front of it on 1.
- **Cost:** the real 14:01 from Vítkov (Os 13329) has no slot; the real 15:01 (13331, alone) is coupled. 17:05 is typed 17:01, so that the trains cross at Odry at :28 – :30.
- **From Suchdol S33 Budišov has offset 8, also at 135** (13:08, 15:15, 17:08: the real minutes): the :08 train waits at Odry from :21 to :30, as the 16:08 does. Every other entry is 120 min apart.
- Tracks: Suchdol 1 beside track 2 (5718–5721,2725; 4 tiles), not the main-line 1; Čermná 1, Svatoňovice 2, Budišov 3 are the passenger platforms (the others are ramps). A pair of 811 + BDtax 782
  is 28/16 tiles long, so 2 tiles: it fits everywhere.
- **Not tried in the game.** Read in `simconvoi.cc` and `documentation/fork-features/coupling.md`.
- **Trains:** the save has 811 + 782 + 811 and one 811 (3 × 811, 1 × 782), needed 4 × 811 and 2 × 782.
- **Not modelled:** the second 811 of 13328 Suchdol 13:08 – Odry (Mon – Thu); 13347 back at 13:39 runs all five days. Suchdol 21:08: 13346 to Odry Mon – Thu, 13316 to Budišov on Fridays.
- `kb/rules/rail-sheets.md` still says S33 ends at Vítkov: out of date, workday trains go to Budišov (owner, 2 Dec, later the same day).

#### Others
- **S31:** offsets 14 / 30 are the real minutes of the even hours; the 2 Dec card moved both to the odd hours (17 / 32) for nothing.
- **S32, S34:** :08 from Suchdol (S34: 14 of 17 trains; S32: 3 of the 5 afternoon trains); the 2 Dec cards took the :15 / :16 of 14 and 15 h.
- **S3/S4 Hranice:** a plain 4 h round, 1 train (the review of 22 Dec). The 8 h circuit of 2 Dec typed Suchdol – Bohumín twice in the same minutes. Os 3000 (Hranice 4:18 – Petrovice) runs through
  like this. Bohumín towards Hranice kept as the owner's point (110 → 92). Tracks: Suchdol 6 and 3 (main side), Bohumín 4, Svinov 3 / 1, Hranice 1 at 5557,2855 (S3 there too). Hranice 3 is the terminus of the built M7 (Os280/2) and Ex2 uses it, 7 is Ex1's; a freight track there (5566,2847) is numbered 1 too.
- **S8:** 690.2 on every S8 train; the 814s only run Os 23102 / 23105. Sp 3054 / 3074 and 3066 / 3086 go by Mošnov, Ostrava Airport.
- Border: Hranice – Polom is okres Přerov (Přerovsko lists S3 and S3/S4 as ours); Klokočov – Vítkov – Budišov is okres Opava.
