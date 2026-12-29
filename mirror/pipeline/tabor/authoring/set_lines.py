"""The line designs of the Tábor page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand for the timetable of Tue 12 Jan 2027; the reasoning is in method-check.md, the run-ons in through-links.tsv, the texts in texts.py.
row() types one row: its road is one real trip (path = the trip's number), or real trips joined end to end (path = [(line, trip, from, to), ...]). Stop names are exact, so a renamed stop stops the run.
Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each (first call at a, last call at b)"""
    hit = [t for t in T[L] if t['sp'] == sp]; assert len(hit) == 1, (L, sp, len(hit)); t = hit[0]
    assert a in t['S'], (L, sp, a, t['S']); i = t['S'].index(a); j = len(t['S']) - 1 - t['S'][::-1].index(b) if b in t['S'] else -1
    assert j > i, (L, sp, a, b, t['S'])
    return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to):
    """the road of a row: a trip number of the line, or [(line, trip, from, to), ...] joined at the common stop; a fifth value = the minutes to the last stop of the part where the real trip stands there"""
    if not isinstance(path, list): path = [(CUR, path, fr, to)]
    st, tm = [], [0]
    for p in path:
        s, m = part(*p[:4]); m = m[:-1] + [p[4]] if len(p) > 4 else m; assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s
    assert st[0] == fr and st[-1] == to, (fr, to, st[0], st[-1])
    return st, tm
def row(fr, to, at, path, lay=2, lines=None, **k):
    """one timed row: at = its minutes ('H:MM') at fr"""
    st, tm = road(path, fr, to); at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    d = dict(fr=fr, to=to, stops=st, rt=tm[-1], lay=lay, at=at)
    if lines: d['lines'] = lines
    d.update(k); return d
def on(L, fr, to, path):
    """the bus runs straight on as line L with its passengers ("pokračuje na lince" in the timetable): the stop where the number changes gets no time"""
    st, tm = road(path, fr, to)
    return dict(fr=fr, to=to, stops=st, rt=tm[-1], lines=[L], untimed=True, board=True, note=f'numbered {L} from here, the passengers stay on')
def back(fr, to, rt, note='empty, no stops on the way'):
    """an untimed row: the bus goes to where its next trip starts"""
    return dict(fr=fr, to=to, stops=[fr, to], rt=rt, note=note, untimed=True, empty=True)
def sim(name, every, *legs):
    d = dict(name=name, every=every, legs=list(legs), why='')
    if every >= 240: d['window'] = ['12:00', '20:00']
    return d
def line(L, core, *sims, anchor=None):
    al = {s for tr in T.values() for t in tr for s in t['S']}
    for x in core: assert x in al, (L, x)
    LINES[L] = dict(core=core, note='', sim=list(sims), **({'anchor': anchor} if anchor else {}))

# THE LINES
TA, SU, PL = 'Tábor, ', 'Sezimovo Ústí, ', 'Planá nad Lužnicí, '
AN, KL, NHV, NLS = TA + 'autobusové nádraží', TA + 'Klokoty, točna', TA + 'nemocnice hlavní vchod', TA + 'sídliště Nad Lužnicí střed'
POL, NEM, KOP = TA + 'poliklinika', TA + 'nemocnice', TA + 'Na Kopečku'
KOV, PRU, INA = SU + 'Kovosvit', SU + 'II Průmyslová', SU + 'I náměstí'
PN, STK, MAS, SVI = PL + 'náměstí', PL + 'Strkov', PL + 'Masokombinát točna', PL + 'Svit'
CEK, CED, NAC, STO, KOS = TA + 'Čekanice, točna', TA + 'Čekanice, dům s pečovatelskou službou', TA + 'Náchod, točna', TA + 'Stoklasná Lhota', 'Košín'
RAT, RAZ, DRA, ZAR, VET = 'Radimovice u Tábora', 'Radimovice u Želče', 'Dražičky', TA + 'Zárybničná Lhota', TA + 'Větrovy'
MES, HLI, MAR, CEL, LUZ, ZIZ = TA + 'Měšice, točna', TA + 'Hlinice', TA + 'Maredova', TA + 'Čelkovice, MŠ', TA + 'Lužnická U Přibíků', TA + 'Žižkovo náměstí'

CUR = '395040'      # every 10 as really from 14:45 to 17:00; at the hospital the bus turns in a minute, as every real one does (else 5 buses)
line(CUR, [NLS, AN, POL, NHV], sim('40', 10, row(NLS, NHV, '15:40', 99), row(NHV, NLS, '15:39', 96, lay=1)))

# 41, 43, 44, 46, 47 share Klokoty - Tábor - Sezimovo Ústí (- Planá), 45 joins them at autobusové nádraží: their minutes were chosen together, both ways (method_notes.py)
CUR = '395041'
line(CUR, [KL, NEM, AN, KOV, SVI],
     sim('41', 30, row(KL, KOV, '15:15', 203), row(KOV, KL, '15:45', 216)),
     sim('41 Svit', 480, row(KL, SVI, '14:20', 181), row(SVI, KL, '15:03', 200)), anchor='14:10')

CUR = '395042'
line(CUR, [NLS, KOV, MAS], sim('42', 480, row(NLS, MAS, '13:15', 19), row(MAS, NLS, '5:47', 4)))

CUR = '395043'
line(CUR, [KL, NEM, AN, KOV, MAS, PN, STK],
     sim('43', 120, row(KL, PN, '16:35', 105), row(PN, KL, '17:20', 106)),
     sim('43 Strkov', 120, row(KL, STK, '15:35', 177), row(STK, KL, '16:17', 178)))

CUR = '395044'
line(CUR, [KL, NEM, POL, KOV, MAS],
     sim('44', 60, row(KL, KOV, '15:40', 29), row(KOV, KL, '16:13', 32)),
     sim('44 Masokombinát', 60, row(KL, MAS, '13:10', 19), row(MAS, KL, '13:37', 22)))

CUR = '395045'
line(CUR, [AN, KOV, PN, STK],
     sim('45', 60, row(AN, PN, '15:00', 53), row(PN, AN, '15:35', 54)),
     sim('45 Strkov', 60, row(AN, STK, '18:23', 97), row(STK, AN, '16:52', 88)), anchor='14:30')

CUR = '395046'
line(CUR, [KL, NEM, AN, INA, PRU], sim('46', 60, row(KL, PRU, '15:48', 63), row(PRU, KL, '16:19', 112)))

CUR = '395047'
line(CUR, [KL, TA + 'Zimní stadion', NEM, AN, KOV], sim('47', 30, row(KL, KOV, '15:25', 103), row(KOV, KL, '15:25', 94)))

# 50 and 51 share Náchod - autobusové nádraží - Čekanice: 51 Radimovice keeps the real minutes of the hourly bus, 51 those of the second one, 50 leaves Náchod between them
CUR = '395050'
line(CUR, [NAC, POL, AN, TA + 'Čekanice, rozcestí', STO, KOS],
     sim('50', 120, row(NAC, KOS, '16:05', 51), row(KOS, NAC, '18:45', 82), row(NAC, STO, '17:10', 57), row(STO, NAC, '15:32', 58)))

CUR = '395051'
line(CUR, [NAC, POL, AN, TA + 'Čekanice, rozcestí', CEK, RAT, CED],
     sim('51', 60, row(CEK, NAC, '15:40', 42), row(NAC, CEK, '15:20', 37)),
     sim('51 Radimovice', 120, row(CEK, RAT, '15:03', 40), row(RAT, CEK, '15:30', 39),
         row(CEK, NAC, '16:05', [(CUR, 44, CEK, AN, 10), (CUR, 90, AN, NAC)]), row(NAC, CEK, '16:35', 43)),
     sim('51 dům s pečovatelskou službou', 480, row(AN, CED, ['12:30', '13:50', '15:00'], 71), row(CED, AN, ['12:49', '13:57', '15:15'], 86, lay=1)))

CUR = '395052'      # 5:45 and 5:54 come round at 13:45 and 13:54
line(CUR, [AN, MES], sim('52', 480, row(AN, MES, ['5:45', '18:15'], 10), row(MES, AN, ['5:54', '18:40'], 9, lay=1)))

CUR = '395053'      # one circuit: the real buses change at Zárybničná Lhota from the Dražičky trip to the short one and back (14:51 - 14:55, 15:51 - 15:55, 16:21 - 16:25)
line(CUR, [ZAR, TA + 'Měšice, náměstí', AN, VET, RAZ, DRA],
     sim('53', 60, row(ZAR, DRA, '14:30', 279), row(DRA, ZAR, '15:13', 304), row(ZAR, RAZ, '14:55', 277), row(RAZ, ZAR, '14:52', 302)), anchor='15:00')

CUR = '395054'
line(CUR, [AN, HLI], sim('54', 480, row(AN, HLI, ['14:25', '15:40'], 25), row(HLI, AN, ['14:40', '15:55'], 18, lay=1)))

CUR = '395056'
line(CUR, [MAR, AN, ZIZ, CEL], sim('56', 60, row(MAR, CEL, '15:30', 18), row(CEL, MAR, '15:01', 15)), anchor='14:30')
CUR = '395057'
line(CUR, [MAR, AN, ZIZ, LUZ], sim('57', 60, row(MAR, LUZ, '16:00', 12), row(LUZ, MAR, '15:30', 11)))
CUR = '395058'
line(CUR, [AN, ZIZ], sim('58', 480, row(AN, ZIZ, ['9:32', '10:47', '11:52', '13:00'], 7), row(ZIZ, AN, ['9:41', '10:56', '12:01', '13:09'], 8, lay=1)))

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))
