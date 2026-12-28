"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
GONE = ['570915', '580924']                                        # no version after 12 December 2026
DT = sorted(l for l in lic if l.startswith('582') and lic[l]['operator'].startswith('Doprava Teplice'))
DU = sorted(l for l in lic if l[:3] in ('572', '582') and lic[l]['operator'].startswith('Dopravní společnost'))
UM = sorted(l for l in lic if l.startswith('572') and lic[l]['operator'].startswith('UMBRELLA'))
TT = sorted(l for l in lic if l.startswith('585')); DC = ['586001']; BI = ['587281', '587282', '587283']; TOWN = TT + DC + BI
CROSS = ['001521']                                                 # a regional line of the Ústecký kraj that runs on into Saxony
COACH = sorted(l for l in lic if lic[l]['kind'] == 'long' and l not in CROSS + GONE)
TROLLEY = [f'5851{i:02d}' for i in range(1, 9)] + ['585819']        # traction T in the city export; 109 and 110 are bus lines
c.update(
 title='Teplicko · Mostecko', output_html='Teplicko - Mostecko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['Lesní brána nádr.', 'Lesní brána, nádraží'], ['aut.nádr.', 'autobusové nádraží'], ['rozc.žel.st.', 'rozcestí železniční stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka'],
  ['žel.přejezd', 'železniční přejezd'], ['VMG zast.', 'VMG zastávka'], ['rozc.st.hranice', 'rozcestí státní hranice'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['sídl.', 'sídliště '], ['křiž.', 'křižovatka'], ['host.', 'hostinec'], ['B.Němcové', 'Boženy Němcové'], ['Hor.nám.', 'Horní náměstí'], ['Mánesovo nám.', 'Mánesovo náměstí'], ['Benešovo nám.', 'Benešovo náměstí'],
  ['1.nám.', '1. náměstí'], ['nám.Legií', 'náměstí Legií'], ['nám.Míru', 'náměstí Míru'], ['nám.', 'náměstí'], ['14.ZŠ', '14. ZŠ'], ['Masarykova nem.', 'Masarykova nemocnice'], ['nem.', 'nemocnice'], ['záv.', 'závod'],
  ['čerp.st.', 'čerpací stanice'], ['zahr.kolonie', 'zahrádkářská kolonie'], ['prům.zóna', 'průmyslová zóna'], ['kruh.kotelny', 'kruhové kotelny'], ['věž.domy', 'věžové domy'], ['Zd.Štěpánka', 'Zdeňka Štěpánka'], ['Čs.mládeže', 'Československé mládeže'],
  ['5.května', '5. května'], ['sanat.', 'sanatorium'], ['Dol.Moldava', 'Dolní Moldava'], ['Hora Sv.Kateřiny', 'Hora Svaté Kateřiny'], ['MěÚ', 'městský úřad'], ['ObÚ', 'obecní úřad'],
  ['n.Bílinou', 'nad Bílinou'], ['p.Milešovkou', 'pod Milešovkou'], ['n.L.', 'nad Labem'], ['Benešova tř.hotel', 'Benešova třída hotel']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', extra_zips=['../cr-plan/data/raw/jdf/2026-12-22/JDF_mestske.zip'],
  export_label='CIS JŘ bus and city exports of 22 Dec 2026', operator_ic='NONE',
  why=f'Scope: scope.json ({len(lic)} licences). Line number = the last three digits of the licence; the town lines of Duchcov and Bílina and the coaches keep the whole licence. '
      'The trolleybus lines of Teplice (585101-585108 and 585819) are only in the city export, 585109 and 585110 in the bus export.',
  line_numbers={l: l for l in DC + BI + COACH}, gone=GONE,
  # the versions of registers/ULK/2026-12-22/works.md (12 January 2027)
  prefer_inner={'001521': '7071.zip', '000481': '5474.zip', '572545': '6621.zip', '580916': '819.zip'},
  extra_lics={**{l: 'dt' for l in DT}, **{l: 'dsuk' for l in DU}, **{l: 'umbrella' for l in UM}, **{l: 'mhdtp' for l in TT}, **{l: 'mhddc' for l in DC}, **{l: 'mhdbi' for l in BI},
              **{l: 'cross' for l in CROSS}, **{l: 'coach' for l in COACH}}),
 line_labels={**{l[-3:]: f'MHD Teplice {l[-3:]}' for l in TT}, '586001': 'MHD Duchcov', **{l: f'MHD Bílina {l[-3:]}' for l in BI}},
 modes={l[-3:]: 'trolleybus' for l in TROLLEY},
 areas=[dict(id='dt', name='Regional lines, Doprava Teplice', prefix='NONE', kind='regional', ic='', operator='Doprava Teplice s.r.o.', operator_short='Doprava Teplice', branch='Doprava Teplice', depot='', fleet=[], licences='Licences ' + ', '.join(DT)),
        dict(id='dsuk', name='Regional lines, Dopravní společnost Ústeckého kraje', prefix='NONE', kind='regional', ic='', operator='Dopravní společnost Ústeckého kraje, příspěvková organizace',
             operator_short='Dopravní společnost Ústeckého kraje', branch='DSÚK', depot='', fleet=[], licences='Licences ' + ', '.join(DU)),
        dict(id='umbrella', name='Regional lines, Umbrella City Lines', prefix='NONE', kind='regional', ic='', operator='UMBRELLA CITY LINES s.r.o.', operator_short='Umbrella City Lines', branch='Umbrella City Lines', depot='', fleet=[], licences='Licences ' + ', '.join(UM)),
        dict(id='mhdtp', name='MHD Teplice', prefix='NONE', kind='mhd', ic='', town='Teplice', operator='Městská doprava Teplice, p.o.', operator_short='Městská doprava Teplice', branch='Městská doprava Teplice', depot='', fleet=[], licences='Licences 585101–585110 and 585819'),
        dict(id='mhddc', name='MHD Duchcov', prefix='NONE', kind='mhd', ic='', town='Duchcov', operator='Technické služby města Duchcova, s.r.o.', operator_short='Technické služby Duchcov', branch='Technické služby Duchcov', depot='', fleet=[], licences='Licence 586001'),
        dict(id='mhdbi', name='MHD Bílina', prefix='NONE', kind='mhd', ic='', town='Bílina', operator='ARRIVA CITY a.s.', operator_short='ARRIVA CITY', branch='ARRIVA CITY', depot='', fleet=[], licences='Licences 587281–587283'),
        dict(id='cross', name='Line to Saxony', prefix='NONE', kind='regional', ic='', operator='Dopravní společnost Ústeckého kraje, příspěvková organizace', operator_short='line to Saxony', branch='DSÚK', depot='', fleet=[], licences='Licence 001521'),
        dict(id='coach', name='Coaches', prefix='NONE', kind='regional', ic='', operator='; '.join(sorted({lic[l]['operator'] for l in COACH})), operator_short='coaches', branch='', depot='', fleet=[], licences='Licences ' + ', '.join(COACH))],
 # a stop of a town JDF whose first part is one of these keeps its name; any other gets the town in front
 towns=['Proboštov', 'Kladruby', 'Novosedlice', 'Dubí', 'Chudeřice', 'Újezdeček', 'Bystřany', 'Teplice', 'Bílina', 'Duchcov', 'Zabrušany'], towns_why='',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(DT + DU + UM + TOWN + CROSS + COACH + GONE) == sorted(lic), 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f); os.makedirs(os.path.dirname(f), exist_ok=True)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
