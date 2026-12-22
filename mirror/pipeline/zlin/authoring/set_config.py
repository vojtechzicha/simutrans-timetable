"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
DS = 'Dopravní společnost Zlín-Otrokovice'
lic = {x['lic'][0]: x for x in sc['lines']}
# traction T in the city export: the trolleybus lines
TROLLEY = ['825001', '825002', '825003', '825004', '825005', '825006', '825007', '825008', '825009', '825010', '825011', '825012', '825013',
           '825014', '825015', '825016', '825099', '825155', '825156']
num = lambda l: str(int(l[3:]))
c.update(
 title='Zlín · Otrokovice', output_html='Zlin.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['Baťova nem.', 'Baťova nemocnice'], ['zdrav.škola', 'zdravotní škola'], ['Želechovice n.Dřev.', 'Želechovice nad Dřevnicí'],
  ['J.A.Bati', 'J. A. Bati'], ['Dr.E.Beneše', 'Dr. E. Beneše'], ['A.Randýskové', 'A. Randýskové'], ['M.Knesla', 'M. Knesla'],
  ['Jar.Staši', 'Jaroslava Staši'], ['Svat.Čecha', 'Svatopluka Čecha'], ['M.Alše', 'Mikoláše Alše'], ['1.máje', '1. máje'],
  ['prům.areál', 'průmyslový areál'], ['prům.zóna', 'průmyslová zóna'], ['pož.zbroj.', 'požární zbrojnice'], ['nová zast.', 'nová zastávka'],
  ['Salaš, zast.', 'Salaš, zastávka'],
  ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka'],
  ['rozc.', 'rozcestí '], ['odb.', 'odbočka'], ['křiž.', 'křižovatka'], ['nám.', 'náměstí'], ['sídl.', 'sídliště'], ['nem.', 'nemocnice'],
  ['zdrav.stř.', 'zdravotní středisko'], ['kult.dům', 'kulturní dům'], ['ObÚ', 'obecní úřad'], ['MěÚ', 'městský úřad']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', extra_zips=['../cr-plan/data/raw/jdf/2026-12-11/JDF_mestske.zip'],
  export_label='CIS JŘ bus and city exports of 9 Dec 2026', operator_ic='60730153', every_workday=True,
  why='Scope: scope.json (38 licences of DSZO). The trolleybus licences are in the city export, the bus licences in the bus export. '
      'Line key = the last three digits of the licence; the card shows the real number (825001 = 1, 826055 = 55).',
  line_numbers={}, extra_lics={},
  # six licences have two versions with the same dates (13 Dec 2026 - 30 Jun 2027), both every workday, both exported on 9 Dec: the same
  # service with other trip numbers and a few trips moved between 55, 56 and 93. The first of each pair (the shared rule's own pick) is read:
  # in the other set 56 publishes the 15:39 railway station - Baťov - Štěrkoviště that the single-version trolleybus licence 825156 also
  # publishes (a double trip), and 93 runs on as 55 in the same minute 2 times against 5 here. The plan (cr-plan dry run) took the other set by
  # the zip name. For 825035, 825036 and 825046 nothing tells them apart (one early trip each, 46 at 17:49 or 17:40). To check with DSZO.
  prefer_inner={'825035': '14733.zip', '825036': '11771.zip', '825046': '2282.zip', '826055': '596.zip', '826056': '12153.zip', '826093': '12221.zip'}),
 line_labels={l[3:]: ('Trolleybus ' if l in TROLLEY else 'Bus ') + num(l) for l in lic},
 modes={l[3:]: 'trolleybus' if l in TROLLEY else 'bus' for l in lic},
 areas=[
  dict(id='zlin', name='Zlín city lines (DSZO)', prefix='825', kind='mhd', ic='60730153', operator=DS, operator_short='DSZO', branch=DS, depot='', fleet=[],
       licences='Licences 825001–825156'),
  dict(id='otrokovice', name='Otrokovice town lines (DSZO)', prefix='826', kind='mhd', ic='60730153', operator=DS, operator_short='DSZO', branch=DS, depot='', fleet=[],
       licences='Licences 826055–826093')],
 towns=[], towns_why='every stop in both exports is written with its town',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No vehicles yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c['terminus_alias'] = {}
c['terminus_alias_why'] = ''
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
