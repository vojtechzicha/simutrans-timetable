"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
BL, ZD = 'BusLine Pardubicko', 'ZDAR'
lic = {x['lic'][0]: x for x in sc['lines']}
bus = [l for l, x in lic.items() if x['operator'].startswith('BusLine')]
zdar = [l for l, x in lic.items() if x['operator'].startswith('ZDAR')]
c.update(
 title='Svitavsko', output_html='Svitavsko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka'], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['sv.Prokopa', 'svatého Prokopa'], ['J.Vrchlického', 'Jaroslava Vrchlického'], ['T.Novákové', 'Terézy Novákové'], ['J.Pernera', 'Jana Pernera'],
  ['Z.Kopala', 'Zdeňka Kopala'], ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Svit.', 'nad Svitavou'], ['n.Loučnou', 'nad Loučnou'], ['n.Orl.', 'nad Orlicí'],
  ['n.L.', 'nad Labem'], ['Mor.Chrastová', 'Moravská Chrastová'], ['Mor.Třebové', 'Moravské Třebové'], ['ins.st.', 'inseminační stanice']],
 stop_name_fixed={'Velké Opatovice,aut.st.': 'Velké Opatovice, autobusové stanoviště'},      # as on Blanensko · Boskovicko
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (47 licences; 680075 runs only on some days and is read on the days named there). Line number = the last three digits of the licence; the town lines and the coaches keep the whole licence (721852 would clash with 680852).',
  line_numbers={'685001': '685001', '685002': '685002', '685003': '685003', '685010': '685010', '721852': '721852', '680075': '680075'},
  extra_lics={**{l: 'busline' for l in bus}, **{l: 'zdar' for l in zdar}, '685001': 'mhdpol', '685002': 'mhdpol', '685003': 'mhdpol', '685010': 'mhdlit', '721852': 'coach', '680075': 'poass'}),
 line_labels={'685001': 'MHD Polička 1', '685002': 'MHD Polička 2', '685003': 'MHD Polička 3', '685010': 'MHD Litomyšl'},
 areas=[
  dict(id='mhdpol', name='MHD Polička', prefix='NONE', kind='mhd', ic='15036278', town='Polička', operator='Zlatovánek', operator_short='Zlatovánek', branch='Zlatovánek', depot='', fleet=[], licences='Licences 685001–685003'),
  dict(id='mhdlit', name='MHD Litomyšl', prefix='NONE', kind='mhd', ic='15036278', town='Litomyšl', operator='Zlatovánek', operator_short='Zlatovánek', branch='Zlatovánek', depot='', fleet=[], licences='Licence 685010'),
  dict(id='busline', name='Regional lines, BusLine Pardubicko', prefix='NONE', kind='regional', ic='07783051', operator=BL, operator_short='BusLine', branch=BL, depot='', fleet=[], licences='Licences ' + ', '.join(sorted(bus))),
  dict(id='zdar', name='Regional lines, ZDAR', prefix='NONE', kind='regional', ic='46965815', operator=ZD, operator_short=ZD, branch=ZD, depot='', fleet=[], licences='Licences ' + ', '.join(sorted(zdar))),
  dict(id='coach', name='Coach', prefix='NONE', kind='regional', ic='19239360', operator='RETROBUS Line', operator_short='RETROBUS', branch='RETROBUS Line', depot='', fleet=[], licences='Licence 721852'),
  dict(id='poass', name='Coach', prefix='NONE', kind='regional', ic='06400086', operator='POASS Technologies', operator_short='POASS', branch='POASS Technologies', depot='', fleet=[], licences='Licence 680075')],
 towns=['Široký Důl'], towns_why='MHD Polička runs to Široký Důl; every other town-line stop gets its town in front',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c['terminus_alias'] = {'Polička, železniční stanice': 'Polička, autobusová stanice'}
c['terminus_alias_why'] = ('In Polička every regional bus sets down at železniční stanice and leaves from autobusová stanice beside it (0 km apart in the tariff); no trip '
                           'calls at both. They are one terminus here, under the name of the stop the buses leave from.')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
