### JR2027: Klatovsko trains (jr27_klatovsko.py, 23 Dec 2026)

Shared module and sources: see `plzensko-sever.md`.

| Card | Every | Trains | Real trains | In the save of 22 Dec |
|---|---|---|---|---|
| R16 (r16) | 120 | 3 | 762 / 773 | continues R16/1 (91), every 60, 3 trains |
| R16 even hours (r16e) | 480, three departures; 120 until the track reaches Železná Ruda | 3 | 764, 760, 760 + 2 h / 767, 771, 779 | – |
| R16 Železná Ruda (r16z) | 480 | 1 | 768 / 775 | – |
| P11 (p11) | 120, two departures | 3 | 17517, 17520, 17519, 17518 | – |
| P24 (p24) | 480, four departures | 3 | 7546, 7548, 7550, 7552 / 7549, 7551, 7553, 7501 | – |

- **R16 is hourly, and one train in eight hours runs through to Železná Ruda** (vagonweb: the same four coaches 768 → 775; 193 to Klatovy, 754 beyond). Through train and hourly line cannot share a departure, so the even hours are typed as three departures and the fourth is the through train. Trains: 3 + 3 + 1 = 7, as many as with one line of seven departures.
  Coupling it behind an hourly R16 was looked at and dropped: the lines have different intervals, so the diesel line would have to lead (the owner wants the electric in front), and the 12:04 would run with nine coaches.
- **R16 even hours waits 3 h 03 min at Klatovy**, because the 17:30 is the train from Železná Ruda. Klatovy then holds up to seven trains at once, for 2 minutes. That is no fault of the design: the real sets stand there just as long (the set of the 15:30 is in at 12:27 at the latest), and the reviewer's count of the real timetable gives seven too.
- **Two steps** (review, 23 Dec): with the track only to Klatovy, R16 and R16 even hours both run every 120, 3 + 3 trains, turns 59 and 63 min, five trains at Klatovy; the three-departure form and the through train come with the track to Železná Ruda. `try_changes.py` checks the ten numbers of the first step.
- **An hourly R16 with the stops Lužany and Borovy does not work:** out at :28, in at :29, so two trains meet before Klatovy every hour. An extra through train beside an hourly R16 has no free place on the single track at any minute from −30 to +30 (review). So the other way under To check is two lines every 2 h without a through train and a fifth P24 each way (3 trains still).
- **P11:** the hourly pattern is the real peak one (16:34 out, 16:01 back, waits of 12 min at Sušice) laid between the 2-hour trains: one line, 3 trains, crossings at Nemilkov and Sušice every hour. The six real trains each way on their own minutes (every 480, six departures at every entry) need 3 trains too.
- **P24** beside the R16: four real trains, 3 units, as in reality. Seasonal: Sp 1702 and 1705 run all five days of the model week only because it lies in the ski season.
