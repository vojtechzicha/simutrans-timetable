"""The Simutrans lines of the Chrudimsko sheet: for each line of the timetable its rows (the road of a real trip or of pieces of real trips, the minutes).
Rules: kb/rules/bus-sheets.md "Simplified cards", "Spacing on a shared road", "Real frequency and real ends". Texts are in set_lines.py, the interval minutes in minutes.py.
B(name, every, row, row ...): a line at an interval, its minutes from minutes.py; X the same every 480 on real minutes, given here. A row is (road, options) or an empty run E()."""
from lines_lib import *
D = {}                                                   # line -> {core: [...], sims: [dict(name, every, legs, window)]}
M = {}                                                   # Simutrans line -> the minute of each timed row
exec(open(os.path.join(ROOT, 'authoring', 'minutes.py'), encoding='utf-8').read())
def L_(line, *core):
    CUR[0] = line; D[line] = dict(core=list(core), sims=[])
def B(name, every, *rows):
    it = iter(M[name]); legs = []
    for r in rows:
        if isinstance(r, dict) and r.get('untimed'): legs.append(r); continue
        x, o = r if isinstance(r, tuple) and len(r) == 2 and isinstance(r[1], dict) else (r, {})
        legs.append(leg(x, next(it), **o))
    D[CUR[0]]['sims'].append(dict(name=name, every=every, legs=legs))
def X(name, *rows, window=('12:00', '20:00')):
    D[CUR[0]]['sims'].append(dict(name=name, every=480, window=list(window), legs=[r if isinstance(r, dict) else leg(r[0], list(r[1]), **(r[2] if len(r) > 2 else {})) for r in rows]))

CH, PA, HL, HS = 'Chrudim, autobusová stanice', 'Pardubice, Hlavní nádraží', 'Hlinsko, nádraží', 'Hlinsko, škola Smetanova'
HM, TR, RO, SE = 'Heřmanův Městec, nádraží', 'Třemošnice, autobusová stanice', 'Ronov nad Doubravou, náměstí', 'Seč, náměstí'
SK, CR, MI, TK, NA = 'Skuteč, náměstí', 'Chrast, náměstí', 'Miřetice, autobusová stanice', 'Trhová Kamenice, náměstí', 'Nasavrky, náměstí'
PL, PZST = 'Polička, autobusová stanice', 'Polička, železniční stanice'

# ------------------------------------------------------------------------------------------------ MHD Chrudim
DT, NV, MK = 'Chrudim, Dopravní terminál', 'Chrudim, Na Větrníku', 'Chrudim, Markovice, hřiště'
L_('625003', NV, MK, DT)
_3 = P('14:02'); _5 = P('14:12', L='625005')
B('MHD Chrudim 3 + 5 + 1', 60, _3, (_5, dict(lines=['625005'])), (P('14:48', L='625001'), dict(lines=['625001'])))
B('MHD Chrudim 3 + 5 + 4', 60, (_3, dict(lay=1)), (_5, dict(lines=['625005'])), (P('14:17', L='625004'), dict(lines=['625004'], note='on as 3, passengers stay on')))
for l in ('625001', '625004', '625005'): L_(l, DT, NV)
L_('625006', DT, 'Chrudim, Topol')
L_('625002', 'Chrudim, Průmyslová II', DT, NV)
X('MHD Chrudim 2', (P('14:25'), ['14:25', '17:43', '18:50'], dict(knot='Dopravní terminál')), (P('14:53'), ['14:53', '18:11', '19:18']),
  E(DT, 'Chrudim, Průmyslová II', 7, 'as the morning 5:25, no time', stops=P('5:25')['S']), window=('14:00', '19:30'))

# ------------------------------------------------------------------------------------------------ Chrudim – Slatiňany – Hlinsko, Pardubice
L_('037', HL, TK, NA, CH, PA)
X('037', (P('13:40'), ['13:40', '17:25']), (P('15:20'), ['11:45', '15:20']))
L_('750', HL, TK, NA, CH, PA)
B('750', 120, (way(part(P('15:15'), to=CH), part(P('14:45'))), dict(knot=CH, core=TK)), (P('18:10'), dict(core=TK)))
L_('754', TK, 'Horní Bradlo, autobusová stanice', 'Horní Bradlo, Vršov', HL)
X('754 + 750', (P('17:10', L='750'), ['12:10', '13:50', '17:10'], dict(lines=['750'], note='on as 754')), (P('15:22'), ['12:36', '15:22', '17:36'], dict(core='Horní Bradlo, autobusová stanice', lay=1)),
  (P('12:53'), ['12:53', '15:40', '17:53'], dict(knot='Horní Bradlo, autobusová stanice', note='on as 750')), (P('16:50', L='750'), ['13:10', '16:50', '19:05'], dict(lines=['750'])))
B('754 Údavy', 120, (P('14:35'), dict(core='Ždírec nad Doubravou, Údavy')), (P('13:10'), dict(knot='Ždírec nad Doubravou, Údavy', core=HL)))
L_('702', CH, 'Bítovany, u rybníčka', MI, HL, 'Hlinsko, Srní')
_sr = part(P('16:38'))                                   # Srní - Hlinsko, nádraží
_zk = 'Žumberk, křižovatka'
B('702', 120, (way(part(P('13:21'), to=_zk), part(P('15:21'), fr=_zk)), dict(core=MI)), (way(_sr, part(P('14:20'))), dict(knot=MI, core='Slatiňany, střed')), (P('12:25'), dict(core=MI)), (way(_sr, part(P('15:47'))), dict(knot=MI, core='Slatiňany, střed')))
X('702 Lukavička', (P('13:51'), ['13:51']), (P('14:15'), ['14:15'], dict(lay=1)), window=('13:30', '15:00'))
L_('705', CH, 'Slatiňany, Škrovád', 'Slatiňany, Trpišov', 'Licibořice, Šiškovice')
_ls = 'Licibořice, Šiškovice'; _tp = 'Slatiňany, Trpišov'
X('705', (P('16:05'), ['11:35', '13:35', '14:45', '16:05'], dict(core=_tp)), (way(part(P('14:10'), to=_tp), part(P('12:10'))), ['12:12', '14:12', '15:34', '16:43'], dict(knot=_tp, lay=1)))
L_('730', CH, 'Lukavice, Lukavička', NA, MI)
X('730', (P('13:20', fr=CH), ['13:20', '16:24']), (P('14:48'), ['14:48', '17:11']), (P('15:05'), ['15:05', '17:28']), (P('15:35'), ['15:32', '19:18']))
X('730 Miřetice', (P('13:20', fr=NA), ['13:20']), (P('14:51'), ['14:51']), window=('13:00', '16:00'))
L_('731', NA, 'Hodonín', 'Krásné, Chlum, zvonice')
B('731', 240, (P('14:05'), dict(core='Hodonín')), P('14:30'), P('15:35'), P('14:30'))

L_('704', CH, 'Přestavlky, kaple', CR)
_os = 'Kočí, OSEVA'
B('704', 240, P('16:40'), way(part(P('17:38'), to=_os), part(P('13:45'), fr=_os)), P('14:50'), P('15:50'))
L_('709', CH, 'Tuněchody', 'Vejvanovice')
X('709', (P('15:47'), ['11:47', '13:49', '15:47']), (P('16:01'), ['12:01', '14:03', '16:01']))
X('709 Vejvanovice', (P('14:47'), ['14:47']), (P('15:13'), ['15:13']), window=('14:30', '16:00'))

# ------------------------------------------------------------------------------------------------ Chrudim – Seč, Bojanov, Běstvina
L_('706', CH, 'Bojanov, kostel', SE)
B('706', 120, P('14:43'), P('15:35'))
L_('707', CH, 'Bojanov, kostel', SE, 'Běstvina, zámek')
B('707', 240, (way(part(P('17:35')), part(P('15:32'))), dict(core='Bojanov, kostel')), (P('12:52'), dict(core=SE)), (P('15:45', fr=CH), {}), (P('16:17'), {}))
B('707 Proseč', 240, (way(part(P('14:38')), part(P('15:32'))), dict(core='Bojanov, kostel')), (P('12:52'), dict(core=SE)))
L_('708', CH, 'Morašice, Skupice', 'Bojanov, Kovářov, muzeum', 'Bojanov, kostel')
B('708 + 706', 120, (P('14:42'), dict(core='Bojanov, Hrbokov, točna', note='on as 706')), (P('15:33', L='706'), dict(lines=['706'], note='on as 708')), (P('13:49'), dict(lay=1)))

# ------------------------------------------------------------------------------------------------ Chrudim – Heřmanův Městec – Čáslav, Ronov, Třemošnice
L_('710', CH, HM, 'Čáslav, železniční stanice')
B('710', 90, (P('14:42'), dict(core=HM)), P('14:18'))
L_('711', CH, 'Dřenice', HM)
X('711', (P('13:20'), ['13:20']), (P('13:36'), ['13:36'], dict(lay=1)), (P('14:45'), ['14:45']), (P('15:05'), ['15:17']), window=('13:00', '16:00'))
L_('713', CH, HM, 'Načešice, obecní úřad', RO)
B('713', 120, (P('14:44'), dict(core=HM)), (P('15:50'), dict(knot=HM)))
B('713 Stolany', 120, (P('15:46'), dict(core=HM)), (way(part(P('16:47'), to=HM), part(P('14:52'))), dict(knot=HM)))
L_('712', RO, 'Ronov nad Doubravou, Moravany')
X('712', (way(part(P('13:40')), part(P('13:58'))), ['12:42', '13:40', '15:45'], dict(core='Ronov nad Doubravou, Moravany')), window=('12:00', '17:00'))
L_('714', CH, HM, 'Prachovice, závod', TR, RO)
_zs = 'Prachovice, ZŠ'                                  # from ZŠ to Třemošnice and back the road of 604 by the works and Skoranov (its 14:54 and 14:28)
B('714', 80, (way(part(P('14:20'), to=_zs), part(P('14:54', L='604'), fr=_zs)), dict(knot=HM, core=HM)), (way(part(P('14:28', L='604'), to=_zs), part(P('15:15'), fr=_zs)), dict(core=HM)))
X('714 Ronov', (P('14:07'), ['14:07', '18:45'], dict(core=TR, note='everyone gets off at Prachovice, závod')), E('Prachovice, závod', TR, 11), (P('15:45'), ['15:45', '19:21']))
L_('715', SE, 'Seč, Dolní Počátky', 'Prachovice, závod', TR, 'Seč, Hoješín')
B('715', 240, (P('12:55'), dict(core='Třemošnice, Starý Dvůr')), (P('14:31'), dict(core=SE)), (P('15:18'), dict(knot=SE, core='Třemošnice, Starý Dvůr')), P('19:55'))
L_('720', HM, 'Míčov-Sušice, Míčov, točna', TR, RO)
_mt = 'Míčov-Sušice, Míčov, točna'
B('720', 120, (way(part(P('13:15')), part(P('18:02'), fr=TR)), dict(core=TR)), (way(part(P('19:35', L='714')), part(P('14:30'))), dict(knot=TR)), (P('14:13'), {}), P('15:34'))

# ------------------------------------------------------------------------------------------------ Pardubice – Heřmanův Městec – Seč, Třemošnice, Běstvina
L_('606', PA, HM, 'Vápenný Podol', SE)
B('606', 60, (P('17:20'), dict(core=HM)), (P('15:35'), dict(knot=HM)))
L_('604', PA, 'Třibřichy, hostinec', HM, TR, 'Běstvina, zámek')
_be = 'Běstvina, zámek'
# out at the afternoon pace: Pardubice - Heřmanův Městec 36 minutes (the 15:54), on by hájovna 23 (the 13:02), to Běstvina 8 (the 14:56)
B('604', 80, (way(part(P('15:54')), part(P('13:02')), part(P('14:56'))), dict(core=HM)), (P('16:01'), dict(knot=HM)))

# ------------------------------------------------------------------------------------------------ Hlinsko
L_('751', HL, 'Herálec', 'Vortová, točna')
B('751', 120, P('15:10'), P('15:35'), P('14:10'), P('14:40'))
L_('755', HL, 'Svratka, autobusová stanice', 'Svratouch, horní', 'Krouna, kampelička', 'Dědová')
_sa, _so, _de = 'Svratka, autobusová stanice', 'Svratouch, horní', 'Dědová'
B('755', 120, (P('15:28'), dict(core=_sa)), (P('15:35'), dict(knot=_so)))
_kp, _rc = 'Kameničky, pošta', 'Svratka, rozcestí Chlumětín'; _t = P('13:06'); _i = max(k for k, z in enumerate(_t['S']) if z == _kp); _j = _t['S'].index(_rc)     # the 17:10 through Dědová to Kameničky, pošta, on by Chlumětín as the 13:06
_dd = way(part(P('17:10', fr=HL), to=_kp), (_t['S'][_i:_j + 1], [m - _t['times'][_i] for m in _t['times'][_i:_j + 1]]), part(P('17:10', fr=HL), fr=_rc), part(P('18:10'), fr=_sa))
B('755 Dědová', 240, (P('14:45'), {}), P('15:15'), (_dd, dict(core=_de)), (P('13:00', fr='Svratouch'), {}))
L_('758', HL, 'Studnice', 'Krucemburk, náměstí Jana Zrzavého')
B('758', 90, (P('14:35'), dict(core='Studnice')), (P('15:18'), dict(knot='Studnice')))
L_('777', HL, 'Pokřikov', SK)
B('777', 80, (P('15:00'), {}), (P('15:45'), dict(core='Pokřikov')))
L_('778', HL, 'Mrákotín, obecní úřad', SK)
B('778', 90, P('14:33'), P('14:28'))
L_('832', HL, 'Borová, železniční stanice', PL)
_bo = 'Borová, železniční stanice'
B('832', 90, (way(part(P('14:20')), part(P('13:10'), fr=_bo)), dict(core=_bo, last=PZST, note='everyone gets off at Polička, železniční stanice; the bus goes on empty to the bus station')), (P('12:50'), dict(knot=_bo)))

# ------------------------------------------------------------------------------------------------ Skuteč, Chrast, Luže
ZD, PRO = 'Skuteč, Žďárec u Skutče, železniční stanice', 'Proseč, náměstí'
L_('831', PL, PRO, SK, ZD)
# 51 and 50 minutes driven: the waits at Borová, Proseč and Skuteč (1, 7 and 2 minutes out, 1, 1 and 7 back) are left out
B('831', 60, (drive(P('14:05'), Borová__železniční=1, Proseč__náměstí=7, Skuteč__náměstí=2), dict(core=PRO)), (drive(P('14:53'), Borová__železniční=1, Proseč__náměstí=1, Skuteč__náměstí=7), dict(core=PRO, last=PZST, note='everyone gets off at Polička, železniční stanice; the bus goes on empty to the bus station')))
B('831 Miřetín', 120, P('12:45'), P('14:20'))
L_('238', SK)
X('238', (P('15:46'), ['13:46', '15:46']))
L_('770', SK, 'Skuteč, KB', 'Krouna, kampelička', 'Krouna, Čachnov, železniční stanice')
B('770', 120, (P('14:53'), dict(knot='Skuteč, KB', core='Krouna, kampelička')), (P('13:45'), dict(knot='Krouna, kampelička')))
L_('771', SK, MI)
X('771', (P('14:28'), ['12:48', '14:28']), (P('13:20'), ['13:20', '15:01']))
KB = 'Skuteč, KB'
L_('774', KB, 'Hluboká, Střítež', 'Luže, kostel', 'Střemošice')
B('774', 240, P('13:25'), P('14:01'), P('15:15'), P('16:55'))
L_('780', CH, CR, SK)
B('780', 120, (P('14:08'), dict(core=CR)), (P('15:10'), dict(knot=CR)))
B('780 Nová Ves', 120, (P('13:08'), dict(core=CR)), (P('14:14'), dict(knot=CR)))
X('780 Slatiňany', (P('13:55'), ['12:38', '13:55', '15:38'], dict(core='Orel')), (P('14:55'), ['13:05', '14:55', '16:28']))
L_('781', CR, MI)
B('781', 120, P('15:40'), P('14:06'), P('12:35'), P('13:04'))
UH, CHO = 'Uhersko, železniční stanice', 'Chroustovice, náměstí'
L_('782', CR, 'Rosice, Bor u Chroustovic', CHO, UH)
B('782', 90, (P('14:08'), dict(core='Rosice, Bor u Chroustovic')), (P('7:00'), dict(knot='Rosice, Bor u Chroustovic')))
HT, PB = 'Hrochův Týnec, náměstí', 'Bořice, Podbor'
L_('783', CR, HT, PB)
X('783', (way(part(P('14:45'), to=HT), part(P('12:57'))), ['12:36', '14:45'], dict(core=HT)), (way(part(P('13:02')), part(P('13:20'))), ['13:16', '15:11'], dict(knot=HT)), window=('12:30', '16:00'))
CZ, LU = 'Chrast, železniční stanice', 'Luže, autobusová stanice'
L_('785', CZ, CR, LU, 'Střemošice')
B('785', 60, (P('13:35'), dict(knot=CR, core='Hroubovice')), (P('15:00'), dict(core=CR)))
X('785 Střemošice', (P('12:32'), ['12:32']), (P('12:56'), ['12:56'], dict(lay=1)), window=('12:00', '14:00'))
DA, HO = 'Dašice, náměstí', 'Pardubice, Hostovice'
L_('651', SK, LU, CHO, UH, DA)
B('651', 120, (P('11:40'), dict(core=CHO)), (P('13:13'), dict(core=LU)))
_br = 'Chroustovice, Březovice, odbočka'
B('651 + 652', 160, (P('12:13'), dict(note='on as 652')), (P('13:40', L='652'), dict(lines=['652'])), (P('13:53', L='652'), dict(lines=['652'], note='on as 651')), (way(part(P('15:30'), to=_br), part(P('14:05', fr=DA), fr=_br)), {}))
L_('652', DA, HO)
VM = 'Vysoké Mýto, autobusové nádraží'
L_('703', CH, HT, CHO, VM)
B('703', 120, P('15:36'), (P('12:27'), dict(core=HT)))
B('703 Blížňovice', 120, P('13:36'), (P('16:35'), dict(core=HT)))
X('703 Poděčely', (P('14:40'), ['14:40']), (P('14:24'), ['13:30']), window=('13:00', '16:00'))
if __name__ == '__main__':
    n = r = b = v = 0
    for L, x in D.items():
        for s in x['sims']:
            nd = need(s['every'], s['legs']); tl = [g for g in s['legs'] if not g.get('untimed')]; n += 1; r += len(s['legs']); b += nd or 99; v += sum(len(slots(s['every'], g)) for g in tl)
            print(f"{s['name']:24} e{s['every']:3} b{nd} " + ' | '.join(f"{g['fr'].split(', ')[0][:9]}>{g['to'].split(', ')[0][:9]} {g['rt']}m " + ('empty' if g.get('untimed') else ' '.join(hm(m) for m in range(720, 1200) if m % s['every'] in slots(s['every'], g))) for g in s['legs']))
    print(n, 'Simutrans lines', r, 'rows', b, 'buses', v, 'values')
