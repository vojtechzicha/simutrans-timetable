# Jihlavsko: method check, 22 Dec 2026, after the review of 23 Dec

Timetable of Tue 12 Jan 2027. 39 public lines; Simutrans lines 47 → 50, timed rows 109 → 120, buses 78 → 77 (draft → this design); 18 Simutrans lines every 480.

Per stretch: departures at the first stop towards the second, 12:00–20:00, all rows of the public line together. "Off" = real trips more than 20 minutes from a departure of their line.

**Interval or exact.** 4 or more each way: the nearest interval that gives at least the real number. Every 60 stays where the busier direction has 6 or more real trips on one minute of the hour. 3 or fewer: the real minutes, or every 120 / 240 where that keeps them within 5 minutes.

**Versions.** 764181: 3070 (the same trips as 6352, more complete holiday calendar). 764182: 5904, where the evening trip 152 runs at weekends like its partner 151; 3095 has it on workdays. 844201: 178 (the same trips as 919, with the connection notes). 764261: 5828, the closure at Hlávkov until 30 April 2027. 764330: 3620, the newest of three with the same trips.

**Joins.** See `through-links.tsv`.

## 100 Jihlava - Měřín - Velké Meziříčí - Velká Bíteš - Brno
Licences 761100, 769100. Draft: 100 every 60, 2 rows, 5; 100 Měřín every 60, 2 rows, 4; 769100 every 60, 2 rows, 4.
This design: 100 every 60, 2 rows, 5 buses; 100 Měřín every 120, 2 rows, 2 buses; 100 rychlík every 60, 2 rows, 3 buses. Interval. The second line every 120 instead of every 60: 2 buses instead of 4, 12 departures each way for 14 and 11. 100 rychlík (licence 769100): 6 from Brno, 4 from Jihlava; from Brno 2 minutes early, 3 buses instead of 4.
- Jihlava, autobusové nádraží → Měřín, náměstí: real 8 (12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40), typed 8 (12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40); back: real 7 (12:47 13:47 14:47 15:47 16:47 17:47 19:47), typed 8 (12:47 13:47 14:47 15:47 16:47 17:47 18:47 19:47)
- Měřín, náměstí → Velké Meziříčí, Novosady: real 11 (12:13 13:13 14:13 14:43 15:13 15:43 16:13 17:13 18:13 18:48 19:13), typed 12 (12:13 12:43 13:13 14:13 14:43 15:13 16:13 16:43 17:13 18:13 18:43 19:13); back: real 11 (12:30 13:00 13:30 14:00 14:30 15:00 15:30 16:30 17:30 18:30 19:30), typed 12 (12:00 12:30 13:30 14:00 14:30 15:30 16:00 16:30 17:30 18:00 18:30 19:30)
- Velké Meziříčí, Novosady → Velká Bíteš, náměstí: real 11 (12:30 13:00 13:30 14:00 14:30 15:00 15:30 16:00 16:30 17:30 18:30), typed 12 (12:30 13:00 13:30 14:30 15:00 15:30 16:30 17:00 17:30 18:30 19:00 19:30); back: real 11 (12:05 13:05 13:35 14:05 14:35 15:05 15:35 16:05 17:05 18:05 19:05), typed 12 (12:05 13:05 13:35 14:05 15:05 15:35 16:05 17:05 17:35 18:05 19:05 19:35)
- Velká Bíteš, náměstí → Brno, ÚAN Zvonařka: real 11 (12:57 13:27 13:57 14:27 14:57 15:27 15:57 16:27 16:57 17:57 18:57), typed 12 (12:57 13:27 13:57 14:57 15:27 15:57 16:57 17:27 17:57 18:57 19:27 19:57); back: real 14 (12:25 12:55 13:25 13:55 14:25 14:55 15:25 15:55 16:25 16:55 17:25 17:55 18:25 19:25), typed 12 (12:25 12:55 13:25 14:25 14:55 15:25 16:25 16:55 17:25 18:25 18:55 19:25)
- Off: Velké Meziříčí, autobusové nádraží 12:57 → Měřín, náměstí (-30); Brno, ÚAN Zvonařka 13:55 → Měřín, náměstí (-30); Velké Meziříčí, Novosady 14:00 → Brno, ÚAN Zvonařka (-30); Měřín, náměstí 15:43 → Brno, ÚAN Zvonařka (-30); Brno, ÚAN Zvonařka 15:55 → Velká Bíteš, náměstí (-30); Brno, ÚAN Zvonařka 17:55 → Velká Bíteš, náměstí (-30)

## 181 Jihlava-Polná-Brzkov-Přibyslav
Licences 764181. Draft: 181 every 60, 2 rows, 3; 181 Polná every 480, 2 rows, 1.
This design: 181 every 60, 2 rows, 3 buses. Interval, 3 buses as in reality. A side line for the 14:11 and 14:31 would only add minutes: Filipovské Chaloupky has 180.
- Jihlava, autobusové nádraží → Polná, autobusová stanice: real 9 (12:41 13:41 14:11 14:31 14:41 15:41 16:41 17:41 18:41), typed 8 (12:41 13:41 14:41 15:41 16:41 17:41 18:41 19:41); back: real 6 (12:50 13:50 14:50 15:50 16:50 18:50), typed 8 (12:50 13:50 14:50 15:50 16:50 17:50 18:50 19:50)
- Polná, autobusová stanice → Přibyslav [HB], železniční stanice: real 6 (13:12 14:12 15:12 16:12 17:12 19:12), typed 8 (12:12 13:12 14:12 15:12 16:12 17:12 18:12 19:12); back: real 5 (12:16 14:16 15:16 16:16 18:16), typed 8 (12:16 13:16 14:16 15:16 16:16 17:16 18:16 19:16)
- Off: Jihlava, autobusové nádraží 14:11 → Polná, autobusová stanice (-30)

## 182 Polná-Jihlava,,Bosch Pávov-Jihlava
Licences 764182, 842182. Draft: 842182 every 480, 2 rows, 1.
This design: 182 every 240, 2 rows, 1 bus; 182 Polná every 480, 2 rows, 1 bus. Interval of four hours for ZDAR (842182), 2 each way, at most 5 minutes off; the round Polná – Jihlava (764182) exact. One public number, two licences, one card. Turn of 1 minute at Jihlava (15:24 / 15:25) as in the timetable.
- Žďár nad Sázavou, autobusové nádraží → Nížkov: real 2 (12:27 16:32), typed 2 (12:27 16:27); back: real 1 (15:11), typed 2 (15:11 19:11)
- Polná, autobusová stanice → Jihlava, autobusové nádraží: real 3 (13:07 14:45 17:10), typed 3 (13:07 14:45 17:07); back: real 3 (14:05 15:25 18:08), typed 3 (14:05 15:25 18:05)
- Off: none

## 183 Polná-Dobronín-Kamenná-Polná
Licences 764183. Draft: 183 + 184 every 480, 3 rows, 1.
This design: 183 every 480, 2 rows, 1 bus. Exact, one bus, two rows: the round in each direction. An own round instead of a chain 183 → 184.
- Polná, autobusová stanice → Dobronín, škola: real 3 (12:16 13:46 15:16), typed 4 (12:16 13:46 15:16 16:46); back: real 1 (13:55), typed 4 (12:35 13:55 15:35 16:55)
- Dobronín, škola → Polná, autobusová stanice: real 1 (13:55), typed 4 (12:35 13:55 15:35 16:55); back: real 3 (12:16 13:46 15:16), typed 4 (12:16 13:46 15:16 16:46)
- Off: none

## 184 Jihlava-Měšín-Střítež-Dobronín
Licences 764184. Draft: no line of its own.
This design: 184 every 480, 2 rows, 1 bus. Exact, 3 each way with one bus. The way back by the road of the 6:25 as far as Ždírec and of the 13:20 from there, so Střítež has buses both ways. No bus turns at Heroltice.
- Dobronín, škola → Měšín: real 3 (13:02 14:02 15:37), typed 3 (13:02 14:04 15:37); back: real 1 (13:25), typed 3 (13:47 14:49 16:24)
- Off: Jihlava, Heroltice 13:20 → Dobronín, otočka (-22)

## 186 Polná-Bohdalov-Kyjov
Licences 764186. Draft: 186 every 120, 2 rows, 1.
This design: 186 every 120, 2 rows, 1 bus. Interval, because Janovice has 4 buses out; the three trips to Kyjov are on it.
- Polná, autobusová stanice → Polná, Janovice: real 4 (12:22 13:22 14:22 16:22), typed 4 (12:22 14:22 16:22 18:22); back: real 3 (13:27 13:37 15:27), typed 4 (13:26 15:26 17:26 19:26)
- Polná, autobusová stanice → Kyjov: real 3 (12:22 14:22 16:22), typed 4 (12:22 14:22 16:22 18:22); back: real 2 (13:00 15:00), typed 4 (13:00 15:00 17:00 19:00)
- Off: Polná, autobusová stanice 13:22 → Polná, Janovice (-60)

## 195 Jihlava - Štoky - Štoky,Petrovice
Licences 763195. Draft: 195 every 60, 2 rows, 1.
This design: 195 every 480, 2 rows, 1 bus. Exact: without the two trips of 193 + 195 (Havlíčkobrodsko) 4 out and 3 back remain. An interval would double the 15:34 or miss an hour. To Petrovice with all four, because the bus stands at Štoky for just that time.
- Jihlava, autobusové nádraží → Štoky, náměstí: real 5 (13:34 14:34 15:34 17:02 18:34), typed 4 (13:34 14:34 17:02 18:34); back: real 4 (14:08 15:08 16:08 18:08), typed 4 (14:08 15:08 18:08 19:08)
- Štoky, náměstí → Štoky, Petrovice: real 2 (14:53 17:30), typed 4 (13:53 14:53 17:21 18:53); back: real 2 (15:01 17:37), typed 4 (14:01 15:01 18:01 19:01)
- Off: Jihlava, autobusové nádraží 15:34 → Štoky, náměstí (+60); Štoky, náměstí 16:08 → Jihlava, autobusové nádraží (+60); Štoky, Petrovice 17:37 → Štoky, náměstí (-24)

## 201 Měřín-Zhoř-Jamné-Polná
Licences 844201. Draft: 201 every 120, 2 rows, 1.
This design: 201 every 120, 2 rows, 1 bus. Interval: every two hours has the real minutes, 4 for 3, 16:58 at 16:53.
- Měřín, náměstí → Zhoř [JI]: real 3 (12:53 14:53 16:58), typed 4 (12:53 14:53 16:53 18:53); back: real 2 (14:09 16:09), typed 4 (12:09 14:09 16:09 18:09)
- Zhoř [JI] → Polná, autobusová stanice: real 2 (13:22 15:22), typed 4 (13:22 15:22 17:22 19:22); back: real 3 (13:49 15:49 17:49), typed 4 (13:49 15:49 17:49 19:49)
- Off: none

## 202 Jihlava-Velký Beranov-Kozlov-Jamné-Nadějov-Arnolec
Licences 764202. Draft: 202 every 120, 2 rows, 1.
This design: 202 every 60, 2 rows, 2 buses. Interval. The real trips stand on one minute an hour both ways, 6 out and 5 back; every 80 needs 2 buses too and bends every minute (coordinator: stays every hour). Back by Jersín and Věžnice as three of the four trips.
- Jihlava, autobusové nádraží → Nadějov: real 6 (12:40 13:40 14:40 15:40 16:40 18:40), typed 8 (12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40); back: real 5 (12:42 13:47 14:20 15:42 17:42), typed 8 (12:42 13:42 14:42 15:42 16:42 17:42 18:42 19:42)
- Jihlava, autobusové nádraží → Arnolec: real 5 (12:40 14:40 15:40 16:40 18:40), typed 8 (12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40); back: real 4 (12:32 13:32 15:32 17:32), typed 8 (12:32 13:32 14:32 15:32 16:32 17:32 18:32 19:32)
- Off: Nadějov 14:20 → Jihlava, autobusové nádraží (-22)

## 260 Humpolec-Větrný Jeníkov-Jihlava
Licences 357260, 764260. Draft: 260 every 60, 2 rows, 2.
This design: 260 every 60, 2 rows, 2 buses. Interval, hourly as in reality. 255 → 260 (13:30 / 13:35) dropped: one link, and the 13:35 is a departure of the hourly line.
- Humpolec, autobusové nádraží → Jihlava, autobusové nádraží: real 7 (12:35 13:35 14:35 15:35 16:35 17:35 18:35), typed 8 (12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35); back: real 7 (12:40 13:40 14:40 15:40 16:40 17:40 18:40), typed 8 (12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40)
- Off: none

## 261 Jihlava-Rantířov-Vyskytná nad Jihlavou-Dudín
Licences 764261. Draft: 261 every 60, 2 rows, 2.
This design: 261 every 80, 2 rows, 2 buses. Interval, the nearest to 6 and 5: every 80, 2 buses. The 13:10 from both ends kept.
- Jihlava, autobusové nádraží → Vyskytná nad Jihlavou, škola: real 6 (13:10 14:10 15:10 16:10 17:40 19:40), typed 6 (13:10 14:30 15:50 17:10 18:30 19:50); back: real 5 (13:33 14:33 15:33 16:33 17:33), typed 6 (12:13 13:33 14:53 16:13 17:33 18:53)
- Jihlava, autobusové nádraží → Dudín: real 5 (13:10 14:10 15:10 16:10 17:40), typed 6 (13:10 14:30 15:50 17:10 18:30 19:50); back: real 5 (13:10 14:10 15:10 16:10 17:10), typed 6 (13:10 14:30 15:50 17:10 18:30 19:50)
- Off: Jihlava, autobusové nádraží 15:10 → Dudín (-40); Dudín 15:10 → Jihlava, autobusové nádraží (-40); Jihlava, autobusové nádraží 17:40 → Dudín (+30)

## 262 Jihlava-Plandry-Vyskytná nad Jihlavou-Nový Rychnov
Licences 764262. Draft: 262 every 60, 2 rows, 2.
This design: 262 every 60, 2 rows, 2 buses. Interval, hourly minutes, 6 out and 5 back; every 80 needs 2 buses too (coordinator: stays every hour). Jiřín both ways: 5 of 6 out and 3 of 5 back call there.
- Jihlava, autobusové nádraží → Nový Rychnov: real 6 (12:40 13:40 14:40 15:40 16:40 18:40), typed 8 (12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40); back: real 5 (12:35 13:40 14:35 15:40 16:35), typed 8 (12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35)
- Off: none

## 263 Mysletín-Větrný Jeníkov
Licences 357263. Draft: 263 + 259 every 480, 5 rows, 1.
This design: 259 + 263 every 480, 4 rows, 1 bus. Through join, two links (12:03 / 12:05 and 15:03 / 15:10), four rows, one bus. Mysletín is a timing point on the way in both directions (real − 60). The way back is the real 14:02 of 259 (no mark in the timetable), plus one departure without a real bus.
- Mysletín → Větrný Jeníkov, náměstí: real 2 (12:05 15:10), typed 2 (12:05 15:10); back: real 2 (13:08 15:33), typed 2 (13:08 15:33)
- Off: none

## 311 Počátky-Horní Dubenky-Batelov-Třešť
Licences 358311. Draft: 311 every 120, 4 rows, 3.
This design: 311 every 120, 4 rows, 3 buses. Interval circuit, four rows with one value each, 3 buses; as two lines there and back the two roads need 4.
- Počátky, autobusové nádraží → Kaliště [JI]: real 5 (13:20 14:00 15:20 16:00 17:20), typed 8 (12:00 13:20 14:00 15:20 16:00 17:20 18:00 19:20); back: real 7 (12:40 13:40 14:40 15:40 16:40 17:40 18:40), typed 8 (12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40)
- Batelov, náměstí → Třešť, náměstí: real 5 (13:53 14:38 15:53 16:38 17:53), typed 8 (12:49 13:45 14:49 15:45 16:49 17:45 18:49 19:45); back: real 6 (12:45 13:45 14:42 15:45 16:45 17:45), typed 8 (12:42 13:45 14:42 15:45 16:42 17:45 18:42 19:45)
- Off: none

## 330 Jihlava-Třešť-Telč
Licences 764330. Draft: 330 every 60, 2 rows, 2; 330 Volevčice every 480, 1 rows, 1.
This design: 330 every 60, 2 rows, 2 buses; 330 BOSCH every 480, 2 rows, 1 bus; 330 Volevčice every 480, 4 rows, 1 bus. Interval, plus the exact shift pair to BOSCH Pávov, and one bus for Volevčice that also runs three of the short trips Jihlava – Třešť, all on the real minutes. 330 → 933 (16:50 / 16:55) dropped: one link, and the 16:02 is a departure of the hourly line.
- Jihlava, autobusové nádraží → Třešť, náměstí: real 11 (13:02 13:47 14:02 14:32 15:02 15:32 16:02 17:02 18:02 18:32 19:32), typed 11 (12:02 13:02 14:02 14:32 15:02 15:32 16:02 17:02 18:02 18:32 19:02); back: real 10 (12:30 13:00 13:30 14:00 14:30 15:30 16:30 17:00 17:30 18:30), typed 11 (12:30 13:00 13:30 14:30 14:30 15:30 16:30 17:00 17:30 18:30 19:30)
- Jihlava, autobusové nádraží → Telč, autobusové nádraží: real 8 (13:02 14:02 14:32 15:02 16:02 17:02 18:02 19:32), typed 10 (12:02 13:02 14:02 14:32 15:02 16:02 17:02 18:02 18:32 19:02); back: real 8 (12:07 12:37 13:07 13:55 15:07 16:07 17:07 18:07), typed 10 (12:07 12:37 13:07 13:55 14:07 15:07 16:07 17:07 18:07 19:07)
- Off: Třešť, náměstí 14:00 → Jihlava, autobusové nádraží (-30); Jihlava, autobusové nádraží 19:32 → Telč, autobusové nádraží (-30)

## 331 Jihlava-Cejle-Kostelec-Rohozná-Batelov
Licences 764331. Draft: 331 every 60, 2 rows, 2; 331 Lovětín every 480, 1 rows, 1.
This design: 331 every 120, 2 rows, 1 bus; 331 Lovětín every 120, 2 rows, 1 bus. Two intervals of 120 that make an hour together, one bus each. Out by Spělov as the 12:05 and 16:05, back by Spělov as the 15:05 from Batelov: Spělov 4 out for 3, Dolní Cerekev 4 for 4. "Nový Svět" and "Nový Svět, č.15" are two stops of one place, so counts of "Nový Svět, č.15" alone mean nothing. 331 → 332 (13:16 / 13:17) dropped.
- Jihlava, autobusové nádraží → Batelov, náměstí: real 7 (12:05 13:05 14:05 14:40 15:05 16:05 18:05), typed 8 (12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05); back: real 5 (12:05 14:15 15:05 16:05 17:05), typed 8 (12:16 13:05 14:16 15:05 16:16 17:05 18:16 19:05)
- Batelov, náměstí → Batelov, Lovětín: real 3 (13:54 15:12 16:54), typed 4 (13:54 15:54 17:54 19:54); back: real 2 (14:05 15:55), typed 4 (12:06 14:06 16:06 18:06)
- Rohozná → Batelov, náměstí: real 7 (12:42 13:07 13:42 14:42 15:42 16:42 18:40), typed 8 (12:42 13:42 14:42 15:42 16:42 17:42 18:42 19:42); back: real 6 (12:05 12:55 14:15 15:05 16:05 17:05), typed 8 (12:16 13:05 14:16 15:05 16:16 17:05 18:16 19:05)
- Jihlava, autobusové nádraží → Dolní Cerekev: real 4 (13:05 14:05 15:05 18:05), typed 4 (13:05 15:05 17:05 19:05); back: real 4 (12:25 14:35 16:25 17:25), typed 4 (12:36 14:36 16:36 18:36)
- Jihlava, autobusové nádraží → Dolní Cerekev, Spělov: real 3 (12:05 14:40 16:05), typed 4 (12:05 14:05 16:05 18:05); back: real 1 (15:25), typed 4 (13:25 15:25 17:25 19:25)
- Off: Rohozná, obec 13:05 → Batelov, náměstí (+22); Jihlava, autobusové nádraží 14:40 → Batelov, Lovětín (-25)

## 332 Třešť-Batelov-Batelov,Bezděčín
Licences 764332. Draft: 332 every 480, 2 rows, 1.
This design: 332 every 480, 2 rows, 1 bus. Exact, 1 each way.
- Batelov, náměstí → Švábov: real 1 (15:55), typed 1 (15:55); back: real 1 (16:03), typed 1 (16:03)
- Off: Batelov, náměstí 13:17 → Třešť, náměstí (no row)

## 333 Jihlava-Třešť-Řásná-Telč
Licences 764333. Draft: 333 every 120, 2 rows, 1; 333 Mrákotín every 120, 2 rows, 1.
This design: 333 every 180, 4 rows, 1 bus. Interval circuit of four rows every 180, one bus: a bus every 90 minutes, 5 for 5 and 5 for 4. Round with the slowest real times 150 to 156 of 180 minutes. Every 160 (6 and 6) would leave 2 of 160 minutes to spare. Offsets: the smallest distance to the real trips of each road.
- Třešť, náměstí → Řásná: real 5 (13:35 14:35 15:35 16:35 18:35), typed 5 (12:35 14:05 15:35 17:05 18:35); back: real 4 (14:04 15:04 16:04 18:04), typed 6 (12:04 13:33 15:04 16:33 18:04 19:33)
- Řásná → Telč, autobusové nádraží: real 5 (13:56 14:56 15:56 16:56 18:56), typed 5 (12:56 14:26 15:56 17:26 18:56); back: real 4 (13:45 14:45 15:51 17:51), typed 5 (13:20 14:45 16:20 17:45 19:20)
- Off: Třešť, náměstí 13:35 → Telč, autobusové nádraží (-30); Telč, autobusové nádraží 13:45 → Třešť, náměstí (+25); Třešť, náměstí 14:35 → Telč, autobusové nádraží (+30); Telč, autobusové nádraží 15:51 → Třešť, náměstí (-29); Třešť, náměstí 16:35 → Telč, autobusové nádraží (-30)

## 336 Třešť-Pavlov-Dlouhá Brtnice
Licences 764336. Draft: 336 every 480, 2 rows, 1.
This design: 336 every 90, 2 rows, 1 bus. Interval: 4 each way at 90 to 95 minutes.
- Třešť, náměstí → Dlouhá Brtnice, obecní úřad: real 4 (13:00 14:35 16:05 17:35), typed 5 (13:05 14:35 16:05 17:35 19:05); back: real 4 (12:00 13:30 15:00 17:00), typed 6 (12:02 13:32 15:02 16:32 18:02 19:32)
- Off: Dlouhá Brtnice, obecní úřad 17:00 → Třešť, náměstí (+28)

## 337 Třešť-Brtnice-Okříšky-Radonín
Licences 764337. Draft: 337 every 120, 2 rows, 1.
This design: 337 every 120, 2 rows, 1 bus. Interval, the nearest to 4 out and 3 back; one bus reaches Radonín too.
- Třešť, náměstí → Brtnice, náměstí: real 4 (12:05 14:05 15:05 16:05), typed 4 (12:05 14:05 16:05 18:05); back: real 3 (13:33 15:33 17:33), typed 4 (13:33 15:33 17:33 19:33)
- Brtnice, náměstí → Okříšky, železniční stanice: real 3 (14:28 15:28 16:28), typed 4 (12:28 14:28 16:28 18:28); back: real 3 (13:17 15:17 17:17), typed 4 (13:17 15:17 17:17 19:17)
- Off: Třešť, náměstí 15:05 → Radonín (-60)

## 338 Třešť-Růžená
Licences 764338, 768338. Draft: 338 every 60, 2 rows, 1.
This design: 338 every 90, 2 rows, 1 bus. Interval, the nearest to 5 and 4: every 90, one bus.
- Třešť, náměstí → Růžená: real 5 (13:35 14:35 15:35 16:35 18:35), typed 6 (12:05 13:35 15:05 16:35 18:05 19:35); back: real 4 (13:45 14:45 15:45 16:45), typed 6 (12:15 13:45 15:15 16:45 18:15 19:45)
- Off: Třešť, náměstí 14:35 → Růžená (-30); Růžená 14:45 → Třešť, náměstí (-30); Třešť, náměstí 15:35 → Růžená (+30); Růžená 15:45 → Třešť, náměstí (+30); Třešť, náměstí 18:35 → Růžená (+30)

## 342 Telč-Zadní Vydří-Borovná-Telč
Licences 764342. Draft: 342 every 120, 1 rows, 1.
This design: 342 + 343 every 480, 2 rows, 1 bus. Exact. Two loops from one stop, one bus instead of two, two rows: a switching pair that saves a bus.
- Off: none

## 343 Telč-Černíč-Radkov-Telč
Licences 764343. Draft: 343 every 480, 1 rows, 1.
This design: no line of its own. With 342.
- Off: none

## 350 Telč-Stará Říše-Předín-Třebíč
Licences 764350. Draft: 350 every 120, 2 rows, 1; 350 Předín every 480, 3 rows, 1.
This design: 350 every 120, 2 rows, 1 bus; 350 Ořechov every 480, 2 rows, 1 bus. Interval on the real minutes, plus the exact fifth bus, which is the only one through Ořechov.
- Telč, autobusové nádraží → Předín: real 5 (12:05 14:05 15:05 16:05 18:05), typed 5 (12:05 14:05 15:05 16:05 18:05); back: real 5 (13:26 14:26 15:26 17:26 19:26), typed 5 (13:26 14:26 15:26 17:26 19:26)
- Předín → Třebíč, železniční stanice: real 4 (12:30 14:30 16:30 18:30), typed 5 (12:30 14:30 15:32 16:30 18:30); back: real 5 (13:00 14:00 15:00 17:00 19:00), typed 5 (13:00 14:00 15:00 17:00 19:00)
- Off: none

## 400 Jihlava-Stonařov-Želetava-Moravské Budějovice
Licences 795400. Draft: 400 every 60, 2 rows, 3.
This design: 400 every 120, 2 rows, 2 buses; 400 Suchá every 120, 2 rows, 2 buses. Two intervals of 120 that make an hour together: the villages Rančířov, Vílanec and Suchá have 3 real buses out and 4 back towards Moravské Budějovice. The shift trips to BOSCH Pávov are all in the hours of the Suchá line.
- Jihlava, autobusové nádraží → Moravské Budějovice, autobusové nádraží: real 7 (12:32 13:35 14:35 15:35 16:35 17:32 18:32), typed 8 (12:32 13:35 14:32 15:35 16:32 17:35 18:32 19:35); back: real 7 (12:12 13:25 14:25 15:25 16:25 17:25 18:25), typed 8 (12:25 13:25 14:25 15:25 16:25 17:25 18:25 19:25)
- Jihlava, autobusové nádraží → Jihlava, BOSCH Pávov: real 2 (13:23 17:30), typed 4 (13:31 15:31 17:31 19:31); back: real 2 (14:15 18:15), typed 4 (12:15 14:15 16:15 18:15)
- Off: none

## 402 Jihlava-Stonařov-Pavlov-Telč
Licences 764402. Draft: 402 every 60, 2 rows, 3.
This design: 402 every 80, 2 rows, 2 buses. Interval, the nearest to 6 each way between Telč and Stonařov: every 80, 2 buses. On the real 13:30 from Jihlava and 13:40 from Telč; it runs close to 400 between Jihlava and Stonařov, as the real buses do.
- Jihlava, autobusové nádraží → Stonařov: real 4 (13:30 14:30 15:30 16:30), typed 6 (12:10 13:30 14:50 16:10 17:30 18:50); back: real 3 (14:06 15:06 16:06), typed 6 (12:46 14:06 15:26 16:46 18:06 19:26)
- Stonařov → Telč, autobusové nádraží: real 6 (13:01 13:54 14:54 15:54 16:54 19:01), typed 6 (12:34 13:54 15:14 16:34 17:54 19:14); back: real 6 (12:23 13:40 14:40 15:40 16:33 18:33), typed 6 (12:20 13:40 15:00 16:20 17:40 19:00)
- Off: Stonařov 13:01 → Telč, autobusové nádraží (+27); Jihlava, autobusové nádraží 15:30 → Telč, autobusové nádraží (-40); Telč, autobusové nádraží 15:40 → Jihlava, autobusové nádraží (-40); Telč, autobusové nádraží 18:33 → Stonařov (-27)

## 403 Jihlava-Stonařov-Nová Říše
Licences 764403. Draft: 403 every 480, 2 rows, 1; 403 Sedlatice every 480, 2 rows, 1.
This design: 403 every 480, 2 rows, 2 buses. Exact, 3 from Jihlava and 2 from Nová Říše, plus the evening pair to Dlouhá Brtnice; a fourth departure costs no bus.
- Jihlava, autobusové nádraží → Stonařov: real 3 (13:50 14:50 16:50), typed 4 (13:50 14:50 16:50 18:50); back: real 2 (13:28 15:28), typed 4 (13:28 15:30 17:28 18:58)
- Dlouhá Brtnice → Nová Říše, náměstí: real 4 (14:21 15:21 17:21 19:06), typed 4 (14:21 15:21 17:21 19:21); back: real 3 (12:52 14:52 18:22), typed 4 (12:52 14:54 16:52 18:22)
- Off: none

## 409 Jihlava-Cerekvička-Rosice-Vílanec,Loučky
Licences 764409, 795409. Draft: 409 every 480, 4 rows, 1.
This design: 409 every 480, 2 rows, 1 bus. Exact, 3 each way, one bus.
- Jihlava, autobusové nádraží → Cerekvička-Rosice, Rosice: real 3 (14:25 16:00 18:00), typed 3 (14:25 16:00 18:00); back: real 1 (16:22), typed 3 (12:21 15:07 16:42)
- Vílanec, Loučky → Jihlava, autobusové nádraží: real 2 (12:11 14:56), typed 3 (12:11 14:57 16:32); back: real 1 (14:25), typed 3 (14:25 16:00 18:00)
- Off: none

## 410 Jihlava-Puklice-Brtnice-Předín-Želetava/Nová Ves
Licences 764410. Draft: 410 every 60, 2 rows, 3; 410 + 337 every 480, 4 rows, 1.
This design: 410 every 80, 2 rows, 2 buses; 410 + 337 every 480, 4 rows, 1 bus. Interval, the nearest to 5 and 4: every 80, 2 buses, 5 to 10 minutes to turn at Jihlava with the slowest real trip. Offsets chosen with 412 (13:25, 14:55 …), not to leave Jihlava together: 13:15, 14:35, 15:55 …. 410 + 337: a switching pair that saves a bus, four rows, every trip real.
- Jihlava, autobusové nádraží → Brtnice, náměstí: real 6 (12:35 13:55 14:55 15:55 16:55 18:55), typed 7 (12:35 13:15 14:35 15:55 17:15 18:35 19:55); back: real 5 (12:37 13:37 14:52 15:37 16:37), typed 7 (12:39 13:59 14:52 15:19 16:39 17:59 19:19)
- Brtnice, náměstí → Předín: real 6 (12:29 14:23 15:23 16:23 17:23 19:23), typed 6 (12:23 13:43 15:03 16:23 17:43 19:03); back: real 5 (12:14 13:09 15:14 16:14 18:04), typed 6 (12:13 13:33 14:53 16:13 17:33 18:53)
- Předín → Želetava: real 4 (12:49 14:46 15:43 17:43), typed 6 (12:46 14:06 15:26 16:46 18:06 19:26); back: real 4 (13:00 15:05 16:05 17:55), typed 6 (12:05 13:25 14:45 16:05 17:25 18:45)
- Off: Želetava 13:00 → Jihlava, autobusové nádraží (-25); Jihlava, autobusové nádraží 13:55 → Želetava (-40); Želetava 17:55 → Brtnice, náměstí (+30)

## 412 Jihlava-Puklice-Brtnice,Přímělkov
Licences 764412. Draft: 412 every 60, 2 rows, 2.
This design: 412 every 180, 4 rows, 1 bus. Interval circuit of four rows every 180, one bus: every 90 minutes, 5 for 5 out and 5 for 4 back, three real minutes out kept. Two rows back, because Svatoslav has only the one road and Komárovice towards Jihlava only the other.
- Jihlava, autobusové nádraží → Brtnice, Střížov, II: real 5 (13:25 14:25 15:25 16:25 17:55), typed 5 (13:25 14:55 16:25 17:55 19:25); back: real 4 (14:08 15:12 16:08 18:28), typed 5 (12:36 14:08 15:36 17:08 18:36)
- Brtnice, Střížov, II → Brtnice, Přímělkov, II: real 2 (13:53 14:53), typed 6 (12:23 13:53 15:23 16:53 18:23 19:53); back: real 2 (14:04 15:08), typed 5 (12:30 14:04 15:30 17:04 18:30)
- Off: Jihlava, autobusové nádraží 14:25 → Brtnice, Přímělkov, II (-30); Brtnice, Přímělkov, II 15:08 → Jihlava, autobusové nádraží (-22); Jihlava, autobusové nádraží 15:25 → Brtnice, Střížov, II (+30); Brtnice, Střížov, II 16:08 → Jihlava, autobusové nádraží (+32)

## 413 Brtnice,Dolní Smrčné-Brtnice-Brtnice,Komárovice
Licences 764413. Draft: 413 every 480, 4 rows, 1.
This design: 413 every 90, 2 rows, 1 bus. Interval, the nearest to 4 each way.
- Brtnice, Uhřínovice, obec → Brtnice, náměstí: real 4 (12:31 13:31 14:31 16:31), typed 6 (12:01 13:31 15:01 16:31 18:01 19:31); back: real 4 (13:20 14:20 15:55 17:20), typed 5 (12:52 14:22 15:52 17:22 18:52)
- Brtnice, náměstí → Brtnice, Panská Lhota: real 5 (12:53 13:53 15:28 16:53 18:53), typed 6 (12:23 13:53 15:23 16:53 18:23 19:53); back: real 4 (13:11 14:11 15:46 17:11), typed 5 (12:43 14:13 15:43 17:13 18:43)
- Brtnice, Panská Lhota → Brtnice, Dolní Smrčné: real 3 (13:04 14:04 15:39), typed 5 (12:34 14:04 15:34 17:04 18:34); back: real 3 (13:08 14:08 15:43), typed 5 (12:39 14:09 15:39 17:09 18:39)
- Off: Brtnice, Komárovice 12:24 → Brtnice, Dolní Smrčné (+25); Brtnice, Dolní Smrčné 13:08 → Brtnice, Uhřínovice, obec (+29); Brtnice, Uhřínovice, obec 14:31 → Brtnice, náměstí (-30); Brtnice, náměstí 18:53 → Brtnice, Panská Lhota (+30)

## 420 Jihlava-Brtnice-Kněžice-Okříšky-Třebíč
Licences 766420. Draft: 420 every 60, 2 rows, 3.
This design: 420 every 60, 2 rows, 3 buses. Interval. To BOSCH Pávov over the whole road, because the three buses reach it anyway; so the four real shift trips keep their end. The 14:08 is the one fast trip (45 for 57 minutes).
- Jihlava, autobusové nádraží → Třebíč, autobusové nádraží: real 10 (12:28 13:28 14:08 14:28 14:38 15:28 16:28 17:28 18:28 19:40), typed 8 (12:28 13:28 14:28 15:28 16:28 17:28 18:28 19:28); back: real 7 (12:25 13:28 14:35 15:35 16:25 17:35 18:35), typed 8 (12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35)
- Jihlava, autobusové nádraží → Jihlava, BOSCH Pávov: real 2 (13:18 17:23), typed 8 (12:33 13:33 14:33 15:33 16:33 17:33 18:33 19:33); back: real 2 (14:17 18:13), typed 8 (12:13 13:13 14:13 15:13 16:13 17:13 18:13 19:13)
- Off: Jihlava, autobusové nádraží 13:25 → Jihlava, Motorpal hala (no row)

## 470 Střítež-Jihlava-Luka nad Jihlavou-Kamenice-Měřín
Licences 764470. Draft: 470 every 60, 2 rows, 3; 470 + 471 every 120, 2 rows, 2.
This design: 470 every 120, 4 rows, 3 buses; 470 JIPOCAR every 240, 2 rows, 1 bus; 470 + 471 every 120, 3 rows, 2 buses. Interval circuit with four rows, 3 buses: out always by Otín (5 real, 8 typed), back by turns, so Jeclov keeps its direct buses from Měřín. Shift pair every four hours. 470 + 471: through join, three links (14:25 / 14:27, 16:25 / 16:27, 14:28 / 14:40), every two hours; Kamenice, náměstí is a timing point on the way back. The row out takes the road of the 15:43, by Nové Domky and Jeclov.
- Jihlava, autobusové nádraží → Kamenice, náměstí: real 11 (12:13 13:13 13:43 14:13 14:43 15:13 15:43 16:13 16:43 17:43 18:43), typed 14 (12:13 13:13 13:43 14:13 14:43 15:13 15:43 16:13 17:13 17:43 18:13 18:43 19:13 19:43); back: real 9 (12:32 13:10 14:10 14:40 15:10 16:10 16:40 18:10 19:10), typed 14 (12:10 12:32 12:40 13:10 14:10 14:40 15:10 16:10 16:32 16:40 17:10 18:10 18:40 19:10)
- Kamenice, náměstí → Měřín, náměstí: real 6 (12:51 13:51 14:51 15:51 17:21 18:21), typed 8 (12:51 13:51 14:51 15:51 16:51 17:51 18:51 19:51); back: real 7 (12:54 13:54 14:54 15:54 16:54 17:54 18:54), typed 8 (12:54 13:54 14:54 15:54 16:54 17:54 18:54 19:54)
- Off: Kamenice, škola 12:20 → Kamenice, Kamenička (+30); Jihlava, autobusové nádraží 16:43 → Měřín, náměstí (-30)

## 472 Jihlava-Velký Beranov-Kamenice-Měřín
Licences 764472. Draft: 472 every 480, 1 rows, 1.
This design: 472 + 471 every 120, 3 rows, 2 buses. 472 + 471: through join, two links (13:27 / 13:30, 15:27 / 15:30), every two hours; with 470 + 471 it carries all trips of 471. The way back as the marked morning run 471 → 472 (Třebíč 6:05, Kamenice, škola 7:04 / 7:10).
- Jihlava, autobusové nádraží → Kamenice, škola: real 2 (12:55 14:55), typed 4 (12:55 14:55 16:55 18:55); back: real 1 (15:30), typed 4 (13:30 15:30 17:30 19:30)
- Off: Jihlava, autobusové nádraží 13:35 → Měřín, náměstí (+40); Měřín, náměstí 14:10 → Jihlava, autobusové nádraží (+35)

## 911 Dačice-Mrákotín-Telč
Licences 340911. Draft: no line of its own.
This design: 911 every 120, 2 rows, 1 bus. Interval: every two hours has all six real minutes, 4 for 3, one bus. Turn of 1 minute at Telč as in the timetable.
- Dačice, autobusové nádraží → Telč, autobusové nádraží: real 3 (12:20 14:20 16:20), typed 4 (12:20 14:20 16:20 18:20); back: real 3 (13:00 15:00 17:00), typed 4 (13:00 15:00 17:00 19:00)
- Off: none

## 931 Telč-Mrákotín-Studená
Licences 764931, 766931, 769931. Draft: 931 every 480, 4 rows, 1.
This design: 931 every 480, 2 rows, 1 bus; 931 Hostětice every 480, 2 rows, 1 bus. Exact, two lines: the road by Hostětice has its own departure towards Studená.
- Telč, autobusové nádraží → Studená, ulice 1. máje, autobusová stanice: real 3 (12:26 14:06 18:36), typed 3 (12:26 14:06 18:36); back: real 2 (12:57 15:27), typed 3 (12:57 15:27 19:07)
- Off: none

## 932 Telč-Nová Říše-Želetava
Licences 764932. Draft: 932 every 480, 6 rows, 1.
This design: 932 every 480, 4 rows, 1 bus. Exact, four rows, one bus as in reality.
- Telč, autobusové nádraží → Krasonice: real 4 (12:07 14:05 15:00 17:00), typed 4 (12:07 14:05 15:00 17:00); back: real 3 (12:50 14:33 16:00), typed 4 (12:50 14:33 16:00 17:25)
- Krasonice → Želetava: real 2 (12:28 15:21), typed 2 (12:28 15:21); back: real 2 (12:40 15:50), typed 2 (12:40 15:50)
- Off: none

## 933 Telč-Dačice-Jemnice
Licences 764933. Draft: 933 every 480, 3 rows, 1.
This design: 933 every 480, 4 rows, 1 bus. Exact, four rows, one bus.
- Telč, autobusové nádraží → Dačice, autobusové nádraží: real 2 (13:20 16:55), typed 2 (13:20 16:55); back: real 1 (14:20), typed 2 (12:57 14:20)
- Dačice, autobusové nádraží → Jemnice, autobusové nádraží: real 1 (17:26), typed 1 (17:26); back: real 0 (), typed 1 (12:28)
- Off: none

## 934 Stará Říše - Nová Říše - Dačice
Licences 766934. Draft: 934 every 120, 2 rows, 1.
This design: 934 every 480, 2 rows, 1 bus. Exact, 2 each way.
- Stará Říše → Dačice, autobusové nádraží: real 2 (13:00 15:00), typed 2 (13:00 15:00); back: real 2 (12:17 14:17), typed 2 (12:17 14:17)
- Off: none

## Left out of the reading

- No trip was left out as day-specific.
- 760999 Jihlava – České Budějovice and 841201 Měřín – Zhoř – Polná have no timetable on 12 January 2027. No village depends on them: 841201 is run by ČSAD as 844201 (201).

## Coverage

519 stops served 13:00–19:00, 493 on this page's lines, 11 on none:
- Polná, rozcestí Filipovské Chaloupky (181): Only the 14:11 and the 14:31 of 181 stop there; 180 (Žďársko page) does all day.
- Jihlava, Heroltice, Švábka (184): On 184's trips at 13:02 and 13:20; line 4 of the Jihlava town network stops there.
- Jihlava, Heroltice (184): On 184's trips at 13:02 and 13:20; line 4 of the Jihlava town network ends there.
- Nadějov, u křížku (202): On the 13:32 of 202 from Arnolec, which goes round by Zhoř; Nadějov has its other stop on every bus.
- Jihlava, Motorpal hala (331, 420): A factory stop where single trips of 331 and 420 start or end; trolleybuses and line 8 of the Jihlava town network stop there.
- Třešť, učiliště (336): On the 13:00 of 336 and in the morning on 330; the other stops of Třešť have a bus all day.
- Třebíč, Sýpky (420): On 420's trips to and from Třebíč, Znojemská (12:05, 14:08 and 14:38); Třebíč town lines stop there.
- Třebíč, Na Holečku (420): On 420's trips to and from Třebíč, Znojemská (12:05, 14:08 and 14:38); Třebíč town lines stop there.
- Třebíč, Marie Majerové (420): On 420's trips to and from Třebíč, Znojemská (12:05, 14:08 and 14:38); Třebíč town lines stop there.
- Třebíč, Hotel Atom (420): On 420's trips to and from Třebíč, Znojemská (12:05, 14:08 and 14:38); Třebíč town lines stop there.
- Třebíč, Znojemská (420): On 420's trips to and from Třebíč, Znojemská (12:05, 14:08 and 14:38); Třebíč town lines stop there.

`places_check.py` over the seven pages: no settlement of this page without a typed line. Single stops with a bus only in the morning: Dačice, Komenského; Mrákotín, Dobrá Voda, obec; Studená, Horní Bolíkov and škola.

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

