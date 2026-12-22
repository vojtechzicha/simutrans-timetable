"""The Simutrans lines of the Svitavsko sheet: for each line of the timetable its rows (the road of a real trip, the minutes). Rules: kb/rules/bus-sheets.md
"Simplified cards", "Spacing on a shared road", "Real frequency and real ends". Texts are in set_lines.py, minutes of the interval lines in minutes.py.
B(name, every, road out, road back): a line there and back at an interval; X: every 480 on the real minutes; more pairs of rows only where named."""
from lines_lib import *
D = {}                                                   # line -> {core: [...], sims: [dict(name, every, legs, window)]}
M = {}                                                   # Simutrans line -> the first slot from 12:00 of each row
exec(open(os.path.join(ROOT, 'authoring', 'minutes.py'), encoding='utf-8').read())
def L_(line, *core): CUR[0] = line; D[line] = dict(core=list(core), sims=[])
def B(name, every, *rows, window=None):
    legs = [iv(r[0], m, **(r[1] if len(r) > 1 else {})) if isinstance(r, tuple) and isinstance(r[0], (dict, tuple)) else iv(r, m) for r, m in zip(rows, M[name])]
    assert len(rows) == len(M[name]), name
    D[CUR[0]]['sims'].append(dict(name=name, every=every, legs=legs, **({'window': list(window)} if window else {})))
def X(name, *rows, window=('12:00', '20:00')):
    D[CUR[0]]['sims'].append(dict(name=name, every=480, window=list(window), legs=[r if isinstance(r, dict) else ex(r[0], *r[1], **(r[2] if len(r) > 2 else {})) for r in rows]))

SA, SZ, LI, PL = 'Svitavy, autobusové nádraží', 'Svitavy, železniční stanice', 'Litomyšl, autobusové nádraží', 'Polička, autobusová stanice'
MT, J, HK = 'Moravská Třebová, autobusové nádraží', 'Jevíčko, náměstí', 'Hradec Králové, Terminál HD'
VM, HO, PA = 'Vysoké Mýto, autobusové nádraží', 'Holice, autobusové nádraží', 'Pardubice, Hlavní nádraží'
BN, PO, BO = 'Březová nad Svitavou, náměstí', 'Brněnec, Moravská Chrastová, pošta', 'Bohuňov, náves'

# ------------------------------------------------------------------------------------------------ from Svitavy
L_('036', SZ, LI, VM, HO, HK)
B('036', 60, P('14:05', fr='Svitavy'), P('14:05', fr='Hradec'))
L_('800', J, 'Městečko Trnávka, kulturní dům', MT, SA)
B('800', 60, P('13:50'), P('15:05'))
X('800 Biskupice', (P('15:03'), ['15:03']), (P('15:14'), ['15:14'], dict(lay=0)), window=('14:00', '16:00'))
L_('801', LI, 'Janov, pošta', SA, SZ)
B('801', 60, (P('16:20'), dict(core=SA)), P('16:12'))
L_('802', SA, 'Hradec nad Svitavou, obecní úřad', 'Radiměř, točna')
X('802', (P('16:35'), ['12:57', '15:04', '16:35', '18:19']), (P('15:43'), ['11:43', '13:33', '15:43', '17:08'], dict(lay=1)))
L_('803', SA, 'Kamenná Horka, horní')
X('803', (P('13:05'), ['13:05', '15:15', '17:35']), (P('15:35'), ['13:25', '15:35', '17:55']))
L_('804', SA, 'Banín, obecní úřad', 'Vítějeves, zdravotní středisko', BO)
X('804', (P('17:14'), ['14:45', '17:14', '19:30']), (P('12:49'), ['12:49', '15:44', '18:14']))
L_('805', SA, 'Opatov, obecní úřad', 'Česká Třebová, Terminál Jana Pernera')
OP, RO_ = 'Opatovec, hostinec', 'Opatov, rozcestí Opatovec'      # two roads: round by Opatovec, and straight (out by Třebovice)
B('805', 240, (P('17:05'), dict(via=[OP])), (P('14:10'), dict(via=[OP])), (P('15:05'), dict(notvia=[OP])), (P('16:20'), dict(notvia=[OP])), window=('14:00', '18:00'))
L_('808', SA, 'Opatovec, hostinec', 'Dětřichov, Víska')
B('808', 90, P('16:08'), (P('16:34'), dict(lay=1)))
L_('809', SA, 'Radiměř, lihovar', 'Rohozná, škola', 'Svojanov, rozcestí')
B('809', 120, P('16:19'), P('15:27'))
L_('811', SA, 'Vendolí, škola', 'Karle, škola', 'Čistá, pohostinství', LI)
B('811', 120, P('14:20', fr='Svitavy'), P('14:55'))
B('811 Vendolí', 120, P('15:15'), P('11:52'))
L_('850', SA, BN, PO)
B('850', 90, (P('14:34'), dict(core='Březová nad Svitavou, železniční stanice')), (P('16:18'), dict(knot='Březová nad Svitavou, železniční stanice')))
L_('851', SA, 'Pohledy, bytovka', BN, PO)
B('851', 90, (P('15:10'), dict(core=BN)), (P('16:55'), dict(knot=BN)))
L_('852', BN, PO, 'Študlov, točna')
X('852', (P('14:40'), ['12:25', '14:40', '15:40', '18:25'], dict(knot=PO)), (P('12:45'), ['12:45', '15:00', '16:10', '18:45'], dict(core=PO)))
L_('853', BN, 'Bělá nad Svitavou, prodejna', 'Vítějeves, zdravotní středisko', BO)
B('853', 90, (P('14:40'), dict(core='Vítějeves, zdravotní středisko')), (P('15:50'), dict(knot='Vítějeves, zdravotní středisko')))
L_('880', SA, 'Koclířov, pošta', MT)
B('880 + 882', 60, P('14:03'), (P('13:48', L='882'), dict(lines=['882'])), P('14:20'))
L_('882', MT, 'Borušov, točna')
# the fast 910 by Rudoltice runs on as 870 with passengers on board (registers/PAK/through.tsv): one line 910 + 870 on Orlickoústecko; here only the slow one by Luková
L_('910', SA, 'Opatov, obecní úřad', 'Anenská Studánka, rozcestí', 'Luková, náměstí', 'Lanškroun, autobusové nádraží')
B('910 Luková', 120, (P('13:35'), dict(core='Anenská Studánka, rozcestí')), (P('14:30'), dict(via=['Luková, náměstí'])))
# ------------------------------------------------------------------------------------------------ from Litomyšl
L_('814', LI, VM, HO, PA)
X('814', (P('14:25'), ['11:20', '14:25']), (P('17:18'), ['15:53', '17:18']))
B('814 Holice', 160, (P('12:45'), dict(notvia=[PA])), (P('13:48'), dict(notvia=[PA])))
L_('816', LI, 'Dolní Újezd, pošta', 'Budislav, hasičská zbrojnice', 'Proseč, náměstí')
PR = 'Proseč, náměstí'; DE = 'Desná, obecní úřad'
B('816', 120, (P('15:50'), dict(notvia=[DE])), P('12:45'))
B('816 Desná', 120, (P('15:00'), dict(via=[DE])), P('17:35'))
B('816 Budislav', 120, (P('16:20'), dict(core=DE)), (P('20:20'), dict(knot=DE)))
L_('818', LI, 'České Heřmanice, náměstí', 'Choceň, železniční stanice')
B('818', 60, P('13:55'), P('14:36'))
L_('819', LI, 'Morašice, obecní úřad', 'Nové Hrady, náměstí')
B('819', 120, P('12:50'), (P('16:32'), dict(notvia=['Makov, Haberka'])))
B('819 Haberka', 120, P('16:25'), (P('15:25'), dict(via=['Makov, Haberka'])))
L_('901', LI, 'Sloupnice, autobusová stanice', 'Ústí nad Orlicí, autobusové nádraží')
B('901', 60, P('13:41'), (P('14:28'), dict(core='Sloupnice, autobusová stanice')))
X('901 Vlčkov', (P('15:45'), ['13:45', '15:45']), (P('16:00'), ['14:00', '16:00'], dict(lay=0)), window=('13:00', '17:00'))
L_('921', VM, 'Cerekvice nad Loučnou, hostinec', LI)
B('921', 120, (P('17:18'), dict(via=['Řídký'])), (P('16:18'), dict(via=['Řídký'])))
B('921 Nová Sídla', 120, (P('12:50'), dict(via=['Nová Sídla'])), (P('15:10'), dict(via=['Nová Sídla'])))
# ------------------------------------------------------------------------------------------------ from Polička
KR = 'Horní Újezd, Krásnoves'; FL, STR = 'Široký Důl, Flídr', 'Polička, Střítež'
L_('824', PL, 'Sebranice, obecní úřad', 'Dolní Újezd, pošta', LI)
B('824', 120, (P('14:50', fr='Polička'), dict(notvia=[KR])), P('14:50', fr='Litomyšl'))
X('824 Krásnoves', (P('16:45'), ['16:45'], dict(via=[KR])), (P('17:30'), ['17:30']), window=('16:00', '18:30'))
L_('825', PL, LI)
B('825', 60, P('14:35'), P('15:03'))
L_('827', PL, 'Široký Důl, kulturní dům', 'Sebranice, obecní úřad', LI)
B('827', 120, (P('14:05'), dict(via=[FL])), (P('13:45'), dict(via=[FL])))
B('827 Střítež', 120, (P('13:25'), dict(via=[STR], core='Široký Důl, kulturní dům')), (P('14:45'), dict(via=[STR])))
PM = 'Pomezí, škola'
L_('828', PL, 'Květná, hostinec', SA)
B('828', 80, (P('13:40'), dict(notvia=[PM])), (P('14:55'), dict(notvia=[PM])))
B('828 Pomezí', 80, (P('13:10', fr='Polička'), dict(via=[PM], core=SA)), (P('14:15'), dict(knot=SA, via=[PM])))
L_('830', PL, 'Proseč, náměstí', 'Chrudim, autobusová stanice', PA, HK)
X('830', (P('13:25'), ['13:25']), leg(P('4:40'), None, untimed=True), window=('12:00', '18:00'))
L_('833', PL, 'Telecí, Lukásova lípa')
X('833', (P('15:37'), ['13:37', '15:37']), (P('16:00'), ['14:00', '16:00'], dict(lay=1)), window=('13:00', '17:00'))
L_('834', PL, 'Bystré, městský úřad', 'Svojanov, městečko', BO)
B('834', 120, P('14:40'), P('12:45'))
L_('835', PL, 'Nedvězí, obecní úřad', 'Bystré, městský úřad')
B('835', 120, (P('14:53'), dict(core='Nedvězí, obecní úřad')), P('15:23'))
L_('839', PL, 'Stašov, kostel', 'Rohozná, škola')
B('839', 120, P('14:45'), P('15:40'))
X('839 Bohuňov', (P('15:45'), ['15:45']), (P('14:06'), ['14:06']), window=('13:30', '17:00'))
L_('840', PL, 'Bystré, městský úřad', 'Olešnice, náměstí')
HL = 'Trpín, Hlásnice, rozcestí'      # out by Modřec as the 16:35, with the detour of the 14:35 to Hlásnice, točna, which has no other bus
B('840', 60, (way(part(P('16:35'), to=HL), part(P('14:35'), fr=HL)), dict(core='Bystré, městský úřad')), (P('14:44'), dict(knot='Bystré, městský úřad', kr=23, rt=42)))
L_('141', PL, 'Telecí, Lukásova lípa', 'Pustá Rybná, hostinec', 'Svratka, autobusová stanice')
B('141', 120, P('16:37'), (P('14:27'), dict(core=PL)))
# ------------------------------------------------------------------------------------------------ Moravská Třebová, Jevíčko, Městečko Trnávka
VO, DP = 'Velké Opatovice, autobusové stanoviště', 'Jevíčko, přehrada'
L_('861', MT, 'Křenov, pošta', J)
B('861 Velké Opatovice', 120, (P('14:40'), dict(via=[VO])), (P('14:48'), dict(via=[VO])))
B('861 přehrada', 120, (P('13:45'), dict(via=[DP])), (P('15:48'), dict(via=[DP])))
L_('862', J, 'Víska u Jevíčka, rozcestí', 'Vrážné, rozcestí', 'Kladky, ZŠ')
B('862', 120, (P('15:20'), dict(core='Víska u Jevíčka, rozcestí')), P('12:10'))
L_('864', PO, 'Křenov, pošta', 'Městečko Trnávka, kulturní dům', J)
X('864', (P('17:00'), ['15:20', '17:00'], dict(notvia=[J])), (P('16:15'), ['13:25', '16:15'], dict(core=PO)), window=('13:00', '18:00'))
KRE = 'Křenov, pošta'
X('864 Jevíčko', (P('13:30'), ['13:30']), (P('14:47'), ['14:47']), (P('15:55'), ['15:55'], dict(notvia=['Městečko Trnávka, kulturní dům'])), empty(KRE, BN, 22), window=('13:00', '17:00'))
L_('865', 'Městečko Trnávka, kulturní dům', 'Městečko Trnávka, Stará Roveň', 'Vranová Lhota, obecní úřad')
B('865', 120, (P('15:15'), dict(core='Městečko Trnávka, Plechtinec')), (P('12:20'), dict(knot='Městečko Trnávka, Plechtinec')))
L_('881', MT, 'Kunčina, obecní úřad', 'Kunčina, Nová Ves, točna')
B('881', 60, P('15:50'), (P('16:08'), dict(lay=1)))
L_('883', MT, 'Rozstání, železniční zastávka', 'Malíkov, náves', 'Městečko Trnávka, kulturní dům')
B('883', 120, (P('14:35'), dict(core='Rozstání, železniční zastávka')), (P('15:15'), dict(knot='Rozstání, horní')))
L_('884', J, 'Jevíčko, léčebna', 'Jevíčko, Zadní Arnoštov')
X('884', (P('12:25', fr=J), ['12:25', '14:30', '15:30'], dict(core='Jevíčko, Svitavská')), (P('15:38'), ['12:38', '14:43', '15:43'], dict(knot='Jevíčko, Svitavská')))
# ------------------------------------------------------------------------------------------------ town lines, coach
WP = 'MHD Polička 1 + 2 + 3'
L_('685001', PL, 'Široký Důl, kulturní dům')
B(WP, 240, P('13:10'), (P('13:45', L='685002'), dict(lines=['685002'])), (P('15:05', L='685003'), dict(lines=['685003'])), P('15:30'), window=('13:00', '16:00'))
L_('685002', PL, 'Polička, Penzion')
L_('685003', PL, 'Polička, Modřec, rybník')
L_('685010', LI, 'Litomyšl, Nedošín, točna', 'Litomyšl, Pazucha')
B('MHD Litomyšl', 360, (way(part(P('12:15')), part(P('13:00')), part(P('13:15'))), dict(via=['Litomyšl, Kornice'], notvia=['Litomyšl, Lidická', 'Litomyšl, Pazucha'])), P('14:15'), (P('15:25'), dict(lay=1)), (P('16:30'), dict(via=['Litomyšl, Lidická'])))
OM = 'Olomouc, Tržnice plocha'
L_('721852', OM, MT, SA, LI, HK)
X('721852', (P('7:35'), ['7:35']), (P('11:40'), ['11:40']), window=('7:00', '13:00'))
CM = 'Praha, Černý Most'
L_('680075', PL, 'Skuteč, náměstí', 'Chrudim, autobusová stanice', 'Čáslav, autobusová stanice', CM)
X('680075', (P('15:00'), ['15:00']), (P('16:45'), ['16:45']), window=('14:00', '18:00'))
