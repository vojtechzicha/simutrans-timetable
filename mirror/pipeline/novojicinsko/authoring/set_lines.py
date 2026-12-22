"""The line designs of the Novojičínsko page: config.json -> lines (every card, every Simutrans line).
Designed by hand on 22 Dec 2026 (timetable of Tue 15 Dec 2026) with bus-schedule-method.md and the joined-lines, simplified-card and
real-frequency rules of 18, 19 and 22 Dec 2026; the reasoning is in method-check-2026-12-22.md. None of these lines is built in the game.
Run by scripts/run.py after 02_timetable (it reads the day's trips).   python3 -X utf8 authoring/set_lines.py

One Simutrans line = one pair of ends, two rows. Four or more trips each way: the plainest interval (30, 40, 60, 80, 90, 120 ...) with at least
the real number of departures 12:00-20:00 and nearest to it, at the minutes most trips keep; short trips on the road count as its departures.
Three or fewer, and shift, factory, school and only-service trips: every 480 with the real departures (Offset + Also at). A run-on the timetable
marks "bez přestupu" (passengers stay on) is one line only if it is regular or one part has no other line; where the bus runs straight on, the
stop of the number change has no time (T). The other run-ons are one sentence on both cards. A slot no real bus keeps is named on the page
(scripts/06_slots.py). `cut` = the words of the card's Simplified sentence on real buses that
run only a part of the road. Helpers: R = a timed row (times at `fr`, 'H:MM@stop' = the time at a later stop, `knot` = all its times are read there;
`road` = the trip whose stops the row lists), T = the next trip of the same bus, straight on, E = an empty run."""
import collections, json, os, re, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
TR = lib.load('trips.json')
for tr in TR.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = collections.OrderedDict(); CUR = None
tmin = lib.tmin
def S(key, L=None):
    pool = sorted({s for t in TR[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    if len(hit) != 1: hit = [s for s in pool if s.endswith(key)] or hit
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(L, fr, to, at):
    """the trip of L that leaves fr at `at` and (if it can) reaches to: (trip, index of fr, index of its last call at to or its end)"""
    m = tmin(at); best = None
    for t in TR[L]:
        for i, s in enumerate(t['S']):
            if s == fr and t['times'][i] % 1440 == m % 1440 and i < len(t['S']) - 1:
                j = [k for k in range(i + 1, len(t['S'])) if t['S'][k] == to]
                r = (t, i, j[-1] if j else len(t['S']) - 1)
                if j: return r
                best = best or r
    assert best, f'{L}: no trip {fr} {at} -> {to}'
    return best
def seg(L, fr, to, at):
    t, i, j = trip(L, fr, to, at); return t['S'][i:j + 1], t['times'][j] - t['times'][i]
def run(L, a, b):
    """minutes from a to b on L (median of the trips that pass both)"""
    d = [t['times'][t['S'].index(b)] - t['times'][t['S'].index(a)] for t in TR[L] if a in t['S'] and b in t['S'] and t['S'].index(a) < t['S'].index(b)]
    return round(statistics.median(d))
def R(fr, to, *at, line=None, also=(), knot=None, upto=None, road=None, stops=None, rt=None, lay=None, knot_rt=None, notvia=None, via=None, say=None):
    L = line or CUR; d = dict(fr=S(fr, L), to=S(to, L)); at = list(at)
    for k, v in enumerate(at):                             # 'H:MM@stop': a trip that starts beyond fr, or passes the stop then
        if isinstance(v, str) and '@' in v: v, z = v.split('@'); at[k] = lib.hm(tmin(v) - run(L, d['fr'], S(z, L)))
    if line or also: d['lines'] = [L, *also]
    if knot: d['knot'] = S(knot, L); d['knot_at'] = at
    else: d['at'] = at
    if knot_rt is not None: d['knot_rt'] = knot_rt
    if upto: d['core_to'] = S(upto, L)
    if road: st, r = seg(L, d['fr'], d['to'], road); assert st[-1] == d['to'], (CUR, fr, to, road, st[-1]); d.update(stops=st, hand=True); rt = rt or (r if d['fr'] == d['to'] or at == [road] else None)
    if stops: d.update(stops=[x if x in ALL else S(x, L) for x in stops], hand=True)
    if rt: d['rt'] = rt
    if lay is not None: d['lay'] = lay
    if say: d['say'] = say                                 # the card's words for a departure that is not at the real minute
    for k, v in (('via', via), ('notvia', notvia)):
        if v: d[k] = [S(x, L) for x in v]
    return d
def T(line, fr, to, road):
    """the bus runs straight on as this trip: no time at its first stop"""
    f, t_ = S(fr, line), S(to, line); st, r = seg(line, f, t_, road); assert st[-1] == t_, (CUR, line, fr, to, road)
    return dict(fr=f, to=t_, lines=[line], untimed=True, stops=st, rt=r, hand=True, note='through', src=road)
ALL = {s for tr in TR.values() for t in tr for s in t['S']}
def E(fr, to, rt):
    assert fr in ALL and to in ALL, (fr, to); return dict(fr=fr, to=to, untimed=True, stops=[fr, to], rt=rt, hand=True, note='empty')
MADE = []                                                  # typed times no trip of the day keeps: named on the page
def sim(name, every, why, *legs, window=None):
    last = [CUR]
    for g in legs:
        if g.get('note') == 'empty': g['lines'] = list(last)          # an empty run keeps the number of the trip before it
        last = g.get('lines', [CUR])
        if g.get('untimed') or every < 480: continue
        at = g.get('knot', g['fr']); D = {t['times'][i] % 480 for l in g.get('lines', [CUR]) for t in TR[l] for i, s in enumerate(t['S'][:-1]) if s == at}
        for v in g.get('knot_at') or g['at']:
            if tmin(v) % 480 not in D: MADE.append((name, at, v))
    return dict(name=name, every=every, legs=list(legs), why=why, window=window or ['12:00', '20:00'])
def line(L, core, note, *sims, cut=None):
    k = []
    for x in core:
        try: k.append(S(x, L))
        except AssertionError: assert x in ALL, (L, 'core', x); k.append(x)
    LINES[L] = dict(core=k, note=note, cut=cut, sim=list(sims))        # cut = how many real buses run only a part of the road

NJ, KAN, FUS, FZS = 'Nový Jičín, autobusové nádraží', 'Kopřivnice, autobusové nádraží', 'Frenštát p.Radh., u škol', 'Frenštát p.Radh., železniční stanice'
SVN, SVM, DUB, HRB = 'Ostrava, Svinov, nádraží', 'Ostrava, Svinov, mosty', 'Ostrava, Dubina', 'Ostrava, Hrabůvka, Poliklinika'
NR, ZB, TYM, CON = 'Ostrava, Mor.Ostrava, Náměstí Republiky', 'Zbyslavice, střed', 'Kopřivnice, Tymphany', 'Frenštát p.Radh., Continental'
BB, BZ, FN, FZ = 'Bílovec, restaurace Beseda', 'Bílovec, železniční stanice', 'Fulnek, náměstí', 'Fulnek, železniční stanice'
SZ, STS, OD, VES = 'Studénka, železniční stanice', 'Studénka, Butovice, STS', 'Odry, autobusová stanice', 'Odry, Veselí, horní konec'
FM, HR, VM, LUB = 'Frýdek-Místek, Frýdek, autobusové nádraží', 'Hranice, autobusová stanice', 'Valašské Meziříčí, autobusová stanice', 'Luboměř, Heltinov'
POH, HOD, MRF, BLA = 'Odry, Pohoř, dolní konec', 'Hodslavice, rod.dům Fr.Palackého', 'Mořkov, rozcestí Frenštát p.Radh.', 'Jeseník n.Odrou, Blahutovice, restaurace'
KOZ, BRU, TRN, TRD = 'Kozlovice, střed', 'Brušperk, střed', 'Trnávka, požární zbrojnice', 'Trnávka, dvorek'
RYC, HOT, LIB, RAZ = 'Hukvaldy, Rychaltice, pod mostem', 'Hukvaldy, hotel', 'Štramberk, Libotín, koupaliště', 'Trojanovice, restaurace Ráztoka'

# ================================================================================================ Bílovecko and Klimkovicko
CUR = '286'; HL, VRA, HRA = 'Hlubočec, točna', 'Vratimov, Kartonážka', 'Hradec n.Moravicí, železniční stanice'
line(CUR, [HRA, HL, 'Velká Polom, střed', SVN, VRA],
 'Ostrava-Svinov – Hrabyně – Hlubočec, and Vratimov – Svinov – Hradec nad Moravicí every four hours.',
 sim('286', 60, '', R(SVN, HL, 49), R(HL, SVN, 48, road='17:58')),
 sim('286 Hradec', 240, '', R(VRA, HRA, '14:13', road='18:13'), R(HRA, VRA, '15:58')))

CUR = '287'; PP = 'Pustá Polom, autobusová stanice'
line(CUR, [PP, 'Kyjovice, has.zbroj.', 'Velká Polom, střed', SVN],
 'Ostrava-Svinov – Velká Polom – Kyjovice – Pustá Polom.',
 sim('287', 60, '', R(SVN, PP, 32), R(PP, SVN, 22)), cut='most of them only to Kyjovice, two stops before Pustá Polom')

CUR = '288'
line(CUR, [ZB, SVN],
 'Two rounds from Ostrava-Svinov to Zbyslavice: 288 by Velká Polom, 679 by Vřesina and Klimkovice, 674 by Poruba and Klimkovice. At Zbyslavice the bus changes its number and goes straight back by another road, and passengers stay on. In reality the 17:20 of 679 and the 19:04 of 671 also run on as 288 (18:05 and 19:45), without a change, and the 12:19 from Zbyslavice goes back as 674 by Poruba.',
 sim('288 + 679', 120, 'Out as 288, back as 679.', R(SVN, ZB, '13:27'), T('679', ZB, SVN, '15:45')),
 sim('674 + 288', 80, 'Out as 674, back as 288.', R(SVN, ZB, '13:24', line='674', road='13:24'), T('288', ZB, SVN, '14:00')))

CUR = '679'; KC = 'Klimkovice, centrum'
line(CUR, [ZB, KC, 'Vřesina, samoobsluha', SVN],
 'Ostrava-Svinov – Vřesina – Klimkovice – Zbyslavice; every two hours one more bus comes back from Zbyslavice as 679, out as 288 (card 288). In reality the 17:20 from Svinov runs on from Zbyslavice as 288 (18:05), without a change. The timetable with the road works, used here, runs to 30 Apr 2027.',
 sim('679', 60, '', R(SVN, ZB, 45), R(ZB, SVN, 35)), cut='half of them only to Klimkovice')

CUR = '628'; JI, SVK = 'Jistebník, železniční stanice', 'Stará Ves n.Ondř., křižovatka'
line(CUR, [BZ, JI, SVK, DUB],
 'Bílovec – Jistebník – Stará Ves – Ostrava, Dubina. In reality the 12:49 of 692 runs on as 628 to Dubina (13:43), and the 14:20 from Jistebník runs on from Bílovec as 629 (14:38), without a change.',
 sim('628', 60, '', R(BZ, DUB, 45), R(DUB, BZ, 49, road='14:44')), cut='half of them only between Bílovec and Jistebník station')

CUR = '629'
line(CUR, [BB, 'Velké Albrechtice, sokolovna', SZ, NJ],
 'Bílovec – Velké Albrechtice – Studénka – Nový Jičín. In reality the 14:38 from Bílovec is the 628 bus from Jistebník (14:20), without a change.',
 sim('629', 90, '', R(BB, NJ, '12:30'), R(NJ, BB, '12:27')), cut='one each way only between Bílovec and Studénka')

CUR = '626'
line(CUR, [BB, STS, SZ, NJ],
 'Bílovec – Studénka – Bartošovice – Nový Jičín, past the main gate of the Vagónka works at Studénka, where three real 626 buses stop between 13:16 and 14:40.',
 sim('626', 90, '', R(BB, NJ, '13:06', stops=seg('626', BB, STS, '17:36')[0][:-1] + seg('626', STS, NJ, '13:08')[0]), R(NJ, BB, '12:38', stops=seg('626', NJ, BZ, '14:05')[0] + [BB])), cut='two of them only from Bílovec to Studénka station')

CUR = '611'; SB = 'Studénka, železniční stanice, bílovecké nást.'
line(CUR, [STS, 'Studénka, Dělnický dům', SB],
 'Studénka town line: Butovice – Dělnický dům – station. The bus runs straight through at Butovice, as in reality.',
 sim('611', 60, '', R(STS, SB, 35, road='12:10', lay=0), R(SB, STS, 13, road='14:08')))

CUR = '613'
line(CUR, [FN, 'Pustějov, pošta', SZ],
 'Fulnek – Pustějov – Studénka, towards Studénka by Jílovec, which has no other line.',
 sim('613', 90, '', R(FN, SZ, '15:58', road='13:20'), R(SZ, FN, '15:08', road='14:01')))

CUR = '673'; BRZ = 'Březová, škola'
line(CUR, [BRZ, 'Fulnek, Lukavec, rozcestí', BZ, KC, SVN],
 'Ostrava-Svinov – Klimkovice – Bílovec – Březová. In reality the 18:06 from Fulnek to Ostrava is the 691 bus from Veselí (17:35), without a change. The timetable with the road works, used here, runs to 28 Feb 2027.',
 sim('673', 90, '', R(SVN, BRZ, '12:29'), R(BRZ, SVN, '12:26')))

CUR = '691'; LUK = 'Fulnek, Lukavec, rozcestí'
line(CUR, [BB, LUK, FN, OD, VES],
 'Bílovec – Fulnek – Odry – Veselí. In reality the 17:35 from Veselí runs on from Fulnek to Ostrava as 673 (18:06), without a change.',
 sim('691', 60, '', R(BB, VES, 43), R(VES, BB, 35)), cut='most of them only on a part of the road')

CUR = '692'; TI = 'Tísek, obecní úřad'
line(CUR, [BZ, 'Těškovice, střed', 'Slatina', TI],
 'A circle from Bílovec by Těškovice and Slatina, 49 minutes; 693 runs it the other way round. In reality the 11:45 to Těškovice runs on as 263 to Opava (12:05, Opavsko · Hlučínsko page), and the 12:49 runs on as 628 to Ostrava, Dubina (13:43), without a change.',
 sim('692', 60, '', R(BZ, BZ, 49, road='14:14')))
CUR = '693'
line(CUR, [BZ, 'Slatina', 'Těškovice, střed'],
 'The circle of 692 the other way round, by Slatina and Těškovice.',
 sim('693', 60, '', R(BZ, BZ, 44, road='13:44')))

CUR = '671'; VY, SK = 'Bílovec, Výškovice, restaurace', 'Skřipov, U Kostela'
line(CUR, [SK, VY, KC, SVM],
 'Ostrava-Svinov – Klimkovice – Těškovice – Výškovice – Skřipov. In reality the 19:04 from Výškovice runs on from Svinov as 288 (19:45), without a change.',
 sim('671', 80, '', R(SVM, SK, '16:10'), R(SK, SVM, '16:15')), cut='half of them only to Výškovice, four stops before Skřipov')

CUR = '672'
line(CUR, ['Slatina', TI, KC, SVM],
 'Ostrava-Svinov – Klimkovice – Tísek – Slatina. One afternoon bus runs on to Bílovec.',
 sim('672', 90, '', R(SVM, 'Slatina', '12:30'), R('Slatina', SVM, '13:14', road='12:19')),
 sim('672 Bílovec', 480, 'One trip; the bus goes back empty.', R(SVM, BZ, '14:50', road='14:50'), E(BZ, SVM, 35)))

CUR = '675'; VIT, NHJ = 'Ostrava, Vítkovice, Český dům', 'Ostrava, Kunčice, NH jižní brána'
line(CUR, [SK, VY, KC, VIT, NHJ],
 'Shift line of the Ostrava works, every eight hours as the shifts change: Skřipov – Vítkovice, and Výškovice – Kunčice, NH.',
 sim('675', 480, '', R(SK, VIT, '12:10'), R(VIT, SK, '14:30')),
 sim('675 NH', 480, '', R(NHJ, VY, '14:15'), R(VY, NHJ, '4:29')))

CUR = '265'; OPV = 'Opava, Východní nádraží'
line(CUR, [OPV, 'Hradec n.Moravicí, železniční stanice', SK, BB],
 'Opava – Hradec nad Moravicí – Skřipov – Bílovec, three buses an afternoon.',
 sim('265', 480, '', R(OPV, BB, '13:32', '15:32'), R(BB, OPV, '14:20', '16:20')))

CUR = '623'; DD, ALB = 'Studénka, Dělnický dům', 'Albrechtičky, mateřská škola'
line(CUR, [DD, SZ, ALB, 'Sedlnice, obecní úřad', NJ],
 'Studénka – Albrechtičky – Sedlnice – Nový Jičín.',
 sim('623', 90, '', R(DD, NJ, '12:47', road='14:17'), R(NJ, DD, '12:43')), cut='three of them only between Studénka and Albrechtičky')

CUR = '625'
line(CUR, [NJ, 'Pustějov, pošta', BB, TI, 'Slatina'],
 'Nový Jičín – Pustějov – Bílovec by two lines, together every hour from Nový Jičín: one ends at Bílovec, one runs on by Tísek to Slatina.',
 sim('625', 120, '', R(NJ, BB, '12:32', notvia=[TI]), R(BB, NJ, '13:15', notvia=[TI])),
 sim('625 Slatina', 120, 'Beyond Bílovec by Tísek to Slatina.', R(NJ, 'Slatina', '13:32', road='18:27', upto=TI), R('Slatina', NJ, '13:52', rt=65,
     stops=['Slatina', 'Slatina, Nový Svět', 'Tísek, Karlovice, rozcestí', 'Tísek, garáž'] + seg('625', TI, NJ, '14:24')[0])), cut='one of them to Slatina, two only to Tísek, the others only to Bílovec')

# ================================================================================================ Odersko, Fulnecko
CUR = '614'; ZSK = 'Odry, ZŠ Komenského'
line(CUR, [OD, FZ, NJ],
 'Nový Jičín – Fulnek – Odry. In reality the 17:10 from Nový Jičín runs on from Odry as 620 (18:08), without a change.',
 sim('614', 60, 'The bus turns at ZŠ Komenského, where the real 13:40 starts, one stop beyond the bus station.',
     R(NJ, ZSK, 10, upto=OD, rt=59, stops=seg('614', NJ, OD, '15:30')[0] + [ZSK]), R(ZSK, NJ, 40, road='13:40', rt=66)), cut='four of them only between Fulnek and Odry')

CUR = '615'; DOB = 'Odry, Dobešov, restaurace'
OSV = seg('615', LUB, NJ, '15:16')[0]; OSV = OSV[:OSV.index(OD)] + ['Odry, Tř.Osvobození', 'Odry, ZŠ Komenského'] + OSV[OSV.index(OD):]      # with the two town stops of the 13:05
OUT = seg('615', NJ, LUB, '16:05')[0]; OUT.insert(OUT.index(OD) + 1, 'Odry, Tř.Osvobození')      # as the 14:05
line(CUR, [NJ, OD, DOB, LUB],
 'Nový Jičín – Odry – Spálov – Luboměř, and Nový Jičín – Vražné – Odry. In reality the 13:58 from Luboměř runs on from Nový Jičín as 987 (15:20), the 14:08 from Dobešov runs on as 620 (14:33), and the 12:13 and 16:38 of 620 run on as 615 (12:26 and 16:48), without a change.',
 sim('615', 60, '', R(NJ, LUB, 35, stops=OUT), R(LUB, NJ, 6, stops=OSV)),
 sim('615 Odry', 120, 'By Vražné.', R(NJ, OD, '14:05', road='16:40'), R(OD, NJ, '12:41', road='16:48')), cut='some of them only on a part of the road')

CUR = '620'; VRZ = 'Vražné, restaurace'
line(CUR, [NJ, 'Suchdol n.Odrou, železniční stanice', OD, POH],
 'Nový Jičín – Suchdol – Odry – Pohoř. In reality the 17:10 of 614 and the 14:08 of 615 run on from Odry as 620 (18:08 and 14:33), and the 12:13 and 16:38 of 620 run on as 615 (12:26 and 16:48), without a change.',
 sim('620', 60, '', R(NJ, POH, 50, road='15:15'), R(POH, NJ, 48)), cut='half of them only to Odry, and four only between Odry and Pohoř')

CUR = '616'; JRS, HER = 'Jeseník n.Odrou, rozcestí Suchdol', 'Starý Jičín, Heřmanice, točna'
line(CUR, [NJ, JRS, BLA, HER],
 'Nový Jičín – Starý Jičín – Jeseník – Blahutovice – Heřmanice. Only the 18:20 really runs on to Heřmanice, two stops beyond Blahutovice. Two more 616 buses run with 619 (card 619).',
 sim('616', 480, '', R(NJ, HER, '13:45', '18:20', upto=BLA, stops=seg('616', NJ, HER, '18:20')[0], rt=41),
     R(HER, NJ, '12:50', '16:50', knot=BLA, knot_rt=4, rt=40, stops=[HER, 'Starý Jičín, Heřmanice, rozcestí'] + seg('616', BLA, NJ, '12:50')[0])))

CUR = '618'
line(CUR, [FZ, 'Suchdol n.Odrou, škola', NJ], 'Fulnek – Suchdol – Kunín – Nový Jičín.',
 sim('618', 60, '', R(FZ, NJ, 40), R(NJ, FZ, 35)))

CUR = '619'; SUZ = 'Suchdol n.Odrou, železniční stanice'
line(CUR, [FZ, SUZ, BLA, NJ],
 'Fulnek – Suchdol – Jeseník – Blahutovice. The 13:25 goes on from Blahutovice to Nový Jičín as 616.',
 sim('619', 480, '', R(FZ, BLA, '12:07', '18:13', knot=SUZ), R(BLA, FZ, '15:45', '18:55')),
 sim('619 + 616', 480, 'Out as 619, straight on as 616 to Nový Jičín, and passengers stay on. The bus comes back as the 15:15 (616) and goes empty to Fulnek.',
     R(FZ, BLA, '13:25', road='13:25'), T('616', BLA, NJ, '14:15'), R(NJ, BLA, '15:15', line='616', road='15:15'), E(BLA, FZ, 30)))

CUR = '667'
line(CUR, [NJ, 'Starý Jičín, náměstí', HER], 'Nový Jičín – Starý Jičín – Heřmanice.',
 sim('667', 90, '', R(NJ, HER, '12:25', road='15:35'), R(HER, NJ, '13:06', road='13:04')))

CUR = '689'
line(CUR, [NJ, 'Bernartice n.Odrou, točna'], 'Nový Jičín – Bernartice.',
 sim('689', 60, '', R(NJ, 'Bernartice n.Odrou, točna', 45), R('Bernartice n.Odrou, točna', NJ, 10)))

CUR = '908'; HUS = 'Hustopeče n.Bečvou, železniční stanice'
line(CUR, [NJ, 'Starý Jičín, náměstí', 'Starý Jičín, Palačov, restaurace', HUS],
 'Nový Jičín – Starý Jičín – Hustopeče nad Bečvou by two roads in turn, together every hour: one by Starojická Lhota, one by Jičina.',
 sim('908', 120, 'By Starojická Lhota.', R(NJ, HUS, '12:40', road='16:40'), R(HUS, NJ, '13:29', road='19:29')),
 sim('908 Jičina', 120, 'By Jičina.', R(NJ, HUS, '13:40', road='12:40'), R(HUS, NJ, '12:29', road='17:29')), cut='two rounds only to Poruba or Palačov')

CUR = '929'
line(CUR, [OD, 'Hranice, CTP zadní brána'], 'Shift bus Odry – Hranice, industrial zone CTP, every eight hours. The timetable with the road works, used here, runs to 30 Apr 2027.',
 sim('929', 480, '', R(OD, 'Hranice, CTP zadní brána', '13:12'), R('Hranice, CTP zadní brána', OD, '14:12')))

CUR = '987'
line(CUR, [NJ, HOD, VM],
 'Nový Jičín – Hodslavice – Valašské Meziříčí. In reality the 14:37 from Hodslavice is the 697 bus from Nový Jičín (14:13), and the 15:20 from Nový Jičín is the 615 bus from Luboměř (13:58), without a change.',
 sim('987', 60, '', R(NJ, VM, 55, lay=2), R(VM, NJ, 24, lay=2)))

CUR = '988'
line(CUR, [NJ, 'Starý Jičín, škola', 'Starý Jičín, Petřkovice', VM],
 'Nový Jičín – Starý Jičín – Lešná – Valašské Meziříčí by two roads out of Nový Jičín in turn: one by the hospital, one by Palackého.',
 sim('988', 120, 'By the hospital.', R(NJ, VM, '13:20', road='14:15'), R(VM, NJ, '14:30', road='16:15')),
 sim('988 Palackého', 120, 'By Palackého.', R(NJ, VM, '16:40', road='16:40'), R(VM, NJ, '17:30', road='17:30')), cut='one round only to Petřkovice')

# ================================================================================================ Nový Jičín, south and east
CUR = '601'
line(CUR, [NJ, 'Nový Jičín, Nemocnice'],
 'The town lines of Nový Jičín: three buses leave the bus station at :10, each on a round of its own that fits in the hour. The bus of 602 goes straight on as 601, and passengers stay on. 603 runs only a few rounds a day. In reality the 18:30 of 602 runs on as 604 (19:10), without a change.',
 sim('602 + 601', 60, '', R(NJ, NJ, 10, line='602', road='13:10'), T('601', NJ, NJ, '13:50')),
 sim('603', 480, 'The 13:50 real round starts at the bus station, not at Tesco.', R(NJ, 'Šenov u N.Jičína, Tesco', '15:10', '16:10', '10:10', line='603'),
     R('Šenov u N.Jičína, Tesco', NJ, '13:50', '15:50', '16:50', line='603', knot=NJ, knot_rt=4, rt=23, stops=seg('603', 'Šenov u N.Jičína, Tesco', NJ, '15:46')[0])),
 sim('604', 60, '', R(NJ, NJ, 10, line='604', road='14:10')))

MOZ = 'Mořkov, železniční stanice'
CUR = '622'
line(CUR, [NJ, 'Hodslavice, dolní konec', MOZ], 'Nový Jičín – Hodslavice – Mořkov.',
 sim('622', 90, '', R(NJ, MOZ, '13:05'), R(MOZ, NJ, '13:27')))
CUR = '665'
line(CUR, [NJ, 'Životice u N.Jičína, kostel', MOZ], 'Nový Jičín – Žilina – Životice – Mořkov.',
 sim('665', 90, '', R(NJ, MOZ, '13:15'), R(MOZ, NJ, '12:10')))

CUR = '696'
line(CUR, [NJ, MRF, FUS, FZS],
 'Nový Jičín – Mořkov – Veřovice – Frenštát. In reality the 13:45 from Nový Jičín runs on from Mořkov to Kopřivnice as 697 (14:06), and the 14:45 from Frenštát is the 657 bus from Kunčice (14:30), without a change.',
 sim('696', 40, '', R(NJ, FZS, '12:38', road='12:05', rt=46), R(FZS, NJ, '13:02', road='13:02', rt=51)),
 sim('696 Continental', 480, 'The two buses by the Continental stop. The 14:12, a school-day bus, starts there and runs direct to Nový Jičín.', R(NJ, FZS, '12:45', road='12:45'),
     R(FZS, NJ, '14:12', knot=CON, knot_rt=4, rt=44, stops=[FZS] + seg('696', CON, NJ, '14:12')[0])),
 cut='half of them only to Frenštát, u škol, one stop before the station')

CUR = '697'
line(CUR, [NJ, HOD, MRF, KAN, TYM],
 'Nový Jičín – Hodslavice – Mořkov – Štramberk – Kopřivnice – Tymphany. In reality the 14:06 from Mořkov is the 696 bus from Nový Jičín (13:45), and the 14:13 from Nový Jičín runs on from Hodslavice back to Nový Jičín as 987 (14:37), without a change.',
 sim('697', 40, '', R(NJ, TYM, '12:08', lay=2), R(TYM, NJ, '12:36', lay=2)),
 cut='two rounds to Tymphany, two to Kopřivnice bus station and four only to Hodslavice or Mořkov')

CUR = '621'; HYU, KZS = 'Nošovice, PZ Hyundai - hlavní brána', 'Kopřivnice, železniční stanice'
line(CUR, [NJ, 'Příbor, Tatra', FM, NR],
 'Nový Jičín – Příbor – Frýdek-Místek, and Nový Jičín – Příbor – Ostrava. At midday one bus runs through to the Hyundai works and back. Three buses run through between 621 and 927, and passengers stay on at Nový Jičín: from Frýdek-Místek at 12:20 and from Ostrava at 14:38 to Hranice, and from Hranice at 13:54 to Ostrava (card 927). The timetable with the road works, used here, runs to 15 Apr 2027.',
 sim('621', 60, '', R(NJ, FM, 12, road='15:12'), R(FM, NJ, 11, road='14:11')),
 sim('621 Ostrava', 120, '', R(NJ, NR, '16:47', road='16:37'), R(NR, NJ, '15:15', road='19:20')),
 sim('621 Hyundai', 480, 'The 12:35 goes straight on from Frýdek to the Hyundai works, and the 14:18 from there straight on to Nový Jičín; passengers stay on.',
     R(NJ, FM, '12:35', road='12:35'), T('621', FM, HYU, '13:18'), R(HYU, FM, '14:18', road='14:18'), T('621', FM, NJ, '14:36')))
CUR = '927'; PSK = 'Příbor, u škol'
line(CUR, [KZS, PSK, NJ, HR],
 'Kopřivnice – Příbor – Nový Jičín – Hranice, and one round by Polom, which has no other bus here. Three buses run through between 621 and 927, and passengers stay on at Nový Jičín: from Frýdek-Místek at 12:20 and from Ostrava at 14:38 to Hranice, and from Hranice at 13:54 to Ostrava. The timetable with the road works, used here, runs to 30 Apr 2027.',
 sim('621 + 927', 480, 'From Frýdek-Místek as 621, straight on by Polom to Hranice as 927, and back through Nový Jičín to Ostrava; it waits there seven minutes, and passengers stay on. The hourly 621 leaves Frýdek-Místek at the real 12:11; this bus leaves at 12:20 and passes Nový Jičín at the real 13:01.',
     R(FM, NJ, '12:20', line='621', road='12:11', rt=41, say='the real 12:11'), T('927', NJ, HR, '13:01'), R(HR, NJ, '13:54', road='13:54'), R(NJ, NR, '14:42', line='621', road='14:42'), E(NR, FM, 30)),
 sim('621 + 927 Kopřivnice', 480, 'From Ostrava as 621; it waits at Nový Jičín, passengers stay on, and goes on to Hranice as 927. The real bus leaves Ostrava at 14:45; here it leaves at 14:38 and stays ten minutes ahead of the hourly 621 from Místek on. Then the evening buses of 927 to Kopřivnice and back. The real 18:14 starts at Příbor, u škol; here the bus starts at Kopřivnice station.',
     R(NR, NJ, '14:38', line='621', road='14:45', rt=64, say='the real 14:45'), R(NJ, HR, '16:01', road='16:01'), R(HR, KZS, '17:00', road='17:00'), R(KZS, HR, '18:14', knot=PSK, knot_rt=9, rt=59, stops=[KZS] + seg('927', PSK, HR, '18:14')[0]),
     R(HR, KZS, '20:00', road='20:00'), E(KZS, NR, 45)))

CUR = '698'
line(CUR, [NJ, 'Závišice, u mostu', KAN, TYM],
 'Nový Jičín – Rybí – Kopřivnice – Tymphany by two roads out of Nový Jičín in turn: one by Bezručova and Riegrova, one by Autopal and Suvorovova. The last real bus of the afternoon leaves at 16:40.',
 sim('698', 90, 'By Bezručova and Riegrova.', R(NJ, TYM, '12:10', road='16:40', rt=40), R(TYM, NJ, '12:55', road='14:25', rt=42)),
 sim('698 Autopal', 90, 'By Autopal and Suvorovova.', R(NJ, TYM, '13:10', road='12:40', rt=40, lay=2), R(TYM, NJ, '13:52', road='13:25', rt=42, lay=2)), cut='half of them only to Kopřivnice bus station')
CUR = '690'
line(CUR, [NJ, 'Štramberk, restaurace Pod Bílou horou', KAN, TYM],
 'Nový Jičín – Rybí – Štramberk – Kopřivnice – Tymphany.',
 sim('690', 60, '', R(NJ, TYM, 40), R(TYM, NJ, 40)), cut='half of them only to Kopřivnice bus station')
CUR = '646'; PBH = 'Štramberk, restaurace Pod Bílou horou'
line(CUR, [NJ, PBH, KAN],
 'Nový Jičín – Rybí – Štramberk – Kopřivnice. The 14:30 from Nový Jičín goes on to Bílovec as 649 (card 649).',
 sim('646', 90, '', R(NJ, KAN, '12:10'), R(KAN, NJ, '13:00')))
CUR = '699'
line(CUR, [NJ, PSK, KAN], 'Nový Jičín – Libhošť – Příbor – Kopřivnice.',
 sim('699', 60, '', R(NJ, KAN, 25), R(KAN, NJ, 25)))

CUR = '677'
line(CUR, [NJ, SZ, KC, SVN],
 'Nový Jičín – Studénka – Klimkovice – Ostrava-Svinov.',
 sim('677', 60, '', R(NJ, SVN, 34, knot=SZ), R(SVN, NJ, 35, road='13:35')), cut='three of them only between Studénka and Svinov')
CUR = '670'; MOB = 'Mošnov, PZ Mobis'
WAY = seg('670', NR, DUB, '19:40')[0][:-1] + seg('670', DUB, NJ, '13:50')[0]; WAY.insert(WAY.index('Mošnov, PZ BEHR'), 'Mošnov, u kruháče'); WAY.insert(WAY.index('Mošnov, PZ BEHR'), 'Mošnov, Malá Strana')   # every stop on both roads at Mošnov
for x in ('Petřvald, Dvorek', 'Mošnov, tělocvična'): WAY.insert(WAY.index('Mošnov, Airport nádraží'), x)      # as the 11:50
line(CUR, [NJ, 'Sedlnice, obecní úřad', 'Mošnov, Airport nádraží', DUB, HRB, NR],
 'Nový Jičín – Sedlnice – Mošnov, Airport – Ostrava, Dubina – Náměstí Republiky. Shift buses run between Ostrava and the Mošnov industrial zone.',
 sim('670', 60, '', R(NJ, NR, 5, road='15:50'), R(NR, NJ, 35, stops=WAY)),
 sim('670 Mošnov', 480, '', R(NR, MOB, '12:57', notvia=[NJ]), R(MOB, NR, '14:14', notvia=[NJ])), cut='most of them only to Dubina or Hrabůvka')

# ================================================================================================ Kopřivnicko, Příborsko, Brušpersko
CUR = '331'; AIR, SBN, MUG = 'Mošnov, Airport nádraží', 'Ostrava, Přívoz, sad B.Němcové', 'Ostrava, Mor.Ostrava, Muglinovská'
line(CUR, [MUG, SBN, DUB, AIR],
 'Shift bus Ostrava, Přívoz – Mošnov industrial zone, every eight hours. The real 19:26 from Mošnov, OAMP to Ostrava, Dubina has no departure here.',
 sim('331', 480, '', R(SBN, AIR, '12:50', road='12:50', rt=49, stops=seg('331', SBN, AIR, '12:50')[0]), R(AIR, MUG, '14:10', road='14:10', rt=54), E(MUG, SBN, 3)))
CUR = '632'; CPK = 'Sedlnice, PZ Mošnov Contera Park'
line(CUR, [KAN, PSK, AIR],
 'Shift buses Kopřivnice – Příbor – Mošnov industrial zone, every eight hours: one round by Mobis and Cromodora, one by Contera Park.',
 sim('632', 480, '', R(KAN, AIR, '12:55', road='12:55', notvia=[CPK]), R(AIR, KAN, '14:13', road='14:13', notvia=[CPK])),
 sim('632 Contera Park', 480, '', R(KAN, AIR, '12:58', road='12:58', via=[CPK]), R(AIR, KAN, '14:08', road='14:08', via=[CPK])))
CUR = '633'; BOR = 'Bordovice, rozcestí'
line(CUR, [KAN, 'Veřovice, škola', BOR, FZS],
 'Kopřivnice – Štramberk – Ženklava – Veřovice, one round Tymphany – Bordovice – Kopřivnice and one trip on to Frenštát.',
 sim('633', 480, 'At Bordovice the bus turns at once, as in reality.', R(TYM, BOR, '14:03', road='14:03'), R(BOR, KAN, '14:52', road='14:52', lay=0), E(KAN, TYM, 9)),
 sim('633 Frenštát', 480, '', R(KAN, FZS, '13:00'), R(FZS, KAN, '11:17')))
CUR = '634'; TV2, LUR = 'Kopřivnice, Tatra vrát.2', 'Kopřivnice, Lubina, rozcestí'
line(CUR, [KAN, 'Kopřivnice, Mniší, střed', 'Lichnov, obecní úřad', FUS, FZS],
 'Kopřivnice – Vlčovice – Mniší – Lichnov – Frenštát by two roads out of Kopřivnice, one by Lubina and one by the Tatra works. In reality the 19:17 from Frenštát runs on from Kopřivnice as 653 (20:00), without a change.',
 sim('634', 120, 'By Lubina.', R(KAN, FZS, '13:38', via=[LUR]), R(FZS, KAN, '14:25', via=[LUR])),
 sim('634 Tatra', 120, 'By the Tatra works.', R(KAN, FZS, '14:28', via=[TV2]), R(FZS, KAN, '13:15', via=[TV2])), cut='half of them only to Frenštát, u škol, one stop before the station')
CUR = '635'
line(CUR, [KAN, 'Kopřivnice, Vlčovice, rozcestí', FUS],
 'Kopřivnice – Vlčovice – Frenštát, the short road without Mniší and Lichnov. In reality the 13:51 runs on from Frenštát to Kunčice as 651 (14:20), and the 14:25 from Frenštát is the 660 bus from Trojanovice, konečná (14:16), without a change.',
 sim('635', 90, '', R(KAN, FUS, '12:28', road='14:18'), R(FUS, KAN, '12:55')),
 sim('635 Continental', 480, 'A school-day bus from the Continental stop straight to Kopřivnice; back at the time of the morning bus (5:13).', R(CON, KAN, '14:12', road='14:12'), R(KAN, CON, '5:13')))
CUR = '637'; LHO = 'Lhotka, střed'
line(CUR, [KAN, 'Tichá, kulturní dům', KOZ, LHO],
 'Kopřivnice – Tatra works – Tichá – Kozlovice; the 18:50 runs on to Lhotka. The 14:26 from Kopřivnice carries the number 636.',
 sim('637', 480, '', R(KAN, KOZ, '14:26', '16:32', also=['636'], notvia=[LHO], stops=seg('636', KAN, KOZ, '14:26')[0], rt=30), R(KOZ, KAN, '15:03', '17:13', notvia=[LHO])),
 sim('637 Lhotka', 480, 'Back at the time of the evening bus from Lhotka (21:06); it passes Kozlovice at 13:13, where a real bus starts.', R(KAN, LHO, '18:50'), R(LHO, KAN, '21:06')))
CUR = '638'; LTO = 'Kopřivnice, Lubina, točna'
line(CUR, [KAN, LTO, RYC],
 'Kopřivnice – Lubina – Hájov – Hukvaldy, Rychaltice.',
 sim('638', 60, '', R(KAN, RYC, 43), R(RYC, KAN, 19)), cut='one round only to Lubina')
CUR = '641'
line(CUR, [KAN, PSK, 'Mošnov, kulturní dům', DUB, HRB, NR],
 'Kopřivnice – Příbor – Mošnov – Petřvald – Ostrava, Dubina – Náměstí Republiky, from Kopřivnice every hour at :25.',
 sim('641', 60, '', R(KAN, NR, 25, road='17:25'), R(NR, KAN, 15, road='18:55')),
 sim('641 Tatra', 480, 'The extra 14:45 from the gate of the Tatra works. It turns at Hrabůvka at once, ends at Kopřivnice bus station and goes empty to the gate.',
     R(TV2, HRB, '14:45', road='14:45'), R(HRB, KAN, '15:52', road='15:52', lay=0), E(KAN, TV2, 3)), cut='most of them only to Dubina or Hrabůvka')
CUR = '373'; PNA, PPO = 'Petřvald, náměstí', 'Příbor, u pošty'
line(CUR, [KAN, PSK, TRN, PNA, DUB],
 'Kopřivnice – Příbor – Trnávka – Petřvald – Ostrava, Dubina, every hour as in reality. One early afternoon round runs on from Trnávka to Brušperk as 374. In reality the 12:38 also runs on from Trnávka, to Ostrava-Svinov as 374 (13:20), without a change.',
 sim('373', 60, '', R(KAN, DUB, 38), R(DUB, KAN, 20)),
 sim('373 + 374', 480, 'Out as 373, straight on from Trnávka to Brušperk as 374, and the same way back; passengers stay on.',
     R(KAN, TRD, '13:08', road='13:08'), T('374', TRD, BRU, '13:50'), R(BRU, TRN, '14:10', line='374', road='14:10'), T('373', TRN, KAN, '14:18')))
CUR = '374'
line(CUR, [SVM, 'Ostrava, Zábřeh, Kotva', 'Stará Ves n.Ondř., pošta', BRU, TRN],
 'Ostrava, Svinov – Stará Ves – Brušperk – Trnávka, every hour as in reality. One more round runs with 373 (card 373). In reality the 13:20 from Trnávka is the 373 bus from Kopřivnice (12:38), and the 15:35 from Brušperk is the 376 bus from Dubina (15:10), without a change.',
 sim('374', 60, '', R(SVM, TRN, 30), R(TRN, SVM, 35)),
 sim('374 Stará Ves', 480, 'On school days. The 13:16 really ends one stop earlier, at Na drahách.', R('Stará Ves n.Ondř., pošta', BRU, '12:39', notvia=[TRN, SVM]), R(BRU, 'Stará Ves n.Ondř., pošta', '13:16', upto='Stará Ves n.Ondř., Na drahách', rt=9, stops=seg('374', BRU, 'Stará Ves n.Ondř., Na drahách', '13:16')[0] + ['Stará Ves n.Ondř., pošta'])))
CUR = '371'; HSK = 'Hukvaldy, Horní Sklenov, restaurace'
line(CUR, [DUB, BRU, RYC, HOT, KOZ, NR],
 'Ostrava, Dubina – Brušperk – Hukvaldy by two lines in turn, together every hour from Dubina: one runs on to Kozlovice, the other from Náměstí Republiky to Horní Sklenov.',
 sim('371', 120, 'To Kozlovice.', R(DUB, KOZ, '17:55'), R(KOZ, DUB, '15:09')),
 sim('371 Horní Sklenov', 120, 'Ostrava, Náměstí Republiky – Dubina – Hukvaldy – Horní Sklenov.',
     R(NR, HSK, '16:40', rt=52, stops=seg('371', NR, DUB, '7:00')[0][:-1] + seg('371', DUB, HSK, '15:55')[0]), R(HSK, NR, '17:45', rt=47, stops=seg('371', HSK, NR, '5:13')[0])),
 sim('372 + 371', 480, 'Ostrava, Náměstí Republiky – Brušperk as 372, straight on to Kozlovice as 371, and the same way back; passengers stay on.',
     R(NR, BRU, '14:35', line='372', road='14:35'), T('371', BRU, KOZ, '15:05'), R(KOZ, BRU, '12:10', road='12:10'), T('372', BRU, NR, '12:40')), cut='half of them only to Hukvaldy, one to Horní Sklenov, and only two evening buses to Náměstí Republiky')
CUR = '370'; REP = 'Řepiště, u kříže'
line(CUR, [DUB, 'Paskov, zámek', REP], 'Ostrava, Dubina – Krmelín – Paskov – Řepiště.',
 sim('370', 60, '', R(DUB, REP, 38, lay=2), R(REP, DUB, 2, lay=2)))
CUR = '376'
line(CUR, [DUB, BRU, RYC, 'Příbor, Tatra', KAN],
 'Ostrava, Dubina – Stará Ves – Brušperk – Hukvaldy, Rychaltice – Příbor – Kopřivnice. The bus turns at Dubina in two minutes. In reality the 15:10 from Dubina runs on from Brušperk to Trnávka as 374 (15:35), without a change.',
 sim('376', 60, '', R(DUB, KAN, 35, road='20:30', lay=2), R(KAN, DUB, 42)), cut='some of them only to Brušperk, Rychaltice or Příbor')
CUR = '379'; KOT = 'Ostrava, Zábřeh, Kotva'
line(CUR, [KOT, SVK, PNA], 'Ostrava, Zábřeh – Krmelín – Stará Ves – Petřvald.',
 sim('379', 80, '', R(PNA, KOT, '14:20'), R(KOT, PNA, '12:22')), cut='one of them only from Stará Ves to Petřvald')
CUR = '643'; PIS, BOU = 'Bartošovice, rozcestí k pískovně', 'Bartošovice, obecní úřad'
line(CUR, [KAN, PSK, BOU, PIS],
 'Kopřivnice – Příbor – Sedlnice – Bartošovice. Here every bus runs to the end of Bartošovice; the real 17:00 ends at the municipal office and the 16:04 starts there. One more round runs only between Kopřivnice and Příbor, Tatra.',
 sim('643', 480, '', R(KAN, PIS, '14:40', '17:00', upto=BOU), R(PIS, KAN, '13:04', '16:04', knot=BOU)),
 sim('643 Příbor', 480, '', R('Příbor, Tatra', KAN, '14:14'), R(KAN, 'Příbor, Tatra', '5:15')))
CUR = '644'
line(CUR, [KAN, PBH, LIB], 'Kopřivnice – Štramberk – Libotín; the bus turns at Libotín in a minute, as in reality.',
 sim('644', 90, '', R(KAN, LIB, '15:45'), R(LIB, KAN, '13:12', lay=1)))
CUR = '645'; ZEN = 'Ženklava, kostel'
line(CUR, [ZEN, PBH, LIB], 'Ženklava – Štramberk – Libotín, mostly on school days. The 14:01 to Ženklava really starts in the middle of Štramberk.',
 sim('645', 480, '', R(LIB, ZEN, '12:34', '14:01', knot=PBH), R(ZEN, LIB, '12:53', '14:28')))
CUR = '649'
line(CUR, [KAN, 'Příbor, Šibeňák', ALB, STS, BB],
 'Kopřivnice – Příbor – Sedlnice – Studénka – Bílovec. The 13:23 and 14:23 from Kopřivnice really end at Studénka, Butovice, and the 12:28 starts there.',
 sim('649', 480, '', R(KAN, BB, '13:23', '14:23', upto='Studénka, Butovice, restaurace Obecní', rt=66, stops=seg('649', KAN, STS, '13:23')[0] + ['Bílovec, most k Vel.Albrechticím', 'Bílovec, u schodů', BZ, BB]),
     R(BB, KAN, '12:18', '12:28', knot='Studénka, Butovice, Mírová', road='16:51')),
 sim('646 + 649', 480, 'Nový Jičín – Kopřivnice as 646, on to Bílovec as 649, and passengers stay on. The bus comes back to Kopřivnice as the 16:51 (649) and goes empty to Nový Jičín.',
     R(NJ, KAN, '14:30', line='646', road='14:30'), R(KAN, BB, '15:08', road='15:08'), R(BB, KAN, '16:51', road='16:51'), E(KAN, NJ, 30)))
CUR = '653'
line(CUR, [KAN, 'Tichá, restaurace Fojtství', FUS, FZS],
 'Kopřivnice – Vlčovice – Tichá – Frenštát; one round runs by the Continental stop to Frenštát station. In reality the 20:00 from Kopřivnice is the 634 bus from Frenštát (19:17), without a change.',
 sim('653', 120, '', R(KAN, FUS, '13:15', notvia=[FZS]), R(FUS, KAN, '13:55', notvia=[FZS], road='16:55')),
 sim('653 Continental', 480, 'The round by the Continental stop.', R(KAN, FZS, '13:10', road='13:10'), R(FZS, KAN, '14:20', road='14:20')))
CUR = '663'
line(CUR, [KZS, KAN], 'The Kopřivnice town loop every 30 minutes, 27 minutes round; in reality until 17:45.',
 sim('663', 30, '', R(KZS, KZS, 15, road='14:15')))
CUR = '664'
line(CUR, [HRB, PSK, FUS], 'Ostrava, Hrabůvka – Mošnov – Příbor – Frenštát, one afternoon bus; back at the time of the morning bus (5:10).',
 sim('664', 480, '', R(HRB, FUS, '15:32'), R(FUS, HRB, '5:10')))
CUR = '662'
line(CUR, [FM, RYC, PSK, KAN], 'Frýdek-Místek – Příbor – Kopřivnice, by two operators.',
 sim('662', 90, '', R(FM, KAN, '12:33', road='12:33'), R(KAN, FM, '13:17')))

# ================================================================================================ Frenštátsko
CUR = '651'; KUT, KUZ = 'Kunčice p.Ondřejníkem, točna', 'Kunčice p.Ondřejníkem, železniční stanice'
line(CUR, [FUS, 'Kunčice p.Ondřejníkem, kostel', KUZ],
 'Frenštát – Kunčice pod Ondřejníkem by Žuchov. The 14:22 from Kunčice goes on from Frenštát to Ostrava as 985, and passengers stay on; the other 985 buses are on the Frýdecko · Těšínsko page. In reality the 14:20 from Frenštát is the 635 bus from Kopřivnice (13:51), without a change.',
 sim('651 + 985', 480, 'The 14:22 from Kunčice goes on from Frenštát to Ostrava as 985, and passengers stay on. The bus comes back as the 16:03 (985).',
     R(FUS, KUT, '12:20', upto=KUZ, rt=17, stops=seg('651', FUS, KUZ, '12:20')[0] + [KUT]), R(KUT, FUS, '14:22', road='14:22'), R(FUS, NR, '14:42', line='985', road='14:42'), R(NR, FUS, '16:03', line='985', road='16:03')),
 sim('651 + 657', 480, 'Out to Kunčice church as 651, straight on as 657 back to Frenštát by Tichá, and passengers stay on. One time to type.', R(FUS, 'Kunčice p.Ondřejníkem, kostel', '14:20', road='14:20'), T('657', 'Kunčice p.Ondřejníkem, kostel', FUS, '14:30')))
CUR = '657'; FRY = 'Frýdlant n.Ost., zahradnictví'
line(CUR, [FUS, 'Tichá, kulturní dům', KUT, 'Čeladná, náměstí', FRY],
 'Frenštát – Tichá – Kunčice – Čeladná – Frýdlant, and short trips only to Kunčice station. At Frýdlant the bus turns in a minute, as in reality. The 14:30 from Kunčice runs with 651 (card 651); in reality it also runs on from Frenštát to Nový Jičín as 696 (14:45), without a change.',
 sim('657', 90, '', R(FUS, FRY, '13:32'), R(FRY, FUS, '14:13', lay=1, road='14:13')),
 sim('657 Kunčice', 90, 'Back by Rákovec and Žuchov.', R(FUS, KUZ, '12:30', notvia=[FRY]), R(KUZ, FUS, '12:56', notvia=[FRY], road='12:46', rt=27)))
CUR = '655'
line(CUR, [FUS, 'Trojanovice, hotel Beskyd', RAZ], 'Frenštát – Trojanovice, Ráztoka. In reality the 13:48 from Frenštát is the 659 bus from Trojanovice, točna (13:36), without a change.',
 sim('655', 40, '', R(FUS, RAZ, '12:18'), R(RAZ, FUS, '12:35')))
CUR = '656'; MAR, PDI = 'Trojanovice, Bystré, Maralův kopec', 'Trojanovice, pod Dílem'
line(CUR, [FUS, 'Trojanovice, u Jandů', MAR],
 'Frenštát – Trojanovice, Bystré, straight by u Braunů, and two rounds by Beskyd and pod Dílem. The bus turns at Bystré in two minutes, as in reality.',
 sim('656', 60, '', R(FUS, MAR, 50, road='14:50'), R(MAR, FUS, 5, lay=2, road='15:05')),
 sim('656 pod Dílem', 480, 'The only buses by pod Dílem. The 13:35 back really runs by u Braunů, and the 13:15 starts at u škol, one stop later.', R(CON, MAR, '13:15', '18:15', knot=FUS, rt=22, via=[PDI]), R(MAR, CON, '13:35', '18:35', upto=FUS, rt=22, lay=1, stops=seg('656', MAR, FUS, '18:35')[0] + [CON])))
CUR = '659'; TOC = 'Trojanovice, točna'
line(CUR, [FUS, TOC, RAZ], 'Frenštát – Trojanovice, točna; the bus turns in a minute, as in reality. In reality the 13:36 from točna runs on from Frenštát to Ráztoka as 655 (13:48), without a change.',
 sim('659', 120, '', R(FUS, TOC, '14:38', '15:23'), R(TOC, FUS, '14:51', '15:36', lay=1)))
CUR = '660'; HUT, KON = 'Trojanovice, u Hutyrů', 'Trojanovice, konečná'
line(CUR, [FUS, KON, HUT], 'Frenštát – Trojanovice, u Hutyrů, every hour as in reality. One round runs only to konečná and back by Horečky; in reality it runs on from Frenštát to Kopřivnice as 635 (14:25), without a change.',
 sim('660', 60, '', R(FUS, HUT, 48), R(HUT, FUS, 6)),
 sim('660 Horečky', 480, 'Only to konečná, and straight back by Horečky and Papratná.', R(FUS, KON, '14:08', road='14:08'), T('660', KON, FUS, '14:16')))
CUR = '661'
line(CUR, [FUS], 'Frenštát town loop by Planiska, two rounds an afternoon on school days, 13 minutes.',
 sim('661', 480, '', R(FUS, FUS, '13:00', '14:20', road='13:00')))

c['lines'] = LINES
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for x in MADE: print('  no trip of the day at this minute:', *x)
print('config.json:', len(LINES), 'lines,', sum(len(x['sim']) for x in LINES.values()), 'Simutrans lines')
