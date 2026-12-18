# Pak requests from the PID regional sheets

From pipeline/pid-regional/scripts/04_vehicles.py (2026-11-02 live map). Buses on the twelve oblast sheets whose type and livery have no object in VZ-PID-bus (regional) or VZ-MHD<Town>-bus (town lines). They are shown as "requested" on the sheets, never as a stand-in (rules/pak-objects.md). "?" = the vehicle window of the live map names no type for the bus (and the bus is not in the register); the second poll day may name it.

| Real type | Wanted object | Buses | Operators | Paint (register) | Example numbers | Sheets |
|---|---|---|---|---|---|---|
| ? | ? (paint unknown) | 5 | ARRIVA CITY 2, ARRIVA STŘEDNÍ ČECHY 1, ČSAD Benešov 1, ČSAD AUTOBUSY České Budějovice 1 | paint not in the register 5 | 17265, 7965, 7966, 92, 93 | kladensko, pribramsko |
| Iveco Crossway LE LINE 14,5M | VZ-PID-Crossway_LE_Line_14_5M-<bílá & polep VDV, zelené šipky> (Iveco Crossway LE LINE 14,5M) | 2 | ABOUT ME 2 | bílá & polep VDV, zelené šipky 2 | 18155, 18156 | benesovsko |
| ? | ? (schéma PID, šedá s červenými svislými pruhy) | 2 | ARRIVA CITY 2 | schéma PID, šedá s červenými svislými pruhy 2 | 1466, 1469 | kladensko, praha-zapad |
| Iveco Crossway PRO 13M | VZ-PID-Crossway_Pro_13M-pidsedocervena | 2 | COMETT PLUS 1, BusLine LK 1 | paint not in the register 2 | 10114, 7519 | mladoboleslavsko, pribramsko |
| Dekstra LF 38 | Dekstra LF 38 (schéma PID, šedá s červenými svislými pruhy) | 1 | MARTIN UHER 1 | schéma PID, šedá s červenými svislými pruhy 1 | 1109 | praha-zapad |
| Irisbus Arway 12,8M | Irisbus Arway 12,8M (paint unknown) | 1 | Pavel Dvořák, Tábor 1 | paint not in the register 1 | 7514 | benesovsko |
| Mercedes-Benz Conecto LF II | VZ-PID-Conecto_LF-<MHD Příbram, červeno-černá> (Mercedes-Benz Conecto LF II) | 1 | ARRIVA STŘEDNÍ ČECHY 1 | MHD Příbram, červeno-černá 1 | 9531 | berounsko |
