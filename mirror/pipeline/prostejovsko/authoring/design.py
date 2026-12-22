"""The Simutrans lines of the Prostějovsko sheet: for each line of the timetable its rows (the road of a real trip or of consecutive real trips, the
minutes). Rules: kb/rules/bus-sheets.md "Simplified cards", "Spacing on a shared road", "Real frequency and real ends". Texts are in set_lines.py.
B(name, every, (road out, minutes), (road back, minutes)): a line there and back; X the same every 480 on the real minutes; more pairs = more rows."""
from lines_lib import *
D = {}                                                   # line -> {core: [...], sims: [dict(name, every, legs, window)]}
M = {}                                                   # Simutrans line -> (minutes out, minutes back): the first slot from 12:00, all lines at an interval
exec(open(os.path.join(ROOT, 'authoring', 'minutes.py'), encoding='utf-8').read())
def L_(line, *core):
    CUR[0] = line; D[line] = dict(core=list(core), sims=[])
def B(name, every, out, back, o={}, b={}):
    mo, mb = M[name]; D[CUR[0]]['sims'].append(dict(name=name, every=every, legs=[iv(out, mo, **o), iv(back, mb, **b)]))
def Q(name, every, *rows):
    """a line of more than two rows at an interval: (road, minutes, options) in the order the bus runs them"""
    D[CUR[0]]['sims'].append(dict(name=name, every=every, legs=[iv(r[0], r[1], **(r[2] if len(r) > 2 else {})) for r in rows]))
def X(name, *rows, window=('12:00', '20:00')):
    D[CUR[0]]['sims'].append(dict(name=name, every=480, window=list(window), legs=[r if isinstance(r, dict) else ex(r[0], *r[1], **(r[2] if len(r) > 2 else {})) for r in rows]))

PV, OT, AN = 'Prostějov, autobusová stanice', 'Olomouc, Tržnice plocha', 'Olomouc, autobusové nádraží'
KO, UP = 'Konice, autobusová stanice', 'Olšany u Prostějova, u parku'

# ------------------------------------------------------------------------------------------------ Prostějov – Olomouc, Lutín, Držovice
L_('400', PV, UP, 'Bystročice, obchod', OT, AN)
B('400', 90, P('17:50'), part(P('14:25')), dict(core=OT), dict(core=PV))
B('400 Bystročice', 90, P('13:00'), P('13:25'), dict(core=OT), dict(knot=OT, core=PV))
L_('401', PV, 'Smržice, ZŠ', 'Čelechovice na Hané, Světničky', 'Lutín, Sigma')
B('401', 60, P('14:45', 'Lutín, Sigma'), P('15:30', fr='Lutín'),
  dict(core='Světničky'), dict(knot='Světničky', core=PV))
L_('402', PV, 'Držovice, hlavní zastávka', 'Držovice, točna')
B('402', 60, P('15:35'), P('15:50'), {}, dict(lay=1))
L_('412', PV, 'Biskupice', UP, 'Lutín, Sigma')
B('412', 80, way(part(P('12:30'), to='Biskupice'), part(P('14:10'))), way(part(P('14:50'), to='Biskupice'), part(P('15:45'), fr='Biskupice')),
  dict(knot='Biskupice', core=UP), dict(knot=UP, core='Biskupice'))

# ------------------------------------------------------------------------------------------------ Tovačov, Přerov
L_('404', PV, 'Tovačov, autobusová stanice', 'Přerov, autobusové nádraží')
X('404', (P('12:45'), ['11:25', '12:45']), (P('13:35'), ['13:35', '15:00']), window=('11:00', '16:00'))
X('404 Biskupice', (P('14:15'), ['14:15']), (P('15:40'), ['15:40']), window=('14:00', '16:30'))
L_('405', PV, 'Hrubčice, obecní úřad', 'Tovačov, autobusová stanice', 'Oplocany')
TV, OV = 'Tovačov, autobusová stanice', 'Hrubčice, Otonovice'
for n, t, r in (('405', '16:50', P('18:00')), ('405 Bedihošť', '14:55', way(part(P('18:00'), to=TV), part(P('11:42'), to=OV), part(P('14:11'))))): B(n, 180, P(t), r, dict(core='Hrubčice, obecní úřad'), dict(knot='Hrubčice, obecní úřad', core=PV))

# ------------------------------------------------------------------------------------------------ Otaslavice, Brodek, Vyškov, Určice
L_('406', 'Otaslavice, pošta', 'Brodek u Prostějova', 'Nezamyslice, ZŠ')
BR = 'Brodek u Prostějova'
Q('406', 240, (P('15:30'), '13:30'), (P('14:50'), '14:30', dict(core=BR)), (P('15:30'), '15:30'), (way(part(P('13:25')), part(P('14:07', L='408'), to='Otaslavice, pošta')), '12:30', dict(core=BR)))
L_('408', PV, 'Otaslavice, pošta', 'Brodek u Prostějova', 'Podivice')
B('408', 120, P('14:40'), P('15:40'))
L_('409', PV, 'Vranovice-Kelčice, Vranovice', 'Dobrochov', 'Otaslavice, pošta')
Q('409', 160, (P('15:15'), '12:25'), (P('14:45'), '13:09'), (way(part(P('16:20')), part(P('14:15'), fr='Brodek u Prostějova')), '13:40'), (P('14:45'), '14:25'))
L_('410', PV, 'Určice, pošta', 'Myslejovice, Kobylničky')
B('410', 60, P('13:50'), P('15:40'))
L_('957', PV, 'Brodek u Prostějova', 'Drysice', 'Vyškov, autobusové nádraží')
B('957', 60, P('15:45'), P('16:47'))

# ------------------------------------------------------------------------------------------------ Plumlov, Drahany, Protivanov
L_('430', PV, 'Mostkovice, pomník', 'Ohrozim, obec', 'Plumlov, Soběsuky', 'Prostějovičky, točna')
B('430', 120, P('17:15'), P('15:40'), dict(core='Prostějovičky, točna'), dict(core='Krumsín, u kostela'))
B('430 Ohrozim', 120, P('16:10'), P('14:13'), dict(core='Prostějovičky, točna'), dict(core='Krumsín, u kostela'))
L_('431', PV, 'Plumlov', 'Drahany', 'Otinoves, dolní konec', 'Rozstání, Baldovec, točna')
OP = 'Otinoves, pohostinství'; KB = 'Rozstání, křižovatka Baldovec'
B('431', 90, P('18:45'), way(part(P('15:00'), to=KB), part(P('10:45'), fr=KB)), dict(core='Drahany'), dict(core='Drahany'))
X('431 Nové Sady', (P('12:25'), ['12:25']), (way(part(P('14:40')), ([OP, 'Otinoves, dolní konec'], [0, 1]), part(P('13:40'), fr='Otinoves, dolní konec')), ['14:40'], dict(core=OP)), window=('12:00', '16:00'))
L_('433', 'Protivanov, ZŠ', 'Protivanov', 'Drahany', 'Otinoves, obecní úřad')
ZS = 'Protivanov, ZŠ'; _cw = way(([ZS, 'Protivanov'], [0, 5]), part(P('14:20')))
X('433', (_cw, ['12:45'], dict(knot='Bousín', core='Drahany')), (_cw, ['14:15'], dict(knot='Bousín', core='Drahany')), (way(part(P('15:26')), (['Protivanov', ZS], [0, 2])), ['15:26'], dict(core='Bousín')), window=('12:30', '16:30'))
L_('434', PV, 'Ohrozim, obec', 'Lipová, točna', 'Protivanov')
B('434', 90, P('14:50', fr=PV), way(part(P('15:50'), to='Lipová, točna'), part(P('14:50', fr='Lipová'))), dict(core='Lipová, točna'), dict(knot='Lipová, točna', core=PV))
L_('435', 'Lipová, točna', 'Suchdol, Jednov', 'Brodek u Konice, náměstí', 'Horní Štěpánov, točna')
X('435', (P('13:15', fr='Lipová'), ['13:15']), (P('14:05'), ['14:05']), window=('13:00', '15:15'))
X('435 Skřípov', (P('13:15', fr='Horní'), ['13:15']), (P('14:19'), ['14:19']), window=('13:00', '15:15'))
L_('961', PV, 'Plumlov', 'Vícov', 'Protivanov', 'Boskovice, autobusové stanoviště')
B('961', 120, P('16:45'), P('18:00'), dict(core='Protivanov'), dict(core='Malé Hradisko'))
for n, r in (('961 Boskovice', P('14:40', fr='Boskovice')), ('961 Benešov', way(part(P('17:10')), part(P('18:00'))))): B(n, 240, P('15:15'), r, dict(core='Protivanov'), dict(knot='Protivanov', core='Malé Hradisko'))
X('961 Hamry', (P('12:40'), ['12:40', '13:45', '14:40']), (P('15:13'), ['13:21', '14:25', '15:13'], dict(core='Plumlov, Soběsuky')), window=('12:30', '15:30'))

# ------------------------------------------------------------------------------------------------ Kostelec, Konice, Kladky
L_('436', PV, 'Ptení', 'Brodek u Konice, náměstí', 'Horní Štěpánov, točna')
B('436', 90, P('15:15'), P('16:30'))
L_('437', PV, 'Kostelec na Hané, železniční stanice', 'Ptení', 'Stražisko, Maleny', KO)
Q('437', 240, (P('12:50'), '13:40', dict(core='Ptení')), (P('14:45', fr=KO), '14:43', dict(knot='Ptení', core=PV)), (P('15:40'), '15:40', dict(core='Ptení')), (P('16:35', fr=KO), '16:35', dict(knot='Ptení', core=PV)))
B('437 Maleny', 120, P('14:45', fr=PV), P('15:25'), dict(core='Ptení'), dict(knot='Ptení', core=PV))
L_('438', PV, 'Kostelec na Hané, Hospoda u pramene', 'Přemyslovice, sokolovna', KO)
B('438', 60, P('16:45', fr=PV), P('16:45', fr=KO),
  dict(core='Přemyslovice, obchod'), dict(knot='Přemyslovice, obchod', core=PV))
L_('439', KO, 'Pěnčín, obecní úřad', 'Čechy pod Kosířem, pošta', 'Drahanovice, železniční stanice', 'Lutín, Sigma', OT, AN)
B('439', 160, P('13:38'), P('15:05', 'Konice, autobusová'), {}, {})
B('439 Lutín', 120, P('15:35'), P('18:20'), dict(knot='Čechy pod Kosířem, pošta', core='Drahanovice, škola'), dict(core='Čechy pod Kosířem, sokolovna'))
L_('440', PV, 'Pěnčín, obecní úřad', KO, 'Kladky, ZŠ')
B('440', 90, way(part(P('16:15')), part(P('15:00'), fr=KO)), P('15:35'), dict(core=KO), dict(knot=KO, core=PV))
L_('441', PV, 'Čechy pod Kosířem, pošta', 'Pěnčín, obecní úřad', 'Raková u Konice', 'Polomí', 'Luká, náměstí')
B('441', 90, P('12:30'), way(part(P('13:38'), to='Polomí'), part(P('15:55'))), dict(core='Bohuslavice'), dict(knot='Bohuslavice', core=PV))
L_('442', 'Raková u Konice', 'Pěnčín, obecní úřad', 'Těšetice, pošta', OT, AN)
B('442', 90, P('16:30'), P('17:10'), {}, dict(knot=OT))
L_('443', KO, 'Suchdol, Jednov', 'Brodek u Konice, náměstí', 'Skřípov, střed')
X('443', (P('13:25'), ['13:25'], dict(core='Suchdol, Jednov')), (P('15:00'), ['15:00'], dict(core='Skřípov, střed')), (P('16:35'), ['16:35'], dict(core='Skřípov, střed')), window=('13:00', '17:30'))
L_('444', KO, 'Skřípov, střed', 'Lipová, točna', 'Horní Štěpánov, točna')
X('444', (P('12:20'), ['12:20'], dict(core='Skřípov, střed')), (P('14:35'), ['14:35'], dict(core='Suchdol, Jednov')), (P('16:35'), ['16:35']), (P('17:46'), ['17:46']), window=('12:00', '18:30'))
L_('445', KO, 'Šubířov', 'Skřípov, LINAPLAST')
X('444 + 445', (part(P('13:45', L='444')), ['13:45'], dict(lines=['444'])), (P('14:05'), ['14:05'], dict(lines=['445'])), (P('15:05'), ['15:05'], dict(lines=['445'], core='Šubířov')), window=('13:30', '15:30'))
L_('446', KO, 'Konice, Ladín', 'Kladky, ZŠ', 'Vysoká')
X('446', (P('13:45'), ['13:45']), (P('14:19'), ['14:19']), (P('14:50'), ['14:50']), (way(part(P('15:18')), part(P('16:02'))), ['15:55'], dict(knot='Kladky, ZŠ')), window=('13:30', '16:30'))
L_('447', KO, 'Hvozd', 'Ludmírov, Ospělov', 'Březsko')
X('447', (P('14:50'), ['13:46', '14:50', '16:05'], dict(core='Ludmírov, Ospělov', knot='Hvozd')), (P('14:18'), ['12:15', '14:18', '15:33'], dict(core='Hvozd')), window=('12:00', '16:30'))
X('447 Březsko', (P('14:35'), ['12:49', '14:35', '15:23', '16:20']), (P('14:46'), ['13:00', '14:46', '15:34', '16:31'], dict(lay=1)), window=('12:30', '17:00'))
L_('448', KO, 'Konice, Nová Dědina, obchod', 'Budětsko')
X('448', (P('14:03'), ['14:03'], dict(core='Budětsko')), (P('14:30'), ['14:30'], dict(core='Přemyslovice, Štarnov')), window=('13:45', '15:15'))
L_('449', 'Ptení, ZŠ', 'Stínava', 'Lipová, točna')
X('449', (P('13:45'), ['13:45']), (P('13:53'), ['13:53'], dict(lay=1)), (P('14:03'), ['14:03']), (P('14:23'), ['14:23'], dict(lay=1)), window=('13:30', '14:45'))
L_('935', KO, 'Šubířov', 'Jevíčko, náměstí')
X('935', (P('16:30'), ['11:40', '13:30', '16:30']), (P('14:50'), ['12:48', '14:50', '17:20']), window=('11:30', '18:00'))
L_('301', KO, 'Raková u Konice', 'Luká, náměstí', 'Hvozd')
B('301', 120, way(part(P('13:40')), part(P('14:24'), fr='Luká, náměstí', to='Hvozd')), P('12:50', 'Raková'), dict(core='Luká, náměstí'), dict(knot='Luká, náměstí', core='Polomí'))

# ------------------------------------------------------------------------------------------------ Kojetín, Němčice, Dřínov, Nezamyslice, Morkovice
L_('931', PV, 'Klenovice na Hané', 'Kojetín, železniční stanice', 'Kroměříž, autobusové nádraží', 'Zlín, autobusové nádraží')
B('931', 90, P('14:45'), P('16:00'), {}, {})
X('931 Zlín', (P('14:15'), ['14:15']), (P('17:15'), ['17:15']), window=('14:00', '18:00'))
L_('932', PV, 'Čelčice', 'Klenovice na Hané, obchod', 'Němčice nad Hanou, železniční stanice', 'Pavlovice u Kojetína, Unčice')
NS = 'Němčice nad Hanou, nákupní středisko'; NZ = 'Němčice nad Hanou, železniční stanice'
B('932', 120, P('14:50'), P('12:45'), dict(knot='Čelčice', core=NZ), dict(core='Čelčice'))
_unc = part(P('16:05', 'Vitčice', L='933'), to=NZ)
B('932 Skalka', 120, P('16:20'), way(_unc, part(P('18:45'), fr=NZ)), dict(knot='Čelčice', core=NZ), dict(knot=NZ, core='Čelčice'))
X('932 Pivín', (P('13:41'), ['13:41', '15:14']), (part(P('15:57'), to='Skalka, lázně'), ['14:08', '15:57'], dict(lay=1)), window=('13:30', '16:30'))
L_('933', PV, 'Dobromilice, pohostinství', NZ, 'Dřínov', 'Pavlovice u Kojetína, Unčice')
B('933', 90, P('13:55'), P('20:23'), dict(core='Dobromilice, pohostinství'), dict(knot='Dobromilice, pohostinství', core=PV))
L_('934', PV, 'Vřesovice', 'Nezamyslice, železniční stanice', 'Koválovice-Osíčany, Osíčany, kaple', 'Morkovice-Slížany, Morkovice, náměstí', 'Uhřice')
MZ = 'Morkovice-Slížany, Morkovice, železniční stanice'; NEZ = 'Nezamyslice, železniční stanice'
B('934', 90, way(part(P('14:00', fr=PV)), part(P('12:55'), fr='Nezamyslice, ZŠ'), part(P('15:45'), fr=MZ)), way(part(P('11:40'), to='Nezamyslice, ZŠ'), part(P('12:30'))),
  dict(core='Vřesovice'), dict(knot='Koválovice-Osíčany, Osíčany, kaple', core='Tištín, náměstí'))
X('934 Němčice', (P('16:30', 'Víceměřice, Jitřenka'), ['16:30', '17:35']), (P('16:44'), ['14:51', '16:44'], dict(lay=1)), window=('14:30', '18:00'))

# ------------------------------------------------------------------------------------------------ MHD Prostějov
def m_(n): return f'MHD Prostějov {n}'
NEM, DOM, CEC = 'Prostějov, nemocnice', 'Prostějov, Domamyslice', 'Prostějov, Čechůvky'
def F(line, m, a): return P(m, fr=a, L=line)
L_('785002', PV, 'Prostějov, Brněnská', NEM);  B(m_(2), 40, F('785002', '15:40', PV), F('785002', '16:10', NEM))
L_('785004', PV, 'Prostějov, Vápenice', DOM);  B(m_(4), 24, F('785004', '15:45', PV), F('785004', '16:07', DOM))
L_('785005', CEC, PV, NEM);                    B(m_(5), 30, F('785005', '14:43', CEC), F('785005', '15:05', NEM), dict(core=PV), dict(core=PV))
L_('785007', DOM, PV, 'Prostějov, Průmyslová zóna B'); B(m_(7), 240, F('785007', '13:18', DOM), F('785007', '14:20', 'Prostějov, Průmyslová zóna B'))
ZB = 'Prostějov, Průmyslová zóna B'
L_('785009', ZB, PV, NEM);                     B(m_(9), 60, F('785009', '15:38', ZB), F('785009', '15:15', NEM), dict(core=PV), dict(core=PV))
L_('785011', PV, 'Prostějov, Brněnská', 'Prostějov, Žešov');   B(m_(11), 60, F('785011', '14:40', PV), F('785011', '15:00', 'Prostějov, Žešov'))
TE = 'Držovice, TESCO'
L_('785016', DOM, NEM, TE);                    X(m_(16), (F('785016', '12:15', DOM), ['12:15', '13:22']), (F('785016', '12:55', TE), ['12:55', '13:48']), window=('12:00', '14:15'))
KR = 'Prostějov, Krasice'
L_('785019', PV, NEM, KR);                     B(m_(19), 40, F('785019', '15:30', PV), F('785019', '15:50', KR), dict(core=NEM), dict(knot=NEM, core=PV))
L_('785021', PV, 'Prostějov, Okružní', NEM);   B(m_(21), 120, F('785021', '14:10', PV), F('785021', '15:45', NEM))
OC = 'Prostějov, Plumlovská OC'
L_('785032', PV, 'Prostějov, sídliště Edvarda Beneše', NEM, OC)
B(m_(32), 60, F('785032', '15:55', PV), F('785032', '16:29', NEM))
X(m_(32) + ' OC', (F('785032', '12:40', PV), ['12:40']), (F('785032', '13:05', OC), ['13:05']), (F('785032', '13:55', PV), ['13:55']), (F('785032', '14:25', OC), ['14:25']), window=('12:30', '15:00'))
L_('785041', PV, 'Prostějov, Žeranovská', DOM); B(m_(41), 120, F('785041', '15:35', PV), F('785041', '14:45', DOM))
L_('785061', PV, NEM, DOM);                    B(m_(61), 48, F('785061', '15:10', PV), F('785061', '15:52', DOM))
# ------------------------------------------------------------------------------------------------ coach
L_('780853', KO, 'Ústí nad Orlicí, železniční stanice', 'Žamberk', 'Králíky, autobusová stanice', 'Hanušovice, železniční stanice')
X('780853', (P('10:25'), ['10:25']), (P('17:00'), ['17:00']), window=('10:00', '17:30'))
