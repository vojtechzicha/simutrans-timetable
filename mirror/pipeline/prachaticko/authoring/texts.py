"""The texts of the page, read by set_lines.py: TEXT {line: (note, [why of each Simutrans line])}, CHECKS, EXC, UNMOD, STATE.
Short, plain English; every number is checked against data/derived/schedule.json and the trips of Tue 12 Jan 2027."""
RUN620 = 'The 13:20 of 620 from Prachatice runs on at Husinec at 13:35 as 659 to Strunkovice nad Blanicí; here people change there from 630.'
RUN651 = 'The 15:20 of 651 from Vacov runs on at Stachy at 15:48 as 636 to Vimperk; here people change at Zdíkov to 640.'
TEXT = {
'630': ('Vimperk – Husinec – Prachatice – Netolice – České Budějovice once an hour, on the real minutes, and a fast bus between České Budějovice and Prachatice every two hours. '
  'Simplified: the 14:11 and the 16:08 from Vimperk leave at :05, the 13:14 and the 19:20 from České Budějovice at :10, and the 19:05 from Vimperk really ends at Prachatice. '
  'The real fast buses leave České Budějovice at 11:38, 13:05, 14:05 and 15:05 and Prachatice at 12:48. The fast buses to České Budějovice stop at Těšovice, Běleč, as the real 12:48 does; the real 11:38 also stops there on the way to Prachatice, here only 628. The fast 17:05 and 19:05 from České Budějovice and the fast 14:48, 16:48 and 18:48 from Prachatice have no real bus.',
  ['Every 60, 4 buses: Vimperk :05 – Husinec :26 – Prachatice :41 – Netolice :05 – České Budějovice, 101 minutes; České Budějovice :10 – Netolice :54 – Prachatice :19 – Husinec :31 – Vimperk, 103 minutes.',
   'Every 120, 2 buses: České Budějovice :05 in odd hours – Netolice, náměstí :43 – Vitějovice – Prachatice, 61 minutes; Prachatice :48 in even hours – Těšovice, Běleč – Netolice, náměstí :15 – České Budějovice, 62 minutes.']),
'620': ('Prachatice – Husinec – Budkov – Vlachovo Březí – Šumavské Hoštice – Vimperk once an hour, at most 10 minutes from the real buses, so that two buses are enough. 630 runs in between. '
  'Simplified: every bus goes by Budkov and Buk; from 12:00 to 20:00 really two buses each way call at Budkov, and four to Prachatice and one to Vimperk at Buk. '
  'The real 12:55 from Prachatice also calls at the school in Šumavské Hoštice, where 632 stops. The 17:58 from Prachatice really goes by Radhostice; here 658 leaves Vlachovo Březí at 18:17. The 16:48 and the 18:48 from Prachatice and the 19:41 from Vimperk have no real bus. ' + RUN620,
  ['Every 60, 2 buses: Prachatice :48 – Vlachovo Březí :13 – Vimperk, 51 minutes; Vimperk :41 – Vlachovo Březí :07 – Prachatice, 51 minutes. The bus turns in 2 minutes at Vimperk.']),
'625': ('Prachatice – Husinec – Vlachovo Březí – Předslavice – Volyně once an hour, on the real minutes from Prachatice. '
  'Simplified: the buses leave Volyně at :08, the real ones mostly at :55, so that two buses are enough. Every bus goes by Tvrzice, Bohunice and Všechlapy, really not the 15:25 from Prachatice and the 17:55 from Volyně. '
  'The 18:25 and the 19:25 from Prachatice and the 12:08 and the 13:08 from Volyně have no real bus.',
  ['Every 60, 2 buses: Prachatice :25 – Husinec :36 – Vlachovo Březí :41 – Volyně, 41 minutes; Volyně :08 – Vlachovo Březí :32 – Prachatice, 41 minutes. The bus turns in 2 minutes at Volyně.']),
'613': ('Prachatice – Husinec – Lažiště – Záblatí – Řepešín every 80 minutes with one bus. '
  'Simplified: from 12:00 to 20:00 really four buses leave Prachatice, at 13:20, 14:32 (only to Lažiště), 15:37 and 17:05 (to Záblatí); back they leave Řepešín at 12:25, 13:55 and 16:11 and Lažiště at 14:50 and 15:30. The 15:30 also calls at škola Národní ulice in Prachatice. '
  'The 18:30 and the 19:50 from Prachatice and the 15:05, the 17:45 and the 19:05 from Řepešín have no real bus.',
  ['Every 80, 1 bus: Prachatice 13:10, 14:30, 15:50, 17:10, 18:30 and 19:50 – Lažiště 19 minutes later – Řepešín, 32 minutes; Řepešín 12:25, 13:45, 15:05, 16:25, 17:45 and 19:05 back, 34 minutes.']),
'628': ('Prachatice – Těšovice, Běleč – Vitějovice – Vrbice – Netolice, four rounds with one bus at the real minutes; only the real 17:35 from Prachatice leaves at 17:54. The 19:35 is the real 11:35. The 17:15 and the 18:50 from Netolice have no real bus.',
  ['Every 480, 1 bus: Prachatice 15:10, 16:35, 17:54 and 19:35 – Vrbice – Netolice, 38 minutes; Netolice 13:20, 15:55, 17:15 and 18:50 back, 37 minutes.']),
'655': ('Vlachovo Březí – Bušanovice – Zálezly – Lčovice – Čkyně, and on as 645 to Vacov: two buses run Vacov – Čkyně – Vlachovo Březí and back, at most 3 minutes from the real buses. '
  'The 13:00 from Vacov runs on at Čkyně as 655 to Vlachovo Březí, and the 16:49 from Vlachovo Březí runs on there at 17:20 as 645 to Vacov, as in reality; the passengers stay on. '
  'Every bus to Vlachovo Březí calls at Bušanovice, really not the 16:22. The 16:05 from Vacov and the 16:50 from Čkyně to Vacov have no real bus.',
  ['Every 480, 2 buses on four rows: Vacov 13:00, 14:35 and 16:05 as 645 – Žár – Čkyně, 15 minutes; Čkyně 13:17, 15:23 and 16:22 – Zálezly – Setěchovice – Vlachovo Březí, 25 minutes; Vlachovo Březí 13:46, 15:49 and 16:49 – Zálezly – Čkyně, 23 minutes; Čkyně 15:20, 16:50 and 17:20 as 645 – Žár – Vacov, 15 minutes. The bus turns in a minute at Vlachovo Březí for the 15:49, as the real one does.']),
'656': ('Vlachovo Březí – Strunkovice nad Blanicí – Velký Bor and back by Malý Bor, one round at the real minutes.',
  ['Every 480, 1 bus: Vlachovo Březí 15:03 – Strunkovice – Šipoun – Velký Bor, 24 minutes; Velký Bor 15:28 – Malý Bor – Strunkovice – Vlachovo Březí, 20 minutes. The bus turns in a minute at Velký Bor, as the real one does.']),
'657': ('Vlachovo Březí – Chlumany – Pěčnov – Dolní and Horní Kožlí – Dachov, two rounds at the real minutes. Back the buses do not call at Kožlí.',
  ['Every 480, 1 bus: Vlachovo Březí 12:00 and 13:40 – Pěčnov – Dachov, 14 minutes; Dachov 12:15 and 13:57 – Pěčnov – Vlachovo Březí, 15 minutes. The bus turns in a minute at Dachov, as the real one does.']),
'658': ('Vlachovo Březí – Uhřice – Radhostice – Šumavské Hoštice, three rounds. The first two are at the real minutes. The 18:17 stands for the real 17:58 of 620 from Prachatice, which goes on from Vlachovo Březí by Radhostice; the 18:39 back has no real bus. '
  'Every bus calls in the village of Uhřice, really only the 14:21 and one bus back in the morning.',
  ['Every 480, 1 bus: Vlachovo Březí 14:21, 15:49 and 18:17 – Radhostice – Šumavské Hoštice, 20 minutes; Šumavské Hoštice 14:42, 16:10 and 18:39 back, 20 minutes. The bus turns in a minute at Šumavské Hoštice, as the real one does for the 14:42.']),
'659': ('Husinec – Vlachovo Březí – Lipovice – Dub – Strunkovice nad Blanicí, four rounds with one bus at the real minutes. Javornice has a bus only on the way to Strunkovice, as in reality after noon. The 17:16 from Strunkovice has no real bus. ' + RUN620,
  ['Every 480, 1 bus: Husinec 13:35, 14:45, 15:45 and 16:45 – Dub – Javornice – Strunkovice, 29 minutes; Strunkovice 14:15, 15:15, 16:20 and 17:16 – Dub – Husinec, 21 minutes. The bus turns in a minute at Strunkovice for the 15:15, as the real one does.']),
'632': ('Lažiště – Žárovná – Šumavské Hoštice – Buk – Včelná pod Boubínem, two rounds with one bus. The 14:10 from Lažiště, the 14:48 from Šumavské Hoštice and the 15:02 from Včelná with the 15:17 on to Lažiště are the real ones. '
  'The real 13:15 from Vimperk to Lažiště is here the 13:10 from Včelná, which leaves Šumavské Hoštice at 13:25; from Vimperk people change there from 630. The 12:40 from Lažiště and the 12:55 from Šumavské Hoštice have no real bus.',
  ['Every 480, 1 bus on three rows: Lažiště 12:40 and 14:10 – Šumavské Hoštice, 9 minutes; Šumavské Hoštice 12:55 and 14:48 – škola – Buk – Včelná, 13 minutes; Včelná 13:10 and 15:02 – Šumavské Hoštice – škola – Lažiště, 26 minutes. The bus turns in a minute at Včelná for the 15:02, as the real one does.']),
'600': ('Prachatice – Lhenice – České Budějovice once an hour, on the real minutes. '
  'Simplified: the real 15:35 from Prachatice to Lhenice and the 14:05 from Lhenice to Prachatice are left out; the bus of the hour runs 25 and 20 minutes from them. '
  'The 18:10 from Prachatice really runs on at Lhenice at 18:40 as 120 to České Budějovice; here it goes on as 600. The 19:10 from Prachatice and the 19:33 from České Budějovice have no real bus.',
  ['Every 60, 3 buses: Prachatice :10 – Lhenice :40 – České Budějovice, 79 minutes; České Budějovice :33 – Lhenice :25 – Prachatice, 80 minutes. The bus turns in 4 minutes at České Budějovice.']),
'605': ('Prachatice – Chroboly – Ktiš – Lhenice every two hours with one bus. '
  'Simplified: every bus goes by Tisovka both ways, 9 minutes longer; from 12:00 to 20:00 really three buses run each way, only the 16:20 from Lhenice by Tisovka, and one goes from Lhenice to Tisovka and back. '
  'The 18:51 from Prachatice and the 17:59 and the 19:59 from Lhenice have no real bus.',
  ['Every 120, 1 bus: Prachatice :51 in even hours – Ktiš :19 – Tisovka – Lhenice, 50 minutes; Lhenice :59 in odd hours – Ktiš :13 – Tisovka – Prachatice, 50 minutes. The bus turns in 2 minutes at Prachatice.']),
'560': ('České Budějovice – Křemže – Brloh once an hour, on the real minutes, every second bus on to Ktiš. '
  'Simplified: from 12:00 to 20:00 really six buses leave České Budějovice and five come back, two of them each way to and from Ktiš. Every bus to České Budějovice calls in Slavče, after noon really only the 12:30 from Brloh and the 15:25 from Ktiš. '
  'The 12:10 and the 19:10 from České Budějovice, the 13:25 and the 19:25 from Ktiš and the 18:30 from Brloh have no real bus.',
  ['Every 120, 3 buses on four rows: České Budějovice :10 in even hours – Křemže :42 – Brloh :07 – Ktiš, 71 minutes; Ktiš :25 in odd hours – Brloh :40 – Křemže :10 – Slavče – České Budějovice, 80 minutes; České Budějovice :10 in odd hours – Křemže :40 – Brloh, 55 minutes; Brloh :30 in even hours – Křemže :00 – Slavče – České Budějovice, 65 minutes.']),
'757': ('Číčenice – Vodňany – Netolice – Lhenice once an hour, on the real minutes, in turn by Rabín and by Malovice. One bus goes out by Rabín and back by Malovice, the other one out by Malovice and back by Rabín. '
  'Simplified: from 12:00 to 20:00 really six buses run towards Lhenice and five back; the 17:40 from Číčenice ends at Netolice, and the 14:40 from Vodňany and the 14:40 from Lhenice do not run beyond Vodňany. '
  'Every bus by Malovice calls at Podeřiště, really only those two; the 14:40 from Lhenice also turns at Malovičky, where 667 and 750 stop. The 12:35 and the 19:40 from Číčenice and the 13:40, the 18:40 and the 19:40 from Lhenice have no real bus.',
  ['Every 120, 1 bus: Číčenice :40 in odd hours – Vodňany :45 – Rabín – Netolice :06 – Lhenice, 38 minutes; Lhenice :40 in even hours – Netolice :54 – Podeřiště – Malovice – Vodňany :16 – Číčenice, 42 minutes.',
   'Every 120, 1 bus: Číčenice :35 in even hours – Vodňany :40 – Malovice – Podeřiště – Netolice :06 – Lhenice, 43 minutes; Lhenice :40 in odd hours – Netolice :54 – Rabín – Vodňany :11 – Číčenice, 37 minutes.']),
'663': ('Netolice – Chvalovice – Strýčice, two rounds, and one bus between Lhenice and Netolice, all at the real minutes. The buses from Strýčice go round by Záboří, Lipanovice, Babice and Dolní Chrášťany. '
  'The other bus runs from Lhenice by Třešňový Újezdec, Vodice and Chvalovice to Netolice and back by Dolní and Horní Chrášťany; in between it runs a round as 664.',
  ['Every 480, 1 bus: Netolice 12:30 and 15:43 – Lužice – Strýčice, 15 minutes; Strýčice 12:46 and 15:59 – Lipanovice – Babice – Netolice, 27 minutes. The bus turns in a minute at Strýčice, as the real one does.',
   'Every 480, 1 bus on four rows: Lhenice 13:00 – Vodice – Netolice, 35 minutes; Netolice 14:21 as 664 – Hrbov – Lhenice, 12 minutes; Lhenice 15:28 as 664 back, 12 minutes; Netolice 16:27 – Dolní Chrášťany – Lhenice, 18 minutes.']),
'664': ('Netolice – Hrbov – Lhenice, one round after noon at the real minutes, beside 757 on the same road. It is on card 663: here one bus runs both lines.', []),
'667': ('Malovičky – Netolice – Velký Bor – Strunkovice nad Blanicí, two rounds with one bus, at most 10 minutes from the real buses. Really two buses leave at 14:05, one from Malovičky to Netolice and one from Netolice to Strunkovice; here the 14:00 from Malovičky goes through, as the real 16:00 does.',
  ['Every 480, 1 bus on three rows: Netolice 13:45 and 15:45 – Malovice – Malovičky, 10 minutes; Malovičky 14:00 and 16:00 – Netolice, náměstí 15 minutes later – Velký Bor – Strunkovice, 34 minutes; Strunkovice 14:38 and 16:40 – Velký Bor – Netolice, 19 minutes.']),
'668': ('A round from Lhenice by Mičovice, Ratiborova Lhota, Třebanice and Hoříkovice back to Lhenice, twice at the real minutes.',
  ['Every 480, 1 bus on one row: Lhenice 13:14 and 16:04 – Mičovice – Třebanice – Lhenice, 34 minutes.']),
'635': ('Vimperk – Horní Vltavice – Lenora – Strážný once an hour, on the real minutes. Simplified: from 12:00 to 20:00 really five buses run to Strážný and four back; the 12:05, the 18:05 and the 19:05 from Vimperk and the 12:10, the 13:10, the 18:10 and the 19:10 from Strážný have no real bus. '
  'The bus to Klášterec and Lipka is on card 647.',
  ['Every 60, 2 buses: Vimperk :05 – Lenora :35 – Strážný, 41 minutes; Strážný :10 – Lenora :21 – Vimperk, 41 minutes.']),
'636': ('Vimperk – Zdíkov – Stachy once an hour, every second bus on to Zadov, at most 10 minutes from most real buses. '
  'Simplified: the 14:45 from Stachy to Zdíkov, the 15:55 from Zdíkov to Vimperk and the 17:50 from Zadov to Stachy have no bus of their own. The 19:10 from Vimperk really ends at Stachy, and the 18:20 from Zadov really starts there, at 18:35. The 19:35 from Stachy has no real bus. ' + RUN651,
  ['Every 120, 1 bus: Vimperk :10 in odd hours – Zdíkov :23 – Stachy :29 – Zadov, Sporthotel, 32 minutes; Zadov, Sporthotel :20 in even hours – Stachy :35 – Zdíkov :41 – Vimperk, 33 minutes.',
   'Every 120, 1 bus: Vimperk :05 in even hours – Zdíkov :18 – Stachy, 18 minutes; Stachy :35 in odd hours – Zdíkov :41 – Vimperk, 18 minutes.']),
'640': ('Vimperk – Zdíkov – Vacov once an hour with one bus, on the real minutes. Every bus to Vacov calls at the school in Zdíkov, as the real 13:35, 14:35 and 15:35 do. '
  'The real 18:05 from Vimperk is left out, here a bus leaves at 17:35 and 18:35. The 19:35 from Vimperk and the 12:02, the 18:02 and the 19:02 from Vacov have no real bus.',
  ['Every 60, 1 bus: Vimperk :35 – Zdíkov :49 – Vacov, 26 minutes; Vacov :02 – Zdíkov :17 – Vimperk, 26 minutes. The bus turns in a minute at Vacov, as the real one does.']),
'641': ('Vimperk – Křesanov – Zdíkov – Putkov, two rounds at the real minutes. The 15:44 from Putkov really ends at Zdíkov; here it runs on to Vimperk.',
  ['Every 480, 1 bus: Vimperk 13:37 and 15:15 – Křesanov – Zdíkov – Putkov, 23 minutes; Putkov 14:02 and 15:44 back, 25 minutes.']),
'645': ('Vimperk – Čkyně – Vacov every two hours, on the real minutes. The buses that run only from Čkyně to Vacov at 15:20, 16:50 and 17:20 and from Vacov to Čkyně at 13:00, 14:35 and 16:05 are on card 655; the 16:50 and the 16:05 have no real bus. '
  'Every bus from Vacov to Vimperk calls in the village of Onšovice, really only one in the morning. The 18:10 from Vimperk really ends at Čkyně. The 17:33 and the 19:33 from Vacov to Vimperk have no real bus.',
  ['Every 120, 1 bus: Vimperk :07 in even hours – Čkyně :20 – Vacov, 28 minutes; Vacov :33 in odd hours – Onšovice – Čkyně :52 – Vimperk, 31 minutes.']),
'647': ('Two short lines from Vimperk with one bus: 647 to Boubská and Bořanovice and then 635 to Klášterec and Lipka, at the real minutes. The bus to Lipka really runs at 7:07; every eight hours it comes round at 15:07.',
  ['Every 480, 1 bus on four rows: Vimperk 14:50 – Bořanovice, 7 minutes; Bořanovice 14:58 back, 7 minutes; Vimperk 15:07 as 635 – Klášterec – Lipka, 11 minutes; Lipka 15:19 as 635 back, 11 minutes. The bus turns in a minute at Bořanovice and at Lipka, as the real ones do.']),
'648': ('Vimperk – Svatá Maří – Záhoří – Bošice – Čkyně every 80 minutes with one bus. '
  'Simplified: from 12:00 to 20:00 really four buses leave Vimperk, at 12:30, 13:50, 14:50 and 16:30, and three Čkyně, at 13:06, 15:24 and 17:00; the 13:50 runs only to Záhoří and goes back at 14:05. Every bus goes by Pravětín, really only the 14:50 and one bus to Vimperk in the morning. '
  'The 17:50 and the 19:10 from Vimperk and the 18:23 and the 19:43 from Čkyně have no real bus, and the 14:23 from Čkyně has none before Záhoří.',
  ['Every 80, 1 bus: Vimperk 12:30, 13:50, 15:10, 16:30, 17:50 and 19:10 – Svatá Maří – Záhoří – Čkyně, 31 minutes; Čkyně 13:03, 14:23, 15:43, 17:03, 18:23 and 19:43 back, 31 minutes. The bus turns in 2 minutes at Čkyně.']),
'651': ('Zdíkov – Stachy – Javorník – Lhota nad Rohanovem – Vacov with one bus, at most 2 minutes from the real buses; only the 12:20 from Javorník to Vacov comes at 12:49. Every bus runs from and to Zdíkov: really the 12:00 from Vacov turns at Javorník, the 15:20 and the 17:05 end at Stachy, and the 17:42 starts there. '
  'The 14:16 from Vacov and the 16:05 from Zdíkov have no real bus. ' + RUN651,
  ['Every 480, 1 bus: Vacov 12:00, 13:05, 14:16, 15:22 and 17:05 – Javorník 15 minutes later – Stachy – Zdíkov, 30 minutes; Zdíkov 12:33, 13:37, 14:50, 16:05 and 17:37 – Stachy – Javorník – Vacov, 30 minutes.']),
'652': ('Zdíkov – Stachy – Úbislav – Benešova Hora – Vacov, three rounds with one bus at the real minutes. The first round really turns at Stachy and leaves there at 12:30, here at 12:37. 651 and 652 leave Zdíkov together at 14:50, as in reality.',
  ['Every 480, 1 bus: Vacov 12:08, 14:08 and 15:25 – Úbislav – Stachy – Zdíkov, 22 minutes; Zdíkov 12:32, 14:50 and 15:50 back, 22 minutes.']),
'949': ('Vimperk – Borová Lada – Kvilda – Horská Kvilda, three rounds with one bus at the real minutes. The 17:06 really ends at Kvilda, the 19:35 is the real 11:35, and the 18:05 from Horská Kvilda has no real bus.',
  ['Every 480, 1 bus: Vimperk 15:00, 17:06 and 19:35 – Borová Lada – Kvilda 40 minutes later – Horská Kvilda, 49 minutes; Horská Kvilda 13:05, 16:05 and 18:05 back, 51 minutes.']),
'953': ('Vimperk – Zdíkov – Nový Dvůr – Pláně – Kvilda, one round at the real minutes. The bus calls at Horská Kvilda only on the way to Kvilda, as in reality after noon.',
  ['Every 480, 1 bus: Vimperk 15:05 – Zdíkov – Horská Kvilda – Kvilda, 41 minutes; Kvilda 15:52 – Zdíkov – Vimperk, 29 minutes.']),
'608': ('Prachatice – Volary – Nová Pec every two hours, a second bus between Prachatice and Volary, and a third one for the 13:31 from Nová Pec, statky, both at the real minutes. '
  'Simplified: the real 17:35 from Prachatice, which ends at Volary, leaves at 17:25. The 11:54 from Prachatice, which comes round at 19:54, is the real 12:20 from Volary to Nová Pec; before Volary it has no real bus. The 19:25 from Prachatice and the 12:31 and the 18:31 from Nová Pec, statky have no real bus.',
  ['Every 120, 1 bus: Prachatice :25 in odd hours – Volary :51 – Nová Pec, statky, 53 minutes; Nová Pec, statky :31 in even hours – Volary :00 – Prachatice, 53 minutes. The bus turns in a minute at Prachatice, as the real one does.',
   'Every 480, 1 bus: Prachatice 14:00 and 15:00 – Volary, 24 minutes; Volary 12:00 and 14:30 back, 24 minutes.',
   'Every 480, 1 bus: Prachatice 11:54 and 19:54 – Volary :20 – Nová Pec, statky, 53 minutes; Nová Pec, statky 13:31 – Volary :00 – Prachatice, 53 minutes.']),
'607': ('Prachatice – Zbytiny – Koryto – Křišťanov – Arnoštov, two rounds; the buses from Prachatice are at the real minutes. The real 15:05 from Arnoštov, here 15:07, does not call at Křišťanov and Koryto and takes 29 minutes to Prachatice. '
  'Here every bus back goes by Křišťanov and Koryto, as the real one does in the morning. The 17:22 from Arnoštov has no real bus.',
  ['Every 480, 1 bus: Prachatice 14:15 and 16:30 – škola Zlatá stezka – Zbytiny – Křišťanov – Arnoštov, 50 minutes; Arnoštov 15:07 and 17:22 back, 50 minutes.']),
'671': ('Volary – Mlynářovice, two rounds at the real minutes. In between the same bus runs 674 to Zátoň.',
  ['Every 480, 1 bus on four rows: Volary 13:25 and 15:30 – Mlynářovice, 15 minutes; Mlynářovice 13:41 and 15:46 back, 15 minutes; Volary 14:05 and 16:05 as 674 – Lenora – Zátoň, 15 minutes; Zátoň 14:21 and 16:21 as 674 back, 13 minutes. The bus turns in a minute at Mlynářovice and at Zátoň, as the real one does at 13:41 and 14:21.']),
'673': ('Volary – Soumarský Most – Dobrá – České Žleby, one round at the real minutes.',
  ['Every 480, 1 bus: Volary 14:35 – České Žleby, 16 minutes; České Žleby 15:08 back, 15 minutes.']),
'674': ('Volary – Lenora – Zátoň, two rounds at the real minutes. They are on card 671: here one bus runs both lines. Both buses from Volary call at škola, really only the 14:05.', []),
'609': ('Prachatice – Oseky, two rounds at the real minutes. Before each of them the same bus runs a round of the town line 610.',
  ['Every 480, 1 bus on three rows: Prachatice, autobusové nádraží 14:25 and 16:15 as town line 610 – COOP supermarket – škola Národní ulice – autobusové nádraží, 10 minutes; autobusové nádraží 14:48 and 16:40 – Oseky, 11 minutes; Oseky 15:00 and 16:52 back, 10 minutes. The bus turns in a minute at Oseky, as the real one does.']),
'376610': ('Town line of Prachatice: a round from the bus station by COOP supermarket, náměstí Přátelství and škola Národní ulice. The 14:25 is the real one; the 16:15 really runs only to COOP supermarket and back. '
  'The rounds are on card 609: here one bus runs both lines. The hospital has a real bus of this line only until 11:50; 600 stops there every hour.', []),
'375650': ('Town line of Vimperk, two rounds from the bus station at the real minutes: the 14:25 by the hospital and sídliště, the 17:05 only by sídliště.',
  ['Every 480, 1 bus on two rows: autobusové nádraží 14:25 – U Gymnázia – Nemocnice – autobusové nádraží – sídliště – Sklářská – autobusové nádraží, 36 minutes; 17:05 – sídliště – Sklářská – autobusové nádraží, 11 minutes.']),
}
CHECKS = [
 ['630, road works', 'Typed by the regular timetable, and so are 620, 628, 663, 664, 667 and 757. Until 30 April 2027 the real buses go round the closed Gregorova street in Netolice and leave out Petrův Dvůr (628, 630, 667) or Rudné doly (663, 664, 757), and until 31 May 2027 the old road by Dasný and Češnovice is closed. More works in Netolice are expected in 2027, on Mírové náměstí and in Václavská street, without a date.',
  'the detour timetables until then; between Netolice and Lhenice 663, 664 and 757 take 9 to 13 minutes longer.'],
 ['630', 'The fast bus is typed every 120. The real fast 14:05 from České Budějovice has only the 14:10, which stops everywhere and takes 6 minutes longer to Prachatice.',
  'the fast bus every 60, 3 buses instead of 2; then eight run each way for three real ones from České Budějovice and one from Prachatice.'],
 ['625', 'Typed every 60. Five of the six real buses leave Volyně at :55, 13 minutes before the typed :08.',
  'Volyně at :55, 3 buses instead of 2.'],
 ['613', 'Typed every 80. The real 14:50 from Lažiště to Prachatice is 29 minutes from a departure and the 15:30 is 11, the 16:11 from Řepešín is 14 and the 15:37 from Prachatice is 13.',
  'the real minutes, every 480 on two lines, 2 buses instead of 1.'],
 ['628', 'The real 17:35 from Prachatice is typed at 17:54.',
  '17:35, 2 buses instead of 1.'],
 ['600', 'Typed every 60. The real 15:35 from Prachatice to Lhenice is 25 minutes from a departure and the 14:05 from Lhenice to Prachatice is 20.',
  'a line of its own for these two, every 480, 1 bus more.'],
 ['605', 'Typed every 120. The real 16:20 from Lhenice is 21 minutes from a departure, the 14:38 from Lhenice to Tisovka is 39 and the 14:58 from Tisovka to Lhenice is 25.',
  'the real minutes, every 480 on two lines, 3 buses instead of 1.'],
 ['560', 'Typed every 120 to each end. The real 18:40 from České Budějovice to Brloh is 30 minutes from a departure.',
  'the real minutes, every 480 on two lines, 4 buses instead of 3.'],
 ['636', 'Typed every 120 to each end. The real 17:50 from Zadov, Churáňov hotel is 32 minutes from a departure, the 15:55 from Zdíkov to Vimperk is 14 and the 15:48 from Stachy is 13.',
  'the real minutes, every 480, 3 buses instead of 2.'],
 ['640', 'Typed every 60. The real 18:05 from Vimperk is 30 minutes from a departure.',
  'a line of its own for it, every 480, 1 bus more.'],
 ['648', 'Typed every 80. The real 14:50 from Vimperk is 20 minutes from a departure, the 15:24 from Čkyně is 19 and the 14:05 from Záhoří to Vimperk is 31.',
  'the real minutes, every 480 on two lines, 2 buses instead of 1.'],
 ['651', 'The real 12:20 from Javorník to Vacov is typed at 12:49.',
  'a line of its own for the round Vacov 12:00 – Javorník 12:20, every 480, 1 bus more.'],
]
EXC = {}
UNMOD = {}
STATE = [['in', 'Timetable of January 2027', 'Every line is typed by the timetable of Tuesday 12 January 2027.'],
         ['out', 'Stops with a bus only in the morning', 'Prachatice, Rožmberská and Prachatice, železniční stanice (town line 610, 5:28 and 5:36), Těšovice, Běleč, náves (628, 5:06 and 7:27), where 628 stops at Běleč after noon, and Nicov (652, 6:26), where 975 stops after noon.'],
         ['out', 'Lines of other pages', '975 is on Klatovsko, 407 (Prachatice, Strunkovice nad Blanicí) and 428 (Vimperk, Čkyně) on Příbramsko, 120, 124, 126, 561, 660 and 755 on Českobudějovicko, 899 on Písecko, 520, 522, 525 and 559 on Českokrumlovsko, 706, 709, 710, 715, 725, 750, 752 and 758 on Strakonicko.']]
