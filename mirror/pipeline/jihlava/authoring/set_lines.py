"""The line designs of the Jihlava page (trolleybuses A-H and city buses): config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Redesigned 22 Dec 2026 on the timetable of Tue 12 Jan 2027 by the big-city rules (each line at its own busiest two hours of the afternoon, regular afternoon branches typed, both ends at one rate, every
terminus a loop) and the rules of 22 Dec (a card quick to type: plain intervals, one value a row where the trips allow it, no one-bus strings, about the real number of vehicles). The reasoning is in
method-check-2026-12-22.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run. Edit and rerun scripts/run.py --audits."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None
def S(key):
    pool = sorted({s for t in T[CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if s == 'Jihlava, ' + key] or [s for s in pool if key in s]
    assert len(hit) == 1, f'{CUR} {key}: {hit}'
    return hit[0]
def leg(fr, to, at=None, sp=None, **k):
    """one row: from, to, the real minute(s) at `fr` (or knot + knot_at + knot_rt); sp = the real trip whose stops and running time the row has. No minute: the bus leaves on arrival."""
    d = dict(fr=S(fr), to=S(to))
    if sp:
        t = next(t for t in T[CUR] if t['sp'] == sp); i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
        k.setdefault('stops', t['S'][i:j + 1]); k.setdefault('rt', t['times'][j] - t['times'][i])
    if at is not None: d['at'] = at if isinstance(at, list) else [at]
    for x in ('via', 'notvia'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if 'knot_at' in k and not isinstance(k['knot_at'], list): k['knot_at'] = [k['knot_at']]
    if at is None and 'knot_at' not in k: k['untimed'] = True
    d.update(k); return d
def hop(a, b, rt): return dict(fr=a, to=b, stops=[a, b], rt=rt, untimed=True, note='empty, no stops on the way')
def sim(name, every, why, *legs, window=('15:00', '17:00')): return dict(name=name, every=every, legs=list(legs), why=why, window=list(window))
def line(L, core, note, *sims, anchor=None): LINES[L] = dict(core=[S(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

J = 'Jihlava, '
DP, HN, MN, MND, MNH = 'Dopravní podnik', 'Hlavní nádraží', J + 'Masarykovo náměstí', J + 'Masarykovo náměstí dolní', J + 'Masarykovo náměstí horní'
HK, MEN, POL, BOSCH, AD, KAU, CHL, DK = 'Horní Kosov', 'Městské nádraží', 'Poliklinika', 'BOSCH Pávov', 'Antonínův Důl', 'Kaufland', 'Chlumova', 'Dům kultury'
A_, B_, C_, D_, E_, F_, G_, H_ = '765101', '765102', '765104', '765107', '765105', '765108', '765109', '765110'

# ------------------------------------------------------------------------------------------------ trolleybuses
CUR = A_
line(CUR, [DP, MNH, HN],
 'Trolleybus A Dopravní podnik – Masarykovo náměstí – Hlavní nádraží every 15 minutes, the same minutes from 6:42 to 18:42, later every 20. '
 'Not here: runs to and from the depot, which are the short trips Dopravní podnik – Brtnická ulice, those from Dům kultury, Chlumova and Gorkého to Dopravní podnik, and the 15:35, 17:05, 18:20, 18:45 and 18:50 from Hlavní nádraží. '
 'The stop Náměstí Svobody is on no card: only five morning trips of A, G and 10 call there, from 7:27 to 7:47.',
 sim('A', 15, 'Dopravní podnik :12, Hlavní nádraží :10, 13 minutes each way, 3 trolleybuses. Each waits 15 minutes at Hlavní nádraží.', leg(DP, HN, 12, sp=309), leg(HN, DP, 10, sp=198)))

CUR = B_; ND, MOT = 'Na Dolech', 'Motorpal hala'
line(CUR, [HN, 'Březinova', MNH, ND, MOT],
 'Trolleybus B Hlavní nádraží – Březinova – Masarykovo náměstí – Nemocnice – Na Dolech every 15 minutes, the same minutes from 6:04 to 18:34. In the afternoon some go two stops on to Motorpal hala: from Hlavní nádraží 13:04, 13:34, 15:04, 17:19 and 18:34, back 13:46, 14:16, 15:46 and 18:01. '
 'Here every second one does; the trolleybuses wait at that end anyway, so it takes no more of them. One more runs from Na Dolech at 15:15.',
 sim('B', 30, 'One line with Hlavní nádraží twice in its schedule: from there at :04 to Motorpal hala, back from Motorpal hala at :16, then at :19 to Na Dolech, back from Na Dolech at :04. 31 minutes each way to Motorpal hala, 29 out and 28 back to Na Dolech, 5 trolleybuses.',
     leg(HN, MOT, 4, sp=155, core_to=ND), leg(MOT, HN, knot=ND, knot_at=[19, 49], knot_rt=3, sp=170), leg(HN, ND, 19, sp=159), leg(ND, HN, 4, sp=158)))

CUR = C_
line(CUR, [HK, MNH, 'Březinova', MEN],
 'Trolleybus C Horní Kosov – Masarykovo náměstí – Březinova – Městské nádraží every 15 minutes, the same minutes from 8:00 to 17:45. One more goes from Horní Kosov to Masarykovo náměstí horní at 13:40.',
 sim('C', 15, 'Horní Kosov :00, Městské nádraží :09, 27 minutes out and 26 back, 5 trolleybuses.', leg(HK, MEN, 0, sp=158), leg(MEN, HK, 9, sp=155)))

CUR = D_; BK = 'Březinova konečná'
line(CUR, [POL, MNH, 'Demlova', HN, BK],
 'Trolleybus D from Poliklinika by Dvořákova and Masarykovo náměstí to Březinova. From 12:27 to 15:00 it goes on to Hlavní nádraží every 30 minutes. From 8:00 to noon and after 15:00 it goes to Březinova konečná instead, in the afternoon about every hour (from Poliklinika 14:57, 15:57, 16:57, 17:42 and 18:27, back 15:37, 16:37, 17:22 and 18:07). '
 'Here one an hour goes to each end, so together they leave Poliklinika every 30 minutes. Březinova konečná has no other line by day.',
 sim('D', 60, 'Poliklinika :27, Hlavní nádraží :00, 24 minutes out and 27 back, 1 trolleybus. At Poliklinika it leaves in the minute it comes in, as the real one does.',
     leg(POL, HN, 27, sp=34, lay=0, core_to='Březinova'), leg(HN, POL, knot='Demlova', knot_at=8, knot_rt=8, sp=39), window=('13:00', '15:00')),
 sim('D Březinova konečná', 60, 'Poliklinika :57, Březinova konečná :37, 19 minutes out and 20 back, 1 trolleybus. At Poliklinika it leaves in the minute it comes in, as the real one does.',
     leg(POL, BK, 57, sp=44, lay=0, core_to='Březinova'), leg(BK, POL, knot='Demlova', knot_at=38, knot_rt=1, sp=45)))

CUR = E_; VR = 'V Ráji'
line(CUR, [VR, MNH, MEN, KAU, MOT],
 'Trolleybus E V Ráji – Masarykovo náměstí – Městské nádraží – Motorpal hala every 30 minutes, the same minutes from 8:45 to 12:45 and from 14:45 to 18:15. Sometimes bus 4 leaves V Ráji in its place (13:43, 14:15, 15:45, 17:45 and 18:45); then E starts in the centre (15:54 from Masarykovo náměstí horní, 17:50 from Brtnická ulice), and the 16:15 and the 18:15 from Motorpal hala end at Dům kultury. '
 'Here it is so every hour: V Ráji has E at :15 and 4 at :45, and every second E runs only between the centre and Motorpal hala. '
 'Not here: short trips for the shift change at Motorpal. Trolleybuses of G run as E from Chlumova 13:27, 14:07 and 14:27 and back from Motorpal hala 13:47, 14:27 and 14:47; others are 13:32 from Brtnická ulice, 13:49 from U Soudu, 14:12 from Motorpal hala to Masarykovo náměstí horní and 14:15 to Královský vršek.',
 sim('E', 60, 'V Ráji :15, Motorpal hala :45, 20 minutes out and 18 back, 1 trolleybus.', leg(VR, MOT, knot=MNH, knot_at=23, knot_rt=8, sp=103), leg(MOT, VR, 45, sp=96, core_to=DK)),
 sim('E Masarykovo náměstí', 60, 'Masarykovo náměstí horní :54, Motorpal hala :15, 11 minutes each way, 1 trolleybus. With E one leaves the centre and Motorpal hala about every 30 minutes.', leg(MNH, MOT, 54, sp=105), leg(MOT, MNH, 15, sp=80, core_to=DK)), anchor='16:00')

CUR = F_; PU = 'Purmerendská'
line(CUR, [DP, MNH, PU],
 'Trolleybus F Dopravní podnik – Masarykovo náměstí – Nemocnice – Purmerendská every 30 minutes, the same minutes from 12:05 to 17:27, later about every hour. Two more run in the afternoon: 13:25 from Dopravní podnik and 17:07 from Purmerendská.',
 sim('F', 30, 'Dopravní podnik :05, Purmerendská :28, 22 minutes out and 20 back, 2 trolleybuses. The real ones leave Purmerendská at :27, in the minute they come in; here they have one minute.', leg(DP, PU, 5, sp=49), leg(PU, DP, 28, sp=42)))

CUR = G_; ZB, FIB = 'Zadní Bedřichov', 'Fibichova'
line(CUR, [HK, FIB, MNH, KAU, ZB, AD],
 'Trolleybus G Horní Kosov – Masarykovo náměstí – Kaufland – Pávov – Antonínův Důl every 20 minutes until 17:00, a few minutes later in the evening. From 13:12 to 16:29 more run between them on the part from Horní Kosov to Kaufland, so one leaves Horní Kosov about every 10 minutes; here all day. '
 'Three of them really run on as E to Motorpal hala for the shift change there: from Horní Kosov 13:12, 13:52 and 14:12, back from Motorpal hala 13:47, 14:27 and 14:47. Here they turn at Kaufland too. '
 'By BOSCH Pávov go the 13:22, 15:02, 16:42 and 18:43 from Horní Kosov and the 15:00, 15:20 and 17:01 from Antonínův Důl; a second 13:22, the 13:32, the 13:42 and the 17:23 from Horní Kosov end there, and the 13:16, 14:11 and 18:10 to Horní Kosov start there. Here all G go straight on; H and 12 call at BOSCH Pávov, and 12 goes from there to Masarykovo náměstí. '
 'The 13:02 from Horní Kosov and the 14:05 from Antonínův Důl go by Střítež, JIPOCAR, which 12 serves. '
 'Not here: more trolleybuses for the shift change at BOSCH Pávov (12:54, 13:07 and 13:36 from Brtnická ulice, 14:08 and 14:18 back), and 12:57 and 13:17 from Masarykovo náměstí dolní to Horní Kosov.',
 sim('G', 20, 'Horní Kosov :02, Antonínův Důl :03, 37 minutes out and 36 back, 4 trolleybuses.', leg(HK, AD, 2, sp=169), leg(AD, HK, 3, sp=158)),
 sim('G Kaufland', 20, 'Horní Kosov :12, Kaufland :12, 17 minutes each way, 2 trolleybuses.',
     leg(HK, KAU, 12, sp=167, core_to=FIB, notvia=[AD, BOSCH]), leg(KAU, HK, 12, sp=144, core_to=CHL, notvia=[AD, BOSCH]), window=('14:00', '16:20')), anchor='16:00')

CUR = H_
line(CUR, [POL, MEN, KAU, ZB, BOSCH],
 'Trolleybus H Poliklinika – Městské nádraží – Kaufland – Bedřichov – BOSCH Pávov every 20 minutes. The two directions go by different streets near Poliklinika: out by U Hřbitova and Dvořákova, back by Na Hliništi. '
 'Some turn at Zadní Bedřichov, one stop earlier (from Poliklinika 14:47, 16:20, 16:40 and 17:59, back 13:01, 15:21, 17:02 and 17:22); here all go to BOSCH Pávov. Around the shift change the 14:20 and the 14:40 leave Poliklinika 7 minutes later, and the 13:40 ends at U Soudu.',
 sim('H', 20, 'Poliklinika :00, BOSCH Pávov :18, 24 minutes out and 22 back, 3 trolleybuses. At Poliklinika they leave in the minute they come in, as the real ones do.',
     leg(POL, BOSCH, 0, sp=171, core_to=ZB, lay=0), leg(BOSCH, POL, knot=ZB, knot_at=[1, 21, 41], knot_rt=3, sp=181)), anchor='16:00')

# ------------------------------------------------------------------------------------------------ buses
CUR = '765002'; ZBO, SM, VB, MB, HEL = 'Zborná', 'Smrčenská', 'Velký Beranov, Obec', 'Malý Beranov', J + 'Helenín'; L12 = '765012'
line(CUR, [ZBO, SM, KAU, MN, MNH, HEL, MB, VB],
 'Bus 2 comes from Zborná every hour and from Smrčenská every hour, through the centre to Helenín, Malý Beranov and Velký Beranov. The Smrčenská buses are typed as they run from 13:50 to 17:17; the 14:50 and the 15:50 really end in the centre. '
 'The Zborná buses end in the east at a different place each time (from Zborná 13:30 Malý Beranov, 14:33 Helenín, 15:30 and 17:30 Velký Beranov, 16:30, 18:13 and 18:58 only the centre); here all end at Malý Beranov, and Velký Beranov has a bus on 2 Smrčenská and one on 12 every hour. '
 'On school days a second bus runs together with the 14:31 to Malý Beranov, the 14:56 from there, the 15:30 from Zborná, the 16:20 and the 17:40 from Velký Beranov and the 16:50 from Smrčenská. From 17:30 on the Zborná buses really run every 45 to 55 minutes. '
 'Not here: from Masarykovo náměstí dolní 13:21 to Velký Beranov, 14:31 and 16:31 to Malý Beranov, 17:07 from Kaufland to Helenín, 15:12 from Helenín to Masarykovo náměstí dolní.',
 sim('2 Smrčenská', 60, 'Smrčenská :50, Velký Beranov :20, 27 minutes out and 30 back, 1 bus. At Smrčenská it leaves in the minute it comes in, as the real one does.',
     leg(SM, VB, 50, sp=98, lay=0, core_to=MNH, notvia=[ZBO]), leg(VB, SM, knot=MN, knot_at=40, knot_rt=20, sp=79, notvia=[ZBO])),
 sim('2 Zborná', 60, 'Zborná :30, Malý Beranov :59, 27 minutes out and 29 back, 1 bus with 2 minutes at each end.',
     leg(ZBO, MB, 30, sp=70, core_to=KAU), leg(MB, ZBO, knot=MN, knot_at=11, knot_rt=12, sp=73)))

CUR = L12; JIP = 'Střítež, JIPOCAR'
line(CUR, [VB, MN, MNH, KAU, JIP, AD],
 'Bus 12 Velký Beranov – Malý Beranov – Masarykovo náměstí – Bedřichov – Pávov – Střítež, JIPOCAR – Antonínův Důl. It runs around the shift changes: from Velký Beranov 13:00, 13:44 and 16:54, from Masarykovo náměstí 15:10, from Malý Beranov 17:08; '
 'from Antonínův Důl 14:15, 14:49, 15:35, 18:05, 18:07 and 18:37. Two buses run together at 13:44 and at 14:49. Here one runs every hour, as from 13:00 to 15:00, and calls at BOSCH Pávov both ways, as the 13:00, 16:54 and 17:08 out and the 15:35 back. The 13:44, the 15:10 and the 16:54 leave out some of the stops.',
 sim('12', 60, 'Velký Beranov :00, Antonínův Důl :07, 48 minutes out and 45 back, 2 buses.',
     leg(VB, AD, knot=MN, knot_at=20, knot_rt=20, sp=13), leg(AD, VB, 7, sp=18, core_to=MNH), window=('13:00', '15:00')))

CUR = '765004'; HE, HC, HD, GOR = J + 'Heroltice', J + 'Henčov', 'Hruškové Dvory', 'Gorkého'
line(CUR, [VR, MNH, HN, HD, HC, HE],
 'Bus 4 from the centre by Hruškové Dvory to the factories, Henčov and Heroltice, about every 30 minutes each way. The real buses change their road and their end nearly every time: by Hlavní nádraží or by Polenská ulice, by Moravské kovárny or by the Swoboda factories, some from V Ráji. '
 'Here two buses keep one road each. Out both go by Hlavní nádraží, one on by the Swoboda factories to Heroltice, one by Moravské kovárny to Henčov; back both by the Swoboda factories and Hlavní nádraží, as all real ones do from 15:00 to 17:00. '
 'So Na Stráni and V Zahrádkách, where in the afternoon only 4 and 41 stop, have two an hour each way; really line 4 has twelve out and eleven back from 13:00 to 19:00. Polenská ulice has no 4 here, really six each way in that time; the regional buses 180 and 181 stop there both ways, and 41 towards the centre. Moravské kovárny has 180, 181 and 41 towards the centre. '
 'Heroltice has buses from the centre at 13:02, 14:00, 14:51, 16:16, 17:21 and 19:23, back at 13:31, 14:46, 15:16, 16:40, 17:47 and 19:47. Not here: the short trips between 13:16 and 14:23 for the shift change.',
 sim('4 Heroltice', 60, 'Masarykovo náměstí horní :16 by Hlavní nádraží, the Swoboda factories and Henčov, Heroltice :46 by the Swoboda factories and Hlavní nádraží. 28 minutes out and 23 back, 1 bus.',
     leg(MNH, HE, 16, sp=51, core_to=HD), leg(HE, MNH, knot=HD, knot_at=58, knot_rt=12, sp=76, core_to=GOR)),
 sim('4 V Ráji', 60, 'V Ráji :45 by Hlavní nádraží and Moravské kovárny to Henčov, back at :12 by the Swoboda factories and Hlavní nádraží. 24 minutes out and 28 back, 1 bus.',
     leg(VR, HC, knot=MNH, knot_at=53, knot_rt=8, sp=77, core_to=HD), leg(HC, VR, knot=HD, knot_at=22, knot_rt=10, sp=74, core_to=GOR)), anchor='16:00')

CUR = '765007'; PO = 'Popice'
line(CUR, [MND, 'Pístov, náves', J + 'Vysoká', PO],
 'Bus 7 Masarykovo náměstí dolní – Pístov – Vysoká – Popice, from the centre at 12:55, 14:05, 15:15, 16:30 and 18:00, back at 13:15, 14:25, 15:35, 16:55 and 18:25. Pístov, Vysoká and Popice have no other bus.',
 sim('7', 72, 'Masarykovo náměstí dolní 15:17, Popice 15:37, 18 minutes each way, 1 bus.', leg(MND, PO, '15:17', sp=29), leg(PO, MND, '15:37', sp=30)))

CUR = '765008'; HY = 'Hybrálec'
line(CUR, [MN, HK, MOT, HY],
 'Bus 8 Masarykovo náměstí – Horní Kosov – Motorpal hala – Hybrálec, from the centre at 13:10, 14:20, 15:10, 16:15 and 18:35, back at 13:35, 14:45, 15:35, 16:40 and 18:50. It goes out by Škola Rošického and Škola Jarní and comes back straight; the 13:35, the 15:35 and the 18:50 leave out Motorpal hala, and the 18:35 goes straight too. '
 'The regional buses 190 and 260 pass Hybrálec at U lyžaře and at Šipnov.',
 sim('8', 60, 'Masarykovo náměstí :15, Hybrálec :40, 23 minutes out and 19 back, 1 bus.', leg(MN, HY, 15, sp=27), leg(HY, MNH, 40, sp=24, core_to=DK), hop(MNH, MN, 2)))

CUR = '765009'; NC = 'NC AVENTIN'
line(CUR, [MND, NC],
 'Bus 9, a free bus to the shopping centre NC AVENTIN, which has no other line. Typed at its real times, 13:50, 15:40 and 18:10, back 14:03, 15:50 and 18:25; two buses run together at 13:50, and one more comes back at 20:17. On the way out it only picks up, on the way back it only sets down.',
 sim('9', 480, 'Masarykovo náměstí dolní – Žižkova – NC AVENTIN, 9 minutes out and 10 back, 1 bus.', leg(MND, NC, ['13:50', '15:40', '18:10'], sp=15), leg(NC, MND, ['14:03', '15:50', '18:25'], sp=16), window=('13:50', '15:50')))

CUR = '765010'; KO, COL = J + 'Kosov', 'Kosovská Colas'
line(CUR, [MND, COL, KO],
 'Bus 10 Masarykovo náměstí dolní – Kosov about every hour, from the centre at 12:35, 13:38, 14:46, 15:25, 16:20, 17:25, 18:50 and 19:42. The 13:38 and the 14:46 start at Masarykovo náměstí and go round by Březinova. Kosov has no other bus.',
 sim('10', 60, 'Masarykovo náměstí dolní :23, Kosov :35, 10 minutes out and 11 back, 1 bus.', leg(MND, KO, knot=COL, knot_at=26, knot_rt=3, sp=29), leg(KO, MND, 35, sp=30)))

CUR = '765041'; SS, MK = 'Swoboda-Stamping', 'Moravské kovárny'
line(CUR, [DP, 'Fritzova', HN, SS, MK],
 'Bus 41, a shift bus to the Swoboda factories three times a day: from Dopravní podnik 5:02 and 13:02 and from Fibichova 21:07, back from Moravské kovárny 6:10, 14:10 and 22:10. Fritzova has no other town bus. The way out goes by Hlavní nádraží, Na Stráni and V Zahrádkách, the way back by Polenská ulice, where no other town bus is typed. At the factories everyone gets off and the bus goes empty to Moravské kovárny, where the way back starts.',
 sim('41', 480, 'Dopravní podnik 13:02 to Swoboda-Stamping, Moravské kovárny 14:10 back, 34 minutes out and 35 back, 1 bus.', leg(DP, SS, '13:02', sp=7), hop(J + SS, J + MK, 4), leg(MK, DP, '14:10', sp=11), window=('13:00', '15:00')))

c['lines'] = LINES
TT = [L for L, x in lib.load('line_class.json').items() if x.get('traction') == 'T']
c['line_modes'] = {L: 'trolleybus' for L in TT}
c['line_modes_why'] = 'Traction T in the CIS JŘ city-transport export (Linky.txt): these lines run trolleybuses; every other line runs buses.'
c['unmodelled'] = {
 '765031': 'Shift bus Dopravní podnik – Nemocnice – BOSCH Pávov, in the afternoon 13:07, back 14:10 and 14:18. Every stop is on A, B, G or H.',
 '765032': 'Shift bus Dopravní podnik – Březinova – BOSCH Pávov, in the afternoon 13:08, back 14:15, and 14:28 from Královský vršek to Masarykovo náměstí dolní. Every stop is on A, C, E, G or H (Překladiště Pávov, one night trip, on G and 12).',
 '765042': 'Shift bus Dopravní podnik – Březinova – Swoboda factories, in the afternoon 13:14, back 14:10, and 13:47 from Znojemská ulice to Na Helenínské. Every stop is on A, C, E, 4 or 41.',
 '765051': 'School bus Škola Rošického – Škola Jarní, 7:50 and on some days 8:40, back 15:00. Both stops are on 8.',
 '765052': 'School bus Masarykovo náměstí – Škola Jungmannova, 7:30, back 13:40.'}
c['coverage_exceptions'] = {'Jihlava, Škola Jungmannova': 'A school stop with one bus each way on school days (š2).'}
c['owner_checks'] = [
 ['B, F and H', 'Typed as they run while 17. listopadu street is closed, until May 2027 as the town says, or July by the national list of closures. The stop 17. listopadu has no bus until then, so it is on no card.',
  'When the street opens: add 17. listopadu between Vysoká škola polytechnická and Na Hliništi, on B and F both ways and on H towards Poliklinika. In spring 2026, with the stop, B and F had the same running times as here.'],
 ['B', 'Every second one goes on to Motorpal hala, two an hour; really five from 13:00 to 19:00, and four back.', 'All every 15 minutes to Na Dolech, two rows instead of four, also 5 trolleybuses. Motorpal hala then has only E and 8.'],
 ['D', 'One an hour to each end. From 12:27 to 15:00 the real ones go to Hlavní nádraží every 30 minutes, later none does.', 'Hlavní nádraží every 30 minutes and Březinova konečná every hour, 3 trolleybuses instead of 2. Poliklinika then has three an hour, really two.'],
 ['G', 'Between the main ones one turns at Kaufland every 20 minutes, all day; really from 13:12 to 16:12. The three that run on to Motorpal hala for the shift change have no line of their own.', 'One an hour from Horní Kosov at :52 on to Motorpal hala, back from there at :27, and the others at Kaufland: 3 trolleybuses instead of 2 and more rows, for three real trips each way.'],
 ['2 and 12', 'Zborná, Smrčenská and Antonínův Důl once an hour each, 4 buses. Velký Beranov then has one at :00 and one at :20; really 13:00, 13:44, 14:20, 15:20, 15:48, 16:20, 16:54, 17:40 and 18:20. Zborná has no direct bus to Velký Beranov, really two each way from 13:00 to 19:00. 12 runs eight times each way from 12:00 to 20:00, really five and six times.',
  '12 every 120 minutes, 1 bus instead of 2, and 2 Zborná on to Velký Beranov, 2 buses instead of 1. No bus saved, and 12 is then thinner than really from 13:00 to 15:00.'],
 ['4', 'Two lines every hour, 2 buses. The real 14:00 and 14:51 to Heroltice and the 15:16 back have no departure within 15 minutes to that end, and no 4 goes by Polenská ulice.', '4 Heroltice out by Polenská ulice and the Swoboda factories, 25 minutes, also 1 bus. Na Stráni and V Zahrádkách then have one an hour on the way out instead of two.'],
 ['E and 4', 'At V Ráji E leaves at :15 and 4 at :45, two an hour as really. E from V Ráji to Motorpal hala then runs six times from 13:00 to 19:00, really seven times out and eight back.',
  'All E from V Ráji every 30 minutes, two rows instead of four, also 2 trolleybuses, and 4 only from Masarykovo náměstí horní, also 1 bus. V Ráji then has no direct bus to Hruškové Dvory, really four from 13:00 to 19:00.'],
 ['7', 'Every 72 minutes, from 12:55 to 16:30 within 2 minutes of the real buses at Masarykovo náměstí. The 18:00 and the 18:25 back are 19 and 24 minutes off.', 'Every 80 minutes from Masarykovo náměstí dolní 14:00, also 1 bus: 18:00 right, the others 5 to 15 minutes off.'],
 ['8', 'Every hour, from 13:10 to 16:40 within 5 minutes of the real buses. The 18:35 and the 18:50 back are 20 and 10 minutes off.', 'The five real times each way every 480 minutes, also 1 bus.'],
 ['10', 'Every hour, from 15:25 to 17:35 within 5 minutes of the real buses. The 12:35, the 13:38, the 14:46, the 18:50 and the 19:42 are 12 to 27 minutes off.', 'The eight real times each way every 480 minutes, two rows of eight values, also 1 bus.']]
c['network_state'] = [
 ['in', 'Timetables valid on Tuesday 12 Jan 2027', '17. listopadu street is closed; B, F and H are typed as they run meanwhile.'],
 ['out', 'Trolleybus T and line 112', 'Both ended on 31 December 2026. All their stops are on the other lines.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))
