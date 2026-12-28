# Step 4 audit, ODIS regional sheets

Timed legs: 162; ok 80, EMPTY 80, MORE 0, FEWER 2; failing legs FIXABLE 81, IRREGULAR 1. (-) = window slot without a real departure within 3 min.

## lounsko-chomutovsko: 162 timed legs, 80 ok, 80 EMPTY, 0 MORE, 2 FEWER (0 auto, 162 hand); failing: 81 FIXABLE, 1 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 526001 | MHD Kadaň 1 | 160 | Kadaň, Strážiště → nemocnice dětské oddělení | EMPTY | hand | 12:50(-) 15:30 18:10(-) | 13:05 15:30 17:30 | FIXABLE: every 480 1:30 5:05 7:30 (3 exact over the day) |
| 526001 | MHD Kadaň 1 | 160 | Kadaň, nemocnice dětské oddělení → Strážiště | EMPTY | hand | 13:07(-) 15:47(-) 18:27(-) | 12:45 13:25 | FIXABLE: every 480 4:45 5:25 (2 exact over the day) |
| 526001 | MHD Kadaň 1 | 160 | Kadaň, Strážiště → nemocnice dětské oddělení | EMPTY | hand | 13:55(-) 16:35 19:15(-) | 13:45 14:50 16:35 | FIXABLE: every 480 0:35 5:45 6:50 (3 exact over the day) |
| 526001 | MHD Kadaň 1 | 160 | Kadaň, nemocnice dětské oddělení → Strážiště | EMPTY | hand | 14:30(-) 17:10 19:50(-) | 14:05 15:13 17:10 | FIXABLE: every 480 1:10 6:05 7:13 (3 exact over the day) |
| 526002 | MHD Kadaň 2 | 60 | Kadaň, Polní → nemocnice dětské oddělení | EMPTY | hand | 16:20(-) 17:20 | 16:32 17:20 | FIXABLE: every 160 0:32 1:20 (3 exact over the day) |
| 526002 | MHD Kadaň 2 | 60 | Kadaň, nemocnice dětské oddělení → Polní | EMPTY | hand | 16:45(-) 17:45 | 17:00 17:45 | FIXABLE: every 160 1:00 1:45 (4 exact over the day) |
| 526003 | MHD Kadaň 3 | 480 | Kadaň, Jungmanova → Brodce | EMPTY | hand | 14:15 15:49(-) | 14:15 | FIXABLE: every 480 6:15 (1 exact over the day) |
| 527356 | MHD Klášterec 356 | 60 | Klášterec nad Ohří, železniční stanice → železniční stanice | EMPTY | hand | 15:56 16:56(-) | 15:10 15:55 16:52 | FIXABLE: every 60 :52 :55 (6 exact over the day) |
| 527357 | MHD Klášterec 357 | 480 | Klášterec nad Ohří, Petlérská → IP Verne III | EMPTY | hand | 13:20 14:35(-) 15:20(-) | 13:20 | FIXABLE: every 480 5:20 (2 exact over the day) |
| 527357 | MHD Klášterec 357 | 480 | Klášterec nad Ohří, Vernéřov, IP Verne III → Petlérská | EMPTY | hand | 14:18 14:54(-) 15:39 | 14:18 14:47 15:37 | FIXABLE: every 480 6:18 6:47 7:37 (4 exact over the day) |
| 565001 | MHD Louny 1 | 60 | Louny, otočka u kotelny → železniční stanice | EMPTY | hand | 14:42(-) 15:42 | 14:35 15:00 15:45 | FIXABLE: every 120 0:35 1:00 1:45 (6 exact over the day) |
| 565001 | MHD Louny 1 | 60 | Louny, železniční stanice → otočka u kotelny | EMPTY | hand | 15:27(-) 16:27(-) | 14:35 14:50 15:15 16:15 | FIXABLE: every 120 0:15 0:35 0:50 1:15 (7 exact over the day) |
| 565001 | MHD Louny 1 Obora | 120 | Louny, EPL hlavní vrátnice → Obora | EMPTY | hand | 12:10(-) 14:10(-) 16:10(-) 18:10(-) | 13:20 14:30 15:40 | FIXABLE: every 480 5:20 6:30 7:40 (3 exact over the day) |
| 565001 | MHD Louny 1 Obora | 120 | Obora → EPL hlavní vrátnice | EMPTY | hand | 12:42(-) 14:42 16:42(-) 18:42(-) | 14:00 14:40 15:05 16:05 | FIXABLE: every 480 0:05 6:00 6:40 7:05 (4 exact over the day) |
| 565002 | MHD Louny 2 | 60 | Postoloprty, Březno, rozcestí skanzen → železniční stanice | EMPTY | hand | 15:04(-) 16:04(-) | 15:15 15:24 16:24 16:54 | FIXABLE: every 90 0:15 0:24 1:24 (8 exact over the day) |
| 565002 | MHD Louny 2 | 60 | Louny, železniční stanice → rozcestí skanzen | FEWER | hand | 15:35 16:35 | 15:10 15:15 15:35 15:45 16:35 | FIXABLE: every 120 0:35 1:10 1:15 1:35 1:45 (13 exact over the day) |
| 565002 | MHD Louny 2 Vršovice | 60 | Louny, otočka u kotelny → Vršovice | EMPTY | hand | 15:33(-) 16:33(-) | 16:00 | FIXABLE: every 120 0:00 (2 exact over the day) |
| 565002 | MHD Louny 2 Vršovice | 60 | Vršovice → otočka u kotelny | EMPTY | hand | 15:04 16:04(-) | 15:05 | FIXABLE: every 480 7:05 (1 exact over the day) |
| 565003 | MHD Louny 3 | 60 | Louny, otočka u kotelny → železniční stanice | EMPTY | hand | 15:20(-) 16:20(-) | 15:50 | FIXABLE: every 160 2:30 (2 exact over the day) |
| 565003 | MHD Louny 3 | 60 | Louny, železniční stanice → otočka u kotelny | EMPTY | hand | 15:50(-) 16:50 | 16:00 16:50 | FIXABLE: every 80 0:00 (3 exact over the day) |
| 566001 | MHD Žatec 1 | 60 | Žatec, železniční stanice → Bezděkov | EMPTY | hand | 15:35 16:35(-) | 15:35 16:12 | FIXABLE: every 96 0:12 1:11 (3 exact over the day) |
| 566001 | MHD Žatec 1 | 60 | Žatec, Bezděkov → železniční stanice | EMPTY | hand | 15:30(-) 16:30(-) | 15:00 15:35 | FIXABLE: every 180 0:00 0:35 (3 exact over the day) |
| 566001 | MHD Žatec 1 Velichov | 120 | Žatec, železniční stanice → Bezděkov | EMPTY | hand | 12:05(-) 14:05 16:05(-) 18:05(-) | 14:05 16:31 18:00 | FIXABLE: every 480 0:31 2:00 6:05 (3 exact over the day) |
| 566001 | MHD Žatec 1 Velichov | 120 | Žatec, Bezděkov → železniční stanice | EMPTY | hand | 13:01 15:01(-) 17:01(-) 19:01(-) | 12:58 16:47 | FIXABLE: every 480 0:47 4:58 (2 exact over the day) |
| 560 | 560 | 120 | Načetín → železniční stanice | EMPTY | hand | 13:54(-) 15:54 17:54 19:54 | 13:44 15:54 17:54 19:55 | FIXABLE: every 480 1:54 3:55 5:44 7:54 (4 exact over the day) |
| 561 | 561 | 120 | Boleboř → poliklinika | EMPTY | hand | 13:07 15:07 17:07 19:07(-) | 13:07 15:07 17:08 | FIXABLE: every 480 1:08 5:07 7:07 (3 exact over the day) |
| 565 | 565 | 120 | Most, nádraží → Radonice | EMPTY | hand | 12:20 14:20 16:20(-) 18:20(-) | 12:21 14:19 18:24 | FIXABLE: every 360 0:21 0:24 (3 exact over the day) |
| 565 | 565 | 120 | Radonice → nádraží | EMPTY | hand | 13:50 15:50(-) 17:50(-) 19:50(-) | 13:50 | FIXABLE: every 480 5:50 (1 exact over the day) |
| 565 | 565 Chbany | 120 | Vysoká Pec → Chbany | EMPTY | hand | 12:08(-) 14:08(-) 16:08(-) 18:08(-) | 12:15 12:45 13:45 14:46 15:45 16:45 17:47 18:47 19:48 | FIXABLE: every 360 0:15 0:45 1:45 2:46 3:45 4:45 5:47 (13 exact over the day) |
| 565 | 565 Chbany | 120 | Chbany → Vysoká Pec | EMPTY | hand | 13:08 15:08(-) 17:08 19:08(-) | 13:06 17:06 19:13 | FIXABLE: every 480 1:06 3:13 5:06 (3 exact over the day) |
| 568 | 568 | 60 | Chomutov, autobusové nádraží → železniční stanice | EMPTY | hand | 14:33 15:33(-) | 14:31 15:25 | FIXABLE: every 120 0:31 1:25 (3 exact over the day) |
| 568 | 568 | 60 | Jirkov, železniční stanice → autobusové nádraží | EMPTY | hand | 14:43(-) 15:43(-) | 14:48 15:48 | FIXABLE: every 60 :48 (8 exact over the day) |
| 569 | 569 | 90 | Chomutov, železniční stanice → Velemyšleves | EMPTY | hand | 16:55(-) | 16:13 | FIXABLE: every 120 0:13 (7 exact over the day) |
| 580 | 580 | 180 | Chomutov, autobusové nádraží → náměstí | EMPTY | hand | 14:15 17:15(-) | 14:15 15:10 17:10 | FIXABLE: every 480 1:10 6:15 7:10 (4 exact over the day) |
| 580 | 580 | 180 | Klášterec nad Ohří, náměstí → autobusové nádraží | EMPTY | hand | 12:13(-) 15:13 18:13 | 15:13 18:13 | FIXABLE: every 480 2:13 7:13 (2 exact over the day) |
| 580 | 580 Verne | 480 | Chomutov, autobusové nádraží → Kulturní centrum | FEWER | hand | 13:05 15:10 | 13:05 14:15 15:10 17:10 | FIXABLE: every 480 1:10 5:05 6:15 7:10 (6 exact over the day) |
| 580 | 580 Verne | 480 | Klášterec nad Ohří, Kulturní centrum → autobusové nádraží | EMPTY | hand | 14:03 16:08(-) | 14:03 15:16 18:16 | FIXABLE: every 360 2:03 3:16 (3 exact over the day) |
| 586 | 586 | 120 | Chomutov, autobusové nádraží → autobusová stanice | EMPTY | hand | 13:05 15:05 17:05 19:05(-) | 13:05 15:05 17:05 | FIXABLE: every 360 3:05 5:05 (3 exact over the day) |
| 586 | 586 | 120 | Vejprty, autobusová stanice → autobusové nádraží | EMPTY | hand | 12:05 14:05(-) 16:05 18:05(-) | 12:05 14:13 16:05 18:13 | FIXABLE: every 240 0:05 2:13 (5 exact over the day) |
| 588 | 588 | 120 | Chomutov, železniční stanice → Hora Svatého Šebestiána | EMPTY | hand | 13:05 15:05 17:05 19:05(-) | 13:05 15:05 17:08 18:38 | FIXABLE: every 480 1:08 2:38 5:05 7:05 (4 exact over the day) |
| 588 | 588 | 120 | Hora Svatého Šebestiána → železniční stanice | EMPTY | hand | 12:24(-) 14:24 16:24 18:24 | 14:24 16:24 18:24 19:24 | FIXABLE: every 480 0:24 2:24 3:24 6:24 (5 exact over the day) |
| 591 | 591 | 120 | Tušimice, důl Merkur → pošta | EMPTY | hand | 13:32 15:32 17:32 19:32(-) | 13:32 15:32 17:32 | FIXABLE: every 480 1:32 5:32 7:32 (3 exact over the day) |
| 591 | 591 Okounov | 120 | Tušimice, důl Merkur → obecní úřad | EMPTY | hand | 12:32(-) 14:32 16:32 18:32 | 14:32 16:32 18:32 | FIXABLE: every 480 0:32 2:32 6:32 (3 exact over the day) |
| 591 | 591 Okounov | 120 | Okounov, obecní úřad → důl Merkur | EMPTY | hand | 13:36 15:36 17:36(-) 19:36(-) | 13:36 15:36 17:27 19:31 | FIXABLE: every 480 1:27 3:31 5:36 7:36 (4 exact over the day) |
| 591 | 591 Verne | 480 | Kadaň, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:10 14:10 15:30(-) 17:10 | 13:10 14:10 17:10 | FIXABLE: every 480 1:10 5:10 6:10 (3 exact over the day) |
| 591 | 591 Verne | 480 | Klášterec nad Ohří, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:31 14:31(-) 16:00(-) 18:15 | 13:30 14:26 18:15 | FIXABLE: every 480 2:15 5:30 6:26 (3 exact over the day) |
| 593 | 593 | 120 | Kadaň, autobusové nádraží → Petlery | EMPTY | hand | 12:12 14:12 16:12 18:12(-) | 12:12 14:12 16:12 | FIXABLE: every 480 0:12 4:12 6:12 (3 exact over the day) |
| 593 | 593 | 120 | Petlery → autobusové nádraží | EMPTY | hand | 13:06 15:06 17:06 19:06(-) | 13:06 15:06 17:06 | FIXABLE: every 480 1:06 5:06 7:06 (3 exact over the day) |
| 598 | 598 | 120 | Podbořany, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:30 15:30 17:30(-) 19:30(-) | 13:30 15:30 | FIXABLE: every 480 5:30 7:30 (2 exact over the day) |
| 599 | 599 | 60 | Podbořany, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:40 16:40(-) | 15:40 16:46 | FIXABLE: every 120 0:46 1:40 (6 exact over the day) |
| 703 | 703 | 480 | Třebívlice, náměstí → ČSAD | EMPTY | hand | 14:39 15:38 16:20(-) 18:38 | 14:39 15:38 18:38 | FIXABLE: every 480 2:38 6:39 7:38 (3 exact over the day) |
| 704 | 704 | 120 | Libčeves, Řisuty → EPL hlavní vrátnice | EMPTY | hand | 13:31 15:31 17:31 19:31(-) | 13:31 15:31 17:31 | FIXABLE: every 480 1:31 5:31 7:31 (3 exact over the day) |
| 705 | 705 | 60 | Peruc, Telce → EPL hlavní vrátnice | EMPTY | hand | 16:06 17:06(-) | 16:06 | FIXABLE: every 180 1:06 (3 exact over the day) |
| 716 | 716 | 90 | Louny, autobusové nádraží → Pnětluky | EMPTY | hand | 13:30 15:00(-) | 13:30 14:30 | FIXABLE: every 60 :30 (5 exact over the day) |
| 717 | 717 | 480 | Tuchořice, Třeskonice → škola | EMPTY | hand | 14:25 15:45(-) | 14:25 | FIXABLE: every 480 6:25 (1 exact over the day) |
| 721 | 721 Počerady | 120 | Louny, autobusové nádraží → Elna | EMPTY | hand | 13:20 15:20 17:20(-) 19:20(-) | 12:50 13:20 13:50 14:20 14:50 15:20 15:50 16:20 17:10 18:40 | FIXABLE: every 360 0:40 1:20 2:20 2:50 3:20 3:50 4:20 5:10 (10 exact over the day) |
| 721 | 721 Počerady | 120 | Výškov, Počerady, Elna → autobusové nádraží | EMPTY | hand | 12:07(-) 14:07 16:07 18:07 | 14:07 15:07 16:07 18:07 | FIXABLE: every 480 0:07 2:07 6:07 7:07 (5 exact over the day) |
| 726 | 726 | 120 | Postoloprty → Postoloprty | EMPTY | hand | 12:05(-) 14:05 16:05 18:05(-) | 14:05 16:05 | FIXABLE: every 480 0:05 6:05 (2 exact over the day) |
| 732 | 732 Komořany | 480 | Chomutov, autobusové nádraží → Obránců míru | EMPTY | hand | 13:50(-) 16:36 | 16:36 | FIXABLE: every 480 0:36 (1 exact over the day) |
| 735 | 735 | 120 | Žatec, autobusové nádraží → Elna | EMPTY | hand | 13:40 15:40 17:40(-) 19:40(-) | 12:30 13:40 15:40 | FIXABLE: every 480 4:30 5:40 7:40 (3 exact over the day) |
| 735 | 735 | 120 | Výškov, Počerady, Elna → autobusové nádraží | EMPTY | hand | 12:39 14:39 16:39 18:39(-) | 12:39 14:39 16:39 | FIXABLE: every 480 0:39 4:39 6:39 (3 exact over the day) |
| 738 | 738 | 480 | Postoloprty → autobusové nádraží | EMPTY | hand | 14:55 16:10(-) | 14:55 | FIXABLE: every 480 6:55 (1 exact over the day) |
| 741 | 741 | 120 | Žatec, autobusové nádraží → Pnětluky | EMPTY | hand | 13:08(-) 15:08 17:08 19:08(-) | 12:13 15:08 17:08 18:20 | FIXABLE: every 480 1:08 2:20 4:13 7:08 (4 exact over the day) |
| 741 | 741 | 120 | Pnětluky → autobusové nádraží | EMPTY | hand | 12:05(-) 14:05(-) 16:05 18:05(-) | 13:08 16:05 17:25 | FIXABLE: every 480 0:05 1:25 5:08 (3 exact over the day) |
| 743 | 743 | 120 | Žatec, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:00(-) 15:00 17:00 19:00 | 13:05 15:00 17:00 19:00 | FIXABLE: every 480 1:00 3:00 5:05 7:00 (5 exact over the day) |
| 743 | 743 Libořice | 480 | Libořice → autobusové nádraží | EMPTY | hand | 13:26(-) | 13:50 | FIXABLE: every 480 5:50 (1 exact over the day) |
| 744 | 744 | 120 | Žatec, železniční stanice → Blatno | EMPTY | hand | 13:28 15:28 17:28 19:28(-) | 13:28 15:28 17:28 | FIXABLE: every 480 1:28 5:28 7:28 (3 exact over the day) |
| 744 | 744 | 120 | Blatno → železniční stanice | EMPTY | hand | 13:16 15:16 17:16(-) 19:16 | 13:16 15:16 17:21 19:16 | FIXABLE: every 360 1:16 3:16 5:21 (5 exact over the day) |
| 744 | 744 + 745 | 480 | Blatno → autobusové nádraží | EMPTY | hand | 19:40(-) | 19:16 | FIXABLE: every 480 3:16 (1 exact over the day) |
| 745 | 745 | 120 | Lubenec, Ležky → železniční stanice | EMPTY | hand | 12:31 14:31 16:31 18:31(-) | 12:31 14:29 16:31 | FIXABLE: every 480 0:31 4:31 6:29 (4 exact over the day) |
| 750 | 750 | 120 | Podbořany, autobusové nádraží → železniční stanice | EMPTY | hand | 13:05 15:05 17:05 19:05(-) | 13:05 15:05 17:05 | FIXABLE: every 360 3:05 5:05 (3 exact over the day) |
| 764 | 764 | 120 | Podbořany, autobusové nádraží → Velká Černoc | EMPTY | hand | 13:05 15:05 17:05 19:05(-) | 13:05 15:05 17:05 | FIXABLE: every 480 1:05 5:05 7:05 (3 exact over the day) |
| 764 | 764 | 120 | Měcholupy, Velká Černoc → autobusové nádraží | EMPTY | hand | 12:25(-) 14:25 16:25 18:25(-) | 14:25 16:25 | FIXABLE: every 480 0:25 6:25 (2 exact over the day) |
| 766 | 766 | 120 | Podbořany, autobusové nádraží → Kralovice | EMPTY | hand | 13:00 15:00 17:00 19:00(-) | 13:00 15:00 17:00 | FIXABLE: every 360 3:00 5:00 (4 exact over the day) |
| 768 | 768 | 120 | Podbořanský Rohozec → autobusové nádraží | EMPTY | hand | 13:35 15:35 17:35 19:35(-) | 13:35 15:35 17:35 | FIXABLE: every 480 1:35 5:35 7:35 (4 exact over the day) |
| 768 | 768 | 120 | Podbořany, autobusové nádraží → Vroutek | EMPTY | hand | 12:05(-) 14:05 16:05 18:05(-) | 14:05 16:05 | FIXABLE: every 480 0:05 6:05 (2 exact over the day) |
| 768 | 768 | 120 | Vroutek → autobusové nádraží | EMPTY | hand | 12:30(-) 14:30 16:30 18:30(-) | 14:30 16:30 | FIXABLE: every 480 0:30 6:30 (2 exact over the day) |
| 152101 | 152101 Most | 120 | Praha, ÚAN Florenc → autobusové nádraží | EMPTY | hand | 12:00 14:00 16:00(-) 18:00 | 12:00 14:00 16:30 18:00 19:00 | FIXABLE: every 360 0:00 1:00 2:00 4:30 (6 exact over the day) |
| 152101 | 152101 Most | 120 | Chomutov, autobusové nádraží → ÚAN Florenc | EMPTY | hand | 12:55 14:55 16:55(-) 18:55(-) | 12:55 14:55 | FIXABLE: every 480 4:55 6:55 (2 exact over the day) |
| 152101 | 152101 | 120 | Praha, ÚAN Florenc → autobusové nádraží | EMPTY | hand | 13:00(-) 15:00 17:00 19:00 | 15:00 17:00 19:00 | FIXABLE: every 480 1:00 3:00 7:00 (3 exact over the day) |
| 152101 | 152101 | 120 | Chomutov, autobusové nádraží → ÚAN Florenc | EMPTY | hand | 13:55 15:55(-) 17:55 19:55(-) | 13:55 17:55 | FIXABLE: every 240 1:55 (2 exact over the day) |
| 156100 | 156100 | 480 | Žatec, autobusové nádraží → Hradčanská | EMPTY | hand | 15:26(-) |  | IRREGULAR |
