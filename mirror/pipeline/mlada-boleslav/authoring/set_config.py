"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
LICS = sorted(l for x in sc['lines'] for l in x['lic'])
# DPMB's own line designations: the first word of the JDF line name (A, B, C, RA, RB, H, 20 ... 80)
NAMES = {l: x['name'].split()[0] for x in sc['lines'] for l in x['lic']}
assert sorted(NAMES) == LICS
c.update(
 title='Mladá Boleslav', output_html='Mladá Boleslav.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='14 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['hl.nádr.', 'hlavní nádraží'], ['aut.st.', 'autobusové stanoviště'], ['sídl.Na Slavoji', 'sídliště Na Slavoji'], ['Komenského nám.', 'Komenského náměstí'],
  ['Staroměstské nám.', 'Staroměstské náměstí'], ['Sahara nám.', 'Sahara náměstí'], ['nám.Míru', 'náměstí Míru'], ['nám.Republiky', 'náměstí Republiky'],
  ['Kosmonosy, nám.', 'Kosmonosy, náměstí'], ['rozc.Podlázky 0.5', 'rozcestí Podlázky'], ['Neuberk rozc.', 'Neuberk rozcestí'], ['rozc.', 'rozcestí'],
  ['hl.sil.', 'hlavní silnice'], ['pož.zbroj.', 'požární zbrojnice'], ['M.Hážové', 'Marie Hážové'], ['17.listopadu', '17. listopadu'],
  ['9.května', '9. května'], ['3.vrátnice', '3. vrátnice'], ['4.vrátnice', '4. vrátnice'], ['14.brána', '14. brána'], ['ŠKODA PC', 'ŠKODA Parts Center']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (23 licences of Dopravní podnik Mladá Boleslav, 265101-265180). All are in the bus export; the city-transport export '
      'has none of them. Each line keeps its whole licence as its key; line_labels give DPMB\'s designations.',
  line_numbers={l: l for l in LICS}, prefer_inner={},
  extra_lics={l: 'dpmb' for l in LICS}),
 line_labels=dict(NAMES),
 areas=[dict(id='dpmb', name='Mladá Boleslav city lines (DPMB)', prefix='NONE', kind='mhd', ic='25137280',
             operator='Dopravní podnik Mladá Boleslav, s.r.o.', operator_short='DPMB', branch='DPMB', depot='', fleet=[], licences='Licences ' + ', '.join(LICS))],
 towns=[], towns_why='Every stop in the DPMB timetables carries its municipality (Mladá Boleslav, Kosmonosy, Bradlec, Plazy, Řepov, Vinec, Dalovice ...).',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
