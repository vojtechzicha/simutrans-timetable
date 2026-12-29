# read by write_method_check.py: the reasons of the design, by hand. CB = České Budějovice, aut. nádr.; TS = Trhové Sviny, aut. nádr.; counts are real trips 12:00-20:00, out / back
HEAD = '''# Českobudějovicko: what was typed and why (timetable of Tue 12 Jan 2027)

Timetable: CIS JŘ export of 25 Dec 2026. Nothing was designed here before and no line is built. Lines of other pages that share the roads: 101 + 305, 300, 353, 359 (Jindřichohradecko), 540 (Českokrumlovsko), 560, 600, 630, 663 (Prachaticko), 750 (Strakonicko), 840, 899 (Písecko), 154, 205, 239 (Táborsko).
At 15:00 really 74 buses of these 53 lines are on the road at once, turns not counted.'''
R = {
'130': '8 / 8, hourly. CB :50 is real five times of eight, :45 three times. 3 buses as really. The quick line of the road; 131 and 150 have the stops.',
'131': '7 / 7, hourly both ways at the real minutes, 3 buses as the exact form needs too. All to Milevská ulice, the real end of three of the seven: 2 to 4 minutes more, taken from the wait. Back from there on the road of the 6:32. Shorter turns with 2 buses only at Hlinecké sídliště, and then 131 leaves Týn in the same minute as 130.',
'150': '8 / 7, all eight to Týn, four of them by Nákří; back one of seven by Nákří. The full road every 60 both ways. CB :00 and Týn :17 instead of :05 and :15 make the round in 180 minutes: 3 buses, at the real minutes 4. Out on the road of the 15:05, back on that of the 17:15 (Nákří).',
'157': 'To Dobřejovice 5, to Týn 3; back 2 from Týn, 2 from Dobřejovice, 1 to Kostelec: hourly to Dobřejovice, every second bus to Týn. By Tuchonice both ways (12:50, 15:00 back, 13:00 out). 157 Dobřejovice: CB :58 so that Dobřejovice keeps the real :45 (the trip takes 45 minutes) and the bus is at Hluboká 2 minutes before 158. The small rounds at Hněvkovice are one real bus, typed whole: Čihovice, škola, kasárna and the village of Hněvkovice have no other line.',
'158': '6 / 3: buses going home, so the rate of the way back. One bus every 120 on Týn :15 (three of three) and Hluboká :56. Run-ons 157 + 158 (13:52, 19:14) and 135 + 158 (15:56) dropped, reasons in through-links.tsv.',
'151': '5 / 5 at :30 to :35, one an hour off the pattern. Hourly with 2 buses, as many as the exact form and every 90 need; every 90 moves four trips by 30 minutes, hourly two by 27.',
'153': '4 / 3. Exact: every 90 with one bus would leave 17:15 and 18:41 more than 40 minutes away. The way back from Písecká Smoleč at 17:52 and 19:18 is the empty way of the real bus. 153 Bechyně for Hvožďany and Dražíč, náves, which have no other line; the way out is the road of the 7:06, the only one there is.',
'155': '6 / 5, hourly with 2 buses, as the exact form. Týn :38 for :40: with the road by Krakovčice (14:40, and 7:01 back, no other bus there) the trip takes 4 to 6 minutes more and the turn at Veselí stays 3 minutes.',
'912': 'No bus after 12:00, five rounds and a one-way trip in the morning. Typed at the same minutes eight hours later, all on the road of the 9:25, one row. As it runs (4218.zip): the square is closed to 30 June 2027.',
'128': '4 / 4, exact, 2 buses as really: the 14:20 from Hluboká and the 15:35 from Dříteň are the round of the second bus, and Mydlovary and Dívčice have no other line. Road and minutes of the 15:45 and the 16:40; the 14:20 (66 minutes) and the 15:35 (55) stand 8 to 11 minutes at Zahájí and Dívčice, and the rounds hold with these times too. Back by Zbudov would take 10 minutes more on every ride.',
'135': '9 / 7, hourly at the real minutes, 2 buses. The 14:40 is one of the two buses that do not come back.',
'136': '1 / 2, exact, with the 11:10 as 19:10 for the balance (the 13:05 is the way back of the 11:10).',
'127': '3 / 3, exact. The 14:50 by Zliv, sídliště takes 17 minutes, here 13 on the straight road; the turn at Češnovice stays 2 minutes or more.',
'138': '8 / 6. 138 + 156: every real 138 of an odd hour meets a 156 towards Týn at Dolní Bukovsko (14:07 / 14:10, 15:54 / 16:01, 17:53 / 17:55) and the 12:00 and 17:20 from Týn run on as 138 (marked). So every second hour through to Týn, every 120, the other hours to Hartmanice: 3 buses for 138 and 156 together. Hourly 138 (2 buses) and 156 exact (3) would need 5.',
'156': 'The rest of 156: Pelejovice and Neplachov, obec, two rounds, exact but for 2 minutes at 15:34 (the real bus turns at Ševětín at once).',
'140': '7 / 6. Hourly at the real minutes, 3 buses, with the real turn of 2 minutes at CB. The 15:00 (two stops before Veselí) is one fast trip: no line. The bus to Soběslav is one round, its road Veselí – Soběslav has 205 hourly.',
'144': '3 / 3, exact, 2 buses as the real trips cross (15:05 and 15:20). Back by Hosín (two of three), out straight (two of three).',
'146': '6 / 5. Hourly with one bus: CB :18, Jelmo :49. The 13:15 takes 30 minutes, the others 28; also then a minute is left at Jelmo.',
'148': '6 rounds. Hourly with one bus on the road of the 15:22 and the 14:36. The minutes are the best fit of all rounds for one bus.',
'100': '13 / 12. Every 40 is a bus short of 13, every 30 needs 4 buses. By the railway station of Třeboň both ways: costs no bus, eight real trips call there.',
'101': 'To Třeboň 3, back 2, and 4 that run on as 305 (typed on Jindřichohradecko: 101 + 305 every 60). Exact with one bus; the 13:09 and the 14:01 from Lišov would each need one more, and 100 follows in 9 and 10 minutes.',
'102': '5 / 5, all at :41 and :45. Hourly, 2 buses, as the exact form.',
'103': '4 / 5. Every 90 gives five each way with 2 buses and six exact trips of nine.',
'333': '5 / 5, one bus. Hourly at :23 and :36.',
'104': '7 / 5, hourly. 104 alone at the real minutes needs 2 buses, with 44 minutes at CB and 19 at Ledenice; the run-on to Borovany and back fits into the wait, so every bus runs through (four rows, no bus more). Links: 14:10, 15:10, 14:49, 15:49.',
'105': '8 / 8, hourly with 2 buses. The bus waits 38 minutes at Borovany, enough for Calofrig nový závod or Hluboká u Borovan, so one line every 120 to each. By Zborov out (five of eight), back by Zborov on one of the two (two of eight).',
'107': '4 / 4, exact, 2 buses as really. Every 120 with one bus loses a whole round (14:20 out, 15:25 back) at Ostrolovský Újezd, which has no other line, and types two departures without a real bus for it.',
'110': '14 + 2 straight / 13 + 1 straight. Every 30 with 3 buses, CB exact. The straight buses save 2 and 5 minutes and fit no interval.',
'160': '7 / 5. One line every 60 to Kaplice, 2 buses; two lines every 120 need 2 as well. Run-on 160 15:15 + 115 15:32 dropped.',
'161': '6 / 5. Hourly at :15 and :35 with one bus; the exact form needs a turn of a minute or 2 buses.',
'163': '5 / 5 (two back only to Ločenice). Hourly at the real minutes, 2 buses, as many as the exact form. The start at Školní is that of the 12:44 and the 13:44; the bus waits there and not at the bus station.',
'165': '4 / 5 full trips. Hourly at the real minutes with 3 buses, as many as the exact form. With 2 buses (TS :33, Třeboň :32) there is no time for Cep: then Cep has no bus to Třeboň. Out on the road of the 10:25, the only full trip by Cep.',
'166': '4 / 5 by Horní Stropnice; Buková 6 / 6 with the 165 buses. One line every 120 leaves Buková, Svébohy and Horní Stropnice with four, so hourly with 2 buses (really 2). Two roads back, since only the 13:25 (and the 7:10) goes by Meziluží and Olbramov. TS :07 and Šejby :49 lie between 165 (:25, :30 at Olešnice) and 170 (:50, :57 at Žár).',
'168': '5 / 4 at Benešov, Pohorská Ves 3 / 3, Klení 2 out, 1 to Benešov, 1 to TS. Two lines every 120, 2 buses as really. Leopoldov in odd hours meets two of the three real buses (12:30, 14:22); in even hours only the 14:50. Klení on the other bus, out and back from Benešov as the 13:03 – 13:18, so it has a bus both ways; Benešov is a timing point there, the passengers stay on.',
'170': '7 / 8, hourly, 2 buses. The end is Calofrig starý závod: the bus waits 5 minutes there instead of 11 at the bus station, and the shift bus (13:45, 14:28) keeps its time. Three trips by Třebeč are not followed: 330 + 355 is there every hour.',
'171': 'Hranice – Nové Hrady 3 / 3, station – Horní Stropnice 5 / 4, Staré Hutě 3 / 3. 171 + 175: three marked links, all on Hranice :02 and Nové Hrady :30. The bus goes back to Hranice at :32 of the next odd hour, as the real 15:32 and 17:32 do, so it stands 64 minutes at Nové Hrady; at once (:32 even) it would stand at Hranice and the three real trips would be an hour away. Staré Hutě :10 meets the real 14:08 and brings the 12:20 and 16:20 from Horní Stropnice to the station at their minute.',
'175': '7 / 7 exact, hourly; the other half on card 171.',
'173': 'One round in the afternoon, one the other way round in the morning: two rows, one bus.',
'112': '6 / 4. Every 80 with one bus is six each way, no trip more than 20 minutes away; exact it needs 2.',
'115': '8 / 6 (and two back from Římov only). To Besednice 4, back 6; to Velešín 3 (12:35, 14:35, 16:35), evenly every two hours, so 115 + 169 every 120 with one bus: Velešín :50 leaves 6 minutes at CB. The 14:35 without its turn at Mokrý Lom, which the other two do not make; for Branišovice and Mokrý Lom the 14:05 goes on to Besednice (14:48, 14:50 for 15:15, 15:17). 115 exact with six times each way needs 3 buses: every 60 needs 3 too and puts two buses at 12:35 and 16:35, every 90 moves most trips by 10 to 40 minutes. 19:50 for 19:35 (= 11:35) saves a fourth bus. The run-on 169 16:10 + 115 16:25 is dropped, reason in through-links.tsv. Nesměň out: 2 minutes more, but the 19:50 would then come in a minute before the 12:55 leaves.',
'169': '4 / 4 with the short ones. One bus runs them all. Strážkovice 15:11 so that Římov keeps the real 15:25.',
'116': '5 / 5, hourly from 13:10 to 15:42 with two real buses. Every 80 with one bus moves all ten trips by 10 to 30 minutes, hourly none by more than 8.',
'561': '3 / 4 at the real minutes, 2 buses. Hourly needs 2 as well, but is eight for three.',
'119': '6 / 5, hourly at the real minutes, 2 buses. The trips that turn in Dubné are folded in: Dubné has 120.',
'120': '7 / 6, hourly. Lhenice :12 for :10: the 14:05 takes 65 minutes; with :10 a fourth bus. Back on the road of the 16:10, since Třešňový Újezdec and Vodice have no other bus to CB: 7 or 8 minutes more on every ride, and koupaliště only on the way out. Čakovec back too would make it 13, so it stays one way.',
'124': '7 / 6. Hourly, 2 buses: out 53 minutes (14:30), back 60 (15:25), the real turns. Two lines every 120 need the same buses and four rows, and cut the 17:30 at Žabovřesky.',
'126': '1 / 2, exact; the way back at 16:05 is needed for the balance. Out from Lékařova Lhota on the road of the 7:10, so the villages have both directions.',
'660': '4 / 5, hourly at :35 both ways with 2 buses. By the regular timetable (1608.zip).',
'754': '2 / 2 exact, one bus.',
'755': '2 / 2. Both real minutes from CB need 3 buses; with 14:41 for 14:20 two do. By the regular timetable (106.zip).',
'330': '330 from Třeboň 4, to Třeboň 4, Kojákovice 1 / 1; 355 7 / 6; 13 marked links. The real round is Třeboň – Suchdol – Borovany – Suchdol – Třeboň, eight hours with 4 buses. Hourly through all the way has the same 4 buses and four rows, every real departure on its minute but the 16:00 / 16:43. Every 120 (2 buses) with a line 355 between (1 bus) needs 3 buses, but puts 330 one way in the wrong hour; it stands under To check. Borovany, railway station is a timing point: the real bus waits 5 and 3 minutes there. On to Tušť, where three real trips end or start; it fits into the wait at Suchdol.',
'355': 'The trips Suchdol – Rapšach. 355 12:33 and 15:33 run on as 353 12:43 and 15:43 (marked), and 355 18:04 comes back from Rapšach; 14:29 is the 6:29, for the balance. The other 353 trips are on Jindřichohradecko.',
'350': '4 / 4 exact, every 120, one bus.',
}
TAIL = '''## Turns and longer real times

- 150 at Týn, 158 at Hluboká, 136 at Dobřejovice: the longer "slowest real" time belongs to another road between the same two stops (157). 128: to a bus that stands on the way.
- 127 at Češnovice: the 17 minutes are the 14:50 by Zliv, sídliště. 156 at Ševětín: 16 minutes on another line. 144 at České Budějovice: the 12:50 takes 50 minutes and the real bus leaves at once at 13:40; typed 47 and 3 minutes.
- 157 Hněvkovice: the 15:05 runs straight through the bus station to Hněvkovice (15:13), so a turn of a minute.
- 330 + 355: the 14:26 from Tušť stands 12 minutes at Suchdol; the others take 51 minutes from Suchdol to Borovany.
- 115 + 169: the 13:35 takes 34 minutes to Římov, the 12:35 and the 16:35 take 30.
- Rows on the road of a morning trip, because no afternoon trip runs there: 153 to Bechyně (7:06), 155 by Krakovčice back (7:01), 165 by Cep (10:25), 126 from Lékařova Lhota (7:10), 173 the other way round (6:30), 912 (9:25), 355 Rapšach by the 18:04; a last piece of 163 (Školní), 333 (Čechova), 153 (keramické závody) and 131 (Milevská ulice).
- Waits of 5 to 8 minutes inside a real trip stay in the running time, without a timing point: 130 at Týn, 171 and 171 + 175 at the station and the bus station of Nové Hrady, 175 at Benešov nad Černou.

## Left out, all named on the cards

101 13:09 and 14:01 (Lišov); 135 14:40; 140 15:00 and 16:10 (Soběslav); 158 13:52 and 15:56; 165 13:50, 14:40, 15:46, 15:58; 171 19:50. Every other real trip of 12:00 to 20:00 has a typed departure on its road; the ones more than about 10 minutes away are under To check.

## Lines on one road

Counted by hand at the main stops, both ways (real / typed mean wait in minutes): České Budějovice – Hluboká 14 / 14 and back 17 / 15, – Týn 11 / 11 and 12 / 10, – Lišov 12 / 11 and 16 / 11, – Ševětín 18 / 15 and 18 / 15, – Borovany 26 / 14 and 24 / 22, – Strážkovice 13 / 13 and 16 / 13, – Římov 28 / 29 and 37 / 30, – Dubné 14 / 13 and 18 / 15; Trhové Sviny – Olešnice 29 / 16 and 24 / 19. 157 and 150, 104 + 105 and 105 at Borovany (:49, :50), 160 and 161 leave within a few minutes of each other as the real ones do.'''
