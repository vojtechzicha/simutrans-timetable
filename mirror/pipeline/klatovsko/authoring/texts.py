"""The texts of the page, read by set_lines.py: the note of each public line (NOTE), what stands on the way (VIA) and extra sentences (MORE) of each Simutrans line, CHECKS, EXC, UNMOD, STATE.
The minutes, running times and buses in the 'why' of a Simutrans line are written by why() from the rows themselves and from data/derived/schedule.json, so run scripts/run.py twice after a change of buses;
authoring/check_design.py compares them. Short, plain English; numbers in NOTE and CHECKS were read from data/derived/schedule.json and trips.json."""
SHORT = {'Staňkov, železniční stanice': 'Staňkov, railway station', 'Bezděkov': 'Bezděkov', 'Slatina [KT]': 'Slatina', 'Klatovy, Terminál-nádraží': 'Klatovy', 'Klatovy, Hlávkova': 'Klatovy, Hlávkova', 'Plzeň, Terminál Hlavní nádraží': 'Plzeň', 'Přeštice, náměstí': 'Přeštice', 'Švihov, železniční stanice': 'Švihov, railway station', 'Švihov, náměstí': 'Švihov, náměstí',
 'Kbel, obecní úřad': 'Kbel', 'Chudenice, náměstí': 'Chudenice', 'Křenice, Přetín': 'Přetín', 'Biřkov, kaplička': 'Biřkov', 'Janovice nad Úhlavou, náměstí': 'Janovice', 'Kbel, Malinec': 'Malinec', 'Klatovy, Habartice, garáž ČSAD': 'Habartice',
 'Plánice, náměstí': 'Plánice', 'Nýrsko, vlakové nádraží': 'Nýrsko, railway station', 'Železná Ruda, Alžbětín, státní hranice': 'Alžbětín', 'Chudenín, Svatá Kateřina, státní hranice': 'Svatá Kateřina', 'Nýrsko, Hodousice': 'Hodousice',
 'Chudenín, Hadrava': 'Hadrava', 'Hamry, točna': 'Hamry', 'Horažďovice, železniční stanice': 'Horažďovice', 'Horažďovice, předměstí železniční stanice': 'Horažďovice předměstí, railway station', 'Nalžovské Hory, Těchonice': 'Těchonice',
 'Pačejov, u školy': 'Pačejov, u školy', 'Pačejov, Pačejov-nádraží': 'Pačejov-nádraží', 'Plánice, Zdebořice': 'Zdebořice', 'Oselce, Kotouň, železniční stanice': 'Kotouň', 'Kadov, Pole': 'Pole', 'Kasejovice, náměstí': 'Kasejovice',
 'Rabí, náměstí': 'Rabí', 'Hradešice, náves': 'Hradešice', 'Sušice, nábřeží': 'Sušice, nábřeží', 'Sušice, železniční stanice': 'Sušice, railway station', 'Kolinec, Malonice': 'Malonice', 'Kolinec, Boříkovy, točna': 'Boříkovy',
 'Petrovice u Sušice, Trsice, rozcestí 2.0': 'Petrovice, Trsice', 'Čachrov, Javorná, prodejna': 'Javorná', 'Běšiny, železniční stanice': 'Běšiny, railway station', 'Dešenice, Divišovice': 'Divišovice', 'Sušice, sídliště Vojtěška': 'Vojtěška',
 'Hartmanice, Kundratice': 'Kundratice', 'Modrava, Filipova Huť': 'Filipova Huť', 'Stachy, autobusová stanice': 'Stachy', 'Nezdice na Šumavě, Pohorsko': 'Pohorsko', 'Kašperské Hory, Červená': 'Červená', 'Kašperské Hory, Tuškov': 'Tuškov',
 'Holýšov, železniční stanice': 'Holýšov', 'Železná Ruda, Hojsova Stráž, rozcestí k železniční stanici': 'Hojsova Stráž', 'Čachrov, Gerlova Huť': 'Gerlova Huť', 'Klatovy, Městské lázně': 'Městské lázně', 'Klatovy, Luby, u drůbežárny': 'Luby',
 'Klatovy, Plánická u kruhového objezdu': 'Plánická'}
try: _S = lib.load('schedule.json')
except Exception: _S = {}
NEED = {s['name']: s['need'] for k, x in _S.items() if k[0] != '_' for s in x['sim']}
def _and(v): return v[0] if len(v) == 1 else ', '.join(v[:-1]) + ' and ' + v[-1]
def _slots(g):
    P = lib.tmin; at = [P(x) for x in g['at']] if 'at' in g else [P(x) - g['knot_rt'] for x in g['knot_at']]
    return at
def _times(P, g):
    at = sorted(_slots(g))
    if 60 % P == 0: return _and([':%02d' % m for m in sorted({(a + k) % 60 for a in at for k in range(0, 60, P)})])
    if P == 120: return ', '.join(':%02d in %s hours' % (a % 60, 'odd' if a // 60 % 2 else 'even') for a in at)
    v = sorted(m for m in range(720, 1200) if any((m - a) % P == 0 for a in at)); t = [hm(m) for m in v]
    return _and(t) if len(t) <= 7 else ', '.join(t[:3]) + ' and so on'
def _sh(x): return SHORT.get(x, x)
def why(s):
    n = NEED.get(s['name'], 0); via = VIA.get(s['name'], []); o = []; L_ = s['legs']; pv = None
    for i, g in enumerate(L_):
        v = via[i] if i < len(via) else ''
        if g.get('board'): o.append(f"straight on as {g['lines'][0]} to {_sh(g['to'])}, {g['rt']} minutes"); pv = g; continue
        if g.get('untimed'): o.append(f"{g['rt']} minutes empty to {_sh(g['to'])}"); pv = g; continue
        same = i % 2 == 1 and pv is not None and pv['to'] == g['fr'] and pv['fr'] == g['to'] and g['fr'] != g['to']
        o.append((f"back {_times(s['every'], g)}" + (f' by {v}' if v else '') if same else f"{_sh(g['fr'])} {_times(s['every'], g)} – " + (v + ' – ' if v else '') + _sh(g['to'])) + f", {g['rt']} minutes"); pv = g
    r = '' if len([1 for g in L_ if not g.get('untimed')]) < 3 else ' on %s rows' % {3: 'three', 4: 'four', 5: 'five', 6: 'six'}[len(L_)]
    return f"Every {s['every']}, {n} bus{'es' if n != 1 else ''}{r}: " + '; '.join(o) + '.' + (' ' + MORE[s['name']] if s['name'] in MORE else '')

VIA = {
 '424': ['Bory – Přeštice – Švihov', '', 'Bory – Horní Lukavice – Přeštice – Nezdice – Švihov', 'the same road'],
 '424 Přeštice': ['Horní Lukavice'], '851': ['Švihov, Třebýcinka – Borovy – Nezdice – Stropčice'], '852': ['Ježovy – Trnčí – Chlumská'], '852 Klatovy': ['Švihov, náměstí – Křenice – Přetín – Chlumská', 'Dolany, Malechov', 'Křenice – Přetín – Chlumská', 'Chlumská – Přetín – Křenice – Švihov, náměstí'],
 '853': ['Svrčovec – Dolany – Švihov – Vřeskovice – Biřkov'], '853 + 858': ['Vřeskovice', '', 'K Lesovně – Kamýk'], '854': ['Tupadly – Tětětice'], '855': ['Slavíkovice – Dlažov – Běhařov', 'Dlažov and Bezděkov'],
 '857': ['Plánická sídliště – Dehtín – Vícenice – Otín – Točník'], '943': ['Sobětice – Mochtín – Hoštice – Kydliny'], '940': ['Ostřetice – Měčín'], '941': ['Otín – Předslav – Nedaničky – Měčín', 'Radkovice', 'Předslav – Otín'], '942': ['Čínov – Hoštice – Obytce'],
 '944': ['Točník – Předslav – Mlýnské Struhadlo'], '945': ['Sobětice – Srbice – Střeziměř'], '960': ['Janovice, Rozvojová zóna'], '961': ['Janovice'], '967': ['Luby – Týnec – Javor'], '962': ['Dešenice – Zelená Lhota – Špičák – Železná Ruda'],
 '963': ['Chudenín and back to Nýrsko – Uhliště', '', 'Uhliště', ''], '964': ['Chudenín – Fleky – Liščí – Chudenín'], '965': ['Komenského', '', 'Komenského', ''], '966': ['Dešenice – Zelená Lhota', '', 'Dešenice – Děpoltice – Zelená Lhota', ''],
 '921': ['Plánice – Zavlekov – Nalžovské Hory – Břežany', 'Ústaleč'], '921 Plánice': ['Bolešiny – Pečetín'], '951': ['Číhaň – Zavlekov – Nalžovské Hory', 'the same road'], '931': ['', 'Nalžovské Hory – Vlkonice – Břežany', 'Břežany – Nalžovské Hory', ''], '931 Těchonice': [],
 '932': ['Neprochovy – Zborovy – Nicov'], '933': ['Křížovice – Číhaň'], '934': ['Horažďovická Lhota – Velký Bor – Holkovice – Oselce'], '934 Chanovice': ['Svéradice – Slatina – Chanovice, závod – Holkovice – Velký Bor'],
 '950 + 934': ['Slatina – Chanovice', 'the same road', 'Svéradice – Slatina', 'Slatina – Svéradice', 'Málkov'], '950': ['Svéradice – Kadov, Pole – Lnáře'], '935': ['Velký Bor – Pačejov-nádraží – Kvášňovice – Nehodiv', 'Nehodiv, Loužná and Strážovice'], '935 Pačejov': ['Štipoklasy – Nehodiv – Kvášňovice', 'Strážovice, Kvášňovice and Kovčín'],
 '935 Horažďovice': ['Velký Bor – Maňovice'], '936': ['Horažďovice, railway station – Třebomyslice – Pačejov, Velešice'], '937': ['Velké Hydčice'], '938': ['Boubín – Kalenice – Kejnice – Frymburk'], '939': ['Budětice – Vlkonice'], '952': ['Týnec – Rabí'], '956': ['Hlupín – Mečichov'],
 '922': ['Kolinec – Tedražice', 'Tedražice', 'Kolinec – Čermná – Odolenov', 'Odolenov and Čermná'], '946': ['Ujčín', '', 'Mlázovy', ''], '947': ['Tedražice – Zbynice – Čejkovy'], '948': ['Čepice – Žichovice – Čímice'],
 '970': ['Běšiny – Chotěšov – Velhartice – Petrovice', 'the same villages'], '970 Petrovice': ['Běšiny – Velhartice'], '968': ['Vrhaveč – Běšiny – Čachrov – Kunkovice'], '969': ['Kozí', 'Kozí, and on to Viteň, Brtí and back to Strážov'],
 '969 Klatovy': ['Vrhaveč – Kozí – Strážov – Brtí', 'Zahorčice – Krotějov', '', 'Kozí – Běšiny – Radinovy – Vrhaveč'], '911': ['Prefa – nábřeží'], '971': ['Maršovice – Přestanice – Hlavňovice – Velhartice – Hory Matky Boží', 'Hory Matky Boží, Přestanice, Keply and Petrovice'],
 '972': ['nábřeží – Petrovice, Mýto – Jiřičná'], '972 Kundratice': ['Petrovice, Mýto – Hartmanice', 'Dolejší Těšov'], '972 + 973': ['nábřeží – Petrovice, Mýto – Jiřičná', 'Nové Městečko and Dlouhá Ves, as 973'], '973 + 972': ['Dlouhá Ves – Nové Městečko', '', 'Gerlova Huť – Prášily – Hartmanice', 'Hartmanice – Prášily', 'Prášily – Hartmanice'],
 '974': ['Kašperské Hory – Rejštejn – Srní – Modrava', '', 'the same road and Svojše', ''], '975': ['Dlouhá Ves – Annín'], '975 Stachy': ['Annín – Rejštejn', 'Nicov', 'Nicov – Kašperské Hory – Rejštejn'],
 '976': ['Albrechtice – Ostružno – Nezdice – Pohorsko'], '977': ['Dražovice – Žihobce – Bílenice – Soběšice – Strašín – Nezdice', 'the same villages'], '977 Žihobce': ['Podmokly – Kadešice', 'Dražovice [KT]'],
 '977 Kašperské Hory': ['Nezdice', '', 'Strašín – Soběšice – Žihobce', 'Žihobce – Bílenice – Soběšice – Strašín – Nezdice'], '978': ['Rejštejn', '', '', ''],
 '822': ['Dolany – Chudenice, Slatina – Chudenice – Koloveč – Hlohovčice', 'Koloveč and Slatina'], '822 Poleň': ['Dolany – Poleň – Chudenice – Koloveč – Staňkov'], '201 Skibus': ['Špičák – Železná Ruda'],
 'MHD Klatovy 1': ['Terminál (:40) – náměstí Míru'], 'MHD Klatovy 2': ['u Škodovky – náměstí Míru – u Gymnázia'],
}
MORE = {
 '853 + 858': 'At Švihov the bus changes its number.',
 '972 + 973': 'At Hartmanice the bus changes its number.',
 '973 + 972': 'The 18:10 has no real bus; it brings the bus back to Sušice.',
 '950 + 934': 'The 11:18 from Horažďovice předměstí is real, its repeat at 19:18 is not. The last trip really ends at the Horažďovice railway station.',
 '851': 'The 16:15 has no real bus; it brings the bus of the 15:23 back.',
 '852': 'The 18:15 has no real bus; it brings the bus of the 17:35 back.',
 '852 Klatovy': 'The 16:18 really ends at the Švihov railway station.',
 '854': 'The 17:37 has no real bus; it brings the bus of the 17:10 back.',
 '855': 'The 11:45 from Klatovy is real, its repeat at 19:45 is not; the 17:52 only brings the bus back.',
 '940': 'The 18:00 has no real bus; it brings the bus of the 17:20 back.',
 '941': 'The bus from Žinkovy waits at Měčín, u školy until the next time there, as the real one does; the passengers stay on. That stop is on the way, so it is typed real − 60 (no − 1). The 17:32 and the 17:44 only bring the bus back. The 11:50 from Klatovy is real, its repeat at 19:50 is not.',
 '944': 'The 18:17 has no real bus; it brings the bus of the 17:18 back.',
 '945': 'The 17:23 has no real bus; it brings the bus of the 16:45 back.',
 '967': 'The 18:00 has no real bus; it brings the bus of the 17:17 back.',
 '931 Těchonice': 'The 17:54 has no real bus; it brings the bus of the 17:40 back.',
 '934': 'The 19:06 has no real bus; it brings the bus of the 18:25 back.',
 '950': 'The 15:45 has no real bus; it brings the bus back.',
 '935 Pačejov': 'The 18:00 has no real bus; it brings the bus of the 17:10 back.',
 '935 Horažďovice': 'The 15:20 has no real bus; it brings the bus of the 14:50 back.',
 '938': 'The 17:20 has no real bus; it brings the bus of the 16:50 back.',
 '947': 'The 17:10 has no real bus; it brings the bus of the 16:30 back.',
 '948': 'The 17:20 has no real bus; it brings the bus of the 16:40 back.',
 '969': 'The 17:02 has no real bus; the 17:16 stands for the 17:26 from Strážov to Viteň and back.',
 '969 Klatovy': 'The 16:50 has no real bus at that hour; the real one leaves Strážov at 8:50. It goes by Radinovy, which really has one bus a day, the 6:14 of 968 from Javorná.',
 '971': 'The 18:10 has no real bus; it brings the bus of the 17:27 back.',
 '974': 'The 12:10 has no real bus; it brings the bus of the 18:45 back.',
 '975': 'The 18:15 has no real bus; it brings the bus of the 17:40 back.',
 '975 Stachy': 'At Kašperské Hory the bus stands, from 13:07 to 14:07 after the first trip, and the passengers stay on. That stop is on the way, so it is typed real − 60 (no − 1).',
 '977': 'The 16:30 has no real bus; it brings the bus of the 15:05 back.',
 '977 Kašperské Hory': 'The 16:45 really ends at Soběšice; from there the bus goes on to Kašperské Hory with no real bus.',
 'MHD Klatovy 1': 'At Luby the bus turns at once, as the real one does.',
 'MHD Klatovy 2': 'At Plánická the bus turns at once, as the real one does.',
}
NOTE = {
'424': 'Plzeň – Přeštice – Švihov – Klatovy once an hour, and a short bus between Plzeň, Bory and Přeštice every two hours. In every second hour the bus runs non-stop from Bory to Přeštice, in the other it calls at Hradčany, Horní Lukavice and Nezdice. Really 8 buses leave Plzeň for Klatovy from 12:00 to 20:00 and 6 come back. Simplified: the real extra buses between Bory and Přeštice run mostly from 13:00 to 16:00. '
       'The 13:56 of 434 from Horšice really runs on from Přeštice to Plzeň, Bory as the 14:10 of 424, and the 18:55 of 435 from Petrovice as the 19:25 of 424; here the lines are apart, and the passengers change.',
'851': 'Švihov – Borovy – Nezdice – Stropčice – Kbel, two buses out and one back at the real minutes. The second bus really starts at Švihov, náměstí at 15:26 and ends at Stropčice.',
'852': 'Švihov – Ježovy – Chudenice, four buses out and three back at the real minutes, one of them from Klatovy. The road through Chudenice is closed, so the buses go round and take about 10 minutes longer.',
'853': 'Klatovy – Dolany – Švihov – Vřeskovice – Biřkov – Přetín every two hours. Really three buses leave Klatovy and two come back, at most 10 minutes from these. Simplified: every bus runs to Přetín; the real 15:15 turns at Biřkov and the 17:05 at Vřeskovice. The midday round of 853 (Švihov 12:42 – Biřkov, back 13:03) is on card 858, one bus with the round of 858.',
'858': 'One bus from the Švihov railway station: the midday round of 853 (Švihov 12:42 – Biřkov, back 13:03) and the round of 858 to Kamýk, at the real minutes. Kamýk has no other bus in the afternoon.',
'854': 'Klatovy – Tupadly – Tětětice – Koryta – Bezděkov, three buses out and two back at the real minutes. The 12:30 and the 17:10 really turn at Koryta, 3 minutes before Bezděkov, so the 12:55 from Koryta leaves 5 minutes later here.',
'855': 'Klatovy – Dlažov – Běhařov – Janovice, at the real minutes. All buses out go by Buková and Slavíkovice, really only the 17:05, which ends at Běhařov.',
'857': 'One round a day after school: Klatovy – Dehtín – Vícenice – Otín – Točník – Klatovy, at its real time. Vícenice has no other bus in the afternoon.',
'943': 'One round a day after school: Klatovy – Sobětice – Mochtín – Hoštice – Kydliny – Klatovy, at its real time.',
'940': 'Klatovy – Ostřetice – Měčín – Malinec. The three buses out are at the real minutes; back they pass Měčín at 13:26 and 16:03, really at 13:15 and 16:04. Simplified: every bus runs to Malinec, really only the 17:20. The 13:30 of 944 from Plánice really runs on from Újezdec to Klatovy as the 14:10 of 940; here 944 goes on by Předslav.',
'941': 'Klatovy – Předslav – Měčín – Žinkovy, at the real minutes or up to 5 minutes from them. Every bus out calls in the village of Nedaničky, 300 m off the road; its one real bus a day is the 5:27 from Klatovy. The 16:45 really ends at Radkovice. The 11:45 from Měčín to Klatovy is left out.',
'942': 'Klatovy – Čínov – Kydliny – Obytce – Habartice, three buses each way at the real minutes, but the first one back leaves at 13:56 instead of 13:46: here every bus out goes round by Hoštice, really the 15:20 and the 16:45.',
'944': 'Klatovy – Předslav – Mlýnské Struhadlo – Plánice, at the real minutes. The 17:18 really ends at Újezd u Plánice. The 13:30 of 944 from Plánice really runs on from Újezdec to Klatovy as the 14:10 of 940; here 944 goes on by Předslav.',
'945': 'Klatovy – Mochtín, Újezdec – Srbice – Chlistov, two buses out and one back at the real minutes.',
'960': 'Klatovy – Janovice – Nýrsko once an hour, really seven buses each way. Between Klatovy and Janovice 961 runs between them. Simplified: every bus calls at the Nýrsko railway station, and every bus to Nýrsko at Janovice, Rozvojová zóna; really only some do.',
'961': 'Klatovy – Janovice – Strážov once an hour; with 960 a bus leaves Klatovy for Janovice about every half hour. Simplified: the real buses run once an hour from 12:35 to 16:53, and one round runs only between Strážov and Janovice.',
'967': 'Klatovy – Luby – Týnec – Javor – Janovice, at the real minutes. The 17:17 really ends at Javor.',
'962': 'Nýrsko – Dešenice – Zelená Lhota – Špičák – Železná Ruda – Alžbětín, every two hours. Simplified: every bus runs to Alžbětín, really only the 12:15 from Nýrsko and the 13:42 back; one real bus starts at Zelená Lhota at 16:14. The real 16:45 from Komenského starts at the Nýrsko railway station at 16:40; 964 leaves there at 16:37.',
'963': 'Nýrsko – Uhliště – Svatá Kateřina, two rounds at the real minutes. The first one goes to Chudenín and back before it leaves Nýrsko.',
'964': 'Nýrsko – Chudenín – Fleky – Liščí – Chudenín – Nýrsko, a round at the real minutes, from and to the railway station. The first bus really starts and ends at Komenského (14:35). The third (Komenského 16:42) really turns at Chudenín.',
'965': 'Nýrsko – Hodousice and Nýrsko – Hadrava, one bus each way at the real minutes. The 13:31 and the 14:16 really start at Komenského (13:35 and 14:20). The short trips inside Nýrsko (12:50 from Komenského, 14:03, 15:03 and 17:03 from the railway station) have no departure of their own: 960, 963, 964 and 966 run between the same stops.',
'966': 'Nýrsko – Dešenice – Zelená Lhota – Hamry, two rounds at the real minutes, the second one out by Děpoltice. The 16:02 from Hamry really ends at Zelená Lhota at 16:13, and 962 leaves there for Železná Ruda one minute later; here the bus runs on to Nýrsko, and 962 passes Zelená Lhota at 16:45.',
'921': 'Klatovy – Plánice once an hour, every second bus on by Zavlekov and Nalžovské Hory to Horažďovice, about on the real minutes. 951 runs on the same road between Horažďovice and Zavlekov. Simplified: every bus from Horažďovice calls at Ústaleč and Břežany, every bus out that ends at Plánice goes by Pečetín; really only some do. The 16:15 from Horažďovice to Plánice has no departure of its own: 931 leaves at 16:08 for Nalžovské Hory and 921 at 17:09 for Plánice. The real 18:40 from Klatovy runs on beyond Plánice; here the 18:32 ends there, and 951 goes to Horažďovice at 18:37. '
       'The short trip at 23:51 in Horažďovice runs only when ordered by phone.',
'951': 'Horažďovice – Nalžovské Hory – Číhaň – Klatovy, the straight road, every two hours with one bus. From Klatovy it runs between the buses of 921. Simplified: the real buses, three from Klatovy and two back, run at uneven minutes, up to 41 minutes from these. The real 14:12 from Klatovy takes 10 minutes longer. The real 14:57 from Horažďovice goes by Břežany and Ústaleč, which have 921, and stops at Bukovák, which has 922. The real 16:08 from Klatovy also calls at Sobětice, which has 922.',
'931': 'Horažďovice – Břežany – Nalžovské Hory – Těchonice and short trips between Nalžovské Hory and Těchonice, at the real minutes. The 13:47 from Těchonice goes by Vlkonice.',
'932': 'Pačejov – Zborovy – Nicov – Plánice, three buses each way at the real minutes. All buses to Plánice go by Neprochovy, really only the second. The 14:15 from Plánice really ends at Pačejov-nádraží, and the 14:29 and the 15:15 to Plánice really start there (14:34 and 15:20). The 17:35 from Pačejov, u školy to Pačejov-nádraží is left out; 936 leaves there at 17:28 and 18:28.',
'933': 'Plánice – Číhaň – Zdebořice once an hour, really four buses each way between 13:30 and 18:00, at most 10 minutes from these.',
'934': 'Horažďovice – Velký Bor – Holkovice – Chanovice – Oselce – Kotouň, and a round by Svéradice, Slatina and the Chanovice factory back by Holkovice, at the real minutes or up to 5 minutes from them. Every bus to Kotouň goes by Horažďovická Lhota, really only the 14:55; the 18:25 really ends at Oselce. The 17:30 from Kotouň is the real 17:25, which ends at Chanovice, restaurace. The 15:23 and the 17:23 really start at Horažďovice předměstí 5 minutes earlier; 921, 936 and 956 run from there. '
       'The 16:15 really goes by Velký Bor and ends at Slatina, the 17:23 ends at Chanovice, restaurace. Three more trips of 934 are on card 950, all with one bus: the 11:18 from Horažďovice předměstí to Oselce, the 12:05 back, and the 13:18 to Chanovice. The last one goes on from there to Kadov as 950, and the 14:06 of 950 from Kadov, Pole runs on from Slatina to Horažďovice as the 14:15 of 934.',
'950': 'One bus from Horažďovice at midday: as 934 to Oselce and back, as 934 to the Chanovice factory, on to Kadov, Pole as 950 and back. Another bus runs by Kadov to Kasejovice in the afternoon. All at the real minutes. The 14:06 of 950 from Kadov, Pole runs on from Slatina to Horažďovice as the 14:15 of 934: one line, the passengers stay on.',
'935': 'Horažďovice – Pačejov – Nehodiv – Plánice, one bus each way the whole road, and buses between Pačejov and Plánice and between Horažďovice and Pačejov-nádraží, at the real minutes. The 17:04 from Horažďovice really ends at Štipoklasy, u ZD, the 17:10 from Plánice at Milčice. Every bus from Pačejov to Plánice goes by Strážovice, really only the 12:54. The real 14:15 from Plánice also calls at Bližanovy, which has 432 and 448.',
'936': 'Horažďovice předměstí – Horažďovice – Třebomyslice – Pačejov once an hour, with one bus. Really five buses go out and four come back; all but the 14:35 from Horažďovice (20 minutes) are at most 11 minutes from these, and only three of them run from or to Horažďovice předměstí. The 12:15 really runs on to Strážovice and back; Strážovice has 932 and 935.',
'937': 'Horažďovice – Velké Hydčice – Hejná, one bus each way after school, at its real time.',
'938': 'Horažďovice – Boubín – Kalenice – Kejnice – Nezamyslice, three buses out and two back at the real minutes (the 15:39 back at 15:42). All buses out call at Frymburk, really only the 16:50.',
'939': 'Rabí – Budětice – Vlkonice – Hradešice once an hour, really four buses each way between 13:40 and 17:12, at most 5 minutes from these. The 13:00 from Horažďovice by Rabí to Vlkonice is left out: change at Rabí, where 952 comes at :02 and 939 leaves at :05.',
'952': 'Horažďovice – Týnec – Rabí – Sušice once an hour, really five buses each way from 13:42 to 17:47, at most 5 minutes from these. Every bus calls in the village of Týnec, really about every second one; the others stop at the crossroads.',
'956': 'Horažďovice – Mečichov – Záboří every 80 minutes. Two operators share the number: ČSAD AUTOBUSY České Budějovice and ARRIVA. Simplified: every bus goes round by Hlupín and Mečichov; really the 12:30 out and four of the six buses back take the straight road, 12 minutes shorter.',
'922': 'Klatovy – Mochtín – Kolinec – Sušice once an hour, by Tedražice and by Odolenov in turn, really six buses from Klatovy and five back. Simplified: some of the real buses are up to 30 minutes away, and two short trips run only between Kolinec and Sušice. The 16:00 from Sušice really goes by Odolenov, the 17:05 by Tedražice.',
'946': 'Two short lines from Kolinec, one bus: to Malonice and to Boříkovy after school, at the real minutes.',
'947': 'Sušice – Tedražice – Čejkovy – Nalžovské Hory, three buses out and two back at the real minutes.',
'948': 'Sušice – Čepice – Žichovice – Čímice – Nezamyslice, three buses out and two back at the real minutes. All buses go by the village of Čepice; the real 12:35 and the 15:40 go by Rabí, which has 952.',
'970': 'Klatovy – Běšiny – Velhartice – Petrovice once an hour, every second bus on to Sušice. Really six buses leave Klatovy and four come back, and one each way runs to and from Sušice: the 17:05 from Klatovy and the 12:40 from Sušice. Every bus to Sušice goes by Chotěšov, really the 13:55 and the 16:10 to Petrovice.',
'968': 'Klatovy – Vrhaveč – Běšiny – Čachrov – Kunkovice – Javorná every two hours. Really three buses go out and two come back, at most 9 minutes from these; the last one out starts at the Běšiny railway station at 17:30, and the 16:15 from Javorná ends there. In the summer holidays another timetable runs.',
'969': 'Strážov – Běšiny railway station to the trains, with the villages Viteň and Brtí beyond Strážov, and one bus from Klatovy that also runs to Divišovice, at the real minutes. Simplified: every bus from Běšiny goes on to Viteň and Brtí, really only the 15:37. The 14:48 from Divišovice runs only when ordered by phone.',
'911': 'Sušice town line: railway station – nábřeží – Vojtěška every 40 minutes, really twelve buses out and eleven back at uneven minutes. The 19:40 really runs on to Volšovy and back; Volšovy has 970, 971 and 972.',
'971': 'Sušice – Petrovice, Maršovice – Hlavňovice – Velhartice – Hory Matky Boží, three buses out and two back at the real minutes. Simplified: every bus out goes by Přestanice, Hlavňovice and Velhartice to Hory Matky Boží and back to Velhartice, really only the 17:27, which ends at Hory Matky Boží; every bus back goes by Keply, really only the 16:22. The 12:36 really starts at the railway station at 12:30.',
'972': 'Sušice – Petrovice – Hartmanice and on to Kundratice, at the real minutes. The buses over Prášily to Železná Ruda are on card 973. The 14:15 of 973 from Sušice runs on from Hartmanice to Železná Ruda as the 14:40 of 972: one line, the passengers stay on. The 15:45 to Hartmanice goes back at 16:21 as 973. The 11:40 from Sušice and the 11:50 from Hartmanice are left out.',
'973': 'Sušice – Dlouhá Ves – Hartmanice, and the buses of 972 over Prášily to Železná Ruda, at the real minutes. The 14:15 of 973 from Sušice runs on from Hartmanice to Železná Ruda as the 14:40 of 972: one line, the passengers stay on. The 16:21 of 973 from Hartmanice back to Sušice is on card 972.',
'974': 'Sušice – Kašperské Hory – Rejštejn – Srní – Modrava – Filipova Huť, four buses out and three back at the real minutes or up to 6 minutes from them. Two buses go by Svojše, really only the 15:07; the 16:45, which really ends at Modrava, is therefore up to 13 minutes late from Čeňkova Pila on. The 18:45 reaches Filipova Huť 15 minutes later than really. The 18:57 from Filipova Huť really starts at Modrava at 19:07. From mid-May to mid-October another line runs instead.',
'975': 'Sušice – Dlouhá Ves – Kašperské Hory, two buses on by Nicov to Stachy, all at the real minutes or up to 8 minutes from them. With 974 a bus leaves Sušice for Kašperské Hory about once an hour. The 12:35 from Sušice really ends at Kašperské Hory, and the 14:10 to Stachy starts there.',
'976': 'Sušice – Ostružno – Nezdice – Pohorsko – Strašín every two hours. Really three buses go out and two come back, at most 7 minutes from these; the 14:55 turns at Pohorsko, the 16:45 runs first to Strašín (17:18, here 17:32) and ends at Pohorsko, and the second bus back starts there at 15:46.',
'977': 'Sušice – Žihobce and on by Soběšice and Strašín to Nezdice, Pohorsko and Kašperské Hory, on three lines at the real minutes. The 15:05 goes by Kadešice and Rozsedly as the 18:45 does, and on from Nezdice to Pohorsko. The 12:58 from Pohorsko really starts at Strašín at 13:05. The 18:45 goes by Bílenice here and is up to 14 minutes late from Soběšice on, the 15:05 up to 8. The 11:35 from Soběšice and the 11:40 from Sušice are left out.',
'978': 'Two short lines from Kašperské Hory, one bus: by Rejštejn to Červená and to Tuškov after school, at the real minutes.',
'822': 'Klatovy – Dolany – Chudenice – Koloveč – Staňkov once an hour, in turn by Slatina and by Poleň; the buses by Poleň run on to Holýšov. The road through Chudenice is closed, so no bus calls at u kovárny. Every bus by Slatina out of Klatovy calls in the village of Hlohovčice, 400 m off the road, really only the 16:35. Simplified: really three buses each way run to and from Holýšov, among them the 12:35 from Klatovy and the 13:44 back by Slatina; some others start or end at Koloveč or Chudenice. The 15:05 from Klatovy to Chudenice and the 15:34 back have no departure of their own: 822 leaves Klatovy at 14:35 and 15:35 and Chudenice at 14:51 and 16:01.',
'201': 'The ski bus of Železná Ruda (licence 435201), every day from 19 December 2026 to 14 March 2027: Hojsova Stráž – Špičák – Železná Ruda – Gerlova Huť. Simplified: the real bus runs from Hojsova Stráž to Gerlova Huť twice a day, and shorter trips between Špičák, Železná Ruda and the camping in between. Take the line out after 14 March.',
'436001': 'Luby – náměstí Míru – hospital – Terminál – Městské lázně once an hour, on the real minutes. Simplified: every bus runs on to Městské lázně, really two there and three back from 12:00 to 20:00; three more each way are buses of line 2 (Plánická 12:59, 15:59 and 16:59, Městské lázně 13:31, 16:31 and 17:31).',
'436002': 'Terminál – náměstí Míru – Plánická every 30 minutes, on the real minutes. Simplified: three real buses each way run on to Městské lázně (Plánická 12:59, 15:59 and 16:59, Městské lázně 13:31, 16:31 and 17:31); here line 1 goes there every hour, and the passengers change at Terminál.',
}
CHECKS = [
 ['424', 'The short buses between Plzeň, Bory and Přeštice are typed every 120. The real 14:50 and 15:05 from Bory and the 12:55 and 13:45 from Přeštice are 12 to 31 minutes from another departure on this road; no real short bus leaves Bory at 17:50 and 19:50. The 18:05 from Plzeň really calls at Horní Lukavice and Hradčany, here the 17:05 and the 19:05 do.',
  'every 60, the same 1 bus, twice as many short buses as really.'],
 ['822', 'The 14:35 from Klatovy really goes by Poleň, whose buses leave at 13:35 and 15:35. The buses by Slatina end at Staňkov; the real 12:35 and 14:35 from Klatovy and the 13:44 from Holýšov run the whole way. The real 13:44 from Holýšov is 25 minutes from a departure there. The 15:10 by Poleň (Poleň 16:07) is an hour from one, there and at Poleň; from Staňkov, where it passes at 15:25, a bus by Slatina leaves at 15:34. The 13:08 from Koloveč by Poleň is 30 minutes from a departure, the 12:00 and the 19:10 from Staňkov 24. No real bus leaves Klatovy at 19:35.',
  'the buses by Slatina on to Holýšov and back, 4 buses instead of 3.'],
 ['852', 'Typed as the buses run with the road through Chudenice closed, probably until October 2027; the same for 853 and 822. The diversion leaves out three stops: Býšov and u kovárny at Chudenice, and hájovna at Malechov. Býšov has no other bus; the village of Malechov keeps 853 and one bus of 852, and Chudenice keeps náměstí and u školy. The stops come back when the road opens, and 852 is then about 10 minutes shorter.',
  'the regular timetable, the same buses.'],
 ['921', 'Typed once an hour to Plánice and every two hours to Horažďovice. The real 14:50 from Klatovy by Pečetín is 18 minutes from a departure, the 13:00 from Horažďovice 9; the 16:15 from Horažďovice to Plánice is 54. No real bus runs from Klatovy to Horažďovice at 17:32 and 19:32 or back at 15:09 and 19:09.',
  'the real minutes, every 480 on more lines, at least the same 3 buses.'],
 ['951', 'Typed every two hours with one bus. The real 14:12, 15:08 and 16:08 from Klatovy are 25 to 31 minutes from a departure, the 12:15 and the 14:57 from Horažďovice 37 and 41.',
  'the real minutes, every 480, 3 buses instead of 1.'],
 ['961', 'Typed once an hour. The real 16:53 from Klatovy is 18 minutes from a departure, the 17:35 from Strážov to Janovice 23, the 18:25 from Janovice to Strážov 28.',
  'every 80, 1 bus instead of 2.'],
 ['922', 'Typed once an hour. The real 12:30 from Sušice is 30 minutes from a departure, the 12:33 from Klatovy 20, the 18:30 to Kolinec 30. The 16:00 goes by Tedražice, really by Odolenov.',
  'every 80 by one road, 2 buses instead of 3; Odolenov or Tedražice then has no 922.'],
 ['931', 'The road I/22 in Nalžovy is closed until about 30 November 2027. Typed as the buses run: 921 and 951 to Horažďovice and the short buses of 931 to Těchonice do not call at Nalžovské Hory, Nalžovy. The stop comes back when the road opens.',
  'the timetable with that stop, the same buses.'],
 ['956', 'Typed every 80. The real 12:30 from Horažďovice and the 13:15, 15:47 and 18:50 from Záboří are 23 to 33 minutes from a departure.',
  'the real minutes, every 480 with six times each way, 2 buses instead of 1.'],
 ['960', 'Typed once an hour. The real 17:35 from Klatovy and the 18:45 and 19:50 from Nýrsko are 25 to 30 minutes from a departure; no real bus leaves Klatovy at 13:02 and 17:02 or Nýrsko at 13:20.',
  'the real minutes, every 480 with seven times each way, the same 2 buses.'],
 ['962', 'Typed every 120. The real 12:15, 14:45 and 16:45 from Nýrsko are 14 to 16 minutes from a departure, the 13:42 from Alžbětín 21, the 17:02 from Železná Ruda 29.',
  'the real minutes, every 480 with three times each way, 2 buses instead of 1.'],
 ['970', 'Typed once an hour, every second bus to Sušice. The real 12:40 from Sušice is 43 minutes from a departure, the 13:55 from Klatovy 9; Chotěšov has its buses at 13:46, 15:46 and 17:46 instead of 14:36 and 16:45. From Klatovy 8 buses are typed for 6 real ones, back 8 for 4, from Sušice 4 for 1.',
  'the hourly line only to Petrovice and one bus a day to Sušice and back, the same 3 buses.'],
 ['911', 'Typed every 40. The real buses are up to 15 minutes from a departure.',
  'the real minutes, every 480 on two lines, 2 buses instead of 1.'],
 ['201', 'Typed every 120 over the whole road. The real 12:00 and 14:00 from Špičák are 46 minutes from a departure, the 13:30 from Železná Ruda 41, the 16:30 from Špičák 44; between Špičák and Železná Ruda the real bus makes four trips one way and three the other from 12:00 to 20:00.',
  'every 90, the same 1 bus, more buses than really.'],
 ['436002', 'Line 2 turns at Terminál. The real 12:59, 15:59 and 16:59 from Plánická and the 13:31, 16:31 and 17:31 from Městské lázně run the whole way.',
  'every second bus of line 2 on to Městské lázně and line 1 only to Terminál, the same 3 buses.'],
]
EXC = {'Mochtín, Újezdec, rozcestí': 'One bus stops at this crossroads, the 16:45 of 945 from Klatovy; here it calls in the village of Újezdec as the 14:50 does.',
       'Malý Bor, Týnec, rozcestí 1.0': 'The crossroads 1 km from Týnec; here every bus of 952 calls in the village itself.'}
UNMOD = {'856': 'One round a day at 7:10: Klatovy – Kal – Tajanov – Klatovy. Tajanov has 854 and Kal 855.'}
STATE = [['in', 'Timetables valid from 13 December 2026', 'The day is Tuesday 12 January 2027. 852, 853 and 822 run as they do with the road through Chudenice closed, probably until October 2027, and 921, 931 and 951 as they do with the road in Nalžovy closed, until about 30 November 2027.'],
         ['in', 'Ski bus 435201', 'It runs from 19 December 2026 to 14 March 2027. No other line on this page counts on it.'],
         ['out', 'MHD Klatovy 4', 'It ended on 30 June 2026; the town runs only lines 1 and 2. Its stops are on these two lines, except nábřeží kpt. Nálepky and Koldinova, which have 822 and 853, and Plánická u Netrvalů, which has 921 and 942.'],
         ['out', 'Summer and holiday lines', 'Domažlice – Klatovy – Prášily – Srní – Kvilda (400981), Železná Ruda – Prášily – Modrava – Kvilda (430979), Horská Kvilda – Kvilda – Bučina (430980), Sušice – Kašperské Hory – Srní – Modrava – Kvilda (431974) and Plzeň – Klatovy – Modrava (440423) have no trip in winter.'],
         ['out', 'Lines of other pages', '821 (Domažlice – Klatovy) is on Domažlicko; 432, 434, 435, 448 and 462 are on Plzeň-jih; 416 (Sušice – Praha) is on Příbramsko. 370949, 370953, 380735, 380954, 380955 and 380958 belong to Jihočeský kraj, which has no page yet.']]
TEXT = {L: (NOTE[L], [why(s) for s in x['sim']]) for L, x in LINES.items()}
