# Pak requests from the PID regional sheets

From pipeline/pid-regional/scripts/04_vehicles.py (2026-11-02 live map). Buses on the twelve oblast sheets whose type and livery have no object in VZ-PID-bus (regional) or VZ-MHD<Town>-bus (town lines). They are shown as "requested" on the sheets, never as a stand-in (rules/pak-objects.md). "?" = the vehicle window of the live map names no type for the bus (and the bus is not in the register); the second poll day may name it.

| Real type | Wanted object | Buses | Operators | Paint (register) | Example numbers | Sheets |
|---|---|---|---|---|---|---|
| ? | ? (paint unknown) | 5 | Okresní autobusová doprava Kolín 2, ARRIVA STŘEDNÍ ČECHY 1, ČSAD Benešov 1, ČSAD AUTOBUSY České Budějovice 1 | paint not in the register 5 | 17265, 7965, 7966, 8610, 8624 | kolinsko, nymbursko, pribramsko |
| ? | ? (schéma PID, šedá s červenými svislými pruhy) | 3 | ARRIVA CITY 3 | schéma PID, šedá s červenými svislými pruhy 3 | 1466, 1468, 1469 | praha-zapad |
| Iveco Crossway LE LINE 14,5M | VZ-PID-Crossway_LE_Line_14_5M-<bílá & polep VDV, zelené šipky> (Iveco Crossway LE LINE 14,5M) | 2 | ABOUT ME 2 | bílá & polep VDV, zelené šipky 2 | 18155, 18156 | benesovsko |
