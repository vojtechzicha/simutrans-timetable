"""config.json of the Bruntálsko per-kraj sheet: the Bruntálsko / Krnovsko / Rýmařovsko ODIS sheet (pipeline/odis-regional-bruntalsko,
timetable and buses of Tue 20 Oct 2026) moved to the timetable of Tue 15 Dec 2026 (CIS JŘ bus export of 11 Dec 2026).
The old sheet's config is read, never written: the old state still rebuilds from its own folder.
config.lines is written by set_lines.py (run after 02_timetable). Run: python3 -X utf8 authoring/set_config.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
OLD = os.path.join(PIPE, 'odis-regional-bruntalsko')
c = json.load(open(os.path.join(OLD, 'config.json'), encoding='utf-8'))
up = lambda p: os.path.normpath(os.path.join('..', 'odis-regional-bruntalsko', p)) if p.startswith('..') else p   # paths of the old folder, seen from here

c['title'] = 'Bruntálsko'
c['output_html'] = 'pipeline/bruntalsko/data/derived/ODIS cards 2026-12-15.html'      # the shared 06_render's page: only an intermediate here
c['vehicle_day'] = '2026-12-15'                     # the shared 02_timetable reads the JDF on this day
c['vehicle_day_label_en'] = 'Tuesday 15 Dec 2026'
c['network_state_label'] = '15 Dec 2026'
c['jdf'] = dict(c['jdf'], zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus JDF export of 11 Dec 2026')
c['live'] = dict(c['live'], dir=up(c['live']['dir']))
for k, v in c['other_sheets'].items():
    for f in ('derived', 'schedule'):
        if f in v: v[f] = up(v[f])
c['keep_roster'] = 'data/published/roster_v2.json'

# Malá Morávka – Karlova Studánka (857891, Zdeněk Jelínek, IČ 73141224 from 13 Dec 2026) and the coach Krnov – Brno (850152, same IČ):
# the plan puts both here. Their own areas, so the shared reader takes them (it reads a licence by prefix + operator IČ).
c['areas'] = [a for a in c['areas'] if a['id'] not in ('jelinek', 'coach')] + [
    dict(id='jelinek', name='Malá Morávka – Karlova Studánka', prefix='NONE', kind='regional', ic='73141224', operator='Zdeněk Jelínek',
         branch='Zdeněk Jelínek', depot='', fleet=[], near=[], note='A small private operator; no live-map or register record.'),
    dict(id='coach', name='Coach', prefix='NONE', kind='regional', ic='73141224', operator='Zdeněk Jelínek', branch='Zdeněk Jelínek',
         depot='', fleet=[], near=[], note='Coach Krnov – Bruntál – Olomouc – Brno.')]
c['jdf']['extra_lics'] = {'857891': 'jelinek', '850152': 'coach'}

# The diversion of 861 (Bruntál – Vrbno – Karlova Studánka, ending at Vrbno, zámeček since September) runs out on 20 Dec 2026,
# five days after the timetable day: a short-term closure, so the regular timetable (as 876 / 912 / 921 on the old sheet).
c['regular_not_diversion'] = dict(c.get('regular_not_diversion', {}), **{
    '853861': 'The diversion of 861 (to Vrbno pod Pradědem, zámeček instead of Karlova Studánka) is valid until 20 Dec 2026, five days after '
              'the timetable day, so the regular timetable from 13 Dec is modelled (shared rule: short-term closures as the regular state).'})
c['stop_name_fixed'] = {'Krnov,žel.st.Cvilín': 'Krnov,žel.st. Cvilín'}   # the second Krnov station (Krnov-Cvilín), written without a comma in the JDF
# lines of Olomoucký kraj that run here without a card: the stops only they serve between 13:00 and 19:00 (checked against every licence: 02d_other_buses.py, make_spec.py)
c['other_kraj'] = {'950904': ['Vrbno p.Prad., Vidly, konečná', 'Vrbno p.Prad., Bílý Potok'], '950901': ['Brumovice, Skrochovice, rozcestí']}
c['texts'] = dict(c.get('texts', {}), eyebrow='ODIS regional and town buses · Krnovsko · Bruntálsko · Rýmařovsko · MHD Krnov · MHD Bruntál')
c['stop_name_expansions'] = [['Dl.Voda', 'Dlouhá Voda']] + [x for x in c['stop_name_expansions'] if x[0] != 'Dl.Voda']          # as Šumpersko · Jesenicko writes it
json.dump(c, open(os.path.join(ROOT, 'config.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('config.json written; lines', len(c.get('lines', {})))
