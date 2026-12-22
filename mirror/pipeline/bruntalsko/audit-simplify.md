# Simplify check, bruntalsko

1. LIMIT: 0 every-480 Simutrans lines over the limit (before: 1)
2. SWITCH: 7 Simutrans lines change number; each must be a through join
   851 851 + 852: 851 / 852
   815 814 + 815: 814 / 815
   815 816 + 815: 815 / 816
   833 833 + 902: 833 / 902
   833 833 + 831: 831 / 833
   865 865 + 866: 865 / 866
   865 865 + 866 Dětřichovice: 865 / 866

3-4. TRIPS and RATE of the public lines that changed (37): real trips 12:00-20:00 | slot within 3 min before → now | within 10 min now | reaching the real end before → now | typed departures before → now
   801      real  30 |  20 →  18 |  27 |  22 →  25 |  48 →  36
   802      real  10 |   4 →   3 |   6 |   5 →   6 |  12 →  12
   805      real   8 |   5 →   4 |   5 |   5 →   5 |   6 →  10
   811      real  12 |   7 →   6 |   8 |  10 →   8 |  21 →  12
   814      real   9 |   3 →   8 |   9 |   5 →   9 |   7 →   9
   816      real   6 |   2 →   6 |   6 |   2 →   6 |   6 →   7
   817      real   5 |   1 →   5 |   5 |   2 →   5 |   6 →   5
   818      real  16 |  13 →  16 |  16 |  11 →  16 |  16 →  18
   819      real  13 |   5 →   3 |   4 |   8 →   4 |  12 →  16
   822      real   9 |   4 →   4 |   6 |   4 →   6 |  12 →  10
   831      real   7 |   3 →   6 |   6 |   3 →   6 |   4 →   9
   832      real   8 |   2 →   2 |   3 |   2 →   3 |   6 →   8
   833      real  12 |   3 →  11 |  12 |   4 →  12 |   6 →  11
   851      real   6 |   3 →   6 |   6 |   3 →   6 |   4 →   6
   861      real  12 |   6 →   6 |  10 |  10 →  10 |  16 →  16
   862      real  12 |   5 →   4 |   6 |   6 →   6 |   8 →  13
   863      real  11 |   4 →   2 |   3 |   5 →   3 |   8 →  12
   865      real   8 |   7 →   8 |   8 |   6 →   8 |   6 →   8
   866      real   8 |   6 →   4 |   6 |   6 →   6 |   6 →   5   THIN
   873      real   4 |   2 →   3 |   3 |   2 →   3 |   4 →   4
   874      real   7 |   2 →   7 |   7 |   2 →   7 |   6 →   6
   877      real  14 |   6 →   9 |  10 |   6 →  10 |  10 →  17
   878      real   6 |   4 →   6 |   6 |   4 →   6 |   4 →   6
   879      real   4 |   2 →   4 |   4 |   2 →   4 |   4 →   4
   880      real  11 |   6 →   3 |   7 |   8 →   7 |  16 →  16
   885      real   7 |   6 →   5 |   5 |   5 →   5 |   8 →   6   THIN
   891      real  12 |  12 →  12 |  12 |  10 →  11 |  16 →  18
   901      real  10 |   5 →   7 |   8 |   6 →   8 |   8 →  10
   902      real   8 |   6 →   8 |   8 |   7 →   8 |  10 →   9
   907      real   7 |   6 →   7 |   7 |   6 →   7 |   6 →   8
   909      real  14 |   4 →   8 |   9 |   6 →   9 |  14 →  17
   910      real  12 |   4 →   6 |   7 |   5 →   7 |   8 →  12
   911      real   6 |   4 →   6 |   6 |   4 →   6 |   4 →   6
   912      real   4 |   2 →   4 |   4 |   2 →   4 |   4 →   4
   913      real   1 |   1 →   1 |   1 |   1 →   1 |   2 →   2
   921      real   6 |   2 →   6 |   6 |   2 →   6 |   2 →   6
   922      real  10 |   8 →  10 |  10 |   8 →  10 |   8 →  10

LOST trips (had a slot, now none within 10 min or cut short): 29
   801/48 Krnov, průmyslová zóna IV 14:16 → Krnov, nemocnice 14:46: nearest slot 11 min off
   801/57 Krnov, nemocnice 15:45 → Krnov, průmyslová zóna IV 16:08: its slot stops short of the last stop
   805/14 Krnov, Hlubčická točna 13:25 → Krnov, Chomýž, točna 13:55: nearest slot 15 min off
   811/14 Horní Benešov, autobusová stanice 12:45 → Krnov, autobusová stanice 13:27: nearest slot 25 min off
   811/24 Horní Benešov, RD závod 18:37 → Krnov, autobusová stanice 19:20: nearest slot 20 min off
   811/21 Krnov, autobusová stanice 19:45 → Horní Benešov, autobusová stanice 20:21: nearest slot 40 min off
   819/18 Bruntál, autobusová stanice 14:20 → Krnov, autobusová stanice 15:02: nearest slot 20 min off
   819/17 Krnov, autobusová stanice 14:25 → Bruntál, autobusová stanice 15:12: nearest slot 25 min off
   819/19 Krnov, autobusová stanice 14:35 → Bruntál, autobusová stanice 15:22: nearest slot 25 min off
   819/28 Bruntál, autobusová stanice 15:40 → Krnov, autobusová stanice 16:27: nearest slot 20 min off
   819/23 Krnov, autobusová stanice 17:15 → Bruntál, autobusová stanice 17:57: nearest slot 15 min off
   832/12 Osoblaha, autobusová stanice 12:51 → Krnov, autobusová stanice 14:06: nearest slot 21 min off
   832/16 Osoblaha, autobusová stanice 15:45 → Krnov, autobusová stanice 17:02: nearest slot 45 min off
   862/23 Bruntál, železniční stanice 16:05 → Karlova Studánka, dolní parkoviště 16:54: nearest slot 40 min off
   862/26 Karlova Studánka, dolní parkoviště 17:15 → Bruntál, železniční stanice 17:55: nearest slot 18 min off
   862/27 Bruntál, železniční stanice 19:10 → Karlova Studánka, dolní parkoviště 19:49: nearest slot 35 min off
   863/17 Bruntál, autobusová stanice 14:20 → Vrbno p.Prad., rozcestí Ludvíkov 15:10: nearest slot 25 min off
   863/24 Vrbno p.Prad., rozcestí Ludvíkov 16:15 → Bruntál, autobusová stanice 17:08: nearest slot 40 min off
   863/21 Bruntál, autobusová stanice 16:25 → Vrbno p.Prad., rozcestí Ludvíkov 17:15: nearest slot 30 min off
   863/26 Vrbno p.Prad., rozcestí Ludvíkov 18:15 → Bruntál, autobusová stanice 19:08: nearest slot 20 min off
   866/13 Světlá Hora, autobusová stanice 13:40 → Světlá Hora, Podlesí 13:54: nearest slot 19 min off
   866/15 Světlá Hora, autobusová stanice 14:02 → Andělská Hora, autobusová stanice 14:06: nearest slot 41 min off
   880/23 Rýmařov, autobusová stanice 16:00 → Stará Ves, Anenská Huť 16:15: nearest slot 12 min off
   880/24 Stará Ves, Anenská Huť 16:15 → Rýmařov, autobusová stanice 16:30: nearest slot 20 min off
   880/17 Rýmařov, autobusová stanice 17:30 → Stará Ves, škola 17:40: nearest slot 18 min off
   885/7 Karlova Studánka, Hvězda autobusová stanice 13:10 → Malá Morávka, Ovčárna točna 13:25: nearest slot 60 min off
   909/15 Bruntál, železniční stanice 12:50 → Moravský Beroun, náměstí 13:43: nearest slot 25 min off
   909/23 Bruntál, železniční stanice 14:45 → Moravský Beroun, náměstí 15:53: nearest slot 25 min off
   910/20 Moravský Beroun, náměstí 16:30 → Bruntál, železniční stanice 17:21: nearest slot 38 min off

5. STOPS no longer served by any line: 0

6. BUSES 62 → 85; Simutrans lines 50 → 72, unchanged 12
   gone: 833 (1), 814 Zátor (1), 877 KARLA (1), 851 (1)
   new: 851 + 852 (1), 814 + 815 (1), 816 + 815 (1), 817 Úvalno (1), 831 Město Albrechtice (1), 831 zóna (1), 833 + 902 (1), 833 + 831 (1), 833 Vysoká (1), 833 Hlinka (1), 901 Holčovice (1), 862 Karlov (1), 865 (1), 865 + 866 Dětřichovice (1), 866 Stará Voda (1), 874 Životice (1), 885 Krnov (1), 891 pila (1), 907 Mnichov (1), 876 (1), 877 Kovohutě (1), 911 Dětřichov (1), 912 Jiříkov (1), 914 (1), 921 Huzová (1), 922 Horní Město (1)
   changed: 801 (2 → 1), 801 PZ (1 → 1), 801 CLO (1 → 1), 802 (1 → 1), 805 (1 → 1), 811 (1 → 1), 811 Sosnová (1 → 1), 814 (1 → 1), 816 (1 → 1), 817 (1 → 1), 818 (1 → 2), 818 Skrochovice (1 → 1), 819 (2 → 2), 822 (1 → 1), 832 (2 → 2), 901 (2 → 2), 902 (1 → 1), 861 (3 → 3), 862 (2 → 1), 863 (2 → 2), 865 + 866 (1 → 1), 873 (1 → 1), 874 (1 → 1), 885 (1 → 1), 907 (1 → 1), 877 (2 → 3), 878 (1 → 1), 879 (1 → 1), 880 (1 → 1), 909 (2 → 2), 909 Leskovec (1 → 1), 910 (2 → 2), 912 (1 → 1), 913 (1 → 2)
