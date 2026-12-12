"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
OPS = [('ARRIVA', 'arriva'), ('ZDAR', 'zdar'), ('UMBRELLA', 'umbrella'), ('CAR - TOUR', 'cartour'), ('BusLine', 'busline')]
def area(l, x):
    if x['kind'] == 'mhd': return 'mhdchr'
    if l == '620606': return 'arriva'                    # line 606 is run by two operators: 650606 UMBRELLA, 620606 ARRIVA
    return next(a for k, a in OPS if x['operator'].startswith(k))
AR = {l: area(l, x) for l, x in lic.items()}
by = lambda a: sorted(l for l, v in AR.items() if v == a)
MHD = by('mhdchr')
c.update(
 title='Chrudimsko', output_html='Chrudimsko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['nádr.', 'nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka'], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.Jana', 'náměstí Jana'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['Dopr.terminál', 'Dopravní terminál'], ['Dr.Malíka', 'Dr. Malíka'], ['Dr.Znojemského', 'Dr. Znojemského'], ['S.K.Neumanna', 'S. K. Neumanna'],
  ['hasič.stanice', 'hasičská stanice'], ['Heřm.Městce', 'Heřmanova Městce'], ['rekr.stř.', 'rekreační středisko'], ['záv.', 'závod'], ['1.díl', '1. díl'], ['u Chr.', 'u Chroustovic'], ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Doubr.', 'nad Doubravou'], ['n.Svit.', 'nad Svitavou'], ['n.Loučnou', 'nad Loučnou'],
  ['n.Orl.', 'nad Orlicí'], ['n.L.', 'nad Labem'], ['ins.st.', 'inseminační stanice']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (45 lines, 46 licences, and 650652 of the Pardubicko sheet, whose buses run with 651). Line number = the last three digits of the licence (606 = 650606 UMBRELLA + 620606 ARRIVA, one line); the town lines keep the whole licence.',
  line_numbers={l: l for l in MHD},
  extra_lics=AR),
 line_labels={l: f'MHD Chrudim {int(l[-3:])}' for l in MHD},
 areas=[
  dict(id='mhdchr', name='MHD Chrudim', prefix='NONE', kind='mhd', ic='25945408', town='Chrudim', operator='ARRIVA autobusy', operator_short='ARRIVA', branch='ARRIVA autobusy', depot='', fleet=[], licences='Licences ' + ', '.join(MHD)),
  dict(id='arriva', name='Regional lines, ARRIVA autobusy', prefix='NONE', kind='regional', ic='25945408', operator='ARRIVA autobusy', operator_short='ARRIVA', branch='ARRIVA autobusy', depot='', fleet=[], licences='Licences ' + ', '.join(by('arriva'))),
  dict(id='zdar', name='Regional lines, ZDAR', prefix='NONE', kind='regional', ic='46965815', operator='ZDAR', operator_short='ZDAR', branch='ZDAR', depot='', fleet=[], licences='Licences ' + ', '.join(by('zdar'))),
  dict(id='umbrella', name='Regional lines, UMBRELLA Coach & Buses', prefix='NONE', kind='regional', ic='02665824', operator='UMBRELLA Coach & Buses', operator_short='UMBRELLA', branch='UMBRELLA Coach & Buses', depot='', fleet=[], licences='Licences ' + ', '.join(by('umbrella'))),
  dict(id='cartour', name='Regional lines, CAR - TOUR', prefix='NONE', kind='regional', ic='49286871', operator='CAR - TOUR', operator_short='CAR - TOUR', branch='CAR - TOUR', depot='', fleet=[], licences='Licences ' + ', '.join(by('cartour'))),
  dict(id='busline', name='Regional lines, BusLine Pardubicko', prefix='NONE', kind='regional', ic='07783051', operator='BusLine Pardubicko', operator_short='BusLine', branch='BusLine Pardubicko', depot='', fleet=[], licences='Licences ' + ', '.join(by('busline')))],
 towns=[], towns_why='every town-line stop gets Chrudim in front',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c['terminus_alias'] = {'Polička, železniční stanice': 'Polička, autobusová stanice'}
c['terminus_alias_why'] = ('In Polička the buses of 831 and 832 set down at železniční stanice and leave from autobusová stanice beside it (as on the Svitavsko sheet); '
                           'no trip calls at both. They are one terminus here, under the name of the stop the buses leave from; the stop lists name both.')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
