"""config.lines of the Bruntálsko page (timetable of Tue 15 Dec 2026), designed 22 Dec 2026.

None of these lines is built in the game, so every line is set fresh from its real trips, by kb/rules/bus-sheets.md "Simplified cards" (22 Dec 2026):
- a plain line there and back between one pair of real ends. Short variants on a longer line's road count as its departures;
- 4 or more trips each way 12:00-20:00: an interval (60, 90, 120, 240), the one whose number of departures is nearest the real number and not under it, at the
  minutes the most trips keep and with the fewest buses (802 and 910 every 80). Where it bends minutes, the card shows the real departures beside the typed ones;
- 3 trips or fewer one way, and shift, factory, school and only-service trips: every 480 with the real departures (480 minutes are those eight hours once);
  where the two ends are one departure apart, the odd slot is a real trip of the same line at another hour, or the bus goes back empty (Departure every 0);
- a through run (timetable note "bez přestupu") has a Simutrans line of its own only where it runs twice or more 12:00-20:00, or where one of its parts has no other line; else both cards name it;
- a switching pair stays one line where apart it takes more buses and it fits in four rows (814 + 815, 816 + 815, 851 + 852, 865 + 866 Dětřichovice);
- a stop served 13:00-19:00 keeps a line each way; what is thinner is on the page (thin_stops).
A row's road is named by its trip (line, trip number); scripts/check_trips.py proves the whole page trip by trip.
Run after 02_timetable and 02c_joined:  python3 -X utf8 authoring/set_lines.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
from lib import load, nm, rel, hm
c = json.load(open(rel('config.json'), encoding='utf-8'))
T = load('trips.json'); JT = load('joined.json')
ALL = {nm(s) for tr in T.values() for t in tr for s in t['stops']}
def S(x):
    if x not in ALL: raise SystemExit(f'no stop {x!r}')
    return x
def trip(k):
    t = JT[k][0] if isinstance(k, str) else next(t for t in T[k[0]] if t['sp'] == k[1])
    return [nm(x) for x in t['stops']], t['times']
def path(k, fr, to, last=False):
    """the stops of a trip from fr to its first (last=True: last) pass of to"""
    st, _ = trip(k); i = st.index(fr); j = len(st) - 1 - st[::-1].index(to) if last else st.index(to, i + 1)
    return st[i:j + 1]
def run(k, fr, to, last=False):
    st, tm = trip(k); i = st.index(fr); j = len(st) - 1 - st[::-1].index(to) if last else st.index(to, i + 1); return tm[j] - tm[i]
def row(fr, to, at, road=None, **kw):
    """a timed row: at = real departures at fr ('H:MM'), or knot= / knot_at= where trips start further on; road = the trip whose stops are built"""
    g = dict(fr=S(fr), to=S(to), lay=kw.pop('lay', 2)); st = kw.pop('stops', None)
    if 'knot' in kw: g.update(knot=S(kw.pop('knot')), knot_at=at)
    else: g['at'] = at
    g['stops'] = [S(x) for x in st] if st else path(road, fr, to, kw.pop('last', False))
    assert g['stops'][0] == fr and g['stops'][-1] == to, (fr, to, g['stops'][0], g['stops'][-1])
    for k in ('via', 'notvia'):
        if k in kw: g[k] = [S(x) for x in kw.pop(k)]
    if 'core_to' in kw: g['core_to'] = S(kw.pop('core_to'))
    g.update(kw); return g
def back(fr, to, road, rt=None, rev=False):
    """an empty run (Departure every 0): the stops of a real trip over that road; the bus leaves on arrival"""
    if road is None: st = [S(fr), S(to)]
    elif rev: st = path(road, to, fr)[::-1]
    else: st = path(road, fr, to)
    return dict(fr=S(fr), to=S(to), untimed=True, stops=[fr, to], road=st, rt=rt if rt is not None else run(road, *((to, fr) if rev else (fr, to))), note='empty')
def sim(name, *legs, every=480, why=''):
    return dict(name=name, every=every, window=['12:00', '20:00'], legs=list(legs), **({'why': why} if why else {}))

# ---------------------------------------------------------------- stops
KAS, KZS, NEM, ALB, PD = 'Krnov, autobusová stanice', 'Krnov, železniční stanice', 'Krnov, nemocnice', 'Krnov, Albert', 'Krnov, Petrův důl'
PZ, CLO, KVR = 'Krnov, průmyslová zóna IV', 'Krnov, st.hranice CLO', 'Krnov, Kostelec, Kostelecký vrch'
CV, JEZ, HLU, CHO, BYT, GUN = 'Krnov, Cvilín točna', 'Krnov, Ježník, točna', 'Krnov, Hlubčická točna', 'Krnov, Chomýž, točna', 'Krnov, Albrechtická bytovky', 'Krnov, Guntramovice'
BZS, BAS, KAR, HRB, SEL = 'Bruntál, železniční stanice', 'Bruntál, autobusová stanice', 'Bruntál, KARLA', 'Bruntál, nový hřbitov', 'Bruntál, Seliko'
HB, RD, HBM, SOS = 'Horní Benešov, autobusová stanice', 'Horní Benešov, RD závod', 'Horní Benešov, pod městem', 'Sosnová, Obecní úřad'
CAK, ZSK, KRA, UVP, UBL, SKR, NEP = 'Čaková, konečná', 'Zátor, škola', 'Krasov, točna', 'Úvalno, K Pochni', 'Brumovice, Úblo, točna', 'Brumovice, Skrochovice, most', 'Neplachovice, škola'
SPU, MA, OAS, SP, DPO = 'Hošťálkovy, Staré Purkartice, točna', 'Město Albrechtice, autobusová stanice', 'Osoblaha, autobusová stanice', 'Slezské Pavlovice', 'Bohušov, Dolní Povelice'
JZS, JSK, VYB, PET = 'Jindřichov, železniční stanice', 'Jindřichov, škola', 'Vysoká, Bartultovice', 'Petrovice, restaurace U hájenky'
VZ, VZS, RL, ZH, HOL, MNI = 'Vrbno p.Prad., zámeček', 'Vrbno p.Prad., železniční stanice', 'Vrbno p.Prad., rozcestí Ludvíkov', 'Zlaté Hory, autobusová stanice', 'Holčovice, pošta', 'Vrbno p.Prad., Mnichov, konečná'
HV, KSD, OVC, KRG, MMP, MMZ = 'Karlova Studánka, Hvězda autobusová stanice', 'Karlova Studánka, dolní parkoviště', 'Malá Morávka, Ovčárna točna', 'Malá Morávka, Karlov, garáž', 'Malá Morávka, pila', 'Malá Morávka, zastávka'
AH, SH, DT, SV = 'Andělská Hora, autobusová stanice', 'Světlá Hora, autobusová stanice', 'Světlá Hora, Dětřichovice, točna', 'Světlá Hora, Stará Voda'
MIL, VAD, VAS, SVO, SVR, HZI = 'Milotice n.Opavou, škola', 'Václavov, dolní', 'Václavov, střed', 'Svobodné Heřmanice, obecní úřad', 'Svobodné Heřmanice, rozcestí', 'Horní Životice, střed'
RAS, RZS, RYZ, BRK, BRA, NVE = 'Rýmařov, autobusová stanice', 'Rýmařov, železniční stanice', 'Ryžoviště, náměstí', 'Břidličná, Kovohutě', 'Břidličná, autobusová stanice', 'Dolní Moravice, Nová Ves, konečná'
SVA, SVS, LBO, DVO, MBN, MBZ, BIL = 'Stará Ves, Anenská Huť', 'Stará Ves, škola', 'Leskovec n.Moravicí, rozcestí Bohdanovice', 'Dvorce, náměstí', 'Moravský Beroun, náměstí', 'Moravský Beroun, železniční stanice', 'Bílčice, obecní úřad'
KOC, GRA, DSK, STE, JIK, OLO = 'Moravskoslezský Kočov, točna', 'Moravský Beroun, Granitol', 'Dětřichov n.Bystř., škola', 'Šternberk, Dvorská', 'Jiříkov, kostel', 'Olomouc, autobusové nádraží'
HUZ, RUD, HMK, UNI = 'Huzová, restaurace', 'Tvrdkov, Ruda, restaurace', 'Horní Město, kulturní dům', 'Uničov, autobusová stanice'
L = {}
def card(k, note, *sims): L[k] = dict(core=[], sim=list(sims), note=note)

# ================================================================ Krnov town lines
# lay=1: the departures of the timetable itself, one minute after the arrival of the line's only bus
card('801', 'Krnov town line nemocnice – Albert – Petrův důl. Three Simutrans lines: 801 to Petrův důl and 801 PZ on to průmyslová zóna IV, each every hour, half an hour apart, and 801 CLO from the zone through to the state border and back '
     'every 4 hours. Simplified: the real buses leave nemocnice about every 30 minutes at uneven minutes; the short trips to Albert count as departures of 801, and the three trips round by Kostelec take the straight road (814 and 819 '
     'stop at Kostelec).',
     sim('801', row(NEM, PD, ['14:42'], ('801', 59), notvia=[PZ, CLO], rt=17), row(PD, NEM, ['15:10'], ('801', 36), notvia=[PZ, CLO], rt=21), every=60),
     sim('801 PZ', row(NEM, PZ, ['14:12'], ('801', 41), notvia=[CLO], rt=25), row(PZ, NEM, ['13:40'], ('801', 46), notvia=[CLO], rt=27), every=60),
     sim('801 CLO', row(PZ, CLO, ['13:10'], ('801', 44), knot=PD), row(CLO, PZ, ['13:40'], ('801', 45), core_to=NEM), every=240))
card('802', 'Krnov town line Cvilín – Kaufland – Albert – station – Ježník, one bus going to and fro. Simplified to every 80 minutes, the bus\'s own round (five real trips each way); the short trips that start or end at Albert run the whole way.',
     sim('802', row(CV, JEZ, ['14:55'], ('802', 15), core_to=ALB, rt=36), row(JEZ, CV, ['14:15'], ('802', 16), core_to=ALB, rt=38), every=80))
card('805', 'Krnov town line Hlubčická – Albert – station – nemocnice – Chomýž, one bus going to and fro. Simplified to every 90 minutes (four real trips each way); the evening trip between nemocnice and Hlubčická and the 12:43 from Albrechtická '
     'bytovky run the whole way.',
     sim('805', row(HLU, CHO, ['14:40'], ('805', 18), core_to=NEM, rt=32), row(CHO, HLU, ['15:32'], ('805', 13), rt=36), every=90))
card('807', 'Krnov town line Albert – Guntramovice and back, one round in the afternoon. Guntramovice has no other line.',
     sim('807', row(ALB, GUN, ['14:17'], ('807', 5)), row(GUN, ALB, ['14:28'], ('807', 6), lay=1)))
# ================================================================ Bruntál town lines
L851 = path(('851', 27), KAR, KAR)
card('851', 'Bruntál town lines 851 and 852, one bus: from the station round the town to KARLA (851), from KARLA by the station round the town and back to KARLA (851), from KARLA the other way round to the station (852), and one round from the station '
     'to the station (15:50 as 851; the 20:00 really goes the other way round as 852).',
     sim('851 + 852', row(BZS, KAR, ['12:50', '16:40'], ('851', 17), lines=['851']),
                row(KAR, KAR, ['14:12', '17:27'], stops=L851, core_to=BZS, rt=44, lines=['851']),
                row(KAR, BZS, ['15:12', '18:27'], stops=trip(('852', 17))[0], rt=37, lines=['852']),
                row(BZS, BZS, ['15:50', '20:00'], stops=trip(('851', 23))[0], only=['15:50', '20:00'], rt=22, lines=['851', '852'], lay=1)))
card('852', '')
# ================================================================ Krnovsko
card('811', 'Krnov – Lichnov – Horní Benešov (811) and Krnov – Lichnov – Sosnová, two exact rounds (811 Sosnová). 811 is simplified to every 2 hours, four trips each way as in reality. Every 811 runs to RD závod, two '
     'stops past Horní Benešov bus station, where half of the trips really end, and comes back by Lichnov, Dubnice, pohostinství, which has no other bus.',
     sim('811', row(KAS, RD, ['15:05'], ('811', 11), core_to=HB, rt=41),
                row(RD, KAS, ['14:20'], stops=path(('811', 18), RD, HB) + path(('811', 14), HB, KAS)[1:], knot=HB, rt=43), every=120),
     sim('811 Sosnová', row(KAS, SOS, ['14:10', '15:40'], ('811', 13)), row(SOS, KAS, ['14:40', '16:10'], ('811', 16))))
card('814', 'Krnov – Brantice – Zátor – Čaková, one bus. The way back goes by Zátor, točna, as the 12:40 does; the 14:15, 15:55 and 18:50 really go straight and are 10 minutes faster. The 15:00 from Krnov to Zátor comes back as 815 and is on the card of 815.',
     sim('814', row(KAS, CAK, ['13:40', '15:25', '18:20', '11:45'], ('814', 13)), row(CAK, KAS, ['12:40', '14:15', '15:55', '18:50'], ('814', 14), lay=0, rt=40, full_rt=True)))
card('815', 'Krnov – Krasov – Čaková – Zátor runs only towards Krnov in the afternoon, each time as the way back of a bus that came as another line: Krnov 15:00 as 814 to Zátor, škola, back at 15:40 as 815 (814 + 815), and Krnov station 13:50 as 816 to Krasov, back at '
     '14:30 as 815 (816 + 815).',
     sim('814 + 815', row(KAS, ZSK, ['15:00'], '814z', lines=['814z']), row(ZSK, KAS, ['15:40'], ('815', 4))),
     sim('816 + 815', row(KZS, KRA, ['13:50'], ('816', 7), lines=['816'], only=['13:50']), row(KRA, KAS, ['14:30'], ('815', 2), starts=True), back(KAS, KZS, None, rt=4)))
card('816', 'Krnov station – bus station – Brantice – Krasov, one bus. The 13:50 comes back as 815 and is on the card of 815.',
     sim('816', row(KZS, KRA, ['15:10', '17:45', '11:55'], ('816', 9), skip=['13:50']), row(KRA, KZS, ['12:30', '15:45', '19:00'], ('816', 8), lay=0)))
card('817', 'Rounds from Krnov by Úvalno and Býkov, one bus (817): at 14:00 and 15:05 out by Úvalno and back by Býkov, at 16:30 the other way round. 817 Úvalno is the 13:05 to Úvalno, K Pochni and back.',
     sim('817', row(KAS, KAS, ['14:00'], ('817', 11), only=['5:40', '8:30', '11:40', '14:00'], last=True), row(KAS, KAS, ['15:05'], ('817', 13), only=['15:05'], last=True),
                row(KAS, KAS, ['16:30'], ('817', 10), only=['4:55', '7:00', '9:20', '16:30'], last=True)),
     sim('817 Úvalno', row(KAS, UVP, ['13:05'], ('817', 9), only=['13:05']), row(UVP, KAS, ['13:25'], ('817', 12), starts=True)))
card('818', 'Krnov – Úvalno – Brumovice – Úblo (818) and two shuttles from Úblo: to Skrochovice, most (818 Skrochovice) and to Neplachovice, škola (818 Neplachovice). 818 goes out by Úvalno, K Pochni, as the 17:40 does. The 15:10 really goes straight and is at Úblo at 15:39; here it '
     'comes about 15:46, so it misses the 15:40 to Skrochovice (next at 19:00).',
     sim('818', row(KAS, UBL, ['15:10', '17:40', '11:05'], ('818', 21), full_rt=True), row(UBL, KAS, ['15:03', '17:40', '19:40'], ('818', 18))),
     sim('818 Skrochovice', row(UBL, SKR, ['14:30', '15:40', '19:00', '11:41'], ('818', 16), notvia=[NEP]), row(SKR, UBL, ['12:00', '14:50', '16:00', '19:20'], ('818', 15), starts=True)),
     sim('818 Neplachovice', row(UBL, NEP, ['12:30', '13:30'], ('818', 12)), row(NEP, UBL, ['13:05', '14:10'], ('818', 11), lay=1)))
card('819', 'Krnov – Brantice – Zátor – Nové Heřminovy – Bruntál, the main line between the two towns. Simplified to every hour from both ends (six real trips to Bruntál, seven back).',
     sim('819', row(KAS, BAS, ['16:00'], ('819', 13), rt=43), row(BAS, KAS, ['12:00'], ('819', 14), rt=47), every=60))
card('822', 'Krnov – Krásné Loučky – Hošťálkovy – Staré Purkartice, one bus. Simplified to every 90 minutes (four real trips out, five back); two trips back really go round by Chomýž, which is on 805.',
     sim('822', row(KAS, SPU, ['14:25'], ('822', 9), rt=30), row(SPU, KAS, ['14:55'], ('822', 12), lay=0, rt=31), every=90))
card('824', 'Krnov – Město Albrechtice – Heřmanovice – Vrbno, zámeček: one round in the afternoon.',
     sim('824', row(KAS, VZ, ['12:05'], ('824', 5)), row(VZ, KAS, ['14:18'], ('824', 4))))
card('831', 'Krnov – Město Albrechtice – Dívčí Hrad – Osoblaha – Slezské Pavlovice every 4 hours (831), the 14:05 to Město Albrechtice and back (831 Město Albrechtice), and the night-shift bus Slezské Pavlovice 19:47 – Krnov, průmyslová zóna, '
     'back at 22:25 (831 zóna). The 12:17 from Slezské Pavlovice is the bus of the 832 from Krnov at 10:30, passengers stay on. The 14:17 Osoblaha – Dolní Povelice is on the card of 833.',
     sim('831', row(KAS, SP, ['14:45'], ('831', 7)), row(SP, KAS, ['16:17'], ('831', 12)), every=240),
     sim('831 Město Albrechtice', row(KAS, MA, ['14:05'], ('831', 3), only=['14:05']), row(MA, KAS, ['14:51'], ('831', 20), starts=True)),
     sim('831 zóna', row(SP, 'Krnov, průmyslová zóna I', ['19:47'], ('831', 14)), back('Krnov, průmyslová zóna I', 'Krnov, průmyslová zóna II', None, rt=1),
                     row('Krnov, průmyslová zóna II', SP, ['22:25'], ('831', next(t['sp'] for t in T['831'] if hm(t['dep']) == '22:25')))))
card('832', 'Krnov – Město Albrechtice – Slezské Rudoltice – Rusín – Osoblaha – Slezské Pavlovice. Simplified to every 2 hours (four real trips out, three back); the trips that end or start at Osoblaha run on from and to Slezské Pavlovice. The way back goes '
     'by Slezské Rudoltice, Víno, as the 14:23 does. The 832 from Krnov at 10:30 runs on as 833 and 831 (Slezské Pavlovice 12:17) without a change.',
     sim('832', row(KAS, SP, ['16:20'], ('832', 9), core_to=OAS, rt=98), row(SP, KAS, ['14:23'], ('832', 14), core_to=MA, rt=93), every=120))
card('833', 'Krnov – Město Albrechtice – Jindřichov – Vysoká – Osoblaha: a few trips a day to different ends, four buses on their real minutes. 833 + 902: the 14:25 to Jindřichov, the school bus on to Osoblaha (15:33 from Jindřichov, škola as 902, from the '
     'station as 833, passengers stay on), 16:44 back to Krnov. 833 + 831: the 12:35 to Osoblaha and on as 831 to Bohušov, Dolní Povelice, passengers stay on; back from Osoblaha at 14:44. 833 Vysoká: the 15:45 and the 18:05. 833 Hlinka: 11:56 and '
     '18:14 Osoblaha – Hlinka – Slezské Pavlovice, back empty; the 11:56 is the bus of the 832 from Krnov at 10:30 and goes on as the 831 at 12:17, passengers stay on. Simplified: the 14:44 and the 15:45 really end at Jindřichov; here they run on.',
     sim('833 + 902', row(KAS, JZS, ['14:25'], ('833', 17), notvia=[OAS, VYB], skip=['12:35', '15:45'], lines=['833']), back(JZS, JSK, ('902', 15)), row(JSK, OAS, ['15:33'], '902o', lines=['902o']), row(OAS, KAS, ['16:44'], ('833', 22), lines=['833'])),
     sim('833 + 831', row(KAS, DPO, ['12:35'], '833o', lines=['833o']), back(DPO, OAS, None, rt=11), row(OAS, KAS, ['14:44'], ('833', 22), core_to=JZS, skip=['16:44'], rt=72, lay=0)),
     sim('833 Vysoká', row(KAS, VYB, ['15:45', '18:05'], ('833', 23), core_to=JZS, notvia=[OAS], skip=['12:35', '14:25']), row(VYB, KAS, ['16:40', '19:07'], ('833', 24), starts=True)),
     sim('833 Hlinka', row(OAS, SP, ['11:56', '18:14'], '833h', lines=['833h', '833i']), back(SP, OAS, ('831', 12))))
card('901', 'Krnov – Město Albrechtice – Holčovice – Heřmanovice – Zlaté Hory every 2 hours (901), on the real 15:44, 17:44 and 19:44 from Zlaté Hory, and the 13:24 Město Albrechtice – Holčovice and back (901 Holčovice). Simplified: the 13:45, 15:05 and 17:15 '
     'from Krnov are bent onto every 2 hours.',
     sim('901', row(KAS, ZH, ['15:05'], ('901', 59), rt=77), row(ZH, KAS, ['15:44'], ('901', 60), rt=72), every=120),
     sim('901 Holčovice', row(MA, HOL, ['13:24'], ('901', 73), starts=True), row(HOL, MA, ['13:59'], ('901', 76), notvia=[KAS])))
card('902', 'Jindřichov – Petrovice (902) and one trip on to Zlaté Hory and back (902 Zlaté Hory). The school trip Jindřichov, škola 15:33 runs on as 833 and is on the card of 833.',
     sim('902', row(JZS, PET, ['15:41', '17:46', '11:41'], ('902', 15), notvia=[ZH]), row(PET, JZS, ['12:06', '16:06', '18:06'], ('902', 20), notvia=[ZH])),
     sim('902 Zlaté Hory', row(JZS, ZH, ['13:21'], ('902', 11)), row(ZH, JZS, ['14:36'], ('902', 16))))
# ================================================================ Bruntálsko
card('861', 'Bruntál, KARLA – station – Světlá Hora – Vrbno – Karlova Studánka, Hvězda every hour. Simplified: six real trips each way, on the hour pattern of the afternoon (station 15:40, 16:40; Hvězda 14:50, 15:50, 16:50). All trips run the whole way; in reality '
     'most start and end at the station, and one round turns at Vrbno, rozcestí Ludvíkov.',
     sim('861', row(KAR, HV, ['15:40'], ('861', 19), knot=BZS, core_to=RL, rt=71), row(HV, KAR, ['14:50'], ('861', 16), core_to=BZS, rt=71), every=60))
card('862', 'Bruntál station – Rudná – Malá Morávka – Karlova Studánka (862), simplified to every 90 minutes (five real trips each way), and one round to Malá Morávka, Karlov on its real minutes (862 Karlov).',
     sim('862', row(BZS, KSD, ['15:15'], ('862', 21), rt=39), row(KSD, BZS, ['16:03'], ('862', 18), rt=40), every=90),
     sim('862 Karlov', row(BZS, KRG, ['14:05'], ('862', 19), notvia=[KSD]), row(KRG, BZS, ['14:40'], ('862', 16), lay=1, starts=True)))
card('863', 'Bruntál bus station – Široká Niva – Karlovice – Vrbno – Karlova Studánka, Hvězda. Simplified to every 90 minutes, all trips the whole way (five real trips out, six back). In reality three trips from Bruntál end at Vrbno, rozcestí Ludvíkov and four '
     'back start there, and the 13:15 from Hvězda ends at Vrbno.',
     sim('863', row(BAS, HV, ['18:25'], ('863', 15), core_to=RL, rt=64), row(HV, BAS, ['12:35'], ('863', 22), knot=RL, rt=68), every=90))
card('865', 'Bruntál – Světlá Hora – Andělská Hora and Dětřichovice (865) and the round of Suchá Rudná, Stará Voda and Podlesí (866), three buses on their real minutes. 865 + 866: Andělská Hora 13:10 to Dětřichovice, from Světlá Hora on as 866 round by Podlesí to '
     'Andělská Hora, then 14:15 as 865 and 866 the same round to Bruntál (passengers stay on at Světlá Hora both times), and the 11:50 back to Andělská Hora. 865: the 13:50 to Andělská Hora and straight back. 865 + 866 Dětřichovice: the 15:05 to '
     'Dětřichovice and Světlá Hora, 15:50 as 866 round to Andělská Hora, 16:55 to Bruntál.',
     sim('865 + 866', row(AH, AH, ['13:10'], stops=trip('865a')[0], lines=['865a'], rt=56), row(AH, BZS, ['14:15'], '865b', lines=['865b']), row(BZS, AH, ['11:50'], ('865', 5), lines=['865'], notvia=[DT], skip=['13:50'])),
     sim('865', row(BZS, AH, ['13:50'], ('865', 9), notvia=[DT], skip=['11:50']), row(AH, BZS, ['14:15'], ('865', 12), notvia=[DT], skip=['16:55'])),
     sim('865 + 866 Dětřichovice', row(BZS, DT, ['15:05'], ('865', 11), lines=['865']), row(DT, SH, ['15:37'], ('865', 14), lines=['865'], notvia=[AH, BZS]),
                                   row(SH, AH, ['15:50'], stops=trip(('866', 11))[0], only=['15:50'], rt=25, lines=['866']), row(AH, BZS, ['16:55'], ('865', 16), lines=['865'], notvia=[DT], skip=['14:15'])))
card('866', 'Andělská Hora – Suchá Rudná – Stará Voda and back at midday (866 Stará Voda). The other trips of 866 run on from 865 or back to it and are on the card of 865.',
     sim('866 Stará Voda', row(AH, SV, ['12:20'], ('866', 12)), row(SV, AH, ['12:40'], ('866', 7), starts=True)))
card('872', 'Bruntál – Milotice nad Opavou, two rounds in the afternoon, one bus.',
     sim('872', row(BAS, MIL, ['13:50', '15:15'], ('872', 7)), row(MIL, BAS, ['14:10', '15:35'], ('872', 10), core_to=BZS, lay=1)))
card('873', 'Bruntál – Václavov, dolní: two rounds, one bus. The 12:35 really turns at Václavov, střed at 12:52; here it runs to the end and passes střed on the way back at 13:03.',
     sim('873', row(BZS, VAD, ['12:35', '13:38'], ('873', 15), core_to=VAS), row(VAD, BZS, ['12:54', '14:05'], ('873', 22))))
card('874', 'Around Horní Benešov, two buses on their real minutes. 874: the school round at 12:45 by the villages to Horní Benešov, pod městem; the 14:31 round the same villages and on to Bruntál; the 17:13 from Bruntál by Horní Benešov to Svobodné Heřmanice and '
     'back. 874 Životice: the 14:22 from pod městem to Svobodné Heřmanice, then the 15:10 from Horní Benešov to Horní Životice and back (on to pod městem, 3 minutes past the real end).',
     sim('874', row(HB, HBM, ['12:45'], ('874', 16), only=['12:45']), back(HBM, HB, None, rt=3), row(HB, BAS, ['14:31'], ('874', 20), only=['14:31', '7:15']), row(BAS, HB, ['17:13'], '874b', lines=['874b'], last=True, rt=60)),
     sim('874 Životice', row(HBM, SVR, ['14:22'], stops=trip(('874', 17))[0], rt=21, starts=True), back(SVR, HB, None, rt=18), row(HB, HZI, ['15:10'], ('874', 19), only=['3:55', '15:10']),
                         row(HZI, HBM, ['15:44'], stops=path(('874', 22), HZI, HB) + [HBM], core_to=HB, starts=True, rt=27)))
card('885', 'Bruntál – Malá Morávka – Karlova Studánka – Ovčárna and back (885), and the 14:40 from Bruntál whose bus goes back from Ovčárna at 15:30 through Bruntál to Krnov, then empty to Bruntál (885 Krnov).',
     sim('885', row(BZS, OVC, ['16:40', '11:40'], ('885', 11), notvia=[KAS], skip=['14:40']), row(OVC, BZS, ['13:30', '17:30'], ('885', 8), notvia=[KAS])),
     sim('885 Krnov', row(BZS, OVC, ['14:40'], ('885', 9), notvia=[KAS], only=['14:40']), row(OVC, KAS, ['15:30'], ('885', 10)), back(KAS, BZS, ('885', 10), rev=True)))
card('891', 'Malá Morávka, Ovčárna – Karlova Studánka, Hvězda – dolní parkoviště every hour on the real minutes (891), and the 17:30 to Malá Morávka, pila (891 pila), back on the minutes of the 8:32 from pila. The other trip to pila, at 16:30, is not typed: '
     'the way back takes 43 minutes, so one bus cannot do both.',
     sim('891', row(OVC, KSD, ['15:30'], ('891', 18), notvia=[MMP]), row(KSD, OVC, ['15:50'], ('891', 33), starts=True), every=60),
     sim('891 pila', row(OVC, MMP, ['17:30'], ('891', 20), only=['17:30']), row(MMP, OVC, ['8:32'], ('891', 5), only=['8:32'])))
card('907', 'Vrbno – Mnichov – Heřmanovice – Zlaté Hory, three rounds in the afternoon, one bus (907), and one evening round to Mnichov (907 Mnichov). They run on the diversion timetable, valid to 11 Dec 2027: rozcestí Ludvíkov is out, and in the afternoon really only the 12:50 stops at Železná, rozcestí; here all three on the way out do.',
     sim('907', row(VZS, ZH, ['12:50', '15:15', '17:30'], ('907', 13)), row(ZH, VZS, ['14:25', '16:30', '18:20'], ('907', 20))),
     sim('907 Mnichov', row(VZS, MNI, ['19:50'], ('907', 31), notvia=[ZH]), row(MNI, VZS, ['20:05'], ('907', 32), lay=0, starts=True)))
# ================================================================ Rýmařovsko
card('876', 'Rýmařov – Břidličná – Ryžoviště: one round at midday (Rýmařov 11:55, Ryžoviště 12:44).',
     sim('876', row(RAS, RYZ, ['11:55'], ('876', 5)), row(RYZ, RAS, ['12:44'], ('876', 8))))
card('877', 'Rýmařov – Břidličná – Bruntál station – KARLA every hour (877), and the shift bus from Kovohutě Břidličná at 14:31 to Rýmařov, back empty (877 Kovohutě). Simplified: seven real trips to Bruntál and six back, from Rýmařov mostly at :40, from Bruntál '
     'station mostly at :20; all run on to KARLA, in reality one each way does. The 14:00 from Rýmařov really goes round by Malá Štáhle, restaurace, which 920 (Opavsko page) serves both ways.',
     sim('877', row(RAS, KAR, ['12:40'], ('877', 13), core_to=BZS, rt=55), row(KAR, RAS, ['13:20'], ('877', 18), knot=BZS, rt=54), every=60),
     sim('877 Kovohutě', row(BRK, RAS, ['14:31'], ('877', 16), starts=True), back(RAS, BRK, ('877', 19))))
card('878', 'Rýmařov – Malá Morávka – Karlov, three rounds, one bus. The evening round (18:05, back 19:35) really turns at Malá Morávka, zastávka, 10 minutes before Karlov.',
     sim('878', row(RAS, KRG, ['14:10', '15:30', '18:05'], ('878', 9), core_to=MMZ), row(KRG, RAS, ['15:05', '16:20', '19:35'], ('878', 8), knot=MMZ)))
card('879', 'Rýmařov – Dolní Moravice – Nová Ves, two rounds, one bus.',
     sim('879', row(RAS, NVE, ['12:00', '13:50'], ('879', 5)), row(NVE, RAS, ['12:30', '14:20'], ('879', 6))))
card('880', 'Rýmařov station – bus station – Stará Ves, Anenská Huť, one bus. Simplified to every hour (six real trips out, five back); in reality most trips start at the bus station, and the evening ones turn at Stará Ves, škola.',
     sim('880', row(RZS, SVA, ['15:15'], ('880', 19), knot=RAS, core_to=SVS, rt=20), row(SVA, RZS, ['15:35'], ('880', next(t['sp'] for t in T['880'] if hm(t['dep']) == '10:03')), core_to=RAS, rt=18), every=60))
card('909', 'Bruntál – Razová – Bílčice – Dvorce – Moravský Beroun station, simplified to every 90 minutes (909), and the trips to Leskovec, rozcestí Bohdanovice on their real minutes (909 Leskovec). The trips that turn at Dvorce and the short round Moravský Beroun – '
     'Bílčice count as departures of 909; most trips really turn at the square, 5 minutes before the station.',
     sim('909', row(BZS, MBZ, ['13:45'], stops=path(('909', 23), BZS, MBN) + path(('909', next(t['sp'] for t in T['909'] if hm(t['dep']) == '22:25')), MBN, MBZ)[1:], core_to=DVO, rt=71),
                row(MBZ, BZS, ['17:15'], stops=path(('909', 18), MBZ, MBN) + path(('909', 16), MBN, BZS)[1:], knot=MBN, core_to=BIL, rt=59), every=90),
     sim('909 Leskovec', row(BZS, LBO, ['12:25', '15:10', '18:35'], ('909', 25)), row(LBO, BZS, ['12:50', '15:43', '19:05'], ('909', 14))))
card('910', 'Bruntál – Valšov – Roudno – Dvorce – Moravský Beroun station. Simplified to every 80 minutes, six trips each way as in reality: the short trips to and from Dvorce and the one to Moravskoslezský Kočov count as its departures. Both ways through Moravskoslezský Kočov, as three of the six real buses back do. Most trips really turn at the square, '
     '5 minutes before the station.',
     sim('910', row(BZS, MBZ, ['15:23'], ('910', 19), core_to=MBN, rt=66), row(MBZ, BZS, ['15:43'], ('910', 12), knot=MBN, rt=63), every=80))
card('911', 'Bruntál – Lomnice – Dětřichov – Moravský Beroun, Granitol every 4 hours, one bus (911), and one round from Bruntál, Seliko to Dětřichov, škola and back to the station (911 Dětřichov).',
     sim('911', row(BZS, GRA, ['12:58'], ('911', 7)), row(GRA, BZS, ['14:15'], ('911', 10)), every=240),
     sim('911 Dětřichov', row(SEL, DSK, ['14:45'], ('911', 11)), row(DSK, BZS, ['15:15'], ('911', 12), starts=True), back(BZS, SEL, ('909', 15) if False else ('865', 9))))
card('912', 'Rýmařov – Jiříkov – Dlouhá Loučka – Šternberk, one round in the afternoon (912), and one round to Jiříkov (912 Jiříkov).',
     sim('912', row(RAS, STE, ['13:40'], ('912', 5)), row(STE, RAS, ['15:25'], ('912', 6))),
     sim('912 Jiříkov', row(RAS, JIK, ['16:26'], ('912', 7), notvia=[STE], only=['16:26']), row(JIK, RAS, ['17:02'], ('912', 8), starts=True)))
card('913', 'Krnov – Horní Benešov – Šternberk – Olomouc: one return a day, Krnov 5:55 and Olomouc 14:10, both typed as they run, two buses (one bus cannot be back in time every 8 hours).',
     sim('913', row(KAS, OLO, ['5:55'], ('913', 1)), row(OLO, KAS, ['14:10'], ('913', 2))))
card('914', 'Bruntál – Lomnice – Dětřichov – Šternberk – Olomouc: one return a day, Bruntál 6:35 and Olomouc 11:50.',
     sim('914', row(BZS, OLO, ['6:35'], ('914', 1)), row(OLO, BZS, ['11:50'], ('914', 2))))
card('921', 'Rýmařov – Břidličná – Huzová – Šternberk – Olomouc, one return in the afternoon (921), and the shift bus Břidličná, Kovohutě – Huzová, two rounds (921 Huzová).',
     sim('921', row(RAS, OLO, ['12:25'], ('921', 59)), row(OLO, RAS, ['16:55'], ('921', 64))),
     sim('921 Huzová', row(BRK, HUZ, ['14:28', '16:10'], ('921', 61), knot=BRA, notvia=[OLO]), row(HUZ, BRA, ['14:55', '16:30'], ('921', 60), core_to=RYZ, lay=0, starts=True), back(BRA, BRK, ('877', 19))))
card('922', 'Rýmařov station – bus station – Horní Město – Tvrdkov – Ruda, four rounds with one bus (922; the first is the 11:20 from the bus station), one trip on to Uničov and back (922 Uničov) and one short round to Horní Město (922 Horní Město). 922 starts and ends at '
     'Rýmařov station, 5 min before the bus station, as the 13:50 and the 15:45 do.',
     sim('922', row(RZS, RUD, ['11:20', '13:55', '15:50', '17:25'], ('922', 65), knot=RAS, notvia=[UNI]), row(RUD, RZS, ['11:53', '14:20', '16:20', '17:50'], ('922', 80), core_to=RAS, starts=True)),
     sim('922 Uničov', row(RAS, UNI, ['12:30'], ('922', 63)), row(UNI, RZS, ['15:09'], ('922', 74), core_to=RAS), back(RZS, RAS, ('880', 19), rt=5)),
     sim('922 Horní Město', row(RAS, HMK, ['14:30'], ('922', 67), notvia=[RUD, 'Tvrdkov, kostel']), row(HMK, RAS, ['14:50'], ('922', 70), starts=True)))
# ================================================================ coach
card('152', 'Coach Krnov – Bruntál – Šternberk – Olomouc – Brno (Zdeněk Jelínek), two coaches. It runs on Mondays, Thursdays and Fridays, Krnov 5:50 and back from Brno 13:30, as typed; on Sundays Krnov 15:40 and Brno 19:30. Not on the other days.',
     sim('152', row('Krnov, Opavská sídliště', 'Brno, ÚAN Zvonařka', ['5:50'], ('152', 1)), row('Brno, ÚAN Zvonařka', 'Krnov, Opavská sídliště', ['13:30'], ('152', 2))))

c['cycle_lay'] = 2
c['cross_trips'] = {n: 'data/derived/joined.json' for n in JT}
c['lines'] = L
# cards changed after they were published (version 5, 28 Dec 2026): old -> new, for the owner who may have built them (the page is not in the register of built lines)
c['changed'] = {
 '907': 'stop in on the way to Zlaté Hory: <b>Vrbno p.Prad., Železná, rozcestí</b>, between Dřevokombinát and Mnichov, Rákosí. The values stay.',
 '910': 'Moravský Beroun, železniční stanice: every 80, Offset 2 → <b>77</b> (five minutes earlier). Stops in on the way to Bruntál: <b>Moravskoslezský Kočov, viadukt – točna – střed – restaurace – řadovka – zastávka – Bruntál, restaurace Sport</b>, between Valšov, železniční stanice and Bruntál, autobusová stanice. Bruntál stays at 62.',
 '922': 'a fourth round with the same bus. Rýmařov, železniční stanice: every 480, Offset 19, also at 289, 404 → also at <b>134</b>, 289, 404. Tvrdkov, Ruda, restaurace: Offset 49, also at 319, 439 → also at <b>172</b>, 319, 439.'}
c['unmodelled'] = {
 '803': 'Krnov town line průmyslová zóna – nemocnice – station – Albert: four trips a day (4:40, 6:37, 21:29, 22:08), none between 12:00 and 20:00. Its stops are on 801 and 802.',
 '806': 'No timetable from 13 Dec 2026: Krnov renumbered its town lines. Its Cvilín end is on 802, its trips to the state border on 801 (801 CLO).',
 '151': 'Coach Karlova Studánka – Rýmařov – Olomouc – Brno: no timetable from 13 Dec 2026.'}
c['other_page'] = {'260': 'Opavsko', '920': 'Opavsko'}
c['owner_checks'] = [
 ('832', 'Slezské Rudoltice, Koberno has two buses a day (6:02 and 8:21) and none here; the narrow-gauge train stops there.', 'the bus of 833 Hlinka also runs 832 by Koberno, one bus as now: every 480, Osoblaha Offset 429 to Slezské Rudoltice, náměstí and Slezské Rudoltice Offset 296 to Osoblaha, with an empty run back after the first and one out before the second.'),
 ('817', 'the round of 11:40 from Krnov by Býkov and Úvalno is not typed, because it leaves before 12:00.', 'a fourth row on 817, Krnov, autobusová stanice Offset 159, with the stops of the 14:00; one bus as now.')]
# real trips 12:00-20:00 that get no typed departure of their own (scripts/check_trips.py), where more than "the next bus is near" is to say
c['no_slot_why'] = {
 '885/6': '891 leaves Ovčárna at the same minute, over the same road',
 '885/7': '891 leaves Karlova Studánka, dolní parkoviště at 12:50 and 13:50 and passes Hvězda about 10 minutes later',
 '851/15': 'the 851 bus is on its round from the station then, and that round does not stop at nový hřbitov. The 12:50 from the station does',
 '910/26': '910 passes there on its way back, and 877 stops there every hour',
 '891/32': 'one bus cannot do both this and the 17:30. 891 leaves at the same minute as far as dolní parkoviště; 862 goes on to Malá Morávka',
 '901/60': 'the 901 slots at Zlaté Hory are 11:44 and 13:44; the 11:44 is the real 12:17 from Holčovice'}
# typed departures with no real trip of their own: what they are
c['spare_why'] = {'909 Leskovec|15:43': 'the way back of the 15:10, no real trip', '833 Vysoká|16:40': 'the way back of the 15:45, no real trip', '891|17:30': 'the real 17:30 goes on to Malá Morávka: 891 pila'}
# ruling of 22 Dec: a stop keeps a line each way it is served 13:00-19:00; what is left thinner is named (from the ONE WAY list of check_trips)
def thin(line, stops, text): c['thin_stops'].append(dict(line=line, stops=stops, text=text))
c['thin_stops'] = []
thin('818', ['Úvalno, Kulturní dům'], 'Úvalno, Kulturní dům towards Brumovice: one real bus (818, 15:22), none here: 818 goes out by Úvalno, K Pochni, whose stops have no other bus that way. 250 (Opavsko page, Krnov 18:25) stops at Kulturní dům.')
thin('877', ['Malá Štáhle, restaurace'], 'Malá Štáhle, restaurace on 877: one real bus towards Bruntál (14:16), none here. 920 (Opavsko page) stops there both ways, every 90 minutes.')
thin('862', ['Malá Morávka, Karlov, SPD', 'Malá Morávka, Karlov, restaurace Praděd', 'Malá Morávka, Karlov, garáž'],
     'Malá Morávka, Karlov on the way from Bruntál to Karlova Studánka: one real bus (862, 16:36), none here. Karlov has 862 Karlov (Bruntál), 878 (Rýmařov) and 891 pila (Karlova Studánka).')
thin('801', ['Krnov, Kostelec, kostel', 'Krnov, Kostelec, Kostelecký vrch', 'Krnov, Kostelec, tělocvična'], 'Krnov, Kostelec on the town line: three real buses (801, 12:10, 14:00 and 19:50), none here. 814 and 819 stop there.')
thin('822', ['Krnov, Chomýž, Blatná', 'Krnov, Chomýž, sportovní areál', 'Krnov, Chomýž, točna'], 'Krnov, Chomýž (Blatná, sportovní areál, točna) on 822: two real buses back (12:45, 16:15), none here. 805 stops there.')
thin('909', ['Mezina, mateřská škola', 'Mezina, kostel'], 'Mezina, kostel and mateřská škola on the long trips of 909: one real bus each way (13:45 out, 15:10 back), none here. 909 Leskovec stops there.')
thin('878', ['Malá Morávka, škola', 'Malá Morávka, Pod Kopřivnou'], 'Malá Morávka, škola and Pod Kopřivnou on 878: one real bus (14:10), none here. 862 stops there.')
thin('851', ['Bruntál, Zeyerova'], 'Bruntál, Zeyerova: one real bus in the afternoon (851, 12:15), none here.')
c['coverage_exceptions'] = {}
c['network_state'] = [['out', '260 and 920', 'their cards are on the Opavsko page.']]
json.dump(c, open(rel('config.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(L), 'cards,', sum(len(x['sim']) for x in L.values()), 'Simutrans lines')
