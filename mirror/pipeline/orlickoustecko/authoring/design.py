"""The Simutrans lines of the Orlickoústecko sheet: for each line of the timetable its rows (the road of a real trip or of consecutive real trips, the
minutes). Rules: kb/rules/bus-sheets.md "Simplified cards", "Spacing on a shared road", "Real frequency and real ends". Texts are in set_lines.py, minutes of the interval lines in minutes.py.
B(name, every, road out, road back): a line there and back; Q: the same with more than two rows, one minute a row; X: every 480 on the real minutes.
P('13:40', 'Koruna', fr='Lanškroun') = the real trip that leaves its first stop at 13:40."""
from lines_lib import *
D = {}                                                   # line -> {core: [...], sims: [dict(name, every, legs, window)]}
M = {}                                                   # Simutrans line -> the first slot from 12:00 of every row, all lines at an interval
exec(open(os.path.join(ROOT, 'authoring', 'minutes.py'), encoding='utf-8').read())
def L_(line, *core): CUR[0] = line; D[line] = dict(core=list(core), sims=[])
def row(x):
    """a row = a road, or (road,), or (road, {its settings}); a road = a real trip or (stops, minutes)"""
    if isinstance(x, dict) or isinstance(x[0], list): return x, {}
    return x[0], (x[1] if len(x) > 1 else {})
def Q(name, every, *rows, window=None):
    assert len(M[name]) == len(rows), name
    d = dict(name=name, every=every, legs=[r if isinstance(r, dict) and r.get('untimed') else iv(row(r)[0], m, **row(r)[1]) for r, m in zip(rows, M[name])])
    if window: d['window'] = list(window)
    D[CUR[0]]['sims'].append(d)
def B(name, every, out, back, o={}, b={}): Q(name, every, (out, o), (back, b))
def X(name, *rows, window=('12:00', '20:00')):
    D[CUR[0]]['sims'].append(dict(name=name, every=480, window=list(window), legs=[r if isinstance(r, dict) else ex(r[0], *r[1], **(r[2] if len(r) > 2 else {})) for r in rows]))

LA, MT = 'Lanškroun, autobusové nádraží', 'Moravská Třebová, autobusové nádraží'
US, UZ, CT = 'Ústí nad Orlicí, autobusové nádraží', 'Ústí nad Orlicí, železniční stanice', 'Česká Třebová, Terminál Jana Pernera'
VM, CK, CZ = 'Vysoké Mýto, autobusové nádraží', 'Choceň, kino', 'Choceň, železniční stanice'
LE, OEZ, ZA, JA = 'Letohrad, autobusové nádraží', 'Letohrad, OEZ', 'Žamberk, autobusové nádraží', 'Jablonné nad Orlicí, autobusová stanice'
KR, KZ, LI, DC = 'Králíky, autobusová stanice', 'Králíky, železniční stanice', 'Litomyšl, autobusové nádraží', 'Dolní Čermná, náměstí'

# ------------------------------------------------------------------------------------------------ Lanškroun, Moravská Třebová
L_('860', LA, 'Rychnov na Moravě, kostel', MT); RH = 'Rychnov na Moravě, horní'
B('860', 120, P('15:40', fr='Lanš'), P('14:45', fr='Mor'), dict(notvia=[RH]), dict(notvia=[RH]))
B('860 Rychnov horní', 120, P('12:40', fr='Lanš'), P('13:40', fr='Mor'), dict(via=[RH]), dict(via=[RH]))
L_('870', LA, 'Tatenice, točna', 'Třebařov, škola', MT); KT = 'Koruna, točna'; TT = 'Tatenice, točna'; SA = 'Svitavy, autobusové nádraží'; AS = 'Anenská Studánka, rozcestí'
Q('910 + 870', 120, (P('16:05', fr='Svi', L='910'), dict(lines=['910'], note='on as 870')), (P('18:45', fr='Lanš'), dict(core='Třebařov, škola')), (P('15:35', fr='Mor'), dict(note='on as 910')), (P('15:20', fr='Lanš', L='910'), dict(lines=['910'])))
B('870', 120, P('14:30', fr='Lanš'), P('14:35', fr='Mor'), dict(core='Třebařov, škola'))
Q('870 + 871', 90, (P('12:00', fr='Lanš'), dict(note='on as 871')), on(P('15:14', fr='Tat', L='871'), '871'), (P('13:44', fr='Cot', L='871'), dict(lines=['871'], note='on as 870')), on(P('14:19', fr='Tat'), '870'))
L_('904', DC, 'Dolní Dobrouč, Na Rychtě', US, LA); RT = 'Rudoltice, točna'
Q('904 + 907', 60, (P('14:01', fr='Dol'), dict(note='on as 907')), (P('14:38', fr='Úst', L='907'), dict(lines=['907'])), (P('14:46', fr='Lanš', L='907'), dict(lines=['907'], note='on as 904')), (P('14:25', fr='Úst'),))
L_('906', US, 'Ústí nad Orlicí, Dolní Houžovec', LA); DH = 'Dolní Houžovec'
B('906', 120, way(part(P('12:50', fr='Úst')), part(P('15:40', fr='Úst'), fr=DH)), way(part(P('4:25', fr='Lanš'), to=DH), part(P('13:20', fr='Úst'))),
  dict(core=DH), dict(knot=DH))
L_('911', LA, RT, 'Dolní Dobrouč, Na Rychtě', LE)
B('911', 60, P('14:36', fr='Lanš'), P('15:36', fr='Leto'))
L_('912', LA, 'Bystřec, kostel', JA)
B('912', 60, P('14:29', fr='Lanš'), P('14:52', fr='Jab'))
L_('913', LA, DC, 'Verměřovice, železniční zastávka', LE, OEZ); JK = 'Dolní Čermná, Jakubovice'
B('913', 60, P('13:36', 'Letohrad, OEZ', fr='Lanš'), way(([OEZ, LE], [0, 3]), part(P('12:41', fr='Leto'))), dict(core=LE), dict(knot=LE))
B('913 Dolní Čermná', 120, P('14:36', JK, fr='Lanš'), P('15:05', JK, fr='Dol'), dict(via=[JK]), dict(via=[JK]))
L_('934', LA, 'Luková, náměstí', 'Třebovice, pila', CT)
B('934', 60, P('14:40', fr='Lanš'), P('14:37', fr='Čes'))
L_('935', CT, 'Česká Třebová, Skuhrov, křižovatka', 'Ostrov, pošta', LA)
_skv = 'Lanškroun, Skleněný vrch'
B('935', 120, P('18:33', fr='Čes'), way(part(P('13:46', fr='Lanš', L='907'), to='Ostrov, pošta'), part(P('15:06', fr='Ost'))), dict(core='Ostrov, pošta'), dict(knot='Ostrov, pošta'))

# ------------------------------------------------------------------------------------------------ Lanškroun, Štíty, Králíky, Výprachtice
L_('950', LA, 'Horní Heřmanice, křižovatka', 'Štíty, náměstí', 'Červená Voda, obecní úřad', KR)
Q('950 + 980', 60, (P('14:37', fr='Lanš'), dict(note='on as 980')), (P('14:38', fr='Král', L='980'), dict(lines=['980'])), (P('14:32', fr='Žam', L='980'), dict(lines=['980'], note='on as 950')), (P('14:22', fr='Král'),))
X('950 Štíty', (P('12:57', fr='Král'), ['12:57']), (P('14:03', fr='Štíty'), ['14:03']), window=('12:30', '15:00'))
X('950 Albrechtice', (P('13:47', fr='Lanš'), ['13:47']), (P('14:00', fr='Alb'), ['14:00']), window=('13:30', '14:30'))
L_('954', KR, 'Králíky, Boříkovice, kostel', 'Červená Voda, obecní úřad', 'Červená Voda, Moravský Karlov, točna')
B('954', 120, P('15:16', fr='Král'), P('14:31', fr='Čer'), dict(core='Králíky, Heřmanice'))
L_('964', LA, 'Výprachtice, škola', 'Horní Heřmanice, křižovatka', 'Orličky, obecní úřad', JA); VY = 'Výprachtice, škola'; BY = 'Bystřec, kostel'
B('964', 120, P('15:46', fr='Lanš'), P('15:30', fr='Jab'), dict(core=VY, notvia=['Výprachtice, Koburk']), dict(knot=VY, notvia=['Výprachtice, Koburk']))
X('964 Horní Heřmanice', (P('14:31', fr='Lanš'), ['12:21', '14:31', '16:21']), (P('15:06', fr='Horní'), ['12:56', '15:06', '17:01']), window=('12:00', '17:30'))
X('964 Výprachtice', (way(part(P('12:20', fr='Jab')), part(P('12:41', fr='Výpr'))), ['12:20'], dict(knot=VY)), (P('13:10', fr='Jab'), ['13:10'], dict(core='Orličky, obecní úřad', notvia=[BY])),
  (P('14:01', fr='Výpr'), ['14:01'], dict(knot='Orličky, obecní úřad')), (way(part(P('14:30', fr='Jab')), part(P('14:51', fr='Výpr'))), ['14:30'], dict(knot=VY)), window=('12:00', '15:30'))
L_('951', KZ, KR, 'Hanušovice, železniční stanice')
B('951', 120, P('15:19', fr='Král'), P('16:06', fr='Han'))
L_('953', KR, 'Králíky, Horní Lipka, konečná', 'Králíky, Dolní Hedeč, klášter'); HL = 'Králíky, Horní Lipka, konečná'
Q('953', 160, (P('13:43', fr='Král'),), (P('13:53', fr='Král'), dict(knot=KR, lay=1)), (P('14:21', fr='Král'),))
L_('980', ZA, 'Pastviny, centrum', 'Mladkov, kostel', KR, 'Dolní Morava, Velká Morava, konečná')
B('980 Dolní Morava', 90, P('12:49', fr='Král'), P('14:48', fr='Dol'), dict(knot=KR), dict(core=KR))

# ------------------------------------------------------------------------------------------------ Jablonné, Letohrad, Žamberk
L_('963', ZA, 'Líšnice, prodejna', 'Nekoř, náměstíčko', JA, LE)
Q('963 + 960', 60, (P('14:35', fr='Žam'),), (P('14:10', fr='Jab', L='960'), dict(lines=['960'], core=LE, note='the bus leaves as 960')), (P('14:30', fr='Leto', L='960'), dict(lines=['960'], knot=LE)), (P('14:56', fr='Jab'), dict(note='the bus leaves as 963')))
L_('961', JA, 'Jamné nad Orlicí, Na brodě')
B('961', 90, P('15:20', fr='Jab'), P('15:35', fr='Jam'), {}, dict(lay=1))
L_('962', JA, 'Sobkovice, kostel', 'Těchonín, kostel')
Q('962', 120, (P('15:25', fr='Jab'),), (P('15:35', fr='Sob'), dict(lay=1)), (P('14:50', fr='Jab'),))
L_('970', LE, 'Lukavice, obecní úřad', ZA)
B('970', 30, P('15:06', fr='Leto'), P('15:05', fr='Žam'), dict(notvia=[OEZ]), dict(notvia=[OEZ]))
X('970 OEZ', (P('13:30', fr='Žam'), ['13:30'], dict(starts=True)), (P('14:08', fr='Leto'), ['14:08'], dict(starts=True)), window=('13:00', '15:00'))
L_('971', 'Letohrad, kulturní dům', LE, 'Nekoř, náměstíčko', 'Klášterec nad Orlicí, škola', 'České Petrovice, křižovatka na Adam')
B('971', 80, P('15:30', fr='Leto'), P('14:34', fr='České'), dict(knot=LE, core='Klášterec nad Orlicí, škola'), dict(core=LE))
L_('972', LE, 'Písečná, vlek', 'Hnátnice, prodejna', US); ZH = 'Žampach, Hlavná, točna'
B('972', 120, P('16:51', fr='Úst'), P('15:32', fr='Leto'), dict(notvia=[ZH]), dict(core=US))
B('972 Žampach', 120, P('15:36', fr='Úst'), P('16:32', fr='Leto'), dict(via=[ZH]), dict(core=US))
L_('973', US, 'Dolní Dobrouč, Lanšperk, železniční zastávka', LE)
X('973', (P('14:41', fr='Úst'), ['13:41', '14:41', '15:41']), (P('14:59', fr='Leto'), ['14:03', '15:03', '16:03']), window=('13:30', '16:30'))
L_('982', ZA, 'Česká Rybná, dolní točna', 'Rybná nad Zdobnicí, škola', 'Slatina nad Zdobnicí, škola'); CR = 'Česká Rybná, dolní točna'
X('982', (P('15:00', fr='Žam'), ['12:25', '15:00', '18:35'], dict(core=CR)), (P('15:47', fr='Slat'), ['13:07', '15:47', '19:17'], dict(knot=CR)), window=('12:00', '20:00'))
L_('243', 'Bartošovice v Orlických horách, Neratov', 'Bartošovice v Orlických horách, obecní úřad', 'Kunvald, Kampelička', 'Žamberk, divadlo')
X('243', (P('13:34', fr='Bar'), ['13:34']), (P('13:49', fr='Kun'), ['13:49']), (P('14:15', fr='Bar'), ['14:15']), (P('15:07', fr='Žam'), ['15:07']), window=('13:30', '15:30'))
L_('902', UZ, US, ZA, 'Kunvald, Kampelička', 'Rokytnice v Orlických horách, železniční stanice')
B('902', 60, P('11:41', fr='Úst'), P('15:00', fr='Rok'), dict(core=ZA), dict(knot=ZA, core=US))

# ------------------------------------------------------------------------------------------------ Ústí nad Orlicí, Česká Třebová
L_('900', CT, 'Dlouhá Třebová, prodejna', US)
B('900', 30, P('14:02', fr='Čes'), P('14:18', fr='Úst'))
L_('903', US, 'Orlické Podhůří, Rviště', 'Brandýs nad Orlicí, železniční stanice', CZ, VM)
B('903', 120, P('14:15', fr='Vys'), P('14:17', fr='Úst'), dict(knot=CZ), dict(core='Orlické Podhůří, Rviště'))
Q('903 + 940', 120, (P('15:17', fr='Úst'), dict(note='on as 940')), on(P('16:30', fr='Cho', L='940'), '940'), (P('15:04', fr='Slou', L='940'), dict(lines=['940'], note='on as 903')), on(P('18:32', fr='Cho'), '903'))
L_('905', US, 'Hrádek, Jednota', 'Brandýs nad Orlicí, splav')
B('905', 120, P('14:16', fr='Úst'), P('15:04', fr='Bra'))
L_('920', VM, 'Zálší, škola', US)
X('920', (P('14:20', fr='Vys'), ['12:20', '14:20', '16:20']), (P('16:16', fr='Úst'), ['12:56', '14:51', '16:16']), window=('12:00', '17:30'))
L_('930', CT, 'Němčice, transformátor', LI); SV = 'Česká Třebová, Svinná'
B('930', 80, P('15:40', fr='Čes'), P('16:30', fr='Lit'), dict(notvia=[SV]), dict(notvia=[SV]))
B('930 Svinná', 80, P('14:58', SV, fr='Čes'), P('4:43', SV, fr='Lit'), dict(), dict())
L_('931', CT, US, 'Vamberk, náměstí', 'Rychnov nad Kněžnou, nemocnice', 'Kvasiny, Škoda Auto'); RN = 'Rychnov nad Kněžnou, nemocnice'
VA = 'Vamberk, náměstí'
X('931', (P('12:26', fr='Úst'), ['12:26']), (P('14:22', fr='Kva'), ['14:22']), empty(US, VA, 35), (P('17:40', fr='Vam'), ['17:40'], dict(starts=True)), window=('12:00', '18:30'))
X('931 Česká Třebová', (P('13:22', fr='Čes'), ['13:22', '17:22']), (P('15:14', fr='Rych'), ['15:14', '18:44'], dict(core=US)), window=('13:00', '20:00'))
L_('932', CT, 'Řetůvka, křižovatka', 'Sloupnice, autobusová stanice', VM); RE, SLO = 'Řetůvka, křižovatka', 'Sloupnice, autobusová stanice'
B('932', 80, P('14:21', fr='Čes'), P('14:33', fr='Vys'), dict(core=RE), dict(core=SLO))
L_('933', LI, 'Česká Třebová, Kozlov, křižovatka', CT)
B('933', 120, P('16:20', fr='Lit'), P('17:10', fr='Čes'))
L_('991', VA, RN, 'Hradec Králové, Terminál HD')
X('991', (P('13:15', fr='Rych'), ['13:15']), (P('15:05', fr='Hra'), ['15:05']), empty(VA, RN, 14), window=('13:00', '16:30'))
L_('705100', UZ, US, 'Ústí nad Orlicí, Hylváty, Dukla', 'Ústí nad Orlicí, Kerhartice, splav'); KS = 'Ústí nad Orlicí, Kerhartice, splav'
_a, _b = P('12:50', fr='Úst'), P('12:43', fr='Úst')
_tail = lambda t: (lambda st, tm: (st[max(i for i, z in enumerate(st) if z == UZ):], [x - tm[max(i for i, z in enumerate(st) if z == UZ)] for x in tm[max(i for i, z in enumerate(st) if z == UZ):]]))(t['S'], t['times'])
B('MHD Ústí nad Orlicí, bus station first', 80, part(_a, to=UZ), way(part(P('15:47', 'Kerhartice, Pod lesem', fr='Úst'), to=UZ), _tail(_a)), dict(core=UZ), dict())
B('MHD Ústí nad Orlicí, Hylváty first', 80, part(_b, to=UZ), way(part(P('14:55', fr='Úst'), to=UZ), _tail(_b)), dict(core=UZ), dict())

# ------------------------------------------------------------------------------------------------ Vysoké Mýto, Choceň
L_('940', VM, CK, CZ, 'Svatý Jiří, bytovky', US)
B('940', 120, P('15:15', fr='Vys'), P('15:46', fr='Úst'))
L_('943', CZ, CK, 'Kostelecké Horky', 'Borohrádek, autobusová stanice'); KH, BH = 'Kostelecké Horky', 'Borohrádek, autobusová stanice'
Q('943', 240, (P('12:40', fr='Cho'), dict(notvia=[BH])), (P('13:05', fr='Kos'), dict(lay=1)), (P('15:00', fr='Cho'),), (P('15:45', fr='Bor'),))
L_('922', VM, 'Cerekvice nad Loučnou, hostinec', 'Nové Hrady, náměstí'); NH = 'Nové Hrady, náměstí'; HR = 'Hrušová, prodejna'
Q('922', 160, (P('12:30', fr='Vys'), dict(notvia=[HR])), (P('14:33', fr='Nov'),), (P('15:00', fr='Vys'), dict(via=[HR])), (P('15:40', fr='Nov'),))
L_('923', VM, 'Zádolí, Stříhanov', NH, 'Proseč, náměstí'); JV = 'Javorník, horní'
B('923', 80, P('13:55', fr='Vys'), P('14:45', fr='Pro'), dict(notvia=[JV], core=NH), dict(notvia=[JV], knot=NH))
B('923 Javorník', 160, P('14:45', fr='Vys'), way(part(P('14:45', fr='Pro'), to=NH), part(P('16:50', fr='Nov'))), dict(via=[JV], core=NH), dict(via=[JV], knot=NH))
L_('924', VM, 'Řepníky, kulturní dům', 'Luže, Košumberk', 'Skuteč, náměstí')
X('924', (P('12:30', fr='Vys'), ['12:30', '14:30', '17:15'], dict(core='Luže, Košumberk')), (P('15:30', fr='Sku'), ['13:20', '15:30', '18:10']), window=('12:00', '19:30'))
L_('925', VM, 'Řepníky, kulturní dům', 'Luže, autobusová stanice'); PO = 'Řepníky, Popovec'; LU = 'Luže, autobusová stanice'
Q('925', 120, (P('13:30', fr='Vys'),), (P('14:20', fr='Luž'),), (part(P('17:35', fr='Vys'), to=PO), dict(core='Vysoké Mýto, Domoradice', notvia=['Řepníky, Pěšice'])), (P('15:10', fr='Řep'), dict(notvia=[LU], lay=0)))
L_('926', VM, 'Sruby, střed', CK); TY = 'Týnišťko, náves'
Q('926', 180, (P('14:40', fr='Vys'), dict(notvia=[TY])), (P('15:07', fr='Cho'), dict(via=[TY])), (P('12:40', fr='Vys'), dict(via=[TY])), (P('13:25', fr='Cho'), dict(notvia=[TY])))
L_('927', VM, 'Vraclav, náves', 'Jenišovice, obecní úřad', LU); JE = 'Jenišovice, obecní úřad'
B('927', 120, P('18:20', fr='Vys'), way(part(P('15:30', fr='Luž'), to=JE), part(P('12:45', fr='Jen'))), dict(core='Vraclav, Sedlec'), dict(knot=JE))
for x in D.values():                                     # the slots of every row at its own first stop, also of the rows without a time
    for s in x['sims']:
        for g, sl in zip(s['legs'], rowslots(s['every'], s['legs'])): g['_sl'] = sl
