"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
# the operator of each licence (Linky.txt IČ of the 9 Dec export); one IDS JMK line is often run under several licences by several operators
OPS = [  # area id, name, short name, IČ, licences
 ('hodonin', 'ČSAD Hodonín a.s.', 'ČSAD Hodonín', '60747536', ['001910', '726109', '726931', '727106', '727550', '727555', '727556', '727665', '727668', '727911', '727920', '727934', '728570', '728664', '728912', '728913', '728930', '728932', '728933', '728935', '728940', '729159', '729174', '729663']),
 ('kyjov', 'ČSAD Kyjov Bus a.s.', 'ČSAD Kyjov Bus', '49447009', ['726550', '726555', '726556', '726570', '726663', '727540', '727542', '727543', '727551', '727571', '727572', '727573', '727574', '727913', '727930', '727931', '727932', '727933', '727940', '728109', '728159', '728521', '728522', '728541', '728666', '728911', '728920', '728934', '729106', '729531', '729642', '729655', '729660', '729661', '729664', '729665', '729667', '729668', '729912']),
 ('bds', 'BDS-BUS, s.r.o.', 'BDS-BUS', '25302078', ['725556', '726542', '726543', '726551', '726572', '726655', '726913', '727109', '727174', '727521', '727522', '727541', '727642', '727663', '727664', '727667', '728531', '728662', '729666', '729911']),
 ('psota', 'Znojemská dopravní společnost - PSOTA, s.r.o.', 'ZDS Psota', '63496283', ['727570', '728540', '728550', '728555', '728556', '728571', '728572', '728573', '728585', '729542', '729551', '729574']),
 ('uo', 'ČSAD Ústí nad Orlicí, a.s.', 'ČSAD Ústí nad Orlicí', '60108851', ['726664', '728106', '728660', '728661', '728663', '728665', '729109']),
 ('tisnov', 'ČSAD Tišnov, spol. s r.o.', 'ČSAD Tišnov', '46905952', ['726540', '729550', '729570']),
 ('bors', 'BORS Břeclav a.s.', 'BORS Břeclav', '49969242', ['729521', '729522', '729541'])]
TOWN = [  # town networks: area id, name, town, operator, IČ, licences
 ('mhdbreclav', 'MHD Břeclav', 'Břeclav', 'BORS Břeclav a.s.', '49969242', ['745561', '745562', '745563', '745564', '745565', '745566', '745567', '745568', '745569']),
 ('mhdhustopece', 'MHD Hustopeče', 'Hustopeče', 'BORS Břeclav a.s.', '49969242', ['729545']),
 ('mhdhodonin', 'MHD Hodonín', 'Hodonín', 'ČSAD Hodonín a.s.', '60747536', ['755901', '755902', '755903', '755904']),
 ('mhdkyjov', 'MHD Kyjov', 'Kyjov', 'ČSAD Kyjov Bus a.s.', '49447009', ['756671', '756672', '756673'])]
COACH = [('coach', 'Coaches', '000446 TOV POPOVICH-BUS / BUS-BOMBA', ['000446'])]   # 001910 is IDS JMK regional line 910 (ČSAD Hodonín), not a coach
XL = {l: a for a, *_, ls in OPS for l in ls}
XL.update({l: a for a, *_, ls in TOWN for l in ls}); XL.update({l: 'coach' for l in COACH[0][3]})
c.update(
 title='Břeclavsko · Hodonínsko', output_html='Breclavsko-Hodoninsko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['rozc.k žel.st.', 'rozcestí k železniční stanici '], ['22.dubna', '22. dubna'],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí '], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['nádr.', 'nádraží'], ['obch.centrum', 'obchodní centrum'], ['n.Mor.', 'nad Moravou'], ['n.Veličkou', 'nad Veličkou'],
  ['u Br.', 'u Brna'], ['rest.Morava', 'restaurace Morava'], ['rest.', 'restaurace'], ['n.Jev.', 'nad Jevišovkou'], ['N.Ves', 'Nová Ves'],
  ['p.Sv.Antonínkem', 'pod Svatým Antonínkem'], ['čerp.st.', 'čerpací stanice'], ['obch.stř.', 'obchodní středisko'], ['obch.dům', 'obchodní dům'],
  ['mech.stř.', 'mechanizační středisko'], ['prostř.zast.', 'prostřední zastávka'], ['hosp.družstvo', 'hospodářské družstvo'], ['háj.', 'hájovna'],
  ['n.Nisou', 'nad Nisou'], ['obchod.centrum', 'obchodní centrum'], ['záv.', 'závod'], ['nem.', 'nemocnice '], ['zast.', 'zastávka'], ['žel.', 'železniční ']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (62 IDS JMK lines, 160 licences; every one is in the bus export, none in the city export). Line number = the last three digits of the licence, '
      'which is the IDS JMK line number (726109, 727109, 728109 and 729109 are all line 109, run by three operators). The international coach 000446 keeps its whole licence '
      '(446 is another IDS JMK line); 001910 is IDS JMK line 910 Hodonín – Skalica – Veselí nad Moravou.',
  line_numbers={'000446': '000446'},
  extra_lics=XL),
 line_labels={'000446': 'Coach Jablonec – Oděsa'},
 areas=[dict(id=a, name=f'Regional lines, {s}', prefix='NONE', kind='regional', ic=ic, operator=n, operator_short=s, branch=s, depot='', fleet=[],
             licences=('Licences ' if len(ls) > 1 else 'Licence ') + ', '.join(ls)) for a, n, s, ic, ls in OPS] +
  [dict(id=a, name=n, prefix='NONE', kind='mhd', ic=ic, town=t, operator=o, operator_short=o.split(' a.s.')[0], branch=o, depot='', fleet=[],
        licences=('Licences ' if len(ls) > 1 else 'Licence ') + ', '.join(ls)) for a, n, t, o, ic, ls in TOWN] +
  [dict(id='coach', name='Coaches', prefix='NONE', kind='regional', ic='', operator='TOV POPOVICH-BUS', operator_short='coaches', branch='', depot='', fleet=[], licences='Licence 000446')],
 towns=[], towns_why='Town-line stops without a town name get their town in front.',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(XL) == sorted(lic), ('every licence of scope.json has an area', sorted(set(lic) ^ set(XL)))
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
