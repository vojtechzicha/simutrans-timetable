"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
LICS = sorted(l for x in sc['lines'] for l in x['lic'])
# DPMJ's own line designations (JDF LinExt): trolleybuses by letter (765101-765110, CIS JŘ city export, traction T), buses by number
# (765002-765052, bus export). 765111 (T) and 765112 ended on 31 December 2026; no file of them is valid in January.
TROLLEY = {'765101': 'A', '765102': 'B', '765104': 'C', '765107': 'D', '765105': 'E', '765108': 'F', '765109': 'G', '765110': 'H'}
BUS = {'765002': '2', '765004': '4', '765007': '7', '765008': '8', '765009': '9', '765010': '10', '765012': '12', '765031': '31', '765032': '32',
       '765041': '41', '765042': '42', '765051': 'š1', '765052': 'š2'}
assert sorted(TROLLEY) + sorted(BUS) and sorted(list(TROLLEY) + list(BUS)) == LICS, 'every licence of scope.json has a designation'
c.update(
 title='Jihlava', output_html='Jihlava.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='12 Jan 2027',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['nám.dolní', 'náměstí dolní'], ['nám.horní', 'náměstí horní'], ['Masarykovo nám.', 'Masarykovo náměstí'], ['Ul.5.května', 'Ulice 5. května'],
  ['Pod Ján.kopečkem', 'Pod Jánským kopečkem'], ['S.K.Neumanna', 'S. K. Neumanna'], ['M.Beranov', 'Malý Beranov'], ['V.Beranov', 'Velký Beranov'],
  [' ul.', ' ulice'], ['zast.', 'zastávka'], ['rozc.', 'rozcestí'], ['aut.nádr.', 'autobusové nádraží'], ['žel.st.', 'železniční stanice'], ['nám.', 'náměstí']],
 stop_name_fixed={'Jihlava,Vysoká\u00a0[JI],rozc.': 'Jihlava, Vysoká, rozcestí', 'Střítež,Jipocar': 'Střítež, JIPOCAR'},          # the name of the regional pages (shared_names.json); the DPMJ files write village and stop in one column, so the reader cannot see the village
 jdf=dict(shared_names='codes', ended={}, zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', extra_zips=['../cr-plan/data/raw/jdf/2026-12-22/JDF_mestske.zip'],
  export_label='CIS JŘ bus and city-transport exports of 22 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (21 licences of Dopravní podnik města Jihlavy). The bus lines 765002-765052 are in the bus export, the trolleybus lines '
      '765101-765110 (traction T) only in the city-transport export. Each line keeps its whole licence as its key; line_labels give DPMJ\'s designations.',
  line_numbers={l: l for l in LICS},
  prefer_inner={'765101': '217.zip', '765105': '364.zip'},
  prefer_inner_why='Files valid on 12 Jan 2027, compared trip by trip. 765101: 217 and 536 have the same 218 trips that day (they differ in one early weekend trip). 765105: 364 and 458 are the same, 169 has '
                   'three trips one minute later in the middle (U Soudu 5:56 and 8:21, Městské nádraží 13:51); the reading of two files of three is taken. 765110: 430 (from 17 Dec 2026) is the newest and wins by the '
                   'shared rule; the three older ones differ from it by one minute at Kaufland in three trips at most. 765002, 765008, 765012, 765109: the file from 1 Jan 2027 wins; 765008 and 765012 run the same trips as in '
                   'the file of 14 Dec, 765002 differs in 3 trips, 765109 in 12. 765052: 3300 and 4494 are the same. No trip of the choice changes a typed value.',
  extra_lics={l: 'dpmj' for l in LICS}),
 line_labels={**{l: f'Trolleybus {n}' for l, n in TROLLEY.items()}, **{l: f'Bus {n}' for l, n in BUS.items()}},
 modes={**{l: 'trolleybus' for l in TROLLEY}, **{l: 'bus' for l in BUS}},
 modes_why='Traction in the JDF Linky row: T for 765101-765110 (trolleybuses), A for the bus lines.',
 areas=[dict(id='dpmj', name='Jihlava city lines (DPMJ)', prefix='NONE', kind='mhd', ic='25512897', town='Jihlava',
             operator='Dopravní podnik města Jihlavy, a.s.', operator_short='DPMJ', branch='DPMJ', depot='', fleet=[], licences='Licences ' + ', '.join(LICS))],
 towns=['Velký Beranov', 'V.Beranov', 'Malý Beranov', 'M.Beranov', 'Střítež', 'Hybrálec'], towns_why='The DPMJ timetables write their stops without the town; every stop gets "Jihlava" in front except those in the '
       'municipalities of Velký Beranov, Malý Beranov, Střítež and Hybrálec (the regional timetables write them as their own municipalities), which are not part of the city.',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No vehicles yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
