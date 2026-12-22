"""The Simutrans lines of the Pardubicko sheet: for each line of the timetable its rows (the road of a real trip or of consecutive real trips, the minutes). Rules: kb/rules/bus-sheets.md
"Simplified cards", "Spacing on a shared road", "Real frequency and real ends". The words are in set_lines.py, the counts used in the words in facts.py.
B(name, every, (road out, minute), (road back, minute)): a line there and back at an interval; the minute is the first slot from 12:00.
X(name, row, ...): the same every 480 on the real minutes, a row = (road, [minutes]) or empty()."""
from lines_lib import *
D = {}                                                   # line -> {core: [...], sims: [dict(name, every, legs, window)]}
def L_(line, *core): CUR[0] = line; D[line] = dict(core=[S(x) for x in core], sims=[])
def row(r): return r if isinstance(r, dict) and 'untimed' in r else leg(r[0], r[1], **(r[2] if len(r) > 2 else {}))
def B(name, every, *rows, window=None): D[CUR[0]]['sims'].append(dict(name=name, every=every, legs=[row(r) for r in rows], **({'window': list(window)} if window else {})))
def X(name, *rows, window): B(name, 480, *rows, window=window)

PA, HK, HO, HJ = 'Pardubice, Hlavní nádraží', 'Hradec Králové, Terminál HD', 'Holice, autobusové nádraží', 'Horní Jelení, náměstí'
PRA, PRZ, PRJ = 'Přelouč, autobusové nádraží', 'Přelouč, železniční stanice', 'Přelouč, Jaselská'
SP, SZ, SH = 'Sezemice, pošta', 'Sezemice, zámostí', 'Sezemice, Havlíčkova'
CH, CHL = 'Chrudim, autobusová stanice', 'Chlumec nad Cidlinou, železniční stanice'
LB, RB = 'Lázně Bohdaneč, autobusové nádraží', 'Rohovládova Bělá, BUS terminál'

# ------------------------------------------------------------------------------------------------ Pardubice - Hradec Králové, Chrudim
L_('600', PA, 'Pohřebačka', HK)
B('600', 60, (Q(19), '12:35'), (Q(24), '12:40'))
L_('601', PA, 'Kunětice', 'Borek', HK)
B('601', 60, (Q(31), '12:35'), (Q(14), '12:45'))
L_('602', PA, 'Stéblová, obecní úřad', 'Staré Ždánice, střed', 'Dobřenice, bytovky')
B('602', 120, (Q(5), '13:20', dict(core='Syrovátka, železniční')), (Q(8), '12:29', dict(knot='Osičky')))
L_('617', HK, 'Opatovice nad Labem, obecní úřad', 'Čeperka, obecní úřad')
X('617', (Q(2), ['13:25', '15:10'], dict(core='Opatovice nad Labem, obecní')), (Q(1), ['14:00', '15:46'], dict(knot='Opatovice nad Labem, obecní')), window=('13:20', '16:20'))
L_('700', PA, 'Mikulovice', CH)
B('700', 20, (Q(54), '12:10'), (Q(57), '12:00'))
L_('701', CH, 'Pardubice, Nemošice, škola', 'Pardubice, zdravotnická škola')
B('701', 240, (Q(5), '13:18'), (Q(6), '14:16'))
L_('716', CH, PA.replace('Hlavní nádraží', 'Masarykovo náměstí'), 'Rybitví, Uma')
X('716', (Q(3), ['13:05']), (Q(4), ['14:16']), window=('13:00', '15:00'))

# ------------------------------------------------------------------------------------------------ Pardubice - Sezemice - Holice, Býšť
L_('200', PA, HO, 'Borohrádek, autobusová stanice', 'Rychnov nad Kněžnou, nemocnice')
B('200', 120, (Q('650/7'), '12:07', dict(core='Rychnov nad Kněžnou, střed')), (Q('661/7'), '12:02', dict(core=PA)))
L_('610', PA, SP, 'Časy', HO, HJ)
B('610', 60, (Q(53), '12:32', dict(core=HO, rt=56, via=['Časy'])), (Q(46), '12:30', dict(knot=HO, via=['Choteč, odbočka'])))
B('610 Holice', 120, (part(Q(41), to=HO), '13:02', dict(via=['Choteč, odbočka'])), (Q(44), '12:17', dict(via=['Časy'])))
L_('603', PA, SP, 'Rokytno, střed', 'Býšť, hostinec', 'Vysoké Chvojno, Soběslavova', 'Býšť, Bělečko')
_pa = part(Q(32))                                        # Sezemice, pošta - Pardubice
_sv, _rs, _bs = 'Býšť, Svoboda', 'Rokytno, střed', 'Býšť, střed'
B('603', 120, (way(part(Q(45), to=_rs), part(Q(29), fr=_rs)), '13:20', dict(core='Býšť, střed', via=['Borek'])), (way(part(Q(34), to=SP), _pa), '12:25', dict(knot='Býšť, střed', core=SP, via=['Sezemice, Lukovna'])))
B('603 Bělečko', 120, (way(part(Q(43), to=_bs), part(Q(35), fr=_bs)), '12:20', dict(core='Býšť, střed', notvia=['Borek'])),
  (way(part(Q(38), to=_sv), part(Q(42), fr=_sv), _pa), '13:27', dict(knot='Býšť, střed', core=SP, notvia=['Sezemice, Lukovna'])))
X('603 Bukovina', (Q(13), ['13:10']), (Q(4), ['13:27']), (Q(27), ['13:40'], dict(lay=1)), (Q(28), ['14:11']), window=('13:00', '14:40'))
L_('680', SP, 'Sezemice, Počaply, Chalupy')
B('680', 60, (way(part(Q(19)), tail(Q(11), SZ)), '12:40', dict(knot='Kladina', core='Počaply, Chalupy')))
L_('650', 'Dašice, náměstí', HO, 'Vysoké Chvojno, Soběslavova', 'Býšť, hostinec', HK)
B('650', 120, (way(part(Q(3), to=HO), part(Q(21))), '13:28', dict(knot=HO, core='Býšť, hostinec', notvia=['Býšť, Bělečko'])), (way(part(Q(18)), part(Q(20), fr=HO, to='Dolní Roveň, Komárov'), part(Q(2), fr='Dolní Roveň, Komárov')), '12:21', dict(core=HO)))
B('650 Bělečko', 120, (Q(11), '12:37', dict(core='Býšť, Koliba')), (Q(18), '13:44'))

# ------------------------------------------------------------------------------------------------ Dašice, Chrast
L_('609', PA, 'Dašice, náměstí', 'Ostřetín, Vysoká u Holic, motorest', 'Jaroslav, náves', HJ)
_hz, _ds = 'Dolní Roveň, Horní Roveň, hasičská zbrojnice', 'Dolní Roveň, škola'
B('609', 60, (way(part(Q(13), to='Jaroslav, náves'), part(Q(19), fr='Jaroslav, náves')), '12:35', dict(core='Dašice, náměstí')), (way(part(Q(24), to=_hz), part(Q(16), fr=_hz, to=_ds), part(Q(24), fr=_ds)), '12:36', dict(knot='Dašice, náměstí', core=PA)))
L_('608', PA, 'Hrochův Týnec, náměstí', 'Hrochův Týnec, Stíčany, hostinec', 'Dolní Bezděkov, kaple', 'Chrast, náměstí')
_od, _ul = 'Hrochův Týnec, Stíčany, odbočka železniční stanice', 'Úhřetická Lhota'
_dbz = 'Dolní Bezděkov, kaple'                            # one bus after the other: out by Stíčany, back by Dolní Bezděkov, out by Dolní Bezděkov, back by Stíčany
B('608', 120, (way(part(Q(11), to=_ul), part(Q(15), fr=_ul, to=_od), part(Q(19), fr=_od)), '12:10', dict(core='Stíčany, hostinec')), (Q(16), '13:50', dict(via=[_dbz])),
  (Q(13), '13:10', dict(via=[_dbz])), (Q(14), '12:50', dict(via=['Stíčany, hostinec'])))

# ------------------------------------------------------------------------------------------------ Holice
VM = 'Vysoké Mýto, autobusové nádraží'
L_('611', HO, 'Jaroslav, náves', VM)
X('611', (Q(11), ['13:45', '15:16']), (Q(14), ['14:14', '15:46'], dict(knot='Jaroslav, náves')), window=('13:40', '16:20'))
L_('612', HO, 'Borohrádek, autobusová stanice', 'Čermná nad Orlicí, Velká Čermná, obecní úřad', HJ)
X('612', (Q(11), ['13:46']), (Q(24, '615'), ['15:00'], dict(lines=['615'])), (Q(13), ['15:46'], dict(notvia=[HJ])), (Q(14), ['16:22']), window=('13:40', '16:50'))
X('612 Koudelka', (Q(9), ['12:16']), (Q(10), ['12:33']), window=('12:10', '12:50'))
L_('613', HO, 'Poběžovice u Holic, točna')
B('613', 60, (Q(11), '12:18'), (Q(10), '12:35'))
L_('614', HJ, 'Jaroslav, náves', 'Radhošť, Sedlíšťka')
X('614', (Q(4), ['14:02']), (Q(1), ['14:26'], dict(lay=0)), window=('14:00', '14:45'))
L_('615', HO, HJ, 'Choceň, železniční stanice')
B('615', 120, (Q(19), '12:45', dict(knot=HJ)), (Q(16), '13:35', dict(core=HJ)))
L_('616', HO, 'Uhersko', 'Trusnov')
B('616', 90, (Q(13), '13:20', dict(core='Uhersko')), (Q(12), '12:22', dict(knot='Uhersko', notvia=['Moravany, Čeradice', 'Uhersko, železniční stanice'])))
X('616 Čeradice', (Q(9), ['12:20']), (Q(10), ['13:03']), window=('12:15', '13:35'))

# ------------------------------------------------------------------------------------------------ Lázně Bohdaneč, Rohovládova Bělá, Dobřenice
L_('607', PA, LB, RB, CHL)
B('607', 60, (Q('650/23'), '12:10', dict(core=RB)), (Q('650/16'), '12:45', dict(core=RB)))
SY = 'Syrovátka, železniční stanice Dobřenice'
L_('635', LB, RB, SY)
B('635', 120, (Q(3), '12:40'), (way(part(Q(6)), part(Q(4), fr=RB)), '12:02', dict(core=RB)))
L_('620', PRA, 'Přelovice', 'Přelouč, Mělice', LB, HK)
_dk = 'Živanice, Dědek, křižovatka'
_bh = 'Břehy, hostinec'
B('620', 120, (way(part(Q(29), to=_bh), part(Q(21), fr=_bh, to=_dk), part(Q(23), fr=_dk)), '12:40', dict(core=LB, notvia=['Přelouč, Mělice'])), (Q(24), '13:43', dict(core=_bh)))
B('620 Lohenice', 120, (Q(23), '13:40', dict(via=['Přelouč, Mělice'])), (way(part(Q(14), to=_bh), part(Q(24), fr=_bh)), '12:38', dict(core=_bh)))
X('620 Mělice', (part(Q(19), fr=PRA), ['12:50', '14:14']), (Q(16), ['12:58', '14:21'], dict(lay=0)), window=('12:45', '14:35'))
L_('628', PRA, 'Sopřeč, socha', RB)
_bo = 'Břehy, obecní úřad'
B('628', 80, (Q(3), '13:10'), (way(part(Q(12), to='Břehy, hostinec'), part(Q(8), fr='Břehy, hostinec')), '12:39', dict(core='Sopřeč, socha')))

# ------------------------------------------------------------------------------------------------ Choltice, Heřmanův Městec
HMN, HMD, CHN = 'Heřmanův Městec, náměstí', 'Heřmanův Městec, nádraží', 'Choltice, náměstí'
L_('605', PA, CHN, 'Svojšice', 'Sovolusky', HMN)
B('605', 120, (Q(15), '12:37'), (Q(20), '13:47'))
B('605 Heřmanův Městec', 120, (Q(17), '13:40'), (Q(14), '12:40', dict(knot=HMD, core=CHN)))
L_('627', PRA, 'Jedousov, kaple', 'Veselí, pomník', CHN, HMN)
_ro = 'Svinčany, Dolní Raškovice, odbočka'
B('627', 160, (way(part(Q(15), to=_ro), part(Q(19), fr=_ro)), '14:26', dict(core=CHN, via=['Jedousov, kaple'])), (Q(14), '12:34', dict(core=CHN, via=['Veselí, pomník'])),
  (Q(21), '13:21', dict(core=CHN, via=['Veselí, pomník'])), (way(part(Q(28)), part(Q(24), fr=CHN)), '13:53', dict(knot=CHN, via=['Jedousov, kaple'])))

# ------------------------------------------------------------------------------------------------ Přelouč - Kladruby, Chlumec, Chvaletice
L_('621', PRA, 'Kladruby nad Labem, hřebčín', 'Kladruby nad Labem, Bílé Vchynice, točna', 'Řečany nad Labem, křižovatka', 'Labské Chrčice')
_ab = part(Q(13), fr=PRA, to=_bo)                        # Přelouč, bus station - railway station - Břehy
B('621 Bílé Vchynice', 120, (way(_ab, part(Q(17), fr=_bo)), '12:25', dict(core='Hlavečník')), (Q(18), '13:07', dict(core='Břehy, obecní')))
B('621 Labské Chrčice', 120, (way(_ab, part(Q(19), fr=_bo)), '13:25', dict(core='Selmice')), (way(part(Q(30)), part(Q(10))), '12:12', dict(core='Selmice')))
L_('622', PRA, 'Strašov, křižovatka', 'Újezd u Přelouče', CHL, 'Káranice, železniční stanice')
B('622', 90, (Q(13), '12:45', dict(core='Újezd u Přelouče')), (Q(14), '13:29', dict(knot='Újezd u Přelouče', core='Strašov, křižovatka')))
X('622 Káranice', (Q(22), ['15:37']), (Q(19), ['16:04']), window=('15:30', '16:30'))
PZ, RE, PK = 'Pardubice, Staré Čívice, Průmyslová zóna', 'Řečany nad Labem, křižovatka', 'Chvaletice, u parkoviště'
L_('623', PRZ, 'Zdechovice', PK, RE, PZ)
B('623', 120, (way(part(Q(12)), tail(Q(10), PK)), '12:25', dict(core='Zdechovice', notvia=[PZ])), (Q(13), '13:30', dict(knot='Zdechovice', notvia=[PZ])))
X('623 Staré Čívice', (Q(9), ['12:43']), (Q(10), ['14:12']), window=('12:40', '15:30'))
L_('624', PRA, 'Brloh, Benešovice', 'Valy, Veselská')
X('624', (Q(13), ['13:50']), (Q(14), ['13:57'], dict(lay=1)), (Q(3), ['15:00']), (Q(4), ['15:12'], dict(lay=0)), window=('13:45', '15:20'))
L_('625', PRZ, 'Litošice', 'Brloh', 'Podhořany u Ronova, Nový Dvůr', 'Semtěš, za křižovatkou')
TU, UO = 'Turkovice, obecní úřad', 'Urbanice, odbočka'
_ring1 = way(part(Q(19)), part(Q(28), to=TU), part(Q(21), fr=TU, to=UO), part(Q(9), fr=UO, to=PRZ))
B('625', 120, (_ring1, '12:25', dict(core='Litošice')), (Q(20), '13:25', dict(core='Brloh')))
X('625 Semtěš', (Q(12), ['12:56']), (Q(9), ['13:17'], dict(lay=0)), (Q(17), ['14:10']), (Q(24), ['14:40'], dict(lay=1)), window=('12:50', '15:00'))
X('625 Lipoltice', (Q(14), ['14:22']), (Q(16), ['15:25']), (Q(27), ['15:42'], dict(lay=1)), window=('14:15', '16:00'))

# ------------------------------------------------------------------------------------------------ town line, coach
L_('655101', PRZ, 'Přelouč, Lipiny', 'Přelouč, Štěpánov')
B('MHD Přelouč', 60, (Q(27), '12:08'), (Q(26), '12:25', dict(core=PRZ)), (Q(73), '12:46', dict(knot=PRZ, core='Přelouč, Masarykovo')))
L_('000174', PA, HK, 'Praha, ÚAN Florenc')
X('000174', (Q(4), ['6:00']), (Q(3), ['8:30'], dict(lay=0)), window=('6:00', '11:30'))
