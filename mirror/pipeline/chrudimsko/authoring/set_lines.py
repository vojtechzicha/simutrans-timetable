"""config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state of the Chrudimsko sheet. The rows are in design.py, the minutes in minutes.py, the counts
in facts.py: this file holds the words. Minutes, running times and buses of every Simutrans line are written from the design, so a changed row changes its text.
Designed on 22 Dec 2026 from the real trips of Tue 15 Dec 2026; the reasoning is in method-check-2026-12-22.md. Edit and rerun scripts/run.py."""
import json, re
from facts import *
c = json.load(open(P_, encoding='utf-8'))
def lst(xs, last=' and '): xs = list(xs); return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + last + xs[-1]
def sh(z):
    """a stop as the texts call it"""
    for a in ('Chrudim, autobusová stanice', 'Pardubice, Hlavní nádraží', 'Heřmanův Městec, nádraží', 'Třemošnice, autobusová stanice', 'Miřetice, autobusová stanice', 'Čáslav, železniční stanice', 'Polička, autobusová stanice',
              'Luže, autobusová stanice', 'Vysoké Mýto, autobusové nádraží', 'Krucemburk, náměstí Jana Zrzavého', 'Uhersko, železniční stanice', 'Běstvina, zámek', 'Krouna, kampelička'):
        if z == a: return z.split(', ')[0]
    if z.endswith(', náměstí'): return z[:-9]
    return {'Prachovice, závod': 'Prachovice works', 'Chrast, železniční stanice': 'Chrast railway station', 'Skuteč, Žďárec u Skutče, železniční stanice': 'Žďárec railway station', 'Krouna, Čachnov, železniční stanice': 'Čachnov',
            'Bojanov, Kovářov, muzeum': 'Kovářov', 'Bojanov, kostel': 'Bojanov, kostel', 'Slatiňany, Trpišov': 'Trpišov', 'Licibořice, Šiškovice': 'Šiškovice', 'Krásné, Chlum, zvonice': 'Chlum', 'Lukavice, Lukavička': 'Lukavička',
            'Míčov-Sušice, Míčov, točna': 'Míčov', 'Seč, Hoješín': 'Hoješín', 'Pardubice, Hostovice': 'Hostovice', 'Horní Bradlo, Vršov': 'Vršov', 'Hluboká, Střítež': 'Střítež', 'Svratouch, horní': 'Svratouch', 'Bořice, Podbor': 'Podbor',
            'Vortová, točna': 'Vortová', 'Chrudim, Dopravní terminál': 'the terminal', 'Chrudim, Na Větrníku': 'Na Větrníku', 'Chrudim, Markovice, hřiště': 'Markovice', 'Chrudim, Průmyslová II': 'Průmyslová II', 'Hlinsko, Srní': 'Srní',
            'Seč, Proseč': 'Proseč'}.get(z, z)
def mins(every, g):
    """the departures of a row, as the cards say them"""
    d = deps(every, g)
    if every == 480: return lst(g.get('at') or [hm(tmin(a) - g['knot_rt']) for a in g['knot_at']])
    if every == 60: return f':{d[0] % 60:02d}'
    if every == 120: return f':{d[0] % 60:02d} in {"even" if d[0] // 60 % 2 == 0 else "odd"} hours'
    return lst(hm(m) for m in d)
VIA = {   # the road of each timed row, where the ends don't say it
 'MHD Chrudim 3 + 5 + 1': ('as 3', 'as 5 round the town, past the terminal and Na Větrníku without a time', 'as 1'), 'MHD Chrudim 3 + 5 + 4': ('as 3', 'as 5 round the town', 'as 4 by V Malecku'),
 'MHD Chrudim 2': ('by the terminal, nemocnice and the shopping centre', ''), '750': ('by Veselý Kopec', 'by Veselý Kopec'),
 '754 + 750': ('as 750 by Veselý Kopec', 'as 754', 'as 754', 'as 750, the direct road'), '754 Údavy': ('by Vítanov, Všeradov and Údavy', 'the same way'),
 '702': ('by Lukavice, škola and Smrček', 'by Tisovec and Smrček', 'by Tisovec', 'by Dolní Babákov'), '702 Lukavička': ('by Výsonín', ''), '705': ('by nemocnice, Škrovád and Svídnice', 'by Kunčí, rybník and Škrovád'),
 '730': ('', '', '', 'by Krupín and Bošov'), '730 Miřetice': ('through Miřetice', ''), '731': ('by Hodonín', 'by Hodonín', 'by Vedralka', 'by Hodonín'),
 '704': ('by Topol, MŠ and Přestavlky', 'by Trojovice, hřiště, Nabočany and Topol', 'by Novoměstská and Přestavlky', 'by Přestavlky'), '709 Vejvanovice': ('through Tuněchody', ''), '706': ('', 'by Šiškovice'),
 '707': ('by Padrťský mlýn and Seč', 'by Seč', 'by Mladoňovice and Rtenín', 'by Nové Lhotice'), '707 Proseč': ('by Prosíčka, Proseč, the dam and Seč', 'by Seč and Padrťský mlýn'),
 '708 + 706': ('as 708 by Morašice and Kovářov', 'as 706 round Horní Bezděkov', 'as 708'), '711': ('', '', 'by Dřenice and Čepí', 'by Rozhovice'),
 '713': ('by Markovice and Lány', 'by Lány and Markovice'), '713 Stolany': ('by Sobětuchy and Stolany', 'by Stolany and Sobětuchy'), '712': ('through Biskupice, Kněžice and Moravany',),
 '714': ('by Rozhovice, Kostelec, Prachovice works and Skoranov', 'the same way'), '714 Ronov': ('round Žlebské Chvalovice and through Třemošnice', ''),
 '715': ('by Počátky', 'by Počátky and Seč', 'through Seč', ''), '720': ('by Slavkovice, Míčov and Třemošnice', 'by Třemošnice and Míčov', 'by Vlastějov and Sušice', ''), '606': ('by Čepí and Vápenný Podol', 'the same way'),
 '604': ('by Dřenice, Kostelec, Prachovice, hájovna and Třemošnice', 'the same way'), '755': ('by Svratka and Svratouch', 'the same way'), '755 Dědová': ('by Filipov', '', 'by Filipov, Dědová, Chlumětín and Svratka', 'by Svratka and Filipov'),
 '758': ('by škola Smetanova and Studnice', 'by Studnice and Tylovo náměstí'), '777': ('by Vojtěchov and Pokřikov', 'the same way'), '778': ('by Mrákotín and Prosetín', 'the same way, and by Malinné'),
 '832': ('by Krouna, Otradov and Rychnov', 'by Čachnov, Krouna and Kladno'), '831': ('by Proseč, Zderaz and Skuteč', 'the same way'), '831 Miřetín': ('by Česká Rybná and Miřetín', 'the same way'),
 '238': ('through Žďárec, Malinné, Mrákotín and Prosetín',), '770': ('by KB, Lešany, Otradov and Krouna', 'by Krouna, Otradov and Lešany'), '771': ('by Prosetín and Tisovec', ''), '774': ('by Perálec', '', 'by Perálec and Hluboká', 'by Střemošice'),
 '780': ('by Vlčnov, Chrast and Chacholice', 'by Chacholice, Chrast and Bítovany'), '780 Nová Ves': ('by Vlčnov, Chrast and Nová Ves', 'the same way'), '780 Slatiňany': ('by Slatiňany', 'by Bítovany and Slatiňany'),
 '781': ('by the railway station and Smrček', 'by Louka and Hlína', 'by Osady Ležáků and Smrček', 'by Smrček'), '782': ('by Rosice and Chroustovice', 'the same way'), '783': ('by Přestavlky and Hrochův Týnec', 'by Hrochův Týnec, Trojovice and Honbice'),
 '785': ('by Hroubovice', 'the same way'), '785 Střemošice': ('through Luže and Košumberk', ''), '651': ('by Luže, Jenišovice and Chroustovice', 'the same way'),
 '651 + 652': ('as 651 by Luže and Chroustovice', 'as 652', 'as 652', 'as 651 by Moravany, Turov and Slepotice'),
 '703': ('by Dolní Bezděkov and Ostrov', 'the same way'), '703 Blížňovice': ('by Dolní Bezděkov, Čankovice, bytovky and Blížňovice', 'by Ostrov'), '703 Poděčely': ('by Blansko, Poděčely and Mentour', 'by Mentour and Poděčely')}
def why(n, every, legs):
    nb = need(every, legs); v = iter(VIA.get(n, ())); o = []; seen = False
    for g in legs:
        if g.get('untimed'): o.append(f"then {'empty' if 'empty' in g['note'] else 'untimed'} to {sh(g['to'])} ({g['rt']} minutes)"); continue
        r = next(v, ''); to = 'round and back' if g['fr'] == g['to'] else f"to {sh(g['to'])}"
        fr = sh(g['fr']); o.append(f"{fr if o else fr[0].upper() + fr[1:]} {mins(every, g)} {to} ({g['rt']} minutes{', ' + r if r else ''})")
    return f"Every {every}, {nb} bus{'es' if nb != 1 else ''}. " + '; '.join(o) + '.'

N = {
 '625003': 'The town buses run lines 3, 5 and 1 or 4 in turn: 3 from Na Větrníku to Markovice, 5 from Markovice through the terminal, the hospital and Na Větrníku back to the terminal, then 1 (terminal :48) or 4 (terminal :17) to Na Větrníku, where the bus starts again as 3. From 4 to 3 passengers stay on. '
           'The real buses run every 30 minutes until 16:32, then at 17:12, 18:12 and 19:30 from Na Větrníku; here every 30 all day. Joined the four numbers need 4 buses, apart at least 6. One trip of 5 (Markovice 12:40) also stops at Strojařů.',
 '625001': 'Terminal :48 to Na Větrníku through Poděbradova and Tovární, 12:48 to 16:48, and four morning trips. On the card of MHD Chrudim 3: the same buses run 3, 5 and 1 or 4 in turn.',
 '625004': 'Terminal :17 to Na Větrníku through Poděbradova, Tovární and V Malecku, hourly 7:17 to 17:17. Until 16:17 the bus runs on from Na Větrníku to Markovice as 3 and passengers stay on. On the card of MHD Chrudim 3: the same buses run 3, 5 and 1 or 4 in turn.',
 '625005': 'Markovice :12 and :42 round the town to the terminal, 51 minutes, until 16:42; then 17:12, 18:12 and 19:07. In the morning the 5:08 runs on from the terminal as 2 to Průmyslová II and, on school days, the 6:40 as 6 to Novoměstská; neither is typed. On the card of MHD Chrudim 3: the same buses run 3, 5 and 1 or 4 in turn.',
 '625002': 'In the afternoon Průmyslová II 14:25 through the terminal, the stadium estate and the shopping centre to Na Větrníku, back 14:53 to the terminal; 17:53 and 19:00 from the terminal to Na Větrníku. Průmyslová I and II, K Píšťovům and the shopping centre have no other line in the afternoon. '
           'Every round starts at Průmyslová II, so 17:43 and 18:50 pass the terminal at the real 17:53 and 19:00; their trips back (18:11, 19:18) have no real bus.',
 '625006': 'Two afternoon trips by one bus: Obce Ležáků 13:47 to Topol, Topol 14:05 to the terminal. No line of its own: every stop is on MHD Chrudim 3, 5 or 704. Topol gets four buses from the town instead of five.',
 '037': 'Fast bus Hlinsko – Trhová Kamenice – Nasavrky – Slatiňany – Chrudim – Pardubice. In the afternoon Pardubice 13:40 and 17:25, Hlinsko 11:45 and 15:20, typed as they are. The short 13:10 from Trhová Kamenice to Chrudim has no slot; 750 leaves there at 13:05.',
 '750': 'Pardubice – Chrudim – Slatiňany – Nasavrky – Trhová Kamenice – Hlinsko, all stops. The real buses run it in pieces at no fixed minute: Pardubice 12:08, 15:15 and 19:50, Chrudim 12:03, 14:45 and 18:33 towards Hlinsko; Hlinsko 14:35 and 18:10, Chrudim 14:26 towards Pardubice. '
        'Simplified: one line every two hours from end to end. The shuttles Hlinsko – Trhová Kamenice, which run on as 754, are on the card of 754.',
 '754': 'Trhová Kamenice – Horní Bradlo – Vršov, and Trhová Kamenice – Údavy – Hlinsko. At Trhová Kamenice the shuttle of 750 from Hlinsko arrives and 754 leaves within a minute (12:35 / 12:36, 17:35 / 17:36): one bus runs Hlinsko – Trhová Kamenice as 750, on to Vršov and back as 754 and back to Hlinsko as 750. The 13:50 from Hlinsko really takes the direct road, twelve minutes shorter. '
        'Joined they need 1 bus, apart 2. The 17:36 really turns at Horní Bradlo; here it goes on to Vršov. The road by Údavy is a plain line every two hours, as most of the real buses run it; the short trips of 778 to Vítanov count with it.',
 '702': 'Chrudim – Slatiňany – Žumberk – Miřetice – Hlinsko, most trips on to Srní. From Chrudim 12:25, 13:21, 14:21, 15:21 and 16:35 to Hlinsko, 17:35 and 18:40 to Miřetice; from Hlinsko 12:22, 14:20, 15:47, 16:31 and 17:28 to Chrudim, 13:23 and 18:15 to Miřetice; short trips to Chrudim from Bítovany (13:02) and Miřetice (14:10). '
        'Simplified: every hour from end to end, 3 buses; every second bus out runs by Lukavice, škola. The roads by Tisovec and by Dolní Babákov take turns, so Chrudim and Srní are each twice in the schedule. Chrudim 13:51 to Lukavička and back is a line of its own: the stop Lukavice, Výsonín has no other bus. The real buses don\'t serve Bítovany and Žumberk, náměstí for now (detour); the regular road is typed.',
 '705': 'Chrudim – Slatiňany – Škrovád – Svídnice – Trpišov – Šiškovice. From Chrudim 11:35 (to Trpišov), 13:35, 14:45 and 16:05; back 12:10 (from Trpišov), 14:10 and 15:36. All typed, at most six minutes off, by one bus. Out they all run by the hospital, Škrovád and Svídnice, as three of the four really do; Lukavice, škola, where the 13:35 and the 14:45 stop, has 702, but no direct bus to Svídnice (really 13:56 and 15:12), and Chrudim, autoservis – Slatiňany, hřebčín has seven buses for eight. The 16:43 back has no real bus.',
 '730': 'Chrudim – Lukavice – Nasavrky, and Nasavrky – Miřetice. From Chrudim 13:20, 14:51 and 16:20; from Nasavrky 13:20 (through Miřetice) and 15:35; Nasavrky 14:48 to Miřetice and back 15:05. Every trip has its slot, at most four minutes off, on two lines of one bus each. The 19:18 from Nasavrky is the real 11:18; the second round to Miřetice (17:11, back 17:28) has no real bus.',
 '731': 'Nasavrky – České Lhotice – Hodonín – Krásné – Chlum. Nasavrky 14:05 by Hodonín and 15:35 by Vedralka, back from Chlum 14:30, and a short round to Hodonín at 15:20. Simplified: both roads in turn every 240, back by Hodonín, 1 bus; the 15:20 has no slot of its own. Vedralka has no other bus.',
 '704': 'Chrudim – Kočí – Honbice – Přestavlky – Chrast: Chrudim 12:40, 14:50, 16:40 and 18:40, Chrast 13:45, 15:50 and 17:38, each by its own road. Simplified: two rounds every 240 with one bus, so every road keeps its stops.',
 '709': 'Chrudim – Tuněchody: Chrudim 11:47, 13:49 and 15:47, back 12:01, 14:03 and 16:01. The 14:47 goes on to Vejvanovice, back 15:13, on a line of its own. Typed as they are.',
 '706': 'Chrudim – Rabštejnská Lhota – Křižanovice – Bojanov – Seč every two hours: Chrudim 12:38, 14:43, 16:38 and 18:15, Seč 13:35, 15:35 and 16:41. Typed every 120 at the minutes most trips keep. The two short trips Bojanov, kostel – Kovářov (13:38, 15:33) are run by the buses of 708: on the card of 708.',
 '707': 'Chrudim – Mladoňovice – Bojanov – Seč – Běstvina. From Chrudim 11:38, 14:38 and 17:35 to Seč, on to Běstvina at 12:35 and 15:32; from Běstvina 12:52 to Chrudim and 15:45 to Seč; Chrudim 15:45 through the village of Mladoňovice to Bojanov and back 16:17. Only the 14:38 runs by Proseč and the Seč dam. '
        'Simplified: two lines every 240 with one bus each, both to Běstvina: one by the dam, one by Padrťský mlýn with the round through Mladoňovice.',
 '708': 'Chrudim – Morašice – Hrbokov – Kovářov – Bojanov: Chrudim 12:46, 14:42, 16:46 and 18:37, back from Kovářov 13:49, 15:44 and 17:28. The bus that comes to Bojanov, kostel runs the short trip of line 706 round Horní Bezděkov to Kovářov (13:38, 15:33) and leaves from there as 708. '
        'Simplified: this round every two hours. Joined they need 1 bus, apart 2.',
 '710': 'Chrudim – Heřmanův Městec – Podhořany – Čáslav. Chrudim 13:42, 14:42, 15:42 and 17:42 (the 12:42 ends at Heřmanův Městec), Čáslav 12:18, 14:18, 15:18, 17:18 and 19:18. Simplified: five each way, so every 90 with 2 buses.',
 '711': 'Chrudim – Sobětuchy – Bylany – Dřenice – Čepí – Heřmanův Městec. Chrudim 13:20 to Dřenice and back 13:36, Chrudim 14:45 to Heřmanův Městec and 15:05 back by Rozhovice. One bus runs all four; the 15:05 really leaves before the 14:45 arrives, so here it leaves at 15:17.',
 '712': 'A loop from Ronov through Biskupice, Kněžice and Moravany and back to Ronov: 12:42, 13:40 and 15:45, typed at these minutes. The 12:42 really leaves out Biskupice.',
 '713': 'Chrudim – Heřmanův Městec – Načešice – Podhořany – Ronov nad Doubravou. From Chrudim about every hour, by Lány or by Stolany: 12:44, 14:44, 15:46, 17:49 and 19:33 to Ronov, 13:46 and 18:36 to Heřmanův Městec. From Ronov 13:36, 15:50, 16:47 and 17:26, short trips from Heřmanův Městec at 12:52, 14:52, 18:15 and 19:00. '
        'Simplified: two lines every two hours, an hour apart, one by Lány and one by Stolany, both to Ronov and back.',
 '714': 'Chrudim – Rozhovice – Heřmanův Městec – Kostelec – Prachovice – Třemošnice. Chrudim 13:10, 14:20, 15:38, 16:35 and 18:40, Heřmanův Městec 12:02 and 19:00; Třemošnice 13:35, 14:16, 15:15, 16:30 and 17:35. Simplified: every 80, always by the works and Skoranov; 604 takes the road by hájovna. '
        'The real 16:35 runs through Lány and Morašice; from there it is now 713 and a change at Heřmanův Městec. Ronov 14:07 round Žlebské Chvalovice to the works and Třemošnice 15:45 and 19:21 to Ronov are a line of their own; the 19:35 from Ronov stands at 18:45 there, and 720 runs from Ronov to Třemošnice too.',
 '715': 'Seč – Počátky – Prachovice works – Třemošnice, and Hoješín. One bus runs Seč 12:55 to the works, 14:31 back through Seč to Hoješín, 15:18 to Třemošnice and 19:55 back to Seč; between them shorter trips (the works 13:16, Seč 16:00 to Starý Dvůr, back 16:20). Simplified: these four in turn every 240 with one bus.',
 '720': 'Heřmanův Městec – Vyžice – Míčov – Třemošnice. Heřmanův Městec 13:15 and 16:05 to Třemošnice, 18:02 on to Ronov, 14:13 (by Vlastějov) and 15:15 to Míčov; Třemošnice 12:07, 14:30 and 17:10, Míčov 14:25 and 15:34 back. '
        'Simplified: a long and a short round every two hours with one bus. The long one goes on to Ronov as the 18:02, which really runs by Sušice before Míčov: Sušice has the short round, but no bus to Třemošnice here. Back from Ronov 720 has no real bus in the afternoon, only from Třemošnice. The short one runs by Vlastějov, which has no other bus.',
 '606': 'Pardubice – Čepí – Heřmanův Městec – Vápenný Podol – Seč, run by UMBRELLA and ARRIVA. From Pardubice every hour at about :20: to Seč 14:20, 15:20, 17:20, 18:28 and 19:37, to Heřmanův Městec 12:26, 13:20 and 16:22. From Seč 12:33, 13:33, 15:35, 16:40 and 18:31, more from Heřmanův Městec and Vápenný Podol. '
        'Simplified: every hour from end to end, 3 buses.',
 '604': 'Pardubice – Dřenice – Heřmanův Městec – Kostelec – Prachovice – Třemošnice – Běstvina. From Pardubice 12:54, 13:54 and 15:54 to Heřmanův Městec, 14:54, 17:25 and 19:25 on to Třemošnice (the 17:25 to Běstvina); from Třemošnice 12:33, 14:28, 16:07 and 18:36, the last two from Běstvina; Heřmanův Městec 13:02 and 14:02 to Třemošnice and 18:02 to Pardubice; Třemošnice 14:56 to Běstvina. '
        'Simplified: every 80 from end to end, 2 buses, always by Prachovice, hájovna. The 14:28 and the 14:54 really run by the works and Skoranov: that road has 714.',
 '751': 'Hourly from Hlinsko at :10, to Herálec in odd hours and to Vortová in even hours, back :35 to :40. One bus. The real 18:10 goes to Herálec.',
 '755': 'Hlinsko – Kameničky – Svratka – Svratouch – Krouna. From Hlinsko 13:06, 14:20 and 15:28 to Krouna, 16:20 and 18:10 to Svratouch, 14:45 to Dědová, 17:10 through Dědová to Svratka; from Krouna 14:10 and 15:35, from Svratouch 13:00, 17:10 and 19:20, from Dědová 15:15. '
        'Simplified: every two hours to Krouna, and every 240 a round to Dědová and one through Dědová to Svratouch: one bus each.',
 '758': 'Hlinsko – Studnice – Vojnův Městec – Krucemburk. Hlinsko 12:10, 14:35, 16:22 and 18:22, Krucemburk 12:35, 15:18, 17:15 and 19:40, and a short round to Studnice (14:15, back 14:23). Simplified: one line every 90 stands for all of them. The real 16:22 and 18:22 leave Hlinsko by Tylovo náměstí.',
 '777': 'Hlinsko – Holetín – Raná – Skuteč. Hlinsko 12:40, 15:00, 17:20 and 18:35, Skuteč 13:05, 15:45 and 18:03, and shuttles Skuteč – Pokřikov (12:10, 14:18, back 12:40, 14:40). Simplified: one line every 80 from end to end, always by Pokřikov, 1 bus.',
 '778': 'Hlinsko – Vojtěchov – Mrákotín – Skuteč. Hlinsko 12:25, 13:45, 14:33, 16:35 and 18:15, Skuteč 12:03, 13:03, 14:28, 15:50 and 17:12. Simplified: every 90 with 1 bus. The short trip Hlinsko 13:45 – Vítanov and back 14:10 has no slot here: 754 Údavy stops in Vítanov four times each way.',
 '832': 'Hlinsko – Krouna – Borová – Polička. Hlinsko 13:10, 15:10 and 18:10 to Polička, 14:20 and 16:10 to Borová; Polička 12:50, 14:08 and 16:13, Borová 15:20 to Hlinsko. Simplified: every 90 to Polička and back, out by Otradov and back by Čachnov and Kladno, which only some of the real buses serve. '
        'In Polička the buses set down at the railway station and leave from the bus station.',
 '831': 'Polička – Borová – Proseč – Zderaz – Skuteč – Žďárec u Skutče. Polička 12:05 and every hour 14:05 to 19:05; Žďárec 12:53 to 16:53, then 18:00 and 19:00, which end at Proseč. Simplified: every hour all the way, Žďárec at :00, 2 buses; the real waits at Proseč and Skuteč, up to seven minutes, are left out. In Polička the buses set down at the railway station and leave from the bus station. Proseč – Miřetín – Skuteč has its own line: Proseč 12:45, 13:40, 15:05 and 16:45, Skuteč 12:05, 14:20, 16:10 and 17:10, simplified to every two hours with 1 bus.',
 '238': 'A loop from Skuteč through Žďárec, Mrákotín and Prosetín, 22 minutes: 13:46 and 15:46, typed as they are.',
 '770': 'Skuteč – Předhradí – Otradov – Krouna – Čachnov. From Skuteč 13:08 and 14:53 to Čachnov, 17:30 and 18:15 to Krouna; from Čachnov 13:45 and 15:27, from Krouna 12:45 and 16:30. Simplified: every two hours, all the way to Čachnov, 1 bus.',
 '771': 'Skuteč – Prosetín – Tisovec – Miřetice: Skuteč 12:48 and 14:28, Miřetice 13:20 and 15:01, typed as they are.',
 '774': 'Skuteč – Perálec – Hluboká – Luže. Skuteč 13:25 to Střítež and back 14:01, 15:15 and 16:50 to Luže, back 16:55 by Střemošice. Simplified: these two rounds every 240 with one bus; the 16:50 to Luže has no slot of its own.',
 '780': 'Chrudim – Chrast – Skuteč. Chrudim :08 every hour to Skuteč: by Chacholice at 12:08, 14:08, 15:08 and 17:08, by Nová Ves at 13:08 and 16:10; the 18:38 ends at Chrast. From Skuteč 13:20, 15:10 and 17:05 by Chacholice, 14:14 and 18:16 by Nová Ves. Simplified: the two roads take turns, two hours each, one bus each. '
        'The short trips Chrudim – Chrast by Slatiňany (12:38, 13:55, 15:38, back 14:55, and 16:28 by Vlčnov) are a line of their own at the real minutes from Chrudim; the 12:38 really ends at Bítovany, and the 13:05 from Chrast has no real bus. From 1 January to 30 April 2027 the real buses don\'t serve Bítovany; the regular road is typed.',
 '781': 'Chrast – Horka – Miřetice, hourly in the afternoon: Chrast 12:35, 13:38, 14:38, 15:40 and 16:40, Miřetice 13:04, 14:06, 15:07 and 16:06. Typed every hour with one bus. Two roads take turns, out by the railway station or Osady Ležáků, back by Louka or Smrček: Chrast and Miřetice are each twice in the schedule.',
 '782': 'Chrast – Rosice – Chroustovice – Uhersko. Chrast 14:08 and 16:15 to Uhersko, 12:40 and 19:02 to Chroustovice, 15:21 to Rosice, Bor; back from Uhersko 15:15 and 17:13, Chroustovice 13:22 and Bor 15:36; Chroustovice 12:30 to Uhersko. Simplified: one line every 90 from end to end, 1 bus.',
 '783': 'Chrast – Hrochův Týnec – Bořice, Podbor. Hrochův Týnec 12:57 to Podbor and back 13:02, 13:20 to Chrast, and 14:45 a loop from Chrast through Hrochův Týnec back to Chrast (15:25). Simplified: Chrast – Hrochův Týnec – Podbor and back, twice in the afternoon with one bus. The 12:36 from Chrast has no real bus: it brings the bus for the 12:57.',
 '785': 'Chrast railway station – Chrast – Hroubovice – Luže, hourly: from the station 13:35, 14:30, 15:39, 16:35, 17:39 and 18:32, from Luže 14:04, 15:00, 16:01 and 17:51, and a 19:20 from Chrast. Simplified: every hour at the minutes most of them keep, 1 bus. Chrast 12:32 to Střemošice and back 12:56 is a line of its own.',
 '651': 'Skuteč – Luže – Jenišovice – Chroustovice – Uhersko or Dašice, no two trips alike. Skuteč 12:13 and 14:05 to Dašice, 16:05 to Chroustovice, 18:17 to Uhersko; back Uhersko 13:13, 16:13 (to Luže) and 19:13, Dašice 14:05 and 15:30, Chroustovice 17:18 and Luže 18:02. Simplified: Skuteč – Uhersko every two hours and Skuteč – Dašice every 160. The 15:30 from Dašice really turns off to Uhersko; from there it is now a change at Chroustovice. The 12:13 to Dašice has its next bus at 14:15, and the 16:13 from Uhersko stands between 15:13 and 17:13. '
        'At Dašice the bus runs a round of line 652 to Hostovice and back while it waits: joined they need 1 bus, apart 2.',
 '652': 'Line 650652: Dašice – Kostěnice – Pardubice, Hostovice and back, 13:40 and 15:08, run by the bus of 651 at 12:40, 15:20 and 18:00. On the card of 651.',
 '703': 'Chrudim – Hrochův Týnec – Chroustovice – Vysoké Mýto (BusLine), on its detour timetable valid to 30 June 2027. Chrudim 12:36, 13:36, 14:40, 15:36, 16:36 and 17:36; Vysoké Mýto 12:27, 13:27, 14:24 and 16:35, 14:50 to Hrochův Týnec, and Hrochův Týnec 16:05 to Chrudim. '
        'Simplified: every hour on two lines, one by Blížňovice and one with Dolní Bezděkov both ways, one bus each. The 14:40 and the 14:24 go by Poděčely and Mentour, which have no other bus: a line of their own, with the 14:24 at 13:30 so that one bus runs both.'}
assert set(N) == set(D), set(N) ^ set(D)
# ------------------------------------------------------------------------------------------------ what differs from the real trips: one entry a line
def nm1(z): return sh(z)
def grp(xs):
    o = {}
    for z, m in xs: o.setdefault(z, []).append(m)
    return '; '.join(f'{z} {lst(hm(m) for m in sorted(set(v)))}' for z, v in o.items())
OTHER = {
 '714': 'the real minutes, every 480: 4 buses, or 3 with empty runs between the trips; 3 here.',
 '037': 'the 13:10 on a line of its own, 1 bus more.',
 '625003': 'MHD Chrudim 3 + 5 + 4 alone, every 60, 2 buses: half of the real service of 3 and 5.', '710': 'every 60 at the real :42 and :18, 3 buses: eight each way for five real ones.',
 '606': 'every second bus only to Heřmanův Městec: also 3 buses, on two lines.', '703': 'without 703 Poděčely 1 bus fewer; Poděčely and Mentour then have no bus.', '720': 'every 90 on one road to Ronov, 1 bus: five each way, but Vlastějov without a bus.',
 '832': 'every 60 at :10 and :08, also 2 buses: eight each way for five and four real ones.', '831': 'with the waits at Proseč and Skuteč and Žďárec at :53 as really: 1 bus more.', '709': 'one line, all four trips on to Vejvanovice: 1 bus fewer, Tuněchody ten minutes later on the way back.',
 '781': 'every 90, also 1 bus: five each way, half of them 30 minutes from the real ones.', '751': 'the 18:10 on to Herálec needs a line of its own, 1 bus more.', '774': 'the 16:50 on a line of its own, 1 bus more.', '731': 'the 15:20 to Hodonín on a line of its own, 1 bus more.',
 '785': 'without 785 Střemošice 1 bus fewer; 774 and line 924 also stop in Střemošice.', '705': 'without the 11:35 and the 16:43, also 1 bus; Svídnice then has three of its four buses.',
 '730': 'the 16:20 on a line of its own instead of the second round to Miřetice, 1 bus more.', '625002': 'only the 14:25 and the 14:53, 1 bus: 17:53 and 19:00 then have no slot.', '783': 'the 15:05 from Hrochův Týnec without Podbor: the same bus, a line of three rows.'}
SKIP = {'625001', '625004', '625005', '625006', '652'}          # named on another card
WITH = {'625003': ['625001', '625004', '625005'], '651': ['652']}                  # numbers whose rows are on this card
def alt(rn, nb): return f"the real minutes, every 480: at least {rn} buses instead of {nb}." if rn > nb else f"the real minutes, every 480, with the real turns of 0 or 1 minute: at least {rn} bus{'es' if rn != 1 else ''}, {'the same as' if rn == nb else str(nb)} here."
_n = [t for t in T['714'] if IN(t['dep'])]; assert (real_need(_n, False), real_need(_n)) == (4, 3)
chk = []
for L in D:
    if L in SKIP: continue
    far = []; idl = []; early = []; tr_ = []
    for l in [L] + WITH.get(L, []):
        rows, tr, near, hit = look(l); tr_ += tr
        far += [(nm1(t['S'][0]), t['dep']) for t in tr if near[id(t)] is None or abs(near[id(t)][2]) > FAR]
        for z, m, e in idle(l): (early if e else idl).append((nm1(z), m) if not e else f'{nm1(z)} {hm(m)} is the real {hm(e)}')
    if not far and not idl and not early: continue
    nb = sum(need(x['every'], x['legs']) for x in D[L]['sims']); ty = [f"{x['name']} every {x['every']}" for x in D[L]['sims']]
    txt = 'Typed: ' + lst(ty) + '.' + (f' Real trips more than {FAR} minutes from a slot: {grp(far)}.' if far else '') + (f' Slots with no real bus from that stop within {FAR} minutes: {grp(idl)}.' if idl else '') + (f" {lst(early)}." if early else '')
    if L == '831': txt = txt[:-1] + '; and from Proseč to Polička after 18:00, where the real buses from Žďárec end.'
    chk.append([L, txt, OTHER.get(L) or alt(real_need(tr_), nb)])
c['owner_checks'] = [[c['line_labels'].get(x[0], x[0])] + x[1:] for x in chk]

strip = lambda g: {k: v for k, v in g.items() if k[0] != '_'}
c['lines'] = {L: dict(core=x['core'], note=N[L], sim=[dict(name=s['name'], every=s['every'], legs=[strip(g) for g in s['legs']], why=why(s['name'], s['every'], s['legs']), **({'window': s['window']} if s.get('window') else {}))
                                                          for s in x['sims']]) for L, x in D.items()}
assert set(VIA) <= {s['name'] for x in D.values() for s in x['sims']}, set(VIA) - {s['name'] for x in D.values() for s in x['sims']}
c['unmodelled'] = {'625006': 'Two afternoon trips, Obce Ležáků 13:47 to Topol and Topol 14:05 to the terminal. Every stop is on MHD Chrudim 3, 5 or 704; Topol gets four buses from the town instead of five.'}
c['coverage_exceptions'] = {
 'Kameničky': 'One afternoon trip of 755 (17:10 from Hlinsko), four before 9:00 and the 11:10 from Hlinsko. Kameničky, škola and Kameničky, pošta are on 755.',
 'Chlumětín, Krejcar': 'One afternoon trip of 755 (17:10 from Hlinsko), four before 9:00 and the 11:10 from Hlinsko. Chlumětín and paseky in the same village are on 755.'}
c['network_state'] = [
 ['in', '703 Vysoké Mýto – Chrudim, detour until 30 June 2027', 'The detour timetable is modelled: the buses run through Vysoké Mýto, železniční stanice and Vraclav instead of Zámrsk, Nová Ves.'],
 ['in', '702 and 780, closed road at Bítovany', 'The regular roads are modelled. The real 702 runs by detour now, without Bítovany and Žumberk, náměstí; the real 780 leaves out Bítovany from 1 January to 30 April 2027.'],
 ['in', 'Timetables valid from 13 December 2026', 'Every other line runs its regular timetable.']]
json.dump(c, open(P_, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(D), 'lines,', sum(len(x['sims']) for x in D.values()), 'Simutrans lines,', sum(len(s['legs']) for x in D.values() for s in x['sims']), 'rows,', sum(need(s['every'], s['legs']) for x in D.values() for s in x['sims']), 'buses')
if os.environ.get('SHOW'):
    for L, x in c['lines'].items():
        print(f"\n[{L}] {x['note']}"); [print(f"   {s['name']}: {s['why']}") for s in x['sim']]
    print(); [print(*o, sep=' | ') for o in c['owner_checks']]
