"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py.
Kladensko: the Kladno town lines (MHD Kladno, ARRIVA CITY a.s., licences 2256xx), the only lines of okres Kladno that are not in PID and on no
sheet (17 Dec 2026). The regional lines are on the PID Kladensko cards; this pipeline designs only the town lines."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
LICS = sorted(l for x in sc['lines'] for l in x['lic'])
# 225607 and 225611 are MHD Kladno licences with versions valid on 12 Jan 2027 that the plan does not list: read them too, to see whether they run
CHECK = ['225607', '225611']
c.update(
 title='Kladensko', output_html='Kladensko.html', snapshot='2026-12-15', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='12 Jan 2027',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 stop_name_expansions=[
  ['nám.Svobody', 'náměstí Svobody'], ['Nám.Svobody', 'náměstí Svobody'], ['žel.zast.město', 'železniční zastávka město'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka'],
  ['aut.nádr.', 'autobusové nádraží'], ['rozc.', 'rozcestí'], ['nám.Starosty Pavla', 'náměstí Starosty Pavla'], ['zdrav.stř.', 'zdravotní středisko'], ['nám.', 'náměstí'], ['křiž.', 'křižovatka'], ['sídl.', 'sídliště']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-30/JDF_bus.zip', export_label='CIS JŘ bus export of 30 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (12 licences of MHD Kladno, ARRIVA CITY a.s.), all in the bus export (none in the city-transport export). '
      'Each line keeps its whole licence as its key; the JDF has no LinExt, so the labels use the last three digits as the plan does (601 for 225601).',
  line_numbers={l: l for l in LICS + CHECK},
  extra_lics={l: 'mhdkladno' for l in LICS + CHECK}),
 line_labels={l: f'MHD Kladno {l[-3:]}' for l in LICS + CHECK},
 areas=[dict(id='mhdkladno', name='MHD Kladno (Arriva City)', prefix='NONE', kind='mhd', ic='27229131', town='Kladno',
             operator='ARRIVA CITY a.s.', operator_short='Arriva City', branch='Arriva City Kladno', depot='', fleet=[], licences='Licences ' + ', '.join(LICS))],
 towns=['Kladno'], towns_why='MHD Kladno writes every stop with its town (Kladno, Kladno-…), so nothing is added.',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: the coordinator picks them.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
