"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
OPS = {'ČSAD AUTOBUSY České Budějovice a.s.': ('csad', 'Regional lines, ČSAD AUTOBUSY České Budějovice', '26060451', 'ČSAD ČB'),
       'TRADO-BUS, s.r.o.': ('trado', 'Regional lines and coaches, TRADO-BUS', '25503316', 'TRADO-BUS'),
       'ICOM transport a.s.': ('icom', 'Regional line, ICOM transport', '46346040', 'ICOM'),
       'ZDAR, a.s.': ('zdar', 'Regional line, ZDAR', '46965815', 'ZDAR')}
lics = {l: x for x in sc['lines'] for l in x['lic'] if not x.get('partner')}
partners = {l: x['partner'] for x in sc['lines'] for l in x['lic'] if x.get('partner')}
# line key = the last three digits, the public number: every licence of one number is on one card (260 = 357260 + 764260, 338, 409, 182 = Polná's 764182 + Žďár's 842182,
# 100 = 761100 + the fast 769100, 931 = 764931 + 766931 + 769931)
NUM = {l: l[-3:] for l in lics}
NUM.update({'764471': '471', '357259': '259'})
c.update(
 title='Jihlavsko', output_html='Jihlavsko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 # The Vysočina timetables write the okres after the village in some licences and not in others ("Jihlava [JI],aut.nádr." and
 # "Jihlava,aut.nádr." are one stop): the mark is dropped, except where two villages of one name meet (stop_name_fixed).
 stop_name_expansions=[
  [' [JI]', ''], [' [TR]', ''], [' [ZR]', ''], [' [JH]', ''], [' [HB]', ''], [' [BM]', ''], [' [PE]', ''], [' [BO]', ''],
  ['n.Jihlavou', 'nad Jihlavou'], ['n.Sáz.', 'nad Sázavou'], ['n.Rok.', 'nad Rokytnou'], ['Mor.Budějovic', 'Moravských Budějovic'],
  ['Ul.5.května', 'ulice 5. května'], ['ul.1.máje aut.st.', 'ulice 1. máje, autobusová stanice'], ['Sv.Kateřiny', 'svaté Kateřiny'],
  ['M.Majerové', 'Marie Majerové'], ['u aut. nádr.', 'u autobusového nádraží'], ['háj.v', 'hájovna v'], ['Helenín zast.', 'Helenín, zastávka'],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['J.Pernera', 'Jana Pernera'], ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Svit.', 'nad Svitavou'], ['n.Loučnou', 'nad Loučnou'], ['n.Orl.', 'nad Orlicí'],
  ['v Orl.h.', 'v Orlických horách'], ['n.Zdob.', 'nad Zdobnicí'], ['n.Kněž.', 'nad Kněžnou'], ['n.L.', 'nad Labem'], ['Mor.Třebové', 'Moravské Třebové'],
  ['Hor.Dobrouč', 'Horní Dobrouč'], ['Dol.Heřmanice', 'Dolní Heřmanice'], ['N.Hradů', 'Nových Hradů'], ['p.Oreb.', 'pod Orebem'], ['sv.Prokopa', 'svatého Prokopa'],
  ['rehab.ústav', 'rehabilitační ústav'], ['evang.kostel', 'evangelický kostel'], ['M.J.Husa', 'Mistra Jana Husa'], ['J.A.Komenského', 'J. A. Komenského'],
  ['Děl.dům', 'Dělnický dům'], ['Dom.důch.', 'Domov důchodců'], ['st.sil.', 'státní silnice '], ['dol.točna', 'dolní točna'], ['nový záv.', 'nový závod'],
  ['záv.', 'závod'], ['háj.', 'hájovna'], ['rest.', 'restaurace'], ['hor.', 'horní'], ['dol.', 'dolní'], [' ul.', ' ulice'],
  ['hl.sil.', 'hlavní silnice'], ['nem.II', 'nemocnice II'], ['stř.Chaloupky', 'středisko Chaloupky'], ['č.15', 'č. 15'],
  # Jihlava's stops in the spelling of the city page (jihlava/)
  ['Jihlava, městské nádraží', 'Jihlava, Městské nádraží'], ['Jihlava, Na růžku', 'Jihlava, Na Růžku'], ['Jihlava, poliklinika', 'Jihlava, Poliklinika'], ['Jihlava, Na dolech', 'Jihlava, Na Dolech'],
  ['Jihlava, ulice 5. května', 'Jihlava, Ulice 5. května'], ['Jihlava, Helenín, zastávka', 'Jihlava, Helenín zastávka']],
 stop_name_fixed={},      # villages that exist twice get the okres in brackets by jdf.shared_names (registers/VYS/shared_names.json)
 # two valid versions of one licence on the service day (registers/VYS/2026-12-22/versions.txt):
 #  764181: the same trips and times; 3070 also has the Christmas break of trip 17.  764182: 3095 runs the evening trip 152 to Polná on workdays and its partner 151 (Polná 17:10) at weekends only; in 5904
 #  both are weekend trips (scope.json counts 3 trips on a workday, as 5904).  844201: the same trips; 178 also has the connection notes.
 #  764261: the closure version (to 30 April 2027, over three months, so modelled as it runs): Šimanov, rozc. Trojan has no bus, 5 minutes more between Hlávkov and Šimanov; 2453 is the regular one.
 #  764330: the newest of three with the same trips.
 jdf=dict(shared_names='codes', ended={}, prefer_inner={'764181': '3070.zip', '764182': '5904.zip', '764261': '5828.zip', '844201': '178.zip'}, zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json. 764471 (471, Třebíčsko) and 357259 (259, Pelhřimovsko) are read for the buses that run on: 470 and 472 as 471 at Kamenice, 259 as 263 at Mysletín; their cards are on those sheets.',
  line_numbers=NUM,
  extra_lics={**{l: OPS[x['operator']][0] for l, x in lics.items()}, **{l: 'partner' for l in partners}}),
 line_labels={},
 areas=[dict(id=a, name=n, prefix='NONE', kind='regional', ic=ic, operator=op, operator_short=sh, branch=op, depot='', fleet=[],
             licences='Licences ' + ', '.join(sorted(l for l, x in lics.items() if x['operator'] == op)))
        for op, (a, n, ic, sh) in OPS.items()] +
       [dict(id='partner', name='Lines of other sheets (259 Pelhřimovsko)', prefix='NONE', kind='regional', ic='26060451', operator='ČSAD AUTOBUSY České Budějovice a.s.',
             operator_short='ČSAD ČB', branch='ČSAD AUTOBUSY České Budějovice a.s.', depot='', fleet=[], licences='Licences 764471, 357259')],
 towns=[], towns_why='',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets=dict(pelhrimovsko=dict(label='Pelhřimovsko', short='Pelhřimovsko page', schedule='../pelhrimovsko/data/derived/schedule.json')), hubs=[])      # 259 beyond Mysletín is typed there
c['terminus_alias'] = {}
c['terminus_alias_why'] = ''
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
