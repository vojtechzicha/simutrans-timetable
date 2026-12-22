"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
TD, TQ, ZG, UH, RB = 'Transdev Morava', 'TQM - holding', 'Z-Group bus', 'ČSAD BUS Uherské Hradiště', 'RETROBUS Line'
allic = [(l, x) for x in sc['lines'] for l in x['lic']]
MHDVM = sorted(l for l, x in allic if l.startswith('946'))          # Valašské Meziříčí town lines (TQM)
MHDVS = sorted(l for l, x in allic if l.startswith('945'))          # Vsetín town lines (Z-Group)
td = sorted(l for l, x in allic if x['operator'].startswith('Transdev') and l != '001101')
tq = sorted(l for l, x in allic if x['operator'].startswith('TQM') and l not in MHDVM)
uh = sorted(l for l, x in allic if x['operator'].startswith('ČSAD BUS'))
MHD = MHDVM + MHDVS
c.update(
 title='Vsetínsko · Valašsko', output_html='Valassko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['pod žel.zast.', 'pod železniční zastávkou'], ['U aut.st.', 'u autobusové stanice'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'], ['OÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['p.Radh.', 'pod Radhoštěm'], ['p.Radhoštěm', 'pod Radhoštěm'], ['Val.Meziříčí', 'Valašské Meziříčí'], ['Val.Klobouky', 'Valašské Klobouky'],
  ['Val.Bystřice', 'Valašská Bystřice'], ['Val.Polanka', 'Valašská Polanka'], ['Val.Senice', 'Valašská Senice'], ['Val.Příkazy', 'Valašské Příkazy'],
  ['Hor.Bečva', 'Horní Bečva'], ['Dol.Bečva', 'Dolní Bečva'], ['Prostř.Bečva', 'Prostřední Bečva'], ['Hor.Lideč', 'Horní Lideč'],
  ['Vel.Karlovice', 'Velké Karlovice'], ['N.Hrozenkov', 'Nový Hrozenkov'], ['Mal.Bystřice', 'Malá Bystřice'],
  ['stan.MHD', 'stanoviště MHD'], ['zdrav.stř', 'zdravotní středisko'], ['rest.', 'restaurace '], ['hor.', 'horní'], ['dol.', 'dolní']],
 # the town lines of Valašské Meziříčí and Vsetín spell some stops of the regional lines another way: one name for one stop
 stop_name_fixed={'Valašské Meziříčí,Žel.st.': 'Valašské Meziříčí,žel.st.', 'Valašské Meziříčí,Za drahou': 'Valašské Meziříčí,za drahou',
  'Valašské Meziříčí,Sokolovna': 'Valašské Meziříčí,sokolovna', 'Valašské Meziříčí,Rozc.k nem.': 'Valašské Meziříčí,rozc.k nem.',
  'Vsetín,Jasenice VIII': 'Vsetín,Jasenice,VIII', 'Vsetín,Jasenice XV': 'Vsetín,Jasenice,XV'},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (57 lines, 79 licences). One line can have two or three licences (947120 + 948120 + 943120): they are read as one line by '
      'the last three digits. The town lines and the two coaches keep their whole licence (001101 would clash with 947101).',
  line_numbers={**{l: l for l in MHD}, '001101': '001101', '940831': '940831'},
  extra_lics={**{l: 'transdev' for l in td}, **{l: 'tqm' for l in tq}, **{l: 'uh' for l in uh}, **{l: 'mhdvm' for l in MHDVM}, **{l: 'mhdvs' for l in MHDVS},
              '001101': 'coach_td', '940831': 'coach_rb'}),
 line_labels={**{l: f'MHD Valašské Meziříčí {int(l[3:])}' for l in MHDVM}, **{l: f'MHD Vsetín {int(l[4:])}' for l in MHDVS}},
 areas=[
  dict(id='mhdvm', name='MHD Valašské Meziříčí', prefix='NONE', kind='mhd', ic='49606395', town='Valašské Meziříčí', operator=TQ, operator_short='TQM', branch=TQ, depot='', fleet=[], licences='Licences ' + ', '.join(MHDVM)),
  dict(id='mhdvs', name='MHD Vsetín', prefix='NONE', kind='mhd', ic='45192120', town='Vsetín', operator=ZG, operator_short='Z-Group', branch=ZG, depot='', fleet=[], licences='Licences ' + ', '.join(MHDVS)),
  dict(id='transdev', name='Regional lines, Transdev Morava', prefix='NONE', kind='regional', ic='06738346', operator=TD, operator_short='Transdev', branch=TD, depot='', fleet=[], licences='Licences ' + ', '.join(td)),
  dict(id='tqm', name='Regional lines, TQM - holding', prefix='NONE', kind='regional', ic='49606395', operator=TQ, operator_short='TQM', branch=TQ, depot='', fleet=[], licences='Licences ' + ', '.join(tq)),
  dict(id='uh', name='Regional lines, ČSAD BUS Uherské Hradiště', prefix='NONE', kind='regional', ic='27752968', operator=UH, operator_short='ČSAD BUS UH', branch=UH, depot='', fleet=[], licences='Licences ' + ', '.join(uh)),
  dict(id='coach_td', name='Coach Vsetín – Púchov', prefix='NONE', kind='regional', ic='06738346', operator=TD, operator_short='Transdev', branch=TD, depot='', fleet=[], licences='Licence 001101'),
  dict(id='coach_rb', name='Coach Horní Bečva – Brno', prefix='NONE', kind='regional', ic='19239360', operator=RB, operator_short='RETROBUS', branch=RB, depot='', fleet=[], licences='Licence 940831')],
 towns=['Valašské Meziříčí', 'Vsetín', 'Krhová', 'Poličná'], towns_why='the town lines write their stops without the town; Krhová and Poličná, villages on MHD Valašské Meziříčí 1, are their own municipalities',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c['terminus_alias'] = {}
c['terminus_alias_why'] = ''
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
os.makedirs(os.path.join(ROOT, 'data', 'raw', '2026-12-15'), exist_ok=True); os.makedirs(os.path.join(ROOT, 'data', 'derived'), exist_ok=True)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
