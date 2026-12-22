"""Real trips 12:00-20:00 that leave a settlement one typed departure short in one direction (scripts/07_settle.py), each with its reason. Trips that left before 12:00, trips inside one town
and runs cut in two at a stop are found by the script."""
_HN = 'the short round Olomouc - Hněvotín, škola (14:25, back 14:57), the only trips of 371 there. The brief names it as a line not to give a bus of its own; 370 runs Hněvotín - Olomouc every 40 minutes, but not by Topolany and Neředín'
_349 = 'line 349 (three trips) is left out as ruled: between Velký Újezd or Výkleky and MORA people change at Mrsklesy, 344 and 343'
_DO = 'a single trip of 340 by Dolánky (15:10 and 16:25 out, 19:40 back); the other trips of 340 run by Tovéř. 923 Moravský Beroun calls at Dolánky twice from Olomouc'
_HY = 'the 12:30 / 12:40 shuttle Hynkov - Příkazy, one round a day, named on the card of 392'
_LI = 'a short trip Tršice - Přestavlky and back (12:40 and 15:35 out, 12:53 and 15:48 back), left off; between Olomouc and Tršice all trips are typed in number'
WHY = {
 '302/57': 'one of the five fast trips back goes round by Březové (14:50 from Litovel); typed on the straight road. 308 serves Březové twice each way',
 '303/20': 'the one 303 back that runs by Měrotín (13:10 from Bouzov); 307 and 309 run back through Měrotín three times',
 '308/14': 'the bus passes Lhota nad Moravou twice, before and after Střeň; both calls are in the 15:04 row of 310, and the count takes a row once',
 '311/5': 'line 311 is left out as ruled, a single trip whose stops all have another bus; people change at Vilémov between 305 and 375',
 '328/14': 'the 12:52 from Domašov, the way back of the 11:55 from Šternberk; typed as the 12:59 from Hraničné Petrovice, so from Jívová on it is there and only its start at Domašov is not',
 '329/9': 'typed 329 runs Moravská Huzová - Štěpánov five times, but ends at Benátky, a part of Moravská Huzová, so the count sees no trip away',
 '329/14': 'the short 17:25 from Stádlo to Šternberk, one way; the four other buses of 329 back are typed',
 '333/22': 'at Domašov the bus from Stará Libavá waits 23 minutes and goes on to Šternberk as a second trip; one row here',
 '333/28': 'at Domašov the bus from Stará Libavá waits 27 minutes and goes on to Šternberk as a second trip; one row here',
 '336/58': 'the one round of the Uničov town line by Benkov (13:50); 312 and 335 Dětřichov call at Benkov',
 '340/19': _DO, '340/353': _DO, '340/344': _DO,
 '343/19': 'the one 343 of the afternoon that goes to MORA through Přáslavice (15:10); 344, 345 and 347 have the road Olomouc - Přáslavice',
 '345/20': 'the one 345 back by Mrsklesy (13:40 from Hranice); 344 runs Mrsklesy - Olomouc',
 '346/17': _LI, '346/24': _LI, '346/327': _LI, '346/328': _LI,
 '347/27': 'the 16:47 from Olomouc that turns by Svésedlice, rozcestí to Velká Bystřice, one trip a day',
 '349/15': _349, '349/17': _349, '349/18': _349,
 '371/23': _HN, '371/24': _HN,
 '378/17': 'the 14:26 from Luběnice by Hněvotín to Olomouc, one trip a day; under To check. 370 runs Hněvotín - Olomouc every 40 minutes',
 '392/489': _HY,
 '500/23': 'the one 500 that starts by Ivaň, rozcestí (12:55 from Tovačov)',
}
