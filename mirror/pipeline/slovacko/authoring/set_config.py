"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
CS = 'ČSAD BUS Uherské Hradiště a.s.'
csad = sorted(l for l, x in lic.items() if x['kind'] == 'reg' and x['operator'].startswith('ČSAD BUS') and not x.get('partner'))
zg = sorted(l for l, x in lic.items() if x['operator'].startswith('Z-Group'))
mhd = sorted(l for l, x in lic.items() if x['kind'] == 'mhd')
COACH = sorted(l for l, x in lic.items() if x['kind'] == 'long')
PARTNER = {l: x['partner'] for l, x in lic.items() if x.get('partner')}
c.update(
 title='Uherskohradišťsko', output_html='Uherskohradistsko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['nám.Velké', 'náměstí Velké'], ['rest.Osmek', 'restaurace Osmek'], ['Bystřice p.Lop.', 'Bystřice pod Lopeníkem'], ['dům peč.služby', 'dům pečovatelské služby'],
  ['záv.Sport', 'závod Sport'], ['dr.Beneše', 'dr. Beneše'], ['hosp.škola', 'hospodářská škola'], ['Ant.Hrubého', 'Antonína Hrubého'], ['rekr.stř.', 'rekreační středisko'],
  ['B.Němcové', 'Boženy Němcové'], ['Březnice, zast.', 'Březnice, zastávka'], ['žel.st.0.', 'železniční stanice 0.'],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut. nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'],
  ['žel.st.', 'železniční stanice'], ['žel. st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '], ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '],
  ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'], ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'],
  ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zdrav.stř.', 'zdravotní středisko'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['nám.', 'náměstí'],
  ['ObÚ', 'obecní úřad'], ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Mor.', 'nad Moravou'], ['rest.', 'restaurace'], ['host.', 'hostinec']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json. Line number = the last three digits of the licence (one line can have licences of two or three contracts: 180 = 802180, 803180, 804180). '
      'The town lines and the coaches keep the whole licence (000391 would clash with 802391).',
  line_numbers={**{l: l for l in mhd + COACH}},
  prefer_inner={}, prefer_inner_why='',
  extra_lics={**{l: 'csad' for l in csad}, **{l: 'zgroup' for l in zg}, **{l: 'mhduh' for l in mhd}, **{l: 'coach' for l in COACH}, **{l: 'partner' for l in PARTNER}}),
 line_labels={**{l: f'MHD Uherské Hradiště {int(l[-2:])}' for l in mhd}, '000391': 'Coach 391', '000260': 'Coach 260', '800801': 'Coach 801', '000059': 'Coach 59', '800804': 'Coach 804'},
 areas=[
  dict(id='csad', name=f'Regional lines, {CS}', prefix='NONE', kind='regional', ic='27752968', operator=CS, operator_short='ČSAD BUS UH', branch=CS, depot='', fleet=[], licences='Licences ' + ', '.join(csad)),
  dict(id='zgroup', name='Regional line, Z-Group bus', prefix='NONE', kind='regional', ic='45192120', operator='Z-Group bus a.s.', operator_short='Z-Group bus', branch='Z-Group bus', depot='', fleet=[], licences='Licence ' + ', '.join(zg)),
  dict(id='mhduh', name='MHD Uherské Hradiště', prefix='NONE', kind='mhd', ic='63496283', town='Uherské Hradiště', operator='Znojemská dopravní společnost - PSOTA, s.r.o.', operator_short='ZDS Psota', branch='ZDS Psota', depot='', fleet=[], licences='Licences ' + ', '.join(mhd)),
  dict(id='coach', name='Coaches', prefix='NONE', kind='regional', ic='', operator='FlixBus CZ s.r.o.; BOBOSPED', operator_short='FlixBus, BOBOSPED', branch='', depot='', fleet=[], licences='Licences ' + ', '.join(COACH)),
  dict(id='partner', name='Lines of other sheets', prefix='NONE', kind='regional', ic='', operator='', operator_short='', branch='', depot='', fleet=[], licences='Licences ' + ', '.join(sorted(PARTNER)))],
 towns=['Staré Město', 'Kunovice'], towns_why='The town lines write their stops with the town ("Uherské Hradiště, Štěpnice", "Staré Město, žel.st.", "Kunovice, Let").',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(csad + zg + mhd + COACH + list(PARTNER)) == sorted(lic), 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
