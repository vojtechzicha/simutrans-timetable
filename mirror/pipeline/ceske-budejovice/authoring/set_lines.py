"""The line designs of the České Budějovice page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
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
def line(L, core, *sims, anchor='15:30'):      # the model window is anchor - 30 to anchor + 90: 15:00-17:00 unless the line is clearly busier in another two hours of 13:00-18:00
    al = {s for tr in T.values() for t in tr for s in t['S']}
    for x in core: assert x in al, (L, x)
    LINES[L] = dict(core=core, note='', sim=list(sims), **({'anchor': anchor} if anchor else {}))

# THE LINES
CB = 'České Budějovice, '
def S(key):
    """a stop by its name without the town, exact"""
    pool = {s for tr in T.values() for t in tr for s in t['S']}; hit = [x for x in (key, CB + key) if x in pool]; assert len(hit) == 1, (key, hit); return hit[0]
def trip(at, fr, to):
    """the number of the line's real trip that leaves fr at that time and goes on to its last stop to"""
    h, m = map(int, at.split(':')); hit = [t for t in T[CUR] if fr in t['S'] and t['times'][t['S'].index(fr)] == h * 60 + m and t['S'][-1] == to]; assert len(hit) == 1, (CUR, at, fr, to, len(hit)); return hit[0]['sp']
def go(fr, to, at, like, **k):
    """a timed row whose road and running time are those of the real trip that leaves fr at `like`"""
    fr, to = S(fr), S(to); return row(fr, to, at, trip(like, fr, to), **k)
MA, NA, PA, NPO = 'Máj - Antonína Barcala', 'Nádraží', 'Papírenská - točna', 'Náměstí Přemysla Otakara II. - sever'
HD, KO, AM, HH = 'Haklovy Dvory', 'Rudolfov, kostel', 'Rudolfov, Na Americe', 'Hlincová Hora, Východní'
PS, SN, IGY, PJ = 'Poliklinika Sever', 'Senovážné náměstí - pošta', 'Družba - IGY', 'Poliklinika Jih'
def core(*k): return [S(x) for x in k]

# ---------------------------------------------------------------- trolleybuses, all on their real minutes
CUR = '325002'      # from 13:40 to 15:20 two patterns, each every 20: Papírenská - Borek and Centrum Rožnov - Nemanice, 10 minutes apart between Nemanice and U Nemocnice
line(CUR, core(PA, 'Centrum Rožnov', PJ, SN, PS, IGY, 'Nemanice', 'Borek, Točna'),
     sim('2', 20, go(PA, 'Borek, Točna', '14:22', '14:22'), go('Borek, Točna', PA, '14:39', '14:39')),
     sim('2 Centrum Rožnov', 20, go('Centrum Rožnov', 'Nemanice', '14:29', '14:29', starts=True), go('Nemanice', 'Centrum Rožnov', '14:34', '14:34', starts=True)), anchor='14:40')

CUR = '325003'      # every 6 as from 14:00 to 15:50; at Nádraží the trolleybus turns in a minute, as at every interval of the day (else 8)
line(CUR, core(MA, 'Výstaviště', PS, SN, NA), sim('3', 6, go(MA, NA, '15:00', '15:00'), go(NA, MA, '15:08', '15:08', lay=1)), anchor='14:40')

CUR = '325005'
line(CUR, core('Rožnov - točna', PJ, NA, IGY, 'Vltava střed', MA), sim('5', 10, go('Rožnov - točna', MA, '15:15', '15:15'), go(MA, 'Rožnov - točna', '15:11', '15:11')))      # 8 and 7 minutes to turn

CUR = '325008'
line(CUR, core('Nemanice', 'Vltava střed', MA), sim('8', 60, go('Nemanice', MA, '15:37', '15:37'), go(MA, 'Nemanice', '15:06', '15:06')))

CUR = '325009'
line(CUR, core('Suché Vrbné', NA, SN, PS, IGY, 'Vltava střed', 'České Vrbné'), sim('9', 10, go('Suché Vrbné', 'České Vrbné', '15:17', '15:17'), go('České Vrbné', 'Suché Vrbné', '15:16', '15:16')), anchor='15:00')

CUR = '325015'
line(CUR, core('České Vrbné', 'Otavská', 'Výstaviště', PJ, PA), sim('15', 15, go('České Vrbné', PA, '15:26', '15:26'), go(PA, 'České Vrbné', '15:22', '15:22')), anchor='15:10')

# ---------------------------------------------------------------- buses
CUR = '325001'      # Haklovy Dvory every 15, by turns to Kostel and Na Americe; every sixth bus to Na Americe (every 180) goes on to Hlincová Hora
line(CUR, core(HD, 'Výstaviště', PS, SN, NA, 'Vráto', 'Rudolfov, Rozcestí', KO, AM, HH),
     sim('1', 30, go(HD, KO, '15:34', '15:34'), go(KO, HD, '15:32', '15:32')),
     sim('1 Na Americe', 180, go(HD, AM, ['14:19', '14:49', '15:19', '15:49', '16:19'], '15:49'), go(AM, HD, ['14:16', '15:16', '15:46', '16:16', '16:46'], '16:16')),
     sim('1 Hlincová Hora', 180, go(HD, HH, '13:49', '13:49'), go(HH, HD, '14:42', '14:42')))

CUR = '325006'
line(CUR, core('Hrdějovice, Točna', 'Kněžské Dvory - sokolovna', 'Strakonická - obchodní zóna', IGY, PS, SN, NA, 'Dobrá Voda, Točna'),
     sim('6', 30, go('Hrdějovice, Točna', 'Dobrá Voda, Točna', '15:13', '15:13'), go('Dobrá Voda, Točna', 'Hrdějovice, Točna', '15:37', '15:37')),
     sim('6 Kněžské Dvory', 30, go('Kněžské Dvory - sokolovna', 'Dobrá Voda, Točna', '15:03', '15:03', starts=True), go('Dobrá Voda, Točna', 'Kněžské Dvory - sokolovna', '15:52', '15:52', notvia=['Hrdějovice, Točna'])))

CUR = '325007'      # every 15 on the shared road; of eight buses in two hours five go to Boršov and three to Včelná, Točna, both ways, as from 15:00 to 17:00
line(CUR, core(MA, 'Výstaviště', PJ, 'Náměstí Bratří Čapků', 'Rožnov', 'Včelná, Pod Tratí', 'Včelná, Točna', 'Boršov nad Vltavou, Březí'),
     sim('7', 120, go(MA, 'Boršov nad Vltavou, Březí', ['14:11', '14:41', '14:56', '15:26', '15:41'], '15:26'), go('Boršov nad Vltavou, Březí', MA, ['14:16', '14:46', '15:16', '15:31', '16:01'], '15:16')),
     sim('7 Včelná', 120, go(MA, 'Včelná, Točna', ['14:26', '15:11', '15:56'], '15:11'), go('Včelná, Točna', MA, ['14:36', '15:06', '15:51'], '15:51')))

CUR = '325010'      # every 24, five in two hours as really; towards Vidov by U Stadionu
line(CUR, core('Kaliště', 'Dobrá Voda, Točna', 'Pohůrka - kulturní dům', NA, PJ, 'Na Děkanských polích', 'Roudné, Náves', 'Vidov, Náves'),
     sim('10', 24, go('Kaliště', 'Vidov, Náves', '15:12', '15:12'), go('Vidov, Náves', 'Kaliště', '15:13', '15:11')))

CUR = '325011'      # every bus goes from Hodějovice round Pražské sídliště and back: one row a line
line(CUR, core('Staré Hodějovice, Náves', 'Nové Hodějovice - točna', 'Mladé - točna', NA, PS, IGY, 'Pražské sídliště'),
     sim('11', 20, go('Nové Hodějovice - točna', 'Nové Hodějovice - točna', '15:13', '15:13', starts=True)),
     sim('11 Staré Hodějovice', 20, go('Staré Hodějovice, Náves', 'Staré Hodějovice, Náves', '15:00', '15:00', starts=True)))

CUR = '325012'      # one circuit: Husova kolonie and Slévárenská by turns, as the real minutes run
line(CUR, core(MA, 'Švábův Hrádek', PS, SN, NA, 'Husova kolonie', 'Slévárenská'),
     sim('12', 60, go(MA, 'Husova kolonie', '15:21', '15:21', starts=True, notvia=[S('Okružní - točna')]), go('Husova kolonie', MA, '15:07', '15:07', starts=True),
         go(MA, 'Slévárenská', '14:51', '13:51'), go('Slévárenská', MA, '14:33', '14:33')), anchor='14:50')

CUR = '325013'
line(CUR, core(PA, 'Metropol', NA, 'Pohůrka - kulturní dům', 'Srubec, Náves', 'Srubec, Na Štětkách'),
     sim('13', 20, go('Srubec, Na Štětkách', PA, '14:30', '14:30'), go(PA, 'Srubec, Na Štětkách', '15:33', '15:33')), anchor='14:40')

CUR = '325014'      # every 90 as from 14:15 to 17:02: two buses to U SCANIE, the third to Areál VŠTE
line(CUR, core('Vltava', 'Výstaviště', PS, 'Rozcestí Hlinsko', 'Nové Vráto - U SCANIE', 'Areál VŠTE'),
     sim('14', 90, go('Vltava', 'Nové Vráto - U SCANIE', ['14:45', '15:15'], '15:15'), go('Nové Vráto - U SCANIE', 'Vltava', ['15:32', '16:02'], '15:32')),
     sim('14 Areál VŠTE', 90, go('Vltava', 'Areál VŠTE', '15:45', '15:45'), go('Areál VŠTE', 'Vltava', '15:00', '15:00')))

CUR = '325016'
line(CUR, core(NA, 'Metropol', 'Litvínovice', 'Litvínovice, Mokré, Točna'), sim('16', 30, go(NA, 'Litvínovice, Mokré, Točna', '15:10', '15:10'), go('Litvínovice, Mokré, Točna', NA, '15:10', '15:10')))

CUR = '325018'      # 12 leaves Máj in the same minute, as the real 14:21, 14:51 and 15:21 do; both roads by Areál VŠTE, which costs no bus
line(CUR, core(MA, 'Vltava střed', 'hřbitov', 'Areál VŠTE', 'Rozcestí Hlinsko', NA), sim('18', 30, go(MA, NA, '15:21', '15:21'), go(NA, MA, '16:30', '16:30')), anchor='16:20')

CUR = '325019'
line(CUR, core(NA, 'Metropol', 'Planá, Náves', 'Homole', 'Homole, Nové Homole', 'Homole, Nové Homole, Korosecký dvůr'),
     sim('19', 60, go(NA, 'Homole, Nové Homole', '15:27', '15:27'), go('Homole, Nové Homole', NA, '16:00', '16:00', starts=True)),
     sim('19 Korosecký dvůr', 60, go(NA, 'Homole, Nové Homole, Korosecký dvůr', '14:57', '14:57'), go('Homole, Nové Homole, Korosecký dvůr', NA, '15:27', '15:27')))

# 21, 22 and 23 end in the square; 21 and 22 really go round it and straight back
CUR = '325021'
line(CUR, core(NPO, NA, 'Havlíčkova kolonie - Aspera'), sim('21', 20, go(NPO, 'Havlíčkova kolonie - Aspera', '15:02', '15:00'), go('Havlíčkova kolonie - Aspera', NPO, '15:24', '15:24')))
CUR = '325022'
line(CUR, core(NPO, NA, 'Metropol', 'Nemocnice'), sim('22', 20, go(NPO, 'Nemocnice', '15:11', '15:10', lay=1), go('Nemocnice', NPO, '15:31', '15:31')))
CUR = '325023'
line(CUR, core(NPO, SN, PS, 'Parkoviště Jírovcova'), sim('23', 10, go(NPO, 'Parkoviště Jírovcova', '15:11', '15:11'), go('Parkoviště Jírovcova', NPO, '15:08', '15:08')))

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))
