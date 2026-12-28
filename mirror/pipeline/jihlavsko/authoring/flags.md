## Checks and what is left of them

Run over the seven pages of the kraj, on their designs of the night of 23 Dec 2026.

**`share_check.py`**: no place of this page loses a third of its buses.

**`settle_check.py --min 2`** (`registers/PLK`, per part of a village and direction), rows with a trip of this page, each with its sentence on the card:
- Brno → Přibyslavice [BO], Velká Bíteš (100: 14 real, 12 typed): the 15:55 and 17:55 to Velká Bíteš, buses going home (14 out, 11 back).
- Jihlava → Třebíč, Třebíč-Borovina (420: 10 real, 8 typed): the 14:08 and 14:38, 10 out and 7 back.
- Velký Beranov ↔ Kozlov, Jamné, Rytířsko, Rybné, Věžnice, Nadějov, Jersín, Arnolec (202: 3 → 0): every bus out stops at Velký Beranov, škola, the check counts that stop as another place.
- Bradlo, Jeclov → Měřín (470: 2 → 0): every bus from Jihlava to Měřín goes by Otín; change at Kamenice. Bradlo and Jeclov have 6 buses from Jihlava as in reality, from 470 + 471 and 470 JIPOCAR.

**`far_check.py`** (`registers/PLK`, no typed bus within 45 minutes), each named on its card:
- 184/2 and 184/3: the village of Heroltice has line 4 of the city; 186/11: the 13:22 to Janovice; 331/27 and 331/19: Lovětín every two hours, from Spělov by a change at Batelov; 333/9: the 13:35 through Mrákotín is at 12:35; 337/11: the 15:05 to Radonín, the fourth bus out against three back;
- 409/5: the 11:40 to Loučky; 412/14: the 16:08 from Střížov through Luka is at 17:08; 470/28 and 470/37: Jeclov and Bradlo; 471/10: the 11:40 from Třebíč at Chlum; 472/9: the school trip Řehořov – Kamenice; 932/14: Jindřichovice and Zdeňkov, which have 935.

**`places_check.py`**: Studená, Horní Bolíkov (one school trip a day, exception), and stops with a bus only in the morning: Dačice, Komenského; Mrákotín, Dobrá Voda, obec; Studená, škola.

**`fast_check.py`**: single trips only: 420 14:08, 202 14:20 from Nadějov, 100 12:57 Velké Meziříčí – Měřín, all named.

**`spacing_check.py`**: 202 and 100 between Kozlov, rozcestí and Jihlava (mean wait 30 minutes, 37 in reality), 472 + 471 and 100 rychlík inside Jihlava (9, 14 in reality). By hand, mean wait real / typed, out and back: Jihlava – Stonařov 32 / 19, 31 / 18; Jihlava – Brtnice 17 / 20, 25 / 18; Jihlava – Puklice 22 / 23, 34 / 27; Jihlava – Vyskytná 27 / 22, 35 / 22;
Jihlava – Polná 15 / 17, 27 / 18 (with 180 every 80); Jihlava – Kamenice 28 / 14, 30 / 15; Jihlava – Kostelec 21 / 22, 28 / 21; Třešť – Hodice 24 / 15, 32 / 21; Třešť – Telč 30 / 19, 29 / 19.

**`check_design.py`** (each line run for six days with its buses): no departure without a bus, no stop pair no real trip has, no real trip on two lines. The same with the slowest real trip of 12:00–18:00 on every row: every round holds. Turns of one minute, as in the timetable: 182 Polná at Jihlava, 911 at Telč.

**Step 4** (`audit-step4.md`): EMPTY on interval rows, which have departures without a real bus by design. **Branch check**: 184 at 13:02 (turns at Heroltice in reality), 420 at 13:53 (the run from Motorpal), both on the cards. **Path check**: 12 departures whose own trip takes a variant of the road, all named or evened out by the other road's row. **Passing check**: EACH WAY on 402, 261 and 410, every 80 where the real trips
stand on the hour; the counts per stretch above are enough each way. The one-way extras are named on the cards.
