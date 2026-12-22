# Novojičínsko, method check of 22 Dec 2026

Timetable of Tue 15 Dec 2026 (JDF export of 11 Dec, diversion versions first). None of these bus lines is built in the game. The lines are in
`authoring/set_lines.py`; this file says how each was decided and what the audits found. It replaces the check of 12 Dec (the draft's).

## Rules used
- Four or more trips each way 12:00-20:00: the plainest interval (30, 40, 60, 80, 90, 120, 160, 180, 240) with at least the real number of departures and nearest to it. A denser one stands only where it keeps the real
  minutes (611, 656, 660, 677, 689: hourly in reality), or fits them clearly better for the same buses (286, 287, 618, 699 every 60; 379 and 671 every 80; 623, 644, 662, 665 every 90). Short trips on the road count as departures.
- Three or fewer each way, and shift, factory, school-day and only-service trips: every 480 with the real departures. A one-bus every-480 line exists only for an end or a stop its main line has not, for such trips, or for a real peak bus (641 Tatra).
- A run-on without a change has a line of its own if it is regular (two or more times the same way, or both ways), if one of its parts has no other line, or if it costs no bus and leaves no two buses of a number together. The others are named in one sentence on both cards and typed nowhere extra.
- Where a row needs one more slot than there are real trips: a real trip of the morning or evening that leaves 8 or 16 hours apart, unless that costs a bus.
- `scripts/06_slots.py` sets every typed departure of 12:00-20:00 against the real trips one to one.

## Result
73 cards, 107 Simutrans lines, 144 buses (12 Dec: 61 bus cards, 72 lines, 107 buses, with 13 numbers left out). The buses come from the handout for the whole kraj
(`../registers/MSK/<date>/roster.json`, read by `authoring/vehicles.py`): one bus on one line, all with a pak128 object.
Real trips 12:00-20:00: 793; typed departures 985. 407 real trips have a departure within 3 minutes (12 Dec: 325), 386 have none
because their line runs at even intervals. Departures per stop, all numbers together: 701 of 706 stops have at least as many as in reality.
No every-480 line has more than four slots a row. Rows over two only on through lines and where the bus goes back empty.

| Card | Before (12 Dec: buses) | Simutrans line | Every | Rows | Slots a row | Buses | Departures typed (12:00-20:00, or the minute) | Real 12-20 | Typed 12-20 |
|---|---|---|---|---|---|---|---|---|---|
| 286 | 286 every 120: 2; 286 Hradec every 240: 1 | 286 | 60 | 2 (2 timed) | 1 | 0 | :49 / :48 | 7/6 | 10/10 |
|  |  | 286 Hradec | 240 | 2 (2 timed) | 1 | 0 | 14:13 18:13 / 15:58 19:58 |  |  |
| 287 | 287 every 120: 1; 287 Pustá Polom every 480: 1 | 287 | 60 | 2 (2 timed) | 1 | 0 | :32 / :22 | 6/5 | 8/8 |
| 288 | 288 + 679 every 240: 1; 674 + 288 every 240: 1 | 288 + 679 | 120 | 2 (1 timed) | 1 | 0 | 13:27 15:27 17:27 19:27 / T | 288 5/4 + 674 1/4 | 6/4 + 0/6 |
|  |  | 674 + 288 | 80 | 2 (1 timed) | 1 | 0 | 12:04 13:24 14:44 16:04 17:24 18:44 / T |  |  |
| 679 | 288 + 679 every 240: 1 | 679 | 60 | 2 (2 timed) | 1 | 0 | :45 / :35 | 9/7 | 12/8 |
| 628 | 628 every 120: 1 | 628 | 60 | 2 (2 timed) | 1 | 0 | :45 / :49 | 8/6 | 8/8 |
| 629 | 629 every 180: 1 | 629 | 90 | 2 (2 timed) | 1 | 0 | 12:30 14:00 15:30 17:00 18:30 / 12:27 13:57 15:27 16:57 18:27 19:57 | 5/5 | 5/6 |
| 626 | 626 every 180: 1 | 626 | 90 | 2 (2 timed) | 1 | 0 | 13:06 14:36 16:06 17:36 19:06 / 12:38 14:08 15:38 17:08 18:38 | 5/5 | 5/5 |
| 611 | 611 every 60: 1 | 611 | 60 | 2 (2 timed) | 1 | 0 | :35 / :13 | 5/4 | 8/8 |
| 613 | 613 every 96: 2; 613 Jílovec every 480: 1 | 613 | 90 | 2 (2 timed) | 1 | 0 | 12:58 14:28 15:58 17:28 18:58 / 12:08 13:38 15:08 16:38 18:08 19:38 | 4/5 | 5/6 |
| 673 | 673 every 180: 1 | 673 | 90 | 2 (2 timed) | 1 | 0 | 12:29 13:59 15:29 16:59 18:29 19:59 / 12:26 13:56 15:26 16:56 18:26 19:56 | 5/4 | 6/6 |
| 691 | 691 every 480: 1 | 691 | 60 | 2 (2 timed) | 1 | 0 | :43 / :35 | 8/6 | 8/8 |
| 692 | 692 every 180: 1 | 692 | 60 | 1 (1 timed) | 1 | 0 | :49 | 0/7 | 0/8 |
| 693 | 693 every 120: 1 | 693 | 60 | 1 (1 timed) | 1 | 0 | :44 | 0/6 | 0/8 |
| 671 | 671 every 80: 2 | 671 | 80 | 2 (2 timed) | 1 | 0 | 12:10 13:30 14:50 16:10 17:30 18:50 / 12:15 13:35 14:55 16:15 17:35 18:55 | 4/5 | 6/6 |
| 672 | 672 every 144: 1 | 672 | 90 | 2 (2 timed) | 1 | 0 | 12:30 14:00 15:30 17:00 18:30 / 13:14 14:44 16:14 17:44 19:14 | 5/4 | 6/5 |
|  |  | 672 Bílovec | 480 | 2 (1 timed) | 1 | 0 | 14:50 / E |  |  |
| 675 | left out | 675 | 480 | 2 (2 timed) | 1 | 0 | 12:10 / 14:30 | 2/1 | 2/2 |
|  |  | 675 NH | 480 | 2 (2 timed) | 1 | 0 | 14:15 / 12:29 |  |  |
| 265 | left out | 265 | 480 | 2 (2 timed) | 2 | 0 | 13:32 15:32 / 14:20 16:20 | 1/2 | 2/2 |
| 623 | 623 every 180: 1 | 623 | 90 | 2 (2 timed) | 1 | 0 | 12:47 14:17 15:47 17:17 18:47 / 12:43 14:13 15:43 17:13 18:43 | 4/3 | 5/5 |
| 625 | 625 every 120: 2; 625 Tísek every 240: 1 | 625 | 120 | 2 (2 timed) | 1 | 0 | 12:32 14:32 16:32 18:32 / 13:15 15:15 17:15 19:15 | 8/7 | 8/8 |
|  |  | 625 Slatina | 120 | 2 (2 timed) | 1 | 0 | 13:32 15:32 17:32 19:32 / 13:52 15:52 17:52 19:52 |  |  |
| 614 | 614 every 120: 2 | 614 | 60 | 2 (2 timed) | 1 | 0 | :10 / :40 | 6/7 | 8/8 |
| 615 | 615 every 80: 2 | 615 | 60 | 2 (2 timed) | 1 | 0 | :35 / :06 | 13/11 | 12/12 |
|  |  | 615 Odry | 120 | 2 (2 timed) | 1 | 0 | 12:05 14:05 16:05 18:05 / 12:41 14:41 16:41 18:41 |  |  |
| 620 | 620 every 120: 2; 620 Pohoř every 180: 1 | 620 | 60 | 2 (2 timed) | 1 | 0 | :50 / :48 | 7/12 | 8/8 |
| 616 | 616 every 180: 1 | 616 | 480 | 2 (2 timed) | 2 | 0 | 13:45 18:20 / 12:46 16:46 | 3/3 | 3/3 |
| 618 | 618 every 120: 3 | 618 | 60 | 2 (2 timed) | 1 | 0 | :40 / :35 | 5/6 | 8/8 |
| 619 | 619 every 180: 1 | 619 | 480 | 2 (2 timed) | 2 | 0 | 17:47 19:41 / 15:45 18:55 | 2/3 | 2/3 |
|  |  | 619 + 616 | 480 | 4 (2 timed) | 1 | 0 | 13:25 / T / 15:15 / E |  |  |
| 667 | 667 every 120: 1 | 667 | 90 | 2 (2 timed) | 1 | 0 | 12:25 13:55 15:25 16:55 18:25 19:55 / 13:06 14:36 16:06 17:36 19:06 | 5/5 | 5/6 |
| 689 | 689 every 120: 1 | 689 | 60 | 2 (2 timed) | 1 | 0 | :45 / :10 | 3/4 | 8/8 |
| 908 | 908 every 120: 1 | 908 | 120 | 2 (2 timed) | 1 | 0 | 12:40 14:40 16:40 18:40 / 13:29 15:29 17:29 19:29 | 5/6 | 8/8 |
|  |  | 908 Jičina | 120 | 2 (2 timed) | 1 | 0 | 13:40 15:40 17:40 19:40 / 12:29 14:29 16:29 18:29 |  |  |
| 929 | 929 every 480: 1 | 929 | 480 | 2 (2 timed) | 1 | 0 | 13:12 / 14:12 | 1/1 | 1/1 |
| 987 | 987 every 180: 2 | 987 | 60 | 2 (2 timed) | 1 | 0 | :55 / :24 | 6/7 | 8/8 |
| 988 | 988 every 120: 2 | 988 | 120 | 2 (2 timed) | 1 | 0 | 13:20 15:20 17:20 19:20 / 12:30 14:30 16:30 18:30 | 7/7 | 8/8 |
|  |  | 988 Palackého | 120 | 2 (2 timed) | 1 | 0 | 12:40 14:40 16:40 18:40 / 13:30 15:30 17:30 19:30 |  |  |
| 601 | 601–604 every 60: 3 | 602 + 601 | 60 | 2 (1 timed) | 1 | 0 | :10 / T | 601 0/6 + 602 0/7 + 603 2/3 + 604 0/6 | 0/8 + 0/8 + 3/3 + 0/8 |
|  |  | 603 | 480 | 2 (2 timed) | 3 | 0 | 15:10 16:10 18:10 / 13:46 15:46 16:46 |  |  |
|  |  | 604 | 60 | 1 (1 timed) | 1 | 0 | :10 |  |  |
| 622 | 622 every 120: 1 | 622 | 90 | 2 (2 timed) | 1 | 0 | 13:05 14:35 16:05 17:35 19:05 / 13:27 14:57 16:27 17:57 19:27 | 2/4 | 5/5 |
| 665 | 665 every 120: 1 | 665 | 90 | 2 (2 timed) | 1 | 0 | 13:15 14:45 16:15 17:45 19:15 / 12:10 13:40 15:10 16:40 18:10 19:40 | 5/3 | 6/5 |
| 696 | 696 every 120: 3 | 696 | 40 | 2 (2 timed) | 1 | 0 | 12:38 13:18 13:58 14:38 15:18 15:58 16:38 17:18 17:58 18:38 19:18 19:58 / 12:22 13:02 13:42 14:22 15:02 15:42 16:22 17:02 17:42 18:22 19:02 19:42 | 11/13 | 13/13 |
|  |  | 696 Continental | 480 | 2 (2 timed) | 1 | 0 | 12:45 / 14:08 |  |  |
| 697 | 697 every 96: 2 | 697 | 40 | 2 (2 timed) | 1 | 0 | 12:08 12:48 13:28 14:08 14:48 15:28 16:08 16:48 17:28 18:08 18:48 19:28 / 12:36 13:16 13:56 14:36 15:16 15:56 16:36 17:16 17:56 18:36 19:16 19:56 | 10/9 | 12/12 |
| 621 | 621 every 160: 2; 621 Ostrava every 120: 2 | 621 | 60 | 2 (2 timed) | 1 | 0 | :12 / :11 | 9/10 | 14/17 |
|  |  | 621 Ostrava | 120 | 2 (2 timed) | 1 | 0 | 12:47 14:47 16:47 18:47 / 13:15 15:15 17:15 19:15 |  |  |
|  |  | 621 Hyundai | 480 | 4 (2 timed) | 1 | 0 | 12:35 / T / 14:18 / T |  |  |
| 927 | 927 every 360: 1 | 621 + 927 | 480 | 5 (3 timed) | 1 | 0 | 12:20 / T / 13:54 / 14:42 / E | 3/2 | 3/3 |
|  |  | 621 + 927 Kopřivnice | 480 | 6 (5 timed) | 1 | 0 | 14:38 / 16:01 / 17:00 / 18:05 / 12:00 / E |  |  |
| 698 | 698 every 120: 4 | 698 | 90 | 2 (2 timed) | 1 | 0 | 12:10 13:40 15:10 16:40 18:10 19:40 / 12:55 14:25 15:55 17:25 18:55 | 8/9 | 11/11 |
|  |  | 698 Autopal | 90 | 2 (2 timed) | 1 | 0 | 13:10 14:40 16:10 17:40 19:10 / 12:22 13:52 15:22 16:52 18:22 19:52 |  |  |
| 690 | 690 every 120: 1 | 690 | 60 | 2 (2 timed) | 1 | 0 | :40 / :40 | 6/8 | 8/8 |
| 646 | 646 every 90: 3 | 646 | 90 | 2 (2 timed) | 1 | 0 | 12:10 13:40 15:10 16:40 18:10 19:40 / 13:00 14:30 16:00 17:30 19:00 | 4/6 | 5/7 |
| 699 | 699 every 120: 2 | 699 | 60 | 2 (2 timed) | 1 | 0 | :25 / :25 | 6/6 | 8/8 |
| 677 | 677 every 120: 2 | 677 | 60 | 2 (2 timed) | 1 | 0 | :06 / :35 | 5/5 | 8/8 |
| 670 | 670 every 120: 3 | 670 | 60 | 2 (2 timed) | 1 | 0 | :05 / :35 | 7/7 | 9/9 |
|  |  | 670 Mošnov | 480 | 2 (2 timed) | 1 | 0 | 12:57 / 14:14 |  |  |
| 331 | left out | 331 | 480 | 3 (2 timed) | 1 | 0 | 12:50 / 14:10 / E | 2/1 | 1/1 |
| 632 | 632 every 480: 1 | 632 | 480 | 2 (2 timed) | 1 | 0 | 12:55 / 14:13 | 2/2 | 2/2 |
|  |  | 632 Contera Park | 480 | 2 (2 timed) | 1 | 0 | 12:58 / 14:08 |  |  |
| 633 | left out | 633 | 480 | 3 (2 timed) | 1 | 0 | 14:03 / 14:52 / E | 1/2 | 2/2 |
|  |  | 633 Frenštát | 480 | 2 (2 timed) | 1 | 0 | 13:00 / 19:17 |  |  |
| 634 | 634 every 90: 2 | 634 | 120 | 2 (2 timed) | 1 | 0 | 13:38 15:38 17:38 19:38 / 12:25 14:25 16:25 18:25 | 7/6 | 8/8 |
|  |  | 634 Tatra | 120 | 2 (2 timed) | 1 | 0 | 12:28 14:28 16:28 18:28 / 13:15 15:15 17:15 19:15 |  |  |
| 635 | 635 every 120: 2 | 635 | 90 | 2 (2 timed) | 1 | 0 | 12:28 13:58 15:28 16:58 18:28 19:58 / 12:55 14:25 15:55 17:25 18:55 | 5/3 | 6/7 |
|  |  | 635 Continental | 480 | 2 (2 timed) | 1 | 0 | 14:12 / 13:13 |  |  |
| 637 | left out | 637 | 480 | 2 (2 timed) | 2 | 0 | 14:26 16:32 / 15:03 17:13 | 637 3/2 + 636 0/1 | 3/2 + 0/1 |
|  |  | 637 Lhotka | 480 | 2 (2 timed) | 1 | 0 | 18:50 / 13:06 |  |  |
| 638 | 638 every 120: 1 | 638 | 60 | 2 (2 timed) | 1 | 0 | :43 / :19 | 6/6 | 8/8 |
| 641 | 641 + 373 every 60: 2; 373 + 641 every 60: 2 | 641 | 60 | 2 (2 timed) | 1 | 0 | :25 / :15 | 9/8 | 9/9 |
|  |  | 641 Tatra | 480 | 3 (2 timed) | 1 | 0 | 14:45 / 15:52 / E |  |  |
| 373 | 641 + 373 every 60: 2; 373 + 641 every 60: 2 | 373 | 60 | 2 (2 timed) | 1 | 0 | :38 / :20 | 7/9 | 9/9 |
|  |  | 373 + 374 | 480 | 4 (2 timed) | 1 | 0 | 13:08 / T / 14:10 / T |  |  |
| 374 | 374 every 60: 2 | 374 | 60 | 2 (2 timed) | 1 | 0 | :30 / :35 | 8/11 | 10/10 |
|  |  | 374 Stará Ves | 480 | 2 (2 timed) | 1 | 0 | 12:39 / 13:16 |  |  |
| 371 | 371 every 120: 1 | 371 | 120 | 2 (2 timed) | 1 | 0 | 13:55 15:55 17:55 19:55 / 13:09 15:09 17:09 19:09 | 371 9/7 + 372 1/1 | 9/9 + 1/1 |
|  |  | 371 Horní Sklenov | 120 | 2 (2 timed) | 1 | 0 | 12:40 14:40 16:40 18:40 / 13:45 15:45 17:45 19:45 |  |  |
|  |  | 372 + 371 | 480 | 4 (2 timed) | 1 | 0 | 14:35 / T / 12:10 / T |  |  |
| 370 | 370 every 90: 2 | 370 | 60 | 2 (2 timed) | 1 | 0 | :38 / :02 | 5/6 | 8/8 |
| 376 | 376 every 120: 2 | 376 | 60 | 2 (2 timed) | 1 | 0 | :35 / :42 | 8/7 | 8/8 |
| 379 | 379 every 180: 1 | 379 | 80 | 2 (2 timed) | 1 | 0 | 13:00 14:20 15:40 17:00 18:20 19:40 / 12:22 13:42 15:02 16:22 17:42 19:02 | 7/5 | 6/6 |
| 643 | 643 every 480: 1 | 643 | 480 | 2 (2 timed) | 2 | 0 | 14:40 17:00 / 12:56 15:56 | 3/4 | 3/3 |
|  |  | 643 Příbor | 480 | 2 (2 timed) | 1 | 0 | 14:14 / 13:15 |  |  |
| 644 | 644 every 180: 1 | 644 | 90 | 2 (2 timed) | 1 | 0 | 12:45 14:15 15:45 17:15 18:45 / 13:12 14:42 16:12 17:42 19:12 | 4/4 | 5/5 |
| 645 | left out | 645 | 480 | 2 (2 timed) | 2 | 0 | 12:30 13:57 / 12:53 14:28 | 2/2 | 2/2 |
| 649 | left out | 649 | 480 | 2 (2 timed) | 2 | 0 | 13:23 14:23 / 12:05 12:15 | 3/3 | 3/3 |
|  |  | 646 + 649 | 480 | 4 (3 timed) | 1 | 0 | 14:30 / 15:08 / 16:51 / E |  |  |
| 653 | 653 every 120: 1; 653 Continental every 480: 1 | 653 | 120 | 2 (2 timed) | 1 | 0 | 13:15 15:15 17:15 19:15 / 13:55 15:55 17:55 19:55 | 5/5 | 5/5 |
|  |  | 653 Continental | 480 | 2 (2 timed) | 1 | 0 | 13:10 / 14:20 |  |  |
| 663 | 653 Kopřivnice every 30: 1 | 663 | 30 | 1 (1 timed) | 1 | 0 | :15 | 0/11 | 0/16 |
| 664 | left out | 664 | 480 | 2 (2 timed) | 1 | 0 | 15:32 / 13:10 | 1/0 | 1/1 |
| 662 | 662 every 90: 1 | 662 | 90 | 2 (2 timed) | 1 | 0 | 12:33 14:03 15:33 17:03 18:33 / 13:17 14:47 16:17 17:47 19:17 | 3/4 | 5/5 |
| 651 | 657 Kunčice every 120: 1 | 651 + 985 | 480 | 4 (4 timed) | 1 | 0 | 12:20 / 14:22 / 14:42 / 16:03 | 1/2 | 1/2 |
|  |  | 651 + 657 | 480 | 2 (1 timed) | 1 | 0 | 14:20 / T |  |  |
| 657 | 657 every 90: 1; 657 Kunčice every 120: 1 | 657 | 90 | 2 (2 timed) | 1 | 0 | 12:02 13:32 15:02 16:32 18:02 19:32 / 12:43 14:13 15:43 17:13 18:43 | 8/9 | 11/11 |
|  |  | 657 Kunčice | 90 | 2 (2 timed) | 1 | 0 | 12:30 14:00 15:30 17:00 18:30 / 12:56 14:26 15:56 17:26 18:56 |  |  |
| 655 | 655 every 120: 2 | 655 | 40 | 2 (2 timed) | 1 | 0 | 12:18 12:58 13:38 14:18 14:58 15:38 16:18 16:58 17:38 18:18 18:58 19:38 / 12:35 13:15 13:55 14:35 15:15 15:55 16:35 17:15 17:55 18:35 19:15 19:55 | 11/11 | 12/12 |
| 656 | 656 every 180: 1 | 656 | 60 | 2 (2 timed) | 1 | 0 | :50 / :05 | 6/6 | 10/10 |
|  |  | 656 pod Dílem | 480 | 2 (2 timed) | 2 | 0 | 13:12 18:12 / 13:35 18:35 |  |  |
| 659 | 659 every 120: 1 | 659 | 120 | 2 (2 timed) | 2 | 0 | 12:38 13:23 14:38 15:23 16:38 17:23 18:38 19:23 / 12:51 13:36 14:51 15:36 16:51 17:36 18:51 19:36 | 5/5 | 8/8 |
| 660 | 660 every 60: 1 | 660 | 60 | 2 (2 timed) | 1 | 0 | :48 / :06 | 5/6 | 9/9 |
|  |  | 660 Horečky | 480 | 2 (1 timed) | 1 | 0 | 14:08 / T |  |  |
| 661 | 661 every 480: 1 | 661 | 480 | 1 (1 timed) | 2 | 0 | 13:00 14:20 | 0/2 | 0/2 |

T = the bus runs straight on, no time; E = empty run (its minutes are an estimate).

## Through runs (JDF `Navaznosti.txt`, "bez přestupu"; the second trip leaving 12:00-20:00)
**On a line of their own** (12 lines):
288 → 679 (13:27, 15:05, 17:25) and 674 → 288 (13:24, 13:44, 15:54): regular. 602 → 601: every hour. 373 → 374 and 374 → 373 (13:08 / 13:50, 14:10 / 14:18): both ways. 371 → 372 and 372 → 371 (12:10 / 12:40, 14:35 / 15:05): 372 has no other line.
621 → Nošovice and back (12:35 / 13:18, 14:18 / 14:36): the works has no other line. 619 → 616 (13:25 / 14:15): both numbers run only every 480. 646 → 649 (14:30 / 15:08): 649 would have two buses for three.
651 → 657 (14:20 / 14:30): the 651 to Kunčice church is not on the interval of any line.
621 → 927 (12:11 / 13:01 and 14:45 / 16:01) and 927 → 621 (13:54 / 14:42): the only direct buses between Hranice and Frýdek-Místek or Ostrava in the afternoon, three of them, on two lines with the two buses 927 needed anyway (5 and 6 rows). On one line they would be 7 or more rows, and the evening buses of 927 would need a third bus.
Two of them do not leave at the real minute, because an hourly 621 is there: Frýdek-Místek 12:20 for 12:11 (621 leaves at 12:11), so the bus passes Nový Jičín at the real 13:01; Ostrava 14:38 for 14:45 (from Místek on, 621 follows 10 minutes later instead of 3). The bus from Hranice leaves Nový Jičín at the real 14:42. 621 Ostrava leaves at :47 instead of :37 for the same reason: at 14:37 the two would be 2 minutes apart at Příbor; at 14:47 they are 5 apart in Nový Jičín, about 10 at Příbor and 13 or more from Místek on.
651 → 985 (14:22 / 14:42): the bus of 651 stands idle at Frenštát then; it comes back as the real 16:03 of 985. Four rows, all at the real minutes, no bus. The nearest 985 departures of the Frýdecko · Těšínsko page are half an hour away.
660 → 635 (14:16 / 14:25) keeps only its 660 half as a line (660 Horečky: Horečky and Papratná have only this bus and the 13:04 back): 635 every 90 types the 14:25 and the 15:28 itself.

**Named on both cards, no line.** Both trips are carried by the lines of their own numbers; where the nearest departure is more than 15 minutes off, no stop and no end is lost and the number of departures holds:
| Run-on | Times | Nearest departures here (minutes off) |
|---|---|---|
| 659 → 655 | 13:36 / 13:48 | 0 / -10 |
| 373 → 374 | 12:38 / 13:20 | 0 / +17 |
| 614 → 620 | 17:10 / 18:08 | 0 / -11 |
| 376 → 374 | 15:10 / 15:35 | +25 / -22 |
| 692 → 628 | 12:49 / 13:43 | 0 / +2 |
| 628 → 629 | 14:20 / 14:38 | -5 / -38 |
| 691 → 673 | 17:35 / 18:06 | 0 / no row there |
| 615 → 987 | 13:58 / 15:20 | +8 / -25 |
| 615 → 620 | 14:08 / 14:33 | +18 / +25 |
| 620 → 615 | 12:13 / 12:26 | -10 / +27 |
| 620 → 615 | 16:38 / 16:48 | +10 / 0 |
| 635 → 651 | 13:51 / 14:20 | +7 / 0 |
| 657 → 696 | 14:30 / 14:45 | -1 / -10 |
| 679 → 288 | 17:20 / 18:05 | +25 / -5 |
| 671 → 288 | 19:04 / 19:45 | 0 / -15 |
| 634 → 653 | 19:17 / 20:00 | -2 / -45 |
| 602 → 604 | 18:30 / 19:10 | -20 / 0 |
| 696 → 697 | 13:45 / 14:06 | +13 / -5 |
| 697 → 987 | 14:13 / 14:37 | -5 / +3 |
| 660 → 635 | 14:16 / 14:25 | -1 / 0 |
| 692 → 263 | 11:45 / 12:05 | +4 / on the other page |

692 → 628 (12:49 / 13:43): the two hourly lines could be one line with the same 3 buses (waits 7 and 15 at Bílovec), but only 3 of its 8 rounds between 12:00 and 20:00 would be close to real trips on both parts (12:49, 14:49 and 15:49), and only the first is a real run-on. So it is named.
615 → 987 (13:58 / 15:20): once a day and one bus more.

After 20:00, not on a card: 673 → 625 (20:10 / 20:52), 615 → 616 (20:20 / 20:37).
691 → 673 was the only direct bus from Fulnek, náměstí to Ostrava on this page; 678 (Opavsko page) runs there at 13:30 and 16:54. 692 at 16:28 really ends at Tísek; 625 and 672 serve Tísek.

## Switching pairs (everyone gets off)
- **641 and 373: apart.** Joined at the real minutes they need 6 or 7 buses, and a line to Náměstí Republiky on top; apart 641 every 60 needs 3 and 373 every 60 needs 3.
- **655 and 659: apart.** One linked pair a day, named. 655 every 40 one bus, 659 every 120 with two slots one bus; a joint circuit saves none.
- **637 + 636: one line, two rows** (out as one number, back as the other): one bus.
- 698 and 690 at Tymphany, 657 and 651 at Kunčice: apart, no bus saved.
- The town lines: 602 + 601 (linked), 603 and 604 are three plain lines with the three buses the circuit of six rows needed.

## Shared roads
Mean wait of a passenger who comes at any minute 12:00-20:00, all lines of the road together (`../audit/spacing_check.py`). "Together" = these minutes on their own before the lines were set apart. No bus, no stop and no count changed.

| Road | Real | Lines leaving together | Set apart | Line's own distance to its real buses |
|---|---|---|---|---|
| Fulnek, žel. st. - Odry | 25 | 28 (614 :30 from Nový Jičín, with 691) | 15 (614 at :10; its way back stays on the real 13:40 and 18:45) | 11.7 → 8.3 |
| Nový Jičín - Hladké Životice | 25 | 28 (614 :30, with 625 :32) | 16 (the same move) | |
| Svinov - Pustá Polom | 32 | 28 (287 :47 / :37, with 286) | 17 (287 at :32 / :22) | 9.7 → 9.9 |
| Nový Jičín - Starý Jičín, Jičina | 35 | 28 (988 by the hospital 13:40, with 908 Jičina) | 22 (988 at 13:20; its way back stays at 14:30) | 38.8 → 35.0 |

- **287** by 5 minutes instead of 15 gives 23 on the main road; by 15 the short road Kyjovice - Pustá Polom, shared with 263 and 264, goes from 18 to 19 (real 52).
- **908 Jičina** at 13:10 / 13:59 would do the same for the road to Jičina, but the two 908 lines would then leave 30 and 90 minutes apart: Nový Jičín - Hustopeče 28 to 33 and back 28 to 37. So 988 has the other minutes.
- **988 by the hospital**: the way back takes 46 to 48 minutes, so the bus has 2 to 4 minutes at Nový Jičín.
- Left: 691 (3 minutes later would now shorten the wait by only 1 to 2), 611 with 677 (23 for 21; 4 minutes would take 611 off its real minutes for 2.9), 626 with 613, 638 with 376 and 698 with 646 (the wait is not longer than the real one), 699 with 641 (24 for 22, no move helps),
  374 with 373 + 374 at Brušperk 14:10 (the link's own real minute).

## Lines worth a word
- **Second operators**: ten lines have trips on a licence with another kraj prefix: 331, 379, 655, 662, 670, 690 and 698 (863..., Transdev Slezsko, Frýdek-Místek), 691, 692 and 693 (902..., 903..., Z-Group bus, Opava).
  All are read. Between 12:00 and 20:00 they add three buses from Kotva and two back on 379, one round on 655 and the 331 at 19:26 from Mošnov, OAMP to Dubina, which has no departure here (on the card). 379 every 80 has 6 for the 6 real buses from
  Kotva (the seventh runs only Stará Ves - Petřvald), 655 every 40 has 12 for 11.
- **696** every 40: 46 minutes out, 51 back before 16:00, so the round closes in 120 with 3 buses (5 and 18 minutes at the ends); every 30 needed 4.
- **697** every 40 with 4 buses (24 and 3 minutes at the ends; the real 16:43 takes 66 minutes out, which leaves 2) carries the 13:45 of 696 and the 14:13 as well; as three lines they took 5.
- **698** in two roads, by Bezručova and by Autopal, every 90 each and together 11 departures for 9 and 8. Real running times 36-40 minutes out and 40-42 back on both roads: turns of 3 and 5 minutes, and of 6 and 2. One bus each.
- **674** has no line of its own: the 15:04 from Svinov is within 20 minutes of 674 + 288, and the 12:19 back by Poruba is named on card 288. It serves no stop and no end alone.
- **635** every 90 (:28 is the real 15:28, :55 the real 14:25 and 15:55). The 13:51 takes 29 minutes by a longer road; the row has the 22-minute road of the 14:18 and 15:28.
- **657 Kunčice** every 90 at 12:30, half an hour after 657.
- **614** turns at ZŠ Komenského, where the real 13:40 starts; still 3 buses. **672** back by Požárnická, **670** back by Dvorek and tělocvična, **286 Hradec** out by Důl Jeremenko and Český dům, **615** out by Tř. Osvobození, **637** out by
  Lubina, rozcestí: the stops of the one or two real buses that run there, at no bus. 641 back by the airport is left out: it would leave about 4 of the 7 minutes at Kopřivnice, for two buses of nine.
- **670** back: u kruháče and Malá Strana (4 of 6 buses) and the works road (2 of 6) in one row, as the outbound buses run. 3 buses as before.
- **988** by the hospital and by Palackého gymnázium in turn, every 120 each: 2 buses.
- **371** in two lines every 120, to Kozlovice and Náměstí Republiky - Horní Sklenov: together every hour, 2 buses; one line every 60 with a side line for each end needs 4. Both real ends stay.
- **674 + 288** every 80: one bus, at most 20 minutes off. Every 90 is up to 30 off, every 60 needs two buses.
- **613** every 90 with one bus (3 and 17 minutes at the ends). Every 80 also fits one bus (6 and 4 minutes) and sits nearer to the real minutes (13:20, 14:38, 15:58, 17:08), one departure more.
- **987** every 60 with one bus: turns of 2 and 3 minutes. **370** every 60 with one bus: 2 and 13 minutes.
- **371 Horní Sklenov**: the way back takes 47 minutes in the afternoon and 54 in the morning; it leaves at :45 so that both fit.
- **677** back by Olbramice and Bravantice (the 13:35 and 16:35); the 14:35, 15:35 and 17:35 run by Josefovice instead. Both roads as two lines would need a fourth bus. This way one stop loses the direct bus instead of five.
- **Buses against the draft**: 17 cards have twice the draft's (628, 629, 626, 673, 691, 672, 623, 615, 619, 908, 697, 927, 690, 632, 643, 656, 660), 371 has 3 for 1. More than twice only on 371 + 372, where 372 and two real ends had no line; the others typed fewer departures than real or left ends out.
- **Works**: 621 to 15 Apr 2027, 673 to 28 Feb, 679, 927 and 929 to 30 Apr; on the five cards. The other diversion versions run all timetable year.

## Audits
- **Slots** (`audit-slots.txt`): the numbers above. Fewer than in reality at a stop, all numbers together: Fulnek, Pohořílky, střed 12 instead of 13; Nový Jičín, Loučka, kolonie 21 instead of 22; Nový Jičín, Bocheta 21 instead of 23; Kopřivnice, Erich Jaeger 20 instead of 21; Nový Jičín, Smetanovy sady 6 instead of 8. They lie on a second road that only some trips take; at Erich Jaeger the last 635 passes at 20:05. On the page under To check, Stops with a gap.
- **A direct bus missing**: 615 13:58 (Luboměř, Heltinov and 13 more → Vražné); 615 14:35 (Odry, Potoční and 1 more → Vražné, Jeseník n.Odrou, Bernartice n.Odrou …); 615 14:26, 14:56, 18:56 (Vražné, restaurace and 1 more → Jakubčovice n.Odrou, Spálov, Luboměř); 620 14:01 (Odry, ZŠ Komenského → Vražné, Suchdol n.Odrou); 620 14:40, 15:57 (Mankovice, kafilerie → Suchdol n.Odrou, Kunín); 621 15:25 (Ostrava, Hrabůvka, Benzina and 1 more → Sedlnice, Libhošť); 625 13:26 (Bílovec, Lubojaty, Niva and 3 more → Bílov, Fulnek, Kujavy …); 625 14:19 (Bílov, ČSSS → Bílovec); 667 13:58 (Nový Jičín, Palackého gymnázium and 1 more → Jeseník n.Odrou); 673 18:06 (Fulnek, náměstí and 1 more → Olbramice); 673 18:12 (Fulnek, Děrné, u Hájků → Velké Albrechtice, Bravantice, Olbramice …); 677 15:01 (Klimkovice, Josefovice, rozcestí and 1 more → Studénka); 677 16:02, 18:02 (Klimkovice, Josefovice, rozcestí → Studénka, Bartošovice, Kunín …); 641 14:50, 15:50 (Mošnov, Airport nádraží → Závišice); 649 12:28 (Studénka, Butovice, Mírová and 9 more → Skotnice). All on the page, same place.
- **Coverage**: every stop of 13:00-19:00 is on a line of this page or, for 39 stops, on one of the Opavsko · Hlučínsko and Frýdecko · Těšínsko pages (read from their present schedules).
- **Both directions** (`../audit/thin_both.py novojicinsko`): one flag. 620 between Mankovice, Tatra and kafilerie (2 trips each way): 615 runs there every hour.
- **Near-doubles** (a trip typed on an every-480 line within 5 minutes of the same number's interval line): 374 at 14:10 (373 + 374, a link that stays), 632 at 12:55 and 12:58 (two real buses), 653 at 13:10 (its own end).
- **Step 4** (`audit-step4.md`): Timed legs: 210; ok 59, EMPTY 141, MORE 0, FEWER 10; failing legs FIXABLE 140, IRREGULAR 11. EMPTY are the interval rows (the window is 12:00-20:00, longer than most lines' own span) and the rows whose trip starts at a later stop; FEWER are the one-trip rows of
  through lines, whose other trips are on the number's own line. Explained by the rules above, not changed.
- **Passing check** (`audit-passing.txt`): a trip counts as off the pattern when no slot passes within 3 minutes, so interval lines are flagged. Verdict per flag of 12 Dec and of today: departures 12:00-20:00 of the number at the flagged stop.

| Line | 12 Dec | Now | Stop | Real each way | Typed each way | Verdict |
|---|---|---|---|---|---|---|
| 286 | ONE WAY | EACH WAY | Velká Polom, střed | 7 / 6 | 10 / 10 | as many or more |
| 287 | EACH WAY | EACH WAY | Ostrava, Svinov, nádraží | 6 / 0 | 8 / 0 | as many or more |
| 288 | - | ONE WAY | Čavisov, obecní úřad | 5 / 3 | 6 / 4 | as many or more |
| 370 | EACH WAY | ONE WAY | Řepiště, u školy | 5 / 6 | 9 / 8 | as many or more |
| 371 | ONE WAY | EACH WAY | Ostrava, Nová Bělá, Plzeňská rozcestí | 8 / 6 | 8 / 8 | as many or more |
| 374 | EACH WAY | ONE WAY | Brušperk, střed | 7 / 9 | 9 / 9 | as many or more |
| 376 | ONE WAY | ONE WAY | Stará Ves n.Ondř., u dubu | 8 / 7 | 8 / 8 | as many or more |
| 379 | - | EACH WAY | Stará Ves n.Ondř., pošta | 7 / 5 | 6 / 6 | FEWER |
| 601 | - | ONE WAY | Nový Jičín, autobusové nádraží | 0 / 6 | 0 / 8 | as many or more |
| 613 | ONE WAY | EACH WAY | Studénka, železniční stanice | 0 / 5 | 0 / 6 | as many or more |
| 614 | EACH WAY | ONE WAY | Odry, autobusová stanice | 6 / 0 | 8 / 8 | as many or more |
| 615 | EACH WAY | EACH WAY | Odry, autobusová stanice | 9 / 6 | 8 / 12 | FEWER |
| 618 | - | EACH WAY | Suchdol n.Odrou, škola | 5 / 6 | 8 / 8 | as many or more |
| 620 | EACH WAY | EACH WAY | Suchdol n.Odrou, železniční stanice | 7 / 7 | 8 / 8 | as many or more |
| 625 | ONE WAY | EACH WAY | Bílovec, železniční stanice | 7 / 6 | 8 / 8 | as many or more |
| 626 | EACH WAY | EACH WAY | Studénka, Butovice, transformátor | 5 / 5 | 5 / 5 | as many or more |
| 628 | EACH WAY | ONE WAY | Jistebník, železniční stanice | 6 / 3 | 8 / 8 | as many or more |
| 629 | EACH WAY | EACH WAY | Velké Albrechtice, u remízy | 5 / 5 | 5 / 5 | as many or more |
| 634 | EACH WAY | EACH WAY | Tichá, rozcestí Tichá | 7 / 6 | 8 / 8 | as many or more |
| 638 | EACH WAY | ONE WAY | Kopřivnice, autobusové nádraží | 0 / 6 | 0 / 8 | as many or more |
| 641 | EACH WAY | ONE WAY | Závišice, rozcestí Příbor Palička | 9 / 9 | 9 / 9 | as many or more |
| 646 | ONE WAY | EACH WAY | Štramberk, restaurace Prosek | 4 / 6 | 5 / 7 | as many or more |
| 655 | EACH WAY | EACH WAY | Trojanovice, u Kociánů | 11 / 11 | 12 / 12 | as many or more |
| 656 | EACH WAY | gone | Trojanovice, u Jandů | 6 / 6 | 10 / 10 | as many or more |
| 657 | EACH WAY | EACH WAY | Tichá, u mostu | 8 / 8 | 11 / 11 | as many or more |
| 667 | EACH WAY | ONE WAY | Starý Jičín, Heřmanice, točna | 5 / 0 | 5 / 0 | as many or more |
| 670 | EACH WAY | ONE WAY | Stará Ves n.Ondř., křižovatka | 7 / 7 | 9 / 9 | as many or more |
| 671 | ONE WAY | ONE WAY | Těškovice, střed | 4 / 5 | 6 / 6 | as many or more |
| 673 | ONE WAY | EACH WAY | Ostrava, Svinov, nádraží | 5 / 0 | 6 / 0 | as many or more |
| 677 | - | ONE WAY | Klimkovice, Josefovice, rozcestí | 3 / 0 | 0 / 0 | FEWER |
| 679 | - | EACH WAY | Vřesina, u potoka | 9 / 7 | 12 / 8 | as many or more |
| 690 | EACH WAY | ONE WAY | Kopřivnice, autobusové nádraží | 2 / 7 | 8 / 8 | as many or more |
| 691 | EACH WAY | EACH WAY | Fulnek, železniční stanice | 5 / 7 | 8 / 8 | as many or more |
| 692 | ONE WAY | ONE WAY | Bílovec, železniční stanice | 0 / 7 | 0 / 8 | as many or more |
| 693 | - | ONE WAY | Tísek, Karlovice, rozcestí | 0 / 7 | 0 / 8 | as many or more |
| 696 | EACH WAY | EACH WAY | Nový Jičín, autobusové nádraží | 0 / 13 | 0 / 13 | as many or more |
| 697 | EACH WAY | EACH WAY | Nový Jičín, autobusové nádraží | 0 / 9 | 0 / 12 | as many or more |
| 698 | EACH WAY | EACH WAY | Závišice, rozcestí Příbor Palička | 8 / 9 | 10 / 11 | as many or more |
| 699 | EACH WAY | ONE WAY | Skotnice, mlýn | 7 / 7 | 8 / 8 | as many or more |
| 908 | ONE WAY | ONE WAY | Starý Jičín, škola | 3 / 2 | 4 / 4 | as many or more |
| 987 | ONE WAY | ONE WAY | Valašské Meziříčí, autobusová stanice | 0 / 6 | 0 / 8 | as many or more |
| 988 | EACH WAY | EACH WAY | Starý Jičín, škola | 7 / 6 | 8 / 7 | as many or more |

- **Path check** (`audit-path.txt`): 11 slots whose trip takes another road than its row. A row lists the road most trips of the line take, or the one that keeps stops on a line; the card names the stops of each such trip.
- **Branch check** (`audit-branch.txt`): one flag, 374 Stará Ves back (13:16 ends at Na drahách, one stop before the row's end); on the card.
- **Turns under 2 minutes**, all as in reality: 611 at Butovice (0), 659 at točna (1), 657 at Frýdlant (1), 644 at Libotín (1), 656 pod Dílem at Bystré (1), 633 at Bordovice (0), 641 Tatra at Hrabůvka (0), 603 at the bus station (1).
- **Simplify check** (`../audit/simplify_check.py novojicinsko --before` the 12 Dec schedule): LIMIT 0; SWITCH lists 12 lines, the through runs above and 637 + 636; THIN names 288, 601 and 616, whose
  through rows have no time and are not counted there, and 620, whose four shuttles Odry - Pohoř are covered by the through buses; STOPS: only the old spelling "Dolní Lhota," (now "Dolní Lhota").
- **Page**: every value recomputed from the page (offset + 61, mod the interval); every every-480 slot found as a trip of the day except 265 16:20 and 619 19:41 (Fulnek; the bus turns there, no real trip), both under To check;
  every stop next to its neighbour on a real trip, except Malá Strana - PZ BEHR on 670 back (outbound buses run it); bus counts, no bus twice.
- The shares of school days: read from the timetable (trips that run neither on 29 Dec nor in July). Mon 14 - Fri 18 Dec: no trip runs on only some workdays.
