# Kladensko: line 300 at its real frequency (23 Dec 2026)

Why: the shorts of 300 were typed at the rate of the trips back (300 Kladno every 120, 4 departures 12:00-20:00 for 10 real ones; the Libušín and three Hřebeč shorts not at all).
Owner's rules used: real frequency and real ends (19 Dec), one plain interval (22 Dec), both ends at one rate. Service day Tue 15 Dec 2026. The lines 300 (Smečno), 300 + 627, 300 + 324,
324 + 300, 300 + 616 and 300 + 322 are unchanged.

| Line | Typed | Real 12:00-20:00 | Step 4, window 15:30-17:30 |
|---|---|---|---|
| 300 Kladno, every 30, 4 buses (was every 120, 1) | Nádraží Veleslavín :15 :45, Energie :16 :46; 16 each way | out 14:15 15:15 15:45 16:15 16:45 17:15 17:45 18:15 18:45 19:35; back 12:46 13:46 15:21 16:16 18:06 | out exact; back 15:46, 16:46, 17:16 have no real trip (fewer buses come back) |
| 300 Libušín, every 60, 3 buses (new) | Nádraží Veleslavín :30, Libušín :47; 8 each way | out 12:30 14:30 15:30 16:30 19:00; back 14:42 15:47 16:55 19:57 | out exact; back 15:47 exact, 16:47 is 8 min from the 16:55 |
| 300 Hřebeč, every 60, 1 bus (new) | Nádraží Veleslavín :38, back empty; 8 out | out 15:38 16:38 17:30 (18:30 is 300 + 322); back 13:23 | exact in the window |

- Every minute is the one most of the line's real trips share (`audit/real_minutes.py`). Energie :46 is every hour 9:46-13:46, :16 the 16:16.
- Libušín towards Prague has no repeating minute (14:42, 15:47, 16:55, 19:57): :47 is the trip of the model hour, 5-10 min from the other three.
- Libušín exact on every 480 (5 slots each way) needs 3 buses too, so the interval was taken.
- Both ways by Libušín, Důl Max (out as the 14:30 and 15:30, back as the 16:55): the stop had buses one way only.
- Two buses leaving together, once in 8 hours each: Nádraží Veleslavín 13:30, 14:45, 18:30; Kladno, u kostela 14:18 (Smečno 13:57 and Energie 14:16).
- 300 + 616 has one link in the afternoon and now runs with the 14:45 of 300 Kladno; it is an existing through line and stays (coordinator told).
- Buses: 8995, 8997 (300 Kladno) and 8965 (300 Libušín) from the 2 Nov poll; 8974, 8909, 8993, 8889 ran these very trips on 15 Dec. Set in roster.json by hand: 04_vehicles.py reads the November
  polls and would undo it, so 04c_pins.py needs a pin for card 300.
