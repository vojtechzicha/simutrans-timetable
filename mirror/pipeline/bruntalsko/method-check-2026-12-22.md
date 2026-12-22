# Method check, Bruntálsko, 22 Dec 2026

The lines of `authoring/set_lines.py` on the timetable of Tue 15 Dec 2026 (152: Thu 17 Dec), against the draft of 12 Dec. None of them is built in the game.
Rules: `kb/rules/bus-sheets.md` "Simplified cards" in its form of the evening of 22 Dec 2026 (interval from 4 trips each way, exact below, short variants count as departures).

## Totals

| | 12 Dec | 22 Dec |
|---|---|---|
| Simutrans lines / buses | 50 / 62 | 72 / 85 |
| real trips 12:00–20:00 / typed departures | 359 / 354 | 359 / 398 |
| real runs with no typed departure of their own | 111 | 13 |
| typed departures with no real run | 127 | 71 |
| runs whose row starts or ends more than 10 min beyond the trip | 18 | 23 |
| runs typed on the minute / within 3 min / more than 15 min off | 156 / 161 / 32 | 217 / 235 / 58 |
| the draft's own measure: typed departures 12:00–19:30 with no trip of the row within 3 min | 140 | 145 |

Intervals bend minutes by rule, so more runs are over 15 min off than in the draft; far fewer have no departure or are invented. One counter for both states:
`scripts/check_trips.py` (one typed departure per real run, least total deviation; a run is one trip, or the trips one bus runs straight on).
On an interval row a run counts as served within 0.6 of the interval (at most 60 min). The counter first used half the interval; with that this page has 16 runs with no departure and the draft 111.

## Per public line

| Line | 12 Dec | 22 Dec | Buses | Real each way | Typed each way |
|---|---|---|---|---|---|
| 152 | 152 every 480, 2 rows, 1/1 slots, 2 buses | 152 every 480, 2 rows, 1/1 slots, 2 buses | 2 → 2 | 0 / 1 | 1 / 1 |
| 801 | 801 every 30, 2 rows, 1/1 slots, 2 buses; 801 PZ every 480, 2 rows, 6/6 slots, 1 bus; 801 CLO every 240, 2 rows, 1/1 slots, 1 bus | 801 every 60, 2 rows, 1/1 slots, 1 bus; 801 PZ every 60, 2 rows, 1/1 slots, 1 bus; 801 CLO every 240, 2 rows, 1/1 slots, 1 bus | 4 → 3 | 16 / 14 | 18 / 18 |
| 802 | 802 every 160, 2 rows, 2/2 slots, 1 bus | 802 every 80, 2 rows, 1/1 slots, 1 bus | 1 → 1 | 5 / 5 | 6 / 6 |
| 805 | 805 every 480, 2 rows, 3/3 slots, 1 bus | 805 every 90, 2 rows, 1/1 slots, 1 bus | 1 → 1 | 4 / 4 | 5 / 5 |
| 807 | 807 every 480, 2 rows, 1/1 slots, 1 bus | 807 every 480, 2 rows, 1/1 slots, 1 bus | 1 → 1 | 1 / 1 | 1 / 1 |
| 811 | 811 every 90, 2 rows, 1/1 slots, 1 bus; 811 Sosnová every 90, 2 rows, 1/1 slots, 1 bus | 811 every 120, 2 rows, 1/1 slots, 1 bus; 811 Sosnová every 480, 2 rows, 2/2 slots, 1 bus | 2 → 2 | 6 / 6 | 6 / 6 |
| 814 | 814 every 180, 2 rows, 1/1 slots, 1 bus; 814 Zátor every 480, 1 rows + 1 empty, 1 slots, 1 bus | 814 every 480, 2 rows, 4/4 slots, 1 bus | 2 → 1 | 4 / 4 | 4 / 5 |
| 815 | – | 814 + 815 every 480, 2 rows, 1/1 slots, 1 bus; 816 + 815 every 480, 2 rows + 1 empty, 1/1 slots, 1 bus | 0 → 2 | 2 / 0 | 2 / 0 |
| 816 | 816 every 180, 2 rows, 1/1 slots, 1 bus | 816 every 480, 2 rows, 3/3 slots, 1 bus | 1 → 1 | 3 / 3 | 3 / 4 |
| 817 | 817 every 90, 1 rows, 1 slots, 1 bus | 817 every 480, 3 rows, 1/1/1 slots, 1 bus; 817 Úvalno every 480, 2 rows, 1/1 slots, 1 bus | 1 → 2 | 2 / 3 | 2 / 3 |
| 818 | 818 every 240, 2 rows, 1/1 slots, 1 bus; 818 Skrochovice every 240, 2 rows, 2/2 slots, 1 bus; 818 Neplachovice every 480, 2 rows, 2/2 slots, 1 bus | 818 every 480, 2 rows, 3/3 slots, 2 buses; 818 Skrochovice every 480, 2 rows, 4/4 slots, 1 bus; 818 Neplachovice every 480, 2 rows, 2/2 slots, 1 bus | 3 → 4 | 8 / 8 | 9 / 9 |
| 819 | 819 every 160, 2 rows, 2/2 slots, 2 buses | 819 every 60, 2 rows, 1/1 slots, 2 buses | 2 → 2 | 6 / 7 | 8 / 8 |
| 822 | 822 every 80, 2 rows, 1/1 slots, 1 bus | 822 every 90, 2 rows, 1/1 slots, 1 bus | 1 → 1 | 5 / 4 | 5 / 5 |
| 824 | 824 every 480, 2 rows, 1/1 slots, 1 bus | 824 every 480, 2 rows, 1/1 slots, 1 bus | 1 → 1 | 1 / 1 | 1 / 1 |
| 831 | 831 every 240, 2 rows, 1/1 slots, 1 bus | 831 every 240, 2 rows, 1/1 slots, 1 bus; 831 Město Albrechtice every 480, 2 rows, 1/1 slots, 1 bus; 831 zóna every 480, 2 rows + 1 empty, 1/1 slots, 1 bus | 1 → 3 | 4 / 2 | 4 / 4 |
| 832 | 832 every 180, 2 rows, 1/1 slots, 2 buses | 832 every 120, 2 rows, 1/1 slots, 2 buses | 2 → 2 | 4 / 3 | 4 / 4 |
| 833 | 833 every 240, 3 rows, 1/1/1 slots, 1 bus | 833 + 902 every 480, 3 rows + 1 empty, 1/1/1 slots, 1 bus; 833 + 831 every 480, 2 rows + 1 empty, 1/1 slots, 1 bus; 833 Vysoká every 480, 2 rows, 2/2 slots, 1 bus; 833 Hlinka every 480, 1 rows + 1 empty, 2 slots, 1 bus | 1 → 4 | 4 / 5 | 6 / 4 |
| 851 | 851 every 480, 2 rows, 2/2 slots, 1 bus | 851 + 852 every 480, 4 rows, 2/2/2/2 slots, 1 bus | 1 → 1 | 5 / 1 | 6 / 0 |
| 852 | – | – | 0 → 0 | 2 / 0 | 2 / 0 |
| 861 | 861 every 60, 2 rows, 1/1 slots, 3 buses | 861 every 60, 2 rows, 1/1 slots, 3 buses | 3 → 3 | 6 / 6 | 8 / 8 |
| 862 | 862 every 240, 2 rows, 2/2 slots, 2 buses | 862 every 90, 2 rows, 1/1 slots, 1 bus; 862 Karlov every 480, 2 rows, 1/1 slots, 1 bus | 2 → 2 | 6 / 6 | 7 / 6 |
| 863 | 863 every 120, 2 rows, 1/1 slots, 2 buses | 863 every 90, 2 rows, 1/1 slots, 2 buses | 2 → 2 | 5 / 6 | 6 / 6 |
| 865 | 865 + 866 every 480, 12 rows + 1 empty, 1/1/1/1/1/1/1/1/1/1/1/1 slots, 1 bus | 865 + 866 every 480, 3 rows, 1/1/1 slots, 1 bus; 865 every 480, 2 rows, 1/1 slots, 1 bus; 865 + 866 Dětřichovice every 480, 4 rows, 1/1/1/1 slots, 1 bus | 1 → 3 | 5 / 2 | 5 / 3 |
| 866 | – | 866 Stará Voda every 480, 2 rows, 1/1 slots, 1 bus | 0 → 1 | 3 / 0 | 3 / 0 |
| 872 | 872 every 480, 2 rows, 2/2 slots, 1 bus | 872 every 480, 2 rows, 2/2 slots, 1 bus | 1 → 1 | 2 / 2 | 2 / 2 |
| 873 | 873 every 240, 2 rows, 1/1 slots, 1 bus | 873 every 480, 2 rows, 2/2 slots, 1 bus | 1 → 1 | 2 / 2 | 2 / 2 |
| 874 | 874 every 180, 2 rows, 1/1 slots, 1 bus | 874 every 480, 3 rows + 1 empty, 1/1/1 slots, 1 bus; 874 Životice every 480, 3 rows + 1 empty, 1/1/1 slots, 1 bus | 1 → 2 | 3 / 3 | 3 / 3 |
| 876 | – | 876 every 480, 2 rows, 1/1 slots, 1 bus | 0 → 1 | 1 / 0 | 1 / 1 |
| 877 | 877 every 120, 2 rows, 1/1 slots, 2 buses; 877 KARLA every 480, 2 rows, 1/1 slots, 1 bus | 877 every 60, 2 rows, 1/1 slots, 3 buses; 877 Kovohutě every 480, 1 rows + 1 empty, 1 slots, 1 bus | 3 → 4 | 7 / 7 | 9 / 8 |
| 878 | 878 every 480, 2 rows, 2/2 slots, 1 bus | 878 every 480, 2 rows, 3/3 slots, 1 bus | 1 → 1 | 3 / 3 | 3 / 3 |
| 879 | 879 every 240, 2 rows, 1/1 slots, 1 bus | 879 every 480, 2 rows, 2/2 slots, 1 bus | 1 → 1 | 2 / 2 | 2 / 2 |
| 880 | 880 every 180, 2 rows, 3/3 slots, 1 bus | 880 every 60, 2 rows, 1/1 slots, 1 bus | 1 → 1 | 6 / 5 | 8 / 8 |
| 885 | 885 every 120, 2 rows, 1/1 slots, 1 bus | 885 every 480, 2 rows, 2/2 slots, 1 bus; 885 Krnov every 480, 2 rows + 1 empty, 1/1 slots, 1 bus | 1 → 2 | 3 / 4 | 3 / 3 |
| 891 | 891 every 60, 2 rows, 1/1 slots, 1 bus | 891 every 60, 2 rows, 1/1 slots, 1 bus; 891 pila every 480, 2 rows, 1/1 slots, 1 bus | 1 → 2 | 5 / 7 | 9 / 9 |
| 901 | 901 every 120, 2 rows, 1/1 slots, 2 buses | 901 every 120, 2 rows, 1/1 slots, 2 buses; 901 Holčovice every 480, 2 rows, 1/1 slots, 1 bus | 2 → 3 | 4 / 6 | 5 / 5 |
| 902 | 902 every 120, 2 rows, 1/1 slots, 1 bus; 902 Zlaté Hory every 480, 2 rows, 1/1 slots, 1 bus | 902 every 480, 2 rows, 3/3 slots, 1 bus; 902 Zlaté Hory every 480, 2 rows, 1/1 slots, 1 bus | 2 → 2 | 5 / 3 | 5 / 4 |
| 907 | 907 every 480, 2 rows, 3/3 slots, 1 bus | 907 every 480, 2 rows, 3/3 slots, 1 bus; 907 Mnichov every 480, 2 rows, 1/1 slots, 1 bus | 1 → 2 | 4 / 3 | 4 / 4 |
| 909 | 909 every 120, 2 rows, 1/1 slots, 2 buses; 909 Leskovec every 180, 2 rows, 1/1 slots, 1 bus | 909 every 90, 2 rows, 1/1 slots, 2 buses; 909 Leskovec every 480, 2 rows, 3/3 slots, 1 bus | 3 → 3 | 6 / 8 | 8 / 9 |
| 910 | 910 every 120, 2 rows, 1/1 slots, 2 buses | 910 every 80, 2 rows, 1/1 slots, 2 buses | 2 → 2 | 6 / 6 | 6 / 6 |
| 911 | 911 every 240, 2 rows, 1/1 slots, 1 bus | 911 every 240, 2 rows, 1/1 slots, 1 bus; 911 Dětřichov every 480, 2 rows + 1 empty, 1/1 slots, 1 bus | 1 → 2 | 3 / 3 | 3 / 3 |
| 912 | 912 every 240, 2 rows, 1/1 slots, 1 bus | 912 every 480, 2 rows, 1/1 slots, 1 bus; 912 Jiříkov every 480, 2 rows, 1/1 slots, 1 bus | 1 → 2 | 2 / 2 | 2 / 2 |
| 913 | 913 every 480, 2 rows, 1/1 slots, 1 bus | 913 every 480, 2 rows, 1/1 slots, 2 buses | 1 → 2 | 0 / 1 | 1 / 1 |
| 914 | – | 914 every 480, 2 rows, 1/1 slots, 1 bus | 0 → 1 | 0 / 0 | 1 / 1 |
| 921 | 921 every 480, 2 rows, 1/1 slots, 1 bus | 921 every 480, 2 rows, 1/1 slots, 1 bus; 921 Huzová every 480, 2 rows + 1 empty, 2/2 slots, 1 bus | 1 → 2 | 3 / 3 | 3 / 3 |
| 922 | 922 every 480, 2 rows, 3/3 slots, 1 bus; 922 Uničov every 480, 2 rows + 1 empty, 1/1 slots, 1 bus | 922 every 480, 2 rows, 3/3 slots, 1 bus; 922 Uničov every 480, 2 rows + 1 empty, 1/1 slots, 1 bus; 922 Horní Město every 480, 2 rows, 1/1 slots, 1 bus | 2 → 3 | 5 / 5 | 5 / 5 |

"Each way" is read along the line's longest trip; a joined row counts for the line it starts as. Fewer typed than real only on: 833 and 851 (read along
one direction: 833 has 9 and 10 in all, 851 with 852 8 and 8), 885 (Ovčárna 12:30 – Hvězda: 891 leaves at the
same minute), 901 (the 12:17 from Holčovice is the slot leaving Zlaté Hory at 11:44).

### Interval or exact, where both were counted
| Line | Exact | Interval | Taken |
|---|---|---|---|
| 801 | 4 lines, 7 buses | 60 + 60 + 240, 3 buses | interval |
| 802 | 3 lines, 3 buses | 80, 1 bus (minutes off in all: 109; every 90: 205) | interval, every 80: the bus's own round is 76–77 min |
| 805 | 2 lines, 2 buses | 90, 1 bus (every 120: 1 bus, 201 min off against 73) | interval |
| 811 (without Sosnová) | 2 buses | 120, 1 bus | interval |
| 819 | 7 slots a row, 4 buses | 60, 2 buses (every 80 is under the real number) | interval |
| 822 | 5 slots a row, 2 buses | 90, 1 bus | interval |
| 832 | 2 lines, 3 buses | 120, 2 buses | interval (4 out, 3 back; all are long trips) |
| 861 | 3 lines, 5 buses | 60, 3 buses, 95 min off; every 80, 2 buses, 230 min off | every 60: the peak runs hourly (14:50, 15:50, 16:50) |
| 862 | 5 slots a row, 2 buses | 90, 1 bus | interval |
| 863 | 3 lines, 6 buses | 90, 2 buses | interval |
| 877 | 2 lines, 5 buses | 60, 3 buses | interval; hourly at :40 from 14:40 to 17:40 |
| 880 | 2 lines, 2 buses | 60, 1 bus, 115 min off; every 80, 1 bus, 235 min off; every 90, 1 bus, 305 min off | every 60 (coordinator, after the review) |
| 901 | 4 slots a row, 3 buses | 120, 2 buses | interval: Zlaté Hory keeps every 2 hours to the minute |
| 909 | 3 lines, 4 buses | 90, 2 buses | interval |
| 910 | 3 lines, 5 buses | 80, 2 buses, 6 each way as in reality (every 90: more minutes off) | interval, every 80 |
| 833 | 4 lines, 4 buses, all real trips on the minute | 120 to Osoblaha, 2 buses, and three short lines more | exact: one or two trips to each end |
| 907 | 3 slots a row, 1 bus (+ Mnichov 1) | 120, 1 bus, up to 25 min off | exact: three trips each way |
| 817 | 3 rounds, 1 bus (+ Úvalno 1) | 90, 6 rounds for 3 | exact |
| 922 | 3 slots a row, 1 bus (+ Horní Město 1) | 120, 1 bus, up to 30 min off | exact: three trips each way |
| 874 | 2 lines, 2 buses, as on 20 Oct | – | exact |

### Lines that need more than twice the draft's buses
833 (1 → 4), 831 (1 → 3), 865 and 866 (1 → 4 together): the draft typed one bus's trips and left the others out (833: 3 of 10 real runs). On 20 Oct 2026 the 833 trips took five buses
(82-1005, 82-1006, 82-1202, 82-2005, 83-1205) and those of 865 / 866 three. 831: the night-shift bus to the industrial zone and the 14:05 to Město Albrechtice have ends of their own.

## Per Simutrans line

| Simutrans line | Every | Rows | Slots a row | Buses | Typed 12–20 | Real runs on them | On the minute / within 3 / runs | Worst, min |
|---|---|---|---|---|---|---|---|---|
| 801 | 60 | 2 | 1/1 | 1 | 8 / 8 | 8 / 6 | 1 / 4 / 14 | 33 |
| 801 PZ | 60 | 2 | 1/1 | 1 | 8 / 8 | 6 / 5 | 1 / 5 / 11 | 30 |
| 801 CLO | 240 | 2 | 1/1 | 1 | 2 / 2 | 2 / 2 | 2 / 4 / 4 | 3 |
| 802 | 80 | 2 | 1/1 | 1 | 6 / 6 | 5 / 5 | 2 / 3 / 10 | 41 |
| 805 | 90 | 2 | 1/1 | 1 | 5 / 5 | 4 / 4 | 2 / 4 / 8 | 33 |
| 807 | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 851 + 852 | 480 | 4 | 2/2/2/2 | 1 | 2 / 2 / 2 / 2 | 2 / 2 / 2 / 1 | 7 / 7 / 7 | 0 |
| 811 | 120 | 2 | 1/1 | 1 | 4 / 4 | 4 / 4 | 2 / 2 / 8 | 40 |
| 811 Sosnová | 480 | 2 | 2/2 | 1 | 2 / 2 | 2 / 2 | 4 / 4 / 4 | 0 |
| 814 | 480 | 2 | 4/4 | 1 | 4 / 4 | 3 / 4 | 7 / 7 / 7 | 0 |
| 814 + 815 | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 816 + 815 | 480 | 2 + 1 empty | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 816 | 480 | 2 | 3/3 | 1 | 3 / 3 | 2 / 3 | 5 / 5 / 5 | 0 |
| 817 | 480 | 3 | 1/1/1 | 1 | 1 / 1 / 1 | 1 / 1 / 1 | 3 / 3 / 3 | 0 |
| 817 Úvalno | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 818 | 480 | 2 | 3/3 | 2 | 3 / 3 | 2 / 3 | 5 / 5 / 5 | 0 |
| 818 Skrochovice | 480 | 2 | 4/4 | 1 | 4 / 4 | 3 / 4 | 7 / 7 / 7 | 0 |
| 818 Neplachovice | 480 | 2 | 2/2 | 1 | 2 / 2 | 2 / 2 | 4 / 4 / 4 | 0 |
| 819 | 60 | 2 | 1/1 | 2 | 8 / 8 | 6 / 7 | 3 / 3 / 13 | 25 |
| 822 | 90 | 2 | 1/1 | 1 | 5 / 5 | 4 / 5 | 4 / 4 / 9 | 40 |
| 824 | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 831 | 240 | 2 | 1/1 | 1 | 2 / 2 | 1 / 2 | 3 / 3 / 3 | 0 |
| 831 Město Albrechtice | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 831 zóna | 480 | 2 + 1 empty | 1/1 | 1 | 1 / 1 | 1 / 0 | 1 / 1 / 1 | 0 |
| 832 | 120 | 2 | 1/1 | 2 | 4 / 4 | 4 / 3 | 2 / 2 / 7 | 46 |
| 833 + 902 | 480 | 3 + 1 empty | 1/1/1 | 1 | 1 / 1 / 1 | 1 / 1 / 1 | 3 / 3 / 3 | 0 |
| 833 + 831 | 480 | 2 + 1 empty | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 833 Vysoká | 480 | 2 | 2/2 | 1 | 2 / 2 | 2 / 1 | 3 / 3 / 3 | 0 |
| 833 Hlinka | 480 | 1 + 1 empty | 2 | 1 | 2 | 2 | 2 / 2 / 2 | 0 |
| 901 | 120 | 2 | 1/1 | 2 | 4 / 4 | 3 / 4 | 5 / 5 / 7 | 40 |
| 901 Holčovice | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 902 | 480 | 2 | 3/3 | 1 | 3 / 3 | 2 / 3 | 5 / 5 / 5 | 0 |
| 902 Zlaté Hory | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 861 | 60 | 2 | 1/1 | 3 | 8 / 8 | 6 / 6 | 6 / 6 / 12 | 25 |
| 862 | 90 | 2 | 1/1 | 1 | 6 / 5 | 5 / 5 | 1 / 2 / 10 | 40 |
| 862 Karlov | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 863 | 90 | 2 | 1/1 | 2 | 6 / 6 | 5 / 4 | 2 / 2 / 9 | 40 |
| 865 + 866 | 480 | 3 | 1/1/1 | 1 | 1 / 1 / 1 | 1 / 1 / 0 | 2 / 2 / 2 | 0 |
| 865 | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 865 + 866 Dětřichovice | 480 | 4 | 1/1/1/1 | 1 | 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 | 4 / 4 / 4 | 0 |
| 866 Stará Voda | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 872 | 480 | 2 | 2/2 | 1 | 2 / 2 | 2 / 2 | 4 / 4 / 4 | 0 |
| 873 | 480 | 2 | 2/2 | 1 | 2 / 2 | 2 / 2 | 3 / 3 / 4 | 12 |
| 874 | 480 | 3 + 1 empty | 1/1/1 | 1 | 1 / 1 / 1 | 1 / 1 / 1 | 3 / 3 / 3 | 0 |
| 874 Životice | 480 | 3 + 1 empty | 1/1/1 | 1 | 1 / 1 / 1 | 1 / 1 / 1 | 3 / 3 / 3 | 0 |
| 885 | 480 | 2 | 2/2 | 1 | 2 / 2 | 1 / 2 | 3 / 3 / 3 | 0 |
| 885 Krnov | 480 | 2 + 1 empty | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 891 | 60 | 2 | 1/1 | 1 | 8 / 8 | 5 / 5 | 10 / 10 / 10 | 0 |
| 891 pila | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 0 | 1 / 1 / 1 | 0 |
| 907 | 480 | 2 | 3/3 | 1 | 3 / 3 | 3 / 3 | 6 / 6 / 6 | 0 |
| 907 Mnichov | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 0 | 1 / 1 / 1 | 0 |
| 876 | 480 | 2 | 1/1 | 1 | 1 / 1 | 0 / 1 | 1 / 1 / 1 | 0 |
| 877 | 60 | 2 | 1/1 | 3 | 8 / 8 | 6 / 6 | 8 / 8 / 12 | 20 |
| 877 Kovohutě | 480 | 1 + 1 empty | 1 | 1 | 1 | 1 | 1 / 1 / 1 | 0 |
| 878 | 480 | 2 | 3/3 | 1 | 3 / 3 | 3 / 3 | 6 / 6 / 6 | 0 |
| 879 | 480 | 2 | 2/2 | 1 | 2 / 2 | 2 / 2 | 4 / 4 / 4 | 0 |
| 880 | 60 | 2 | 1/1 | 1 | 8 / 8 | 6 / 5 | 3 / 3 / 11 | 25 |
| 909 | 90 | 2 | 1/1 | 2 | 6 / 5 | 4 / 4 | 2 / 2 / 8 | 45 |
| 909 Leskovec | 480 | 2 | 3/3 | 1 | 3 / 3 | 3 / 2 | 5 / 5 / 5 | 0 |
| 910 | 80 | 2 | 1/1 | 2 | 6 / 6 | 5 / 4 | 1 / 6 / 9 | 22 |
| 911 | 240 | 2 | 1/1 | 1 | 2 / 2 | 2 / 2 | 4 / 4 / 4 | 0 |
| 911 Dětřichov | 480 | 2 + 1 empty | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 912 | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 912 Jiříkov | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 913 | 480 | 2 | 1/1 | 2 | 1 / 1 | 0 / 1 | 1 / 1 / 1 | 0 |
| 914 | 480 | 2 | 1/1 | 1 | 1 / 1 | 0 / 0 | 0 / 0 / 0 | – |
| 921 | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 921 Huzová | 480 | 2 + 1 empty | 2/2 | 1 | 2 / 2 | 2 / 2 | 4 / 4 / 4 | 0 |
| 922 | 480 | 2 | 3/3 | 1 | 3 / 3 | 3 / 3 | 6 / 6 / 6 | 0 |
| 922 Uničov | 480 | 2 + 1 empty | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 922 Horní Město | 480 | 2 | 1/1 | 1 | 1 / 1 | 1 / 1 | 2 / 2 / 2 | 0 |
| 152 | 480 | 2 | 1/1 | 2 | 1 / 1 | 0 / 1 | 1 / 1 / 1 | 0 |

Over two rows (every 480), none over four: 851 + 852 (four rows of two: the two town lines as one bus runs them all afternoon), 865 + 866 Dětřichovice (four of one: the pair 865 / 866 at Světlá Hora and Andělská Hora),
865 + 866, 817, 833 + 902, 874 and 874 Životice (three of one: one real bus each, as on 20 Oct). No line has more than four slots a row.

## Joined lines
- **Through** ("bez přestupu" rows of Navaznosti.txt, checked in `scripts/02c_joined.py`), by the ruling of 22 Dec (a: twice or more 12:00–20:00; b: a part with no other line):
  865 → 866 at Světlá Hora, 13:39 and 14:19: (a), and (b) for the 866 to Podlesí. 833 → 831 at Osoblaha 14:12 / 14:17: (b), neither the 12:35 to Osoblaha nor the 14:17 to Dolní Povelice has another line.
  902 → 833 at Jindřichov 15:37 / 15:39: (b), the school trip and the 15:39 to Osoblaha have no other line. 833/18 → 833/11 and 833/36 → 833/35 at Hlinka, 832/11 → 832/19 at Dolní Povelice: one line number.
  832 (Krnov 10:30) → 833 → 831 (Slezské Pavlovice 12:17): once, and all parts are slots here (832 10:20, 833 Hlinka 11:56, 831 12:17): named on the cards of 831 and 832, no line of its own.
- **Switching, one line because it takes fewer buses** (chains of 20 Oct 2026): 814 + 815 and 816 + 815 (joined / apart, counted from the running times: 814 + 815 1 / 2 (814 out, 815 back); 816 + 815 1 / 2 (816 out, 815 back); 851 + 852 1 / 2 (851 with the 15:50 round and an empty run, 852 with its own); 865 + 866 Dětřichovice 1 / 2 (865 to Dětřichovice, empty to Andělská Hora and the 16:55 back; the 866 round)). 865/14 → 866/11 (15:44 → 15:50) has no "bez přestupu" row.
- Every other real turn between lines (the chains of 20 Oct and the poll of 22 Dec show them all afternoon) is typed apart.

## Buses
Counted row by row (`scripts/05b_joined.py`): each slot of an every-480 line runs as long as its real trip, an interval line as long as its full trip; the next row leaves at least 2 minutes later. Shorter turns only
where the timetable itself turns the line's own bus so (same bus on 20 Oct, or the only bus of the line): 807 at Krnov, Guntramovice 1 min, 851 + 852 at Bruntál, železniční stanice 1 min, 814 at Čaková, konečná 0 min, 816 at Krasov, točna 0 min, 822 at Hošťálkovy, Staré Purkartice, točna 0 min, 833 + 831 at Osoblaha, autobusová stanice 0 min, 862 Karlov at Malá Morávka, Karlov, garáž 1 min, 872 at Milotice n.Opavou, škola 1 min, 907 Mnichov at Vrbno p.Prad., Mnichov, konečná 0 min, 921 Huzová at Huzová, restaurace 0 min.
The buses are the kraj-wide handout `registers/MSK/2026-12-22/roster.json`: 79 seen or recorded on their line, 4 designed, 2 extra; to draw: nothing.

| Simutrans line | Bus not seen on it | | Ran its trips on 20 Oct 2026 |
|---|---|---|---|
| 818 Neplachovice | 83-2003 SOR CN 10,5 | designed | 83-2006 4 of 4 (now on 818) |
| 831 zóna | extra bruntalsko 1 SOR C 12 | extra | 82-1006 1 of 1 (now on 833 Hlinka) |
| 832 | 83-1011 SOR CN 12 | designed | 82-1006 3 of 5 (now on 833 Hlinka), 82-1001 1 of 5 (now on 832) |
| 833 + 831 | 83-2010 SOR CN 10,5 | designed | 82-2005 2 of 2 (now on 902) |
| 833 Vysoká | 84-1011 SOR CN 12 | designed | 82-1202 2 of 3 (now on 831), 83-1205 1 of 3 (now on 818 Skrochovice) |
| 913 | extra bruntalsko 2 SOR C 12 | extra | 83-1204 1 of 1 (now on 913) |

## Shared audits
- `audit-step4.md`: Timed legs: 151; ok 96, EMPTY 55, MORE 0, FEWER 0; failing legs FIXABLE 46, IRREGULAR 9. (-) = window slot without a real departure within 3 min. Read over 12:00–20:00, not two hours, so every slot is tested. The interval lines fail it by the rule (minutes bent): 801, 802, 805, 811, 819, 822, 831, 832, 861, 862, 863, 877, 880, 891, 901, 909, 910, 801 PZ. The exact ones: 851 + 852 from Bruntál, železniční stanice; 814 from Krnov, autobusová stanice; 816 from Krnov, železniční stanice; 818 from Krnov, autobusová stanice; 818 Skrochovice from Brumovice, Úblo, točna; 831 zóna from Krnov, průmyslová zóna II; 833 Vysoká from Vysoká, Bartultovice; 833 Hlinka from Osoblaha, autobusová stanice; 902 from Jindřichov, železniční stanice; 865 + 866 from Bruntál, železniční stanice; 873 from Václavov, dolní; 885 from Bruntál, železniční stanice; 891 pila from Malá Morávka, pila; 907 Mnichov from Vrbno p.Prad., Mnichov, konečná; 876 from Rýmařov, autobusová stanice; 909 Leskovec from Leskovec n.Moravicí, rozcestí Bohdanovice; 913 from Krnov, autobusová stanice; 914 from Bruntál, železniční stanice; 914 from Olomouc, autobusové nádraží; 152 from Krnov, Opavská sídliště:
  each is the slot that balances the row (the real trip runs at another hour) or, for 909 Leskovec 15:43 and 873 12:54, the bus coming back; all are on the page under To check or in the row.
- `audit-branch.txt`: 34 rows read at a midpoint, all ok.
- `audit-path.txt`: 4 slots whose trip takes another road; the card names the stops.
- `audit-passing.txt`: EACH WAY on 819, 863, 880, 909, ONE WAY on 801, 802, 811, 832, 861, 862, 910: interval lines, and exact ones only for a short trip named on the page; it asks for 3 minutes. The trips are on the pattern within the minutes given in the table above.
- `audit-simplify.md` (`../audit/simplify_check.py` against the draft): no line over the limit, no stop lost; its "LOST" list is trips now more than 10 min from a slot (interval lines).
- Coverage: 485 stops served 13:00–19:00, all on a line here or on 920 (Opavsko: Malá Štáhle, restaurace). Uncovered: 0.
- `../audit/thin_both.py`: only roads named on the page (801 by Kostelec, 822 by Chomýž, 862 by Karlov, 878 by Pod Kopřivnou, 885 Ovčárna – Hvězda beside 891).
- `scripts/check_page.py`: values, buses, stop lists, limits, each-way counts, and every minute under "Real departures, whole day" against the timetable.

## Timetable versions
- 907 (853907) and 824 (852824) have a diversion version valid as long as the regular one (13 Dec 2026 – 11 Dec 2027): read as run (`scripts/02b_other_days.py`). 907 passes rozcestí Ludvíkov and, but for
  the 12:50, Železná, rozcestí without stopping; seen on the live map on 22 Dec at 17:06 (907/26: Rákosí, then Dřevokombinát). 824 keeps its stops on the 12:05 and the 14:18 and runs 4–6 min longer (not seen on the map: the poll starts at 16:47).
- 874 and 852 have two regular versions each, trip for trip the same. 861, 901 and 880 have diversions that end by 20 Dec: regular. No other licence has a long diversion.

## Empty runs
Typed minutes against the fastest real trip with passengers between the same two stops (whole day, any line).

| Simutrans line | From – to | Typed | Real, the same way | Real, the other way |
|---|---|---|---|---|
| 816 + 815 | Krnov, autobusová stanice – Krnov, železniční stanice | 4 | 2 min (822, 11:45) | 3 min (822, 13:21) |
| 831 zóna | Krnov, průmyslová zóna I – Krnov, průmyslová zóna II | 1 | 1 min (801, 13:02) | 1 min (801, 13:07) |
| 833 + 902 | Jindřichov, železniční stanice – Jindřichov, škola | 4 | 4 min (833, 13:19) | 3 min (833, 6:58) |
| 833 + 831 | Bohušov, Dolní Povelice – Osoblaha, autobusová stanice | 11 | 11 min (831, 23:22) | 11 min (831, 12:25) |
| 833 Hlinka | Slezské Pavlovice – Osoblaha, autobusová stanice | 8 | 7 min (832, 9:55) | 6 min (831, 16:02) |
| 874 | Horní Benešov, pod městem – Horní Benešov, autobusová stanice | 3 | 3 min (811, 11:53) | 3 min (260, 12:56) |
| 874 Životice | Svobodné Heřmanice, rozcestí – Horní Benešov, autobusová stanice | 18 | 14 min (874, 6:44) | 12 min (874, 14:31) |
| 885 Krnov | Krnov, autobusová stanice – Bruntál, železniční stanice | 25 | 24 min (152, 5:55) | 24 min (152, 15:56) |
| 877 Kovohutě | Rýmařov, autobusová stanice – Břidličná, Kovohutě | 24 | 24 min (877, 11:00) | 19 min (921, 18:37) |
| 911 Dětřichov | Bruntál, železniční stanice – Bruntál, Seliko | 8 | 3 min (865, 5:25) | 4 min (852, 15:45) |
| 921 Huzová | Břidličná, autobusová stanice – Břidličná, Kovohutě | 3 | 3 min (877, 11:21) | 3 min (876, 12:57) |
| 922 Uničov | Rýmařov, železniční stanice – Rýmařov, autobusová stanice | 5 | 2 min (880, 9:45) | 2 min (880, 10:18) |

Dolní Povelice – Osoblaha: bus 82-2005 did it in 11 min on 20 Oct (831/16 at Dolní Povelice 14:33, 833/20 from Osoblaha 14:44), so the 14:44 leaves on arrival. 891 pila has no empty run: the first design had 22 min back to
Ovčárna, the real trip takes 43. It now comes back as the real 8:32 (slot 16:32), and the 16:30 to pila is named, not typed.

## Rows on a longer road than some of their trips (`full_rt`)
814 back by Zátor, točna (40 min; the 14:15, 15:55 and 18:50 really take 30) and 818 out by Úvalno, K Pochni (36 min; the 15:10 really takes 29, so it misses the 15:40 from Úblo to Skrochovice): every departure is counted with the
road's own time. The buses stay the same. 877 goes straight; Malá Štáhle, restaurace is on 920 (Opavsko page).

## Not a mistake
- 806 and 151 have no timetable from 13 Dec; 803 runs only before 7:00 and after 21:00. 876 (Ryžoviště 12:44) and 914 (Bruntál 6:35, Olomouc 11:50) have their line.
- 914 leaves before 12:00, but its 11:50 passes nine stops after that. Buses 12:00–20:00, both ways, real / typed without 914: Horní Loděnice, Nové Dvorce 4 / 2 and restaurace 5 / 4; Dětřichov, Krahulčí, rozcestí 5 / 4, škola 6 / 5, pila 7 / 6;
  Lomnice, zastávka u hřiště, farma and Tylov 7 / 6 each; Valšov, u Malovaných 7 / 6. No other bus goes from Horní Loděnice to Dětřichov, Lomnice and Bruntál.
- Left out: the stops without a bus between 13:00 and 19:00 are checked against every licence of the export, bus and town (`scripts/02d_other_buses.py`). Licences 890921, 890922, 950901 and 950904 of Olomoucký kraj stop in the okres and have no card.
- Every trip of Tue 15 Dec runs on every workday 14–18 Dec; 152 runs Mon, Thu, Fri.
