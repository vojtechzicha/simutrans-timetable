"""The texts of the page, read by set_lines.py: the note of each public line (NOTE), what stands on the way (VIA) and extra sentences (MORE) of each Simutrans line, CHECKS, EXC, UNMOD, STATE.
The minutes, running times and buses in the 'why' of a Simutrans line are written by why() from the rows themselves and from data/derived/schedule.json, so run scripts/run.py twice after a change of buses;
authoring/check_design.py compares them. Short, plain English; numbers in NOTE and CHECKS were read from data/derived/schedule.json and trips.json."""
SHORT = {'Štědrá, Brložec': 'Brložec', 'Vrbice, Bošov': 'Bošov', 'Karlovy Vary, terminál': 'Karlovy Vary', 'Chodov, sídliště': 'Chodov, sídliště', 'Chodov, autobusové nádraží': 'Chodov, bus station', 'Kraslice, autobusová stanice': 'Kraslice', 'Vřesová, kombinát': 'Vřesová, kombinát',
 'Nejdek, autobusová stanice': 'Nejdek', 'Nejdek, sídliště': 'Nejdek, sídliště', 'Nejdek, METALIS': 'Nejdek, METALIS', 'Vintířov, velkolom Jiří': 'Vintířov, velkolom Jiří', 'Ostrov, náměstí': 'Ostrov', 'Boží Dar, celnice': 'Boží Dar', 'Jáchymov, Mariánská, ÚSP': 'Mariánská, ÚSP', 'Jáchymov, radnice': 'Jáchymov',
 'Potůčky, paneláky': 'Potůčky', 'Abertamy, náměstí': 'Abertamy', 'Hroznětín, náměstí': 'Hroznětín', 'Otovice, pošta': 'Otovice', 'Šemnice, Pulovice': 'Pulovice', 'Sadov, Stráň': 'Stráň', 'Vojkovice, Jakubov, škola': 'Jakubov', 'Doupovské Hradiště, Lučiny': 'Lučiny', 'Perštejn, kino': 'Perštejn',
 'Žlutice, železniční stanice': 'Žlutice, railway station', 'Žlutice, hostinec Zlaté hrábě': 'Žlutice, Zlaté hrábě', 'Bochov, náměstí': 'Bochov', 'Lubenec, Karlovarská': 'Lubenec', 'Manětín, náměstí': 'Manětín', 'Toužim, autobusová stanice': 'Toužim', 'Mariánské Lázně, autobusová stanice': 'Mariánské Lázně',
 'Teplá, železniční stanice': 'Teplá', 'Bečov nad Teplou, železniční stanice': 'Bečov', 'Nová Ves u Bečova, Louka': 'Louka', 'Stanovice, Hlinky': 'Hlinky', 'Pila, restaurace': 'Pila', 'Bochov, Javorná': 'Javorná', 'Ostrov, Nemocnice': 'Nemocnice', 'Ostrov, Průmyslová zóna II': 'Průmyslová zóna II', 'Ostrov, Nádraží': 'Nádraží',
 'Jáchymov, Fibichova': 'Fibichova'}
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
    return _and(t) if len(t) <= 7 else ', '.join(t[:8]) + ' and so on'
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
 '222': ['Stará Role – Jenišov – Mírová', 'the same road'], '202 + 222': ['Mírová – Chodov, sídliště – Vřesová – Jindřichovice – Šindelová – Rotava', 'Rotava, Jindřichovice, Vřesová and Chodov, sídliště'],
 '202 + 222 Vintířov': ['Mírová – Chodov, sídliště – Vřesová – Jindřichovice – Rotava', 'Rotava, Jindřichovice, Vřesová, Vintířov and Chodov', 'Chodov – Vintířov – Vřesová – Jindřichovice – Šindelová – Rotava'], '202 Vintířov': ['Rotava – Jindřichovice – Dolní Nivy – Vřesová', 'the same road'], '202 + 222 Vřesová': ['Mírová – Chodov', ''],
 '300': ['Mezirolí – Děpoltovice – Fojtov', ''], '300 Otovice': ['Otovice – Nivy – Děpoltovice', ''], '300 Smolné Pece': ['Mezirolí – the Smolné Pece turn-off', ''],
 '306': ['Mezirolí – Nová Role – Božičany', ''], '306 Jimlíkov': ['Mezirolí – Nová Role – Jimlíkov – Mírová', ''], '301': ['Tatrovice – Vřesová', ''], '301 Vintířov': ['Tatrovice – Vřesová', ''], '303': ['Vysoká Pec – Rudné – Nové Hamry'],
 '304': ['Hroznětín – Odeř – Děpoltovice', ''], '307': ['Hroznětín – Merklín – Odeř – Nová Role – Božičany – Chodov', ''],
 '308': ['Dalovice, nádraží – Sadov – Hájek', ''], '308 Boží Dar': ['Sadov – Hájek – Ostrov – Jáchymov', ''], '308 Mariánská': ['Sadov – Hájek – Ostrov – Jáchymov', ''],
 '309': ['Ostrov', ''], '309 Ostrov': ['', 'Dalovice'], '309 Potůčky': ['Dalovice – Sadov – Hájek – Ostrov – Jáchymov – Abertamy – Pernink – Horní Blatná', ''], '309 Ostrov – Potůčky': ['Jáchymov – Abertamy – Pernink – Horní Blatná', 'Horní Blatná – Abertamy – Jáchymov – Ostrov – Sadov – Dalovice'],
 '310': ['Otovice – Hroznětín – Merklín – Pernink', ''], '310 Hroznětín': ['Otovice – Velký Rybník', '', 'Dalovice – Ostrov – Bystřice', 'Velký Rybník – Otovice'],
 '312': ['Dalovice – Vysoká – Bor – Nová Víska', 'Bor and Dalovice'], '311 + 312': ['Sadov – Hájek – Nová Víska – Bor – Stráň – Bor', 'Dalovice – Otovice – Sadov – Bor – Stráň', 'Bor – Dalovice'],
 '313': ['Šemnice, most – Kyselka – Velichov – Vojkovice', ''], '313 Šemnice': ['Velichov – Kyselka', 'Kyselka and Velichov', 'Velichov – Kyselka – Šemnice', 'Šemnice and Kyselka'], '314': ['Velichov – Kyselka – Dolní Lomnice', 'Kyselka and Velichov'], '315': ['Květnová – Krásný Les – Stráž nad Ohří', ''],
 '401': ['Andělská Hora – Stružná – Bochov', 'Bochov and Bražec'], '401 Bražec': ['Stružná – Bražec – Bochov', 'Verušice, Ratiboř and Bochov'], '401 Čichalov': ['Čichalov – Verušičky'], '402 + 403': ['Údrč – Budov – Vahaneč – Albeřice', 'Vrbice – Chyše'], '402 Radošov': ['Radošov – Verušičky – Valeč – Verušičky – Radošov', 'Bražec – Javorná – Radošov – Javorná – Bražec', 'Radošov – Verušičky', 'Vrbice'],
 '403': ['Protivec – Chyše – Lubenec – Vrbice', 'Jeřeň, Kostrčany, Chyše, Mokrá and Čichalov', 'Čichalov – Mokrá – Chyše – Lubenec – Vrbice – Valeč – Vrbice', 'Jeřeň – Valeč – Vrbice', 'Chyše'], '413': ['Knínice – Verušičky – Týniště – Albeřice', 'Albeřice, Verušičky and Čichalov'],
 '404': ['Semtěš – Borek – Kobylé – Kolešov – Novosedly – Chlum – Borek'], '353': ['Novosedly – Kolešov', ''], '405': ['Štědrá – Borek', 'Borek and Štědrá'], '405 Prohoř': ['Zbraslav – Prohoř – Štědrá', 'Komárov – Štědrá – Prohoř – Zbraslav', 'Zbraslav – Štědrá – Prohoř – Štědrá', 'Štědrá – Zbraslav – Borek'],
 '409': ['Kozlov', ''], '409 Sovolusky': ['Sovolusky – Kozlov', 'Kozlov and Sovolusky'], '415': ['Teplá – Horní Kramolín', ''], '415 Teplá': ['Bezděkov – Dobrá Voda', 'Dobrá Voda, Bezděkov and Políkno'],
 '408': ['Chylice – Krásné Údolí – Otročín – Měchov', 'Měchov and Otročín', 'Sedlo – Otročín – Bečov – Nová Ves', 'Nová Ves, Bečov, Měchov, Odolenovice and Chylice'], '408 Otročín': ['Sedlo – Krásné Údolí – Otročín – Krásné Údolí', 'Chylice – Krásné Údolí'],
 '410': ['Březová – Stanovice – Bečov – Chylice', 'Chylice, Bečov, Stanovice and Březová'], '411': ['Březová – Kolová', '', 'Březová – Kolová – Pila', ''],
 '412': ['Olšová Vrata – Kolová', 'Hůrky'], '410 + 412': ['Březová – Stanovice', '', 'Březová – Kolová – Pila – Stanovice – Hlinky', 'Hlinky, Stanovice, Kolová and Březová'],
 '414': ['Kozlov – Mirotice – Číhaná – Javorná – Dlouhá Lomnice', 'Bražec – Nová Víska – Dlouhá Lomnice – Javorná – Číhaná – Mirotice – Kozlov', 'the same road', 'Dlouhá Lomnice – Číhaná – Mirotice – Kozlov'], '414 Těšetice': ['Těšetice', 'Německý Chloumek – Dlouhá Lomnice – Nová Víska – Žalmanov'],
 'MHD Ostrov 1': ['náměstí – Zámek', ''], 'MHD Ostrov 2': ['Krušnohorská – Hornická', ''], 'MHD Ostrov 3 + 4': ['Vykmanov – Hluboký – Poliklinika – Zámek', 'Tesco – Lidl – Poliklinika – Zámek'], 'MHD Jáchymov 1': ['střed', 'střed', '', 'Kulturní dům, střed and Škola'],
}
MORE = {
 '202 + 222': 'At Chodov, sídliště the bus changes its number.', '202 + 222 Vintířov': 'At Chodov the bus changes its number.', '202 + 222 Vřesová': 'At Chodov, sídliště the bus changes its number.',
 '311 + 312': 'At Karlovy Vary the bus changes its number.', '402 + 403': 'At Valeč the bus changes its number. The 13:46 from Valeč has no real bus; it brings the bus of the 13:05 back.',
 '408': 'The 10:50 from Toužim is real, its repeat at 18:50 is not.', '410 + 412': 'At Karlovy Vary the bus changes its number.',
 '301': 'At Chodov the bus goes back at once, as the real one does.',
 '312': 'The 17:20 has no real bus; it brings the bus of the 16:45 back.',  '414 Těšetice': 'The 16:40 has no real bus.',
 'MHD Ostrov 3 + 4': 'The 13:51 is the round of line 3, the other rows are line 4.',
 '402 Radošov': 'The first bus really turns at Verušičky and stands there from 12:45 to 13:15; here it runs on to Valeč and back in that time.',
 '403': 'The bus goes on at once at Valeč and at Lubenec, as the real one does.',
 '405': 'The 14:42 and the 18:30 have no real bus; they bring the bus back.',
 '414': 'The 13:19 stands for the real 13:28 from Kozlov; the bus goes there from Bochov first.',
}
T405 = 'The 14:20 of 415 from Mariánské Lázně really runs on from Toužim as the 15:15 of 405; here the passengers change at Toužim.'
T315 = 'The 12:20 of 309 from Karlovy Vary really runs on from Ostrov as the 12:50 of 315; here the passengers change at Ostrov.'
NOTE = {
'222': 'Karlovy Vary – Stará Role – Jenišov – Mírová – Chodov. With the lines to Kraslice and Vřesová on card 202 a bus leaves about every half hour both ways; 222 has no departure of its own where one of those passes (Karlovy Vary 12:55, 14:15, 15:00 and 18:00, Chodov 15:18, 17:35 and 18:00). Really 16 buses leave Karlovy Vary from 12:00 to 20:00 and 14 come back, here 16 and 15. Simplified: the real 14:00, 15:15, 17:00 and 17:30 from Karlovy Vary and the 13:30 from Chodov are 15 minutes from a departure.',
'202': 'Kraslice – Rotava – Jindřichovice – Dolní Nivy – Vřesová – Chodov, every bus at its real minute. Most buses really run on at Chodov to or from Karlovy Vary as 222, and the passengers stay on, so 202 and 222 are one line there. From Karlovy Vary to Kraslice at 12:55, 15:00 and 18:00, back at 16:35 and 17:00; between Kraslice and Vintířov at 12:45 and back at 14:28; and one round from Karlovy Vary to the Vřesová factory. The 15:00 and the 18:00 go by Šindelová, the 16:35 and the 18:00 by Vintířov.',
'300': 'Nejdek – Fojtov – Děpoltovice – Karlovy Vary: 300 by Nová Role, Mezirolí every 80 minutes, 300 Otovice by Otovice and Nivy every two hours, and 300 Smolné Pece by the turn-off of that village, one bus each way at its real minute. Really nine buses each way from 12:00 to 20:00, here eleven, at most 30 minutes from the real ones. Simplified: by Otovice really three buses go to Nejdek and one comes back, here four each way; the 14:40 from Karlovy Vary really goes by Elektrosvit. The 14:00 from Nejdek really starts at METALIS, which has 303 and 304.',
'301': 'Nejdek – Tatrovice – Vřesová and on to Chodov or to Vintířov, two buses each way to each end at the real minutes. Every bus starts and ends at Nejdek, sídliště; really the 14:25 from Nejdek starts at the bus station, the 15:00 from Chodov ends there, and the 13:10 from Chodov runs on to náměstí and METALIS, which have 303 and 304.',
'303': 'Nejdek – Vysoká Pec – Rudné – Nové Hamry – Nejdek, three rounds at the real minutes.',
'304': 'Nejdek – Děpoltovice – Hroznětín – Ostrov, three buses each way at the real minutes. Every bus runs from and to METALIS; really the 12:15 from Nejdek starts at the bus station and the 15:35 from Ostrov ends there.',
'306': 'Karlovy Vary – Stará Role – Nová Role and on to Chodov, every 80 minutes by Božičany and every 80 minutes by Jimlíkov and Mírová. With 300 a bus leaves Karlovy Vary for Mezirolí at least every 30 minutes. Really 11 buses leave Karlovy Vary from 12:00 to 20:00 and 10 come back, here 12 each way, at most 25 minutes from the real ones. Simplified: every bus runs to Chodov, really five; four come from there and the others turn at Nová Role. Only the 13:50 really goes by Jimlíkov.',
'307': 'Ostrov – Hroznětín – Merklín – Nová Role – Božičany – Chodov – Vřesová, kombinát every 80 minutes. Really six buses each way from 12:00 to 20:00, at most 36 minutes from these. Simplified: every bus goes by Merklín, really all but the 15:35 from Ostrov and the 16:05 from Chodov, and every bus runs to Vřesová, kombinát, really only the 13:40 from Ostrov and the 14:44 back. The 12:40 from Ostrov really goes by Jimlíkov to Vintířov, velkolom Jiří, which has 202 and 301, and the 12:35 from Chodov runs on from Ostrov to the Vykmanov turn-off, which has 308 and 309. '
       'One short round is left out: the 14:08 from the Vykmanov turn-off really runs on from Ostrov as the 14:15 to Merklín and is back at Ostrov at 14:48.',
'308': 'Karlovy Vary – Sadov – Hájek – Ostrov with three ends: Ostrov every 80 minutes, Boží Dar every 90, Mariánská at the real minutes every four hours. With 309 18 buses go from Karlovy Vary to Sadov and Hájek from 12:00 to 20:00 and 18 come back, really 17 and 13. Simplified: the real buses are at most 40 minutes from one to the same end. The 15:30 to Jáchymov and the 12:45 from there have no line of their own; the buses of Boží Dar run there. The short trips Jáchymov 14:20 – Boží Dar and back at 14:30 are the buses that pass Jáchymov at 14:23 and leave Boží Dar at 14:00. '
       'The 17:05 from Boží Dar really runs from Ostrov to Karlovy Vary by Bohatice, not by Sadov and Hájek. Some buses to and from the mountains really pass Ostrov, jídelna instead of náměstí.',
'309': 'Karlovy Vary – Ostrov – Jáchymov by the straight road every hour, a second hourly bus to Ostrov that comes back by Dalovice, and every two hours a bus by Dalovice, Sadov, Ostrov and Jáchymov to Abertamy, Pernink, Horní Blatná and Potůčky. One more bus to Potůčky runs at its real minutes, 14:00 from Ostrov, Zámek and 15:05 back to Karlovy Vary. With 308 a bus leaves Karlovy Vary for Ostrov about every 14 minutes, really about every 16. ' + T315 + ' Simplified: every bus of 309 Potůčky runs the whole road. Really the 13:45 starts at Abertamy, the 17:10 starts at Jáchymov and ends at Horní Blatná, and from Potůčky the 12:30 ends at Ostrov, the 14:25 at Abertamy and the 16:10 at Jáchymov. '
       'The 17:50 from Horní Blatná is 43 minutes from a departure. The hourly bus from Jáchymov stops at Ostrov, Průmyslová zóna II; of the real ones on the straight road only the 13:45 and the 17:50 do.',
'310': 'Karlovy Vary – Otovice – Hroznětín – Merklín – Pernink – Abertamy every two hours, and the school bus to Hroznětín with two rounds at the real minutes, the second one out by Dalovice and Ostrov. Really four buses run to Abertamy from 12:00 to 20:00 and two come back, because the 16:35 and the 18:05 from Karlovy Vary end there; here four each way. The 15:05 and the 16:30 from Abertamy are 42 and 43 minutes from a departure, the 18:05 from Karlovy Vary is 39.',
'311': 'A school bus at 14:12 from Otovice by Sadov, Hájek, Nová Víska, Bor and Stráň to Karlovy Vary. It reaches Karlovy Vary at 15:05, and the same bus then leaves here as the 15:15 of 312 by Otovice and Sadov to Pulovice and comes back at 16:05: one line, all at the real minutes. At Karlovy Vary everybody gets off.',
'312': 'Karlovy Vary – Dalovice – Vysoká – Bor – Stráň, two buses out and one back at the real minutes. The third round, 15:15 by Otovice and Sadov to Pulovice and 16:05 back, is on card 311. Every bus out goes by Nová Víska and Bor, statek, really only the 13:15. The 13:50 from Stráň really ends at Dalovice.',
'313': 'Karlovy Vary – Kyselka – Velichov – Vojkovice – Jakubov every two hours, and the buses through the village of Šemnice at their real minutes: 14:24 from Jakubov, 15:45 from Karlovy Vary, and the school trips Kyselka 13:10 – Šemnice, most and back at 13:20. Really five buses each way from 12:00 to 20:00; the 13:30 from Karlovy Vary is 15 minutes from a departure and the 16:40 from Jakubov is 30. The school trips really start and end at Kyselka; here the bus comes from Jakubov and goes back there.',
'314': 'Ostrov – Velichov – Kyselka – Dolní Lomnice – Lučiny every 90 minutes. Really four buses each way between 12:50 and 17:07, at most 25 minutes from these. Simplified: every bus runs to Lučiny by Dolní Lomnice, really only the 15:10; the 12:50 and the 13:55 end at Kyselka and the 16:30 at Velichov.',
'315': 'Ostrov – Krásný Les – Stráž nad Ohří – Perštejn every 90 minutes. Really five buses leave Ostrov between 12:50 and 18:10 and four come back. Simplified: every bus runs to Perštejn, really only the 12:50 and the 13:40 back; the others end at Boč, Stráž nad Ohří or Krásný Les. The 18:10 from Ostrov is 40 minutes from a departure and the 17:48 from Krásný Les is 39, the others at most 21. ' + T315,
'401': 'Karlovy Vary – Stružná – Bochov – Žlutice every hour, in turn through Andělská Hora and by Bražec, and one bus from Žlutice by Čichalov and Verušičky to Bochov at its real 12:45. In the afternoon 305 (Berounsko · Rakovnicko) runs between them, half an hour later from Karlovy Vary. Really five buses each way from 12:00 to 20:00, at most 30 minutes from these, and one more each way only between Bochov and Žlutice (12:45 from Žlutice, 13:05 from Bochov). '
       'Simplified: the buses that leave Karlovy Vary in even hours go through Andělská Hora, really only the 14:00. Those that leave Žlutice in even hours go by Verušice and Ratiboř, really only the 13:50, the others by Bražec, really only the 12:30.',
'402': 'Bochov – Valeč by Údrč, Budov, Vahaneč and Albeřice, and a second line by Bražec, Javorná and Radošov, at the real minutes. The 14:40 reaches Valeč when the 15:19 of 403 leaves for Žlutice, so one bus runs both here and then goes empty to Bochov. Údrč, Budov, Záhoří and Vahaneč have a bus only towards Valeč here; their real buses to Bochov all run before 11:00. The second line is one bus with its real trips: to Verušičky and back (12:15), to Radošov and back (15:20), to Valeč (18:05) and back by Vrbice (18:50). '
       'The 12:15 runs on from Verušičky to Valeč here and passes Verušičky on the way back at 13:16, really at 13:15. The turn-off to Týniště, where it really stops, has 413. The 13:05 from Bochov really goes by Verušičky, not by Vahaneč.',
'403': 'Žlutice – Chyše – Lubenec – Valeč, one bus from 13:35 to 17:46 at the real minutes. The 15:30 from Žlutice is really two trips, the second one the 16:35 from Valeč to Lubenec, and the 16:50 from Lubenec is three trips one after the other, by Valeč and Vrbice to Žlutice; the passengers stay on. At Vrbice, Bošov the bus waits from 17:14 to 17:25, as the real one does. The 15:19 of 403 from Valeč to Žlutice is on card 402.',
'404': 'Žlutice – Pšov – Novosedly – Pšov – Žlutice, three rounds at the real minutes. All three run as the 18:00. The 15:15 really runs the other way round and calls at the Domašín turn-off, which has 353; the 16:05 ends at Borek.',
'353': 'Manětín – Novosedly – Kolešov – Žlutice, one bus each way at its real minute.',
'405': 'Žlutice – Štědrá – Toužim at the real minutes, on two lines: straight by Borek, and by Zbraslav and Prohoř with the way back by Komárov. Really four buses leave Toužim from 12:00 to 20:00 and one Brložec, and three leave Žlutice. ' + T405 + ' The 15:15 from Žlutice to Brložec starts at the railway station at 15:20 here, not at Nádražní.',
'408': 'Toužim – Otročín – Bečov – Nová Ves – Louka, and two rounds from Toužim, to Otročín and by Chylice to Krásné Údolí, all at the real minutes. The timetable names a small bus for most trips and none for the 16:25, the 18:30 and their ways back, so there are two lines. The buses to and from Louka are really two trips of 408 each, and the passengers stay on at Bečov.',
'409': 'Bochov – Kozlov – Toužim every hour, at most 10 minutes from the real buses but for the 12:40 from Bochov, which is 30 minutes from a departure. Really nine buses leave Bochov from 12:00 to 20:00 and eight Toužim. Simplified: every second bus goes by Sovolusky both ways, really only the 14:00 and the 16:17 from Bochov and the 7:15 from Toužim.',
'410': 'Karlovy Vary – Březová – Stanovice – Bečov – Toužim every two hours, at the real minutes or up to 15 minutes from them: the 13:00 from Karlovy Vary leaves at 13:10, the 13:45 from Toužim at 13:50 and the 12:05 at 11:50. One bus to Stanovice, Hlinky and back (14:10 and 15:20) is on card 412. Between Bečov and Toužim 323 (Plzeň-sever · Rokycansko) runs between them. '
       'Simplified: every bus goes by Chylice, Přílezy and Odolenovice, really the 13:00 from Karlovy Vary and the 12:05 and the 13:45 from Toužim; the others are 11 minutes quicker.',
'411': 'Karlovy Vary – Březová – Kolová – Pila, every second bus on to Javorná, with the real ends, at most 15 minutes from the real buses.',
'412': 'Karlovy Vary – Olšová Vrata – Kolová – Pila and back with a small bus, and Karlovy Vary – Pila – Stanovice – Hlinky – Javorná and back with a bigger one, all at the real minutes. The bigger bus first runs as 410 to Stanovice, Hlinky and back; it reaches Karlovy Vary at 15:56, and the 16:00 of 412 leaves with it.',
'413': 'Žlutice – Verušičky – Valeč every two hours. The three real buses (15:45 from Žlutice, 14:55 and 16:55 from Valeč) are at their minutes. Every bus to Valeč calls in the village of Týniště; its one real bus a day is the 6:45 from Valeč. The road from Čichalov to the main road is closed until 10 December 2027, so the buses from Valeč make a detour and take 48 minutes.',
'414': 'Rounds from Bochov by Dlouhá Lomnice, Číhaná, Mirotice and Kozlov, most of them by Javorná too, and a second bus to Těšetice and on the short round by Dlouhá Lomnice, at the real minutes. The 13:28 from Kozlov runs the other way round to Bochov; here its bus leaves Bochov at 13:19 and goes to Kozlov first. The 14:10 really ends at Kozlov, here it comes round to Bochov.',
'415': 'Toužim – Teplá every hour, every second bus on to Mariánské Lázně. Really seven buses each way between Toužim and Teplá from 12:00 to 20:00, at most 30 minutes from these. ' + T405 + ' Simplified: four buses run to Mariánské Lázně and back, really three; the 15:15 from Mariánské Lázně to Teplá is 55 minutes from a departure. The buses that end at Teplá go by Bezděkov and Dobrá Voda, really the 15:45; back they go by Dobrá Voda, Bezděkov and Políkno, really only the 6:58 from Teplá. The 14:33 from Toužim to Mariánské Lázně really goes by Dobrá Voda.',
'426001': 'Ostrov town line: Nemocnice – náměstí – Zámek – Průmyslová zóna II every 80 minutes. Really six buses each way between náměstí and Nemocnice from 12:00 to 20:00 and five between náměstí and Zámek, at most 25 minutes from these; some start or end at náměstí or Zámek.',
'426002': 'Ostrov town line: náměstí – Nádraží, two buses each way at the real minutes.',
'426003': 'Ostrov town lines 3 and 4 with one bus, every trip at its real minute: the round of line 3 by Tesco, Lidl and Poliklinika at 13:51, the round of line 4 by Vykmanov and Hluboký at 12:30, and line 4 to Vykmanov at 15:00 and straight back at 15:10.',
'426004': 'A round from náměstí by Vykmanov, Hluboký and Poliklinika at 12:30, and a bus to Vykmanov at 15:00 and straight back at 15:10. It is on card MHD Ostrov 3: one bus runs both lines.',
'427001': 'Jáchymov town line: radnice – střed – Škola and back twice, straight from radnice to Fibichova twice and from there round by the school twice, at the real minutes. Left out are the 14:55 from radnice to Fibichova, 45 minutes after a departure, which takes the bus home, and the trips to Mariánská and back (10:43 and 11:30), where 308 runs.',
}
CHECKS = [
 ['222', 'Typed with six departures every four hours each way, beside the buses of 202 at their real minutes. The real 14:00, 15:15, 17:00 and 17:30 from Karlovy Vary and the 13:30 from Chodov are 15 minutes from a departure.',
  'the real minutes, every 480 on two lines, 3 buses instead of 2.'],
 ['300', 'Typed every 80, every two hours by Otovice, and the two buses by the Smolné Pece turn-off at their real minutes. The real 15:30 from Karlovy Vary and the 16:10 from Nejdek are 30 minutes from a departure, the 19:20 from Karlovy Vary and the 12:00 from Nejdek are 20, the 12:55 from Karlovy Vary by Otovice is 25, the 14:45 from Nejdek by Otovice is 27.',
  'the real minutes, every 480 on more lines, at least the same 3 buses.'],
 ['306', 'Typed every 80 to Chodov on each of two roads. The real buses are up to 25 minutes from a departure, and about half of them turn at Nová Role.',
  'the buses by Jimlíkov only to Nová Role, the same 2 buses; Jimlíkov then has no bus.'],
 ['307', 'Typed every 80 to Vřesová, kombinát. The real 12:40 and 15:10 from Ostrov are 35 minutes from a departure, the 17:05 from Chodov is 34 and at Hroznětín 36, the 13:40 and the 18:10 from Ostrov are 25. Left out: the short round from the Vykmanov turn-off to Merklín and back (14:08 to 14:48).',
  'the short round on a line of its own, every 480, 1 bus more.'],
 ['308', 'Ostrov typed every 80 and Boží Dar every 90. To Boží Dar the real 12:30 from Karlovy Vary is 28 minutes from a departure and the 16:00 is 32; the 14:30 and the 16:00 from Boží Dar are 27 and 30.',
  'the real minutes, every 480 on four lines, about 8 buses instead of 4.'],
 ['309', 'Typed every hour to Jáchymov and to Ostrov, every two hours to Potůčky. The real 13:25, 15:45 and 16:25 from Karlovy Vary to Jáchymov are 20 minutes from a departure, the 17:40 to Ostrov 20. On the road to Potůčky the 14:00 from Ostrov and the 15:05 back are typed at their real minutes; the 17:50 from Horní Blatná is 43 minutes from a departure.',
  'the real minutes, every 480 on more lines, about 8 buses instead of 6.'],
 ['310', 'Abertamy typed every two hours. The real 15:05 and 16:30 from Abertamy are 42 and 43 minutes from a departure, the 18:05 from Karlovy Vary is 39.',
  'the real minutes, every 480 with four times each way, 2 buses instead of 1.'],
 ['313', 'Typed every two hours, and the buses through Šemnice at their real minutes. The real 13:30 from Karlovy Vary is 15 minutes from a departure, the 16:40 from Jakubov is 30.',
  'the real minutes, every 480 with five times each way, the same 2 buses; Šemnice then needs a line of its own, 1 bus more.'],
 ['314', 'Typed every 90 to Lučiny. The real 12:50 and 16:30 from Ostrov and the 14:30 from Kyselka are 25 minutes from a departure. No real bus leaves Ostrov after 16:30.',
  'every two hours, the same 1 bus; the real 13:55 is then 55 minutes from a departure.'],
 ['315', 'Typed every 90 to Perštejn. The real 18:10 from Ostrov is 40 minutes from a departure, the 17:48 from Krásný Les is 39, the 16:20 from Boč is 21.',
  'the real minutes with the real ends, every 480 on three lines, 3 buses instead of 1.'],
 ['401', 'Typed every hour, and the 12:45 from Žlutice by Čichalov on a line and a bus of its own. The real 12:30 from Žlutice is 30 minutes from a departure, the 15:15 is 15. Left out: the 13:05 from Bochov to Žlutice, 29 minutes from a departure. No real bus leaves Karlovy Vary at 12:00, 13:00 and 18:00.',
  'a line of its own for the 13:05 from Bochov too, every 480, 1 bus more.'],
 ['413', 'Typed as the buses run with the road from Čichalov to the main road closed, until 10 December 2027. On the way from Valeč to Žlutice the bus makes a detour, takes 11 minutes longer and does not call at Verušičky, rozcestí; the stop comes back when the road opens. The same timetable is used for 401.',
  'the regular timetable, the same buses.'],
 ['409', 'Typed every hour. The real 12:40 from Bochov is 30 minutes from a departure.',
  'a line of its own for it, every 480, 1 bus more.'],
 ['410', 'Typed every two hours. The real 12:05 from Toužim is 15 minutes from a departure, the 13:00 from Karlovy Vary is 10.',
  'the real minutes, every 480 with five times each way, 3 buses instead of 2.'],
 ['411', 'Typed every four hours to Pila and to Javorná in turn. The buses to Pila leave Karlovy Vary 10 minutes after 410. The real 13:05 from Karlovy Vary is 15 minutes from a departure, the 17:30 and the 13:50 from Pila are 10.',
  'the real minutes, every 480 on two lines, 2 buses instead of 1.'],
 ['415', 'Typed every hour, every second bus to Mariánské Lázně. The real 12:45, 14:33 and 15:45 from Toužim are 23 to 25 minutes from a departure, the 17:40 from Teplá is 30, the 15:15 from Mariánské Lázně to Teplá is 55. To Mariánské Lázně the 13:50 is 40 minutes from one and the 14:33 is 37.',
  'the real minutes, every 480 on more lines, about 4 buses instead of 2.'],
 ['426001', 'Typed every 80. The real 12:00 from náměstí to Nemocnice and the 13:43 from Průmyslová zóna II are 25 minutes from a departure, the 12:08 from Nemocnice is 17.',
  'the real minutes, every 480 with six times each way, the same 1 bus.'],
 ['427001', 'Left out: the 14:55 from radnice to Fibichova, the last bus of the day, 45 minutes after a departure.',
  'a third time on all four rows, the same bus; three of the four new times then have no real bus.'],
]
EXC = {'Nová Role, Mezirolí, náves': 'One bus stops here in the afternoon, the 14:00 of 307 from Chodov; 300 and 306 stop at two other stops of Mezirolí.',
       'Pšov, Kobylé, střelnice': 'One bus stops here in the afternoon, the 15:15 of 404; every round of 404 stops in the village of Kobylé.',
       'Toužim, OZAP': 'One bus stops here in the afternoon, the 13:10 of 415 from Teplá; the bus station has every line of the town.',
       'Toužim, hřbitov': 'Two buses of 415 stop here in the afternoon, the 12:45 from Toužim and the 14:20 from Mariánské Lázně; the bus station has every line of the town.'}
UNMOD = {}
STATE = [['in', 'Timetables valid from 1 January 2027', 'The day is Tuesday 12 January 2027. 401 and 413 run as they do with the road from Čichalov to the main road closed, until 10 December 2027. The bridge in Šemnice is closed until 16 August 2027; 313 has only one timetable for the year, and it is typed by that.'],
         ['out', 'Stops with one bus a day that no line of this page serves', 'Teplička and Bečov nad Teplou, Krásný Jez (410 at 4:19 from Karlovy Vary) have 323 on Plzeň-sever · Rokycansko. Ostrov, restaurace Růže (314, 5:01) has no bus here; Zámek is the next stop.'],
         ['out', 'Lines of other pages', '100 (Aš – Cheb – Karlovy Vary) is on Chebsko; 216, 218, 219, 221, 302, 316 and the other 304, Karlovy Vary – Loket – Sokolov, on Sokolovsko; 305 (Praha – Bochov – Karlovy Vary) on Berounsko · Rakovnicko; 323 (Plzeň – Toužim – Karlovy Vary) and the coaches 421305 and 440080 Karlovy Vary – Plzeň on Plzeň-sever · Rokycansko; 582 (Vejprty – Boží Dar), 767 (Podbořany – Valeč) and the coach 421530 Praha – Chomutov on Lounsko · Chomutovsko; the FlixBus 000109 Ostrava – Praha – Ostrov on Karvinsko · Orlovsko · Havířovsko.']]
TEXT = {L: (NOTE[L], [why(s) for s in x['sim']]) for L, x in LINES.items()}
