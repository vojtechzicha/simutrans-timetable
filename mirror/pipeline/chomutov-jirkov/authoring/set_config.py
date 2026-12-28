"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
OP = 'Dopravní podnik měst Chomutova a Jirkova'
lic = {x['lic'][0]: x for x in sc['lines']}
TROLLEY = ['525340', '525341', '525350', '525351', '525352', '525353']      # traction T in the city export
num = lambda l: l[3:]
c.update(
 title='Chomutov · Jirkov', output_html='Chomutov Jirkov.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['aut.nádr.', 'autobusové nádraží'], ['žel.zast.', 'železniční zastávka'], ['žel.st.', 'železniční stanice'], ['zdrav.stř.', 'zdravotní středisko'],
  ['čerp.st.', 'čerpací stanice'], ['V.Nezvala', 'Vítězslava Nezvala']],
 # the timetable writes the stops of Chomutov without the town and "Kaufland" and "Březenec" without Jirkov (the save has them under Jirkov);
 # a stop that the regional lines use too is written as on the Lounsko · Chomutovsko page, so that the checks over both pages find the shared roads
 stop_name_fixed={'Chomutov,Kaufland': 'Jirkov, Kaufland', 'Březenec': 'Jirkov, Březenec', 'Březenec,škola': 'Jirkov, Březenec, škola', 'Březenec,U rybníka': 'Jirkov, Březenec, U rybníka',
  'Přečáply': 'Přečaply', 'Přečáply,starý cukrovar': 'Přečaply, starý cukrovar', 'Údlice': 'Údlice, náměstí', 'Chomutov,Důl J.Žižka': 'Chomutov, Důl Jana Žižky',
  'Chomutov,Kadaňská,kaplička': 'Chomutov, Kadaňská kaplička', 'Chomutov,Kadaňská,škola': 'Chomutov, Kadaňská škola', 'Chomutov,Kostnická,škola': 'Chomutov, Kostnická škola',
  'Chomutov,U lávky': 'Chomutov, Lesopark u lávky', 'Chomutov,Poliklinika': 'Chomutov, poliklinika', 'Chomutov,Pražská,čerp.st.': 'Chomutov, Pražská čerpací stanice',
  'Chomutov,U hřbitova': 'Chomutov, u hřbitova', 'Chomutov,U pekárny': 'Chomutov, u pekárny'},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', extra_zips=['../cr-plan/data/raw/jdf/2026-12-22/JDF_mestske.zip'],
  export_label='CIS JŘ bus and city exports of 22 Dec 2026', operator_ic='64053466', every_workday=True,
  why='Scope: scope.json (20 licences of DPCHJ). The trolleybus licences are in the city export, the bus licences in the bus export. '
      'Line key = the last three digits of the licence, the number on the bus (525340 = 340).',
  line_numbers={}, extra_lics={}, prefer_inner={}),
 line_labels={num(l): ('Trolleybus ' if l in TROLLEY else 'Bus ') + num(l) for l in lic},
 modes={num(l): 'trolleybus' if l in TROLLEY else 'bus' for l in lic},
 areas=[dict(id='chomutov', name='Chomutov and Jirkov town lines (DPCHJ)', prefix='5253', kind='mhd', ic='64053466', operator=OP, operator_short='DPCHJ', branch=OP, depot='', fleet=[],
             town='Chomutov', licences='Licences 525301–525353')],
 towns=['Jirkov', 'Spořice', 'Droužkovice', 'Březno', 'Černovice', 'Údlice', 'Přečáply', 'Březenec'],
 towns_why='the timetable writes the stops of Chomutov without the town; the first part of a name that is one of these places is kept',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No vehicles yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c['terminus_alias'] = {}
c['terminus_alias_why'] = ''
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert all(l.startswith('5253') for l in lic) and set(TROLLEY) <= set(lic)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f); os.makedirs(os.path.dirname(f), exist_ok=True)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
