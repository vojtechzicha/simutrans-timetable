## JR2027: local trains 012 · 014 · 235 · 210 · 212 (jr27_local_east.py, 2 Dec 2026)

Part of Trains PID. The LINES of build_012_014_235.py with these JR2027 changes (Mon–Fri 11–15 Jan 2027):
- 014: Uhlířské Janovice leg Os 22223 (15:33) instead of Os 22225 (now 17:31, crosses an earlier train); same minutes as 2026.
- 210 Čerčany + Čisovice: Čerčany leg Os 9015 (15:55) instead of Os 9017 (now waits only 18 min at Týnec while a
  Čerčany – Týnec shuttle runs). Čisovice / Dobříš trains leave Praha hl. n. at :25 (no wait at Vršovice any more), so the
  Vršovice timetable entry goes and the 2026 Vršovice-start extra trains are ordinary trains. Praha-Krč closed.
- 235 / 235 short: Malešov stay 4 min, still the hourly crossing, kept timed as a wait point.
- 212 Havlíčkův Brod: the Ledeč crossing now has the train to Zruč waiting :18 – :26; both Ledeč entries timed.
- 225 Jihlava (new, 11 Dec 2026; the owner built Havlíčkův Brod – Jihlava město): the Os that run only on that track (13 + 14 a
  workday), Os 8373 / 8376, every 60, 2 vehicles; save line Os225 (1519, empty on 2 Dec). Single track: Os × Os at Dobronín,
  Os × R9 / Sp at Šlapanov. Back leg 8376 because it leaves Šlapanov at :10 (8372 :09), so it also clears the Sp. Vehicles ČD 650.2
  (vagonweb 2026, Os 8368). ČD lists no works on line 225 (11 Dec). `real_cat: 'Os'` (shared builder) keeps the Sp out of its trains.
  Not added: the Sp, two pairs a day end at Jihlava město (from Havlíčkův Brod 9:03 and 11:03, back 10:33 and 12:33).
- check_track.py (RAIL_YEAR=2027): no meeting outside real crossing places. 25 vehicles (23 without 225, as in 2026 and in the save).
