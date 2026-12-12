"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
OPS = [  # area id, operator name in scope.json starts with, short name, IČ (JDF Dopravci.txt)
 ('cartour', 'CAR - TOUR', 'CAR - TOUR', '49286871'), ('umbrella', 'UMBRELLA', 'UMBRELLA', '02665824'),
 ('buslinekhk', 'BusLine KHK', 'BusLine KHK', '05666449'), ('arriva', 'ARRIVA', 'ARRIVA autobusy', '25945408'),
 ('transdev', 'Transdev', 'Transdev Čechy', '15040500')]
of = lambda a: sorted(l for l, x in lic.items() if x['kind'] == 'reg' and x['operator'].startswith(next(o[1] for o in OPS if o[0] == a)))
COACH = sorted(l for l, x in lic.items() if x['kind'] == 'long')
c.update(
 title='Pardubicko', output_html='Pardubicko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['žel.st.Dobřenice', 'železniční stanice Dobřenice'], ['nám.17.listopadu', 'náměstí 17. listopadu'], ['hl.brána', 'hlavní brána'], ['socha sv.Václava', 'socha svatého Václava'],
  ['Fakultní nem.', 'Fakultní nemocnice'], ['nem.', 'nemocnice'], ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka'], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Svit.', 'nad Svitavou'], ['n.Loučnou', 'nad Loučnou'], ['n.Orl.', 'nad Orlicí'], ['n.Cidl.', 'nad Cidlinou'],
  ['n.Kněž.', 'nad Kněžnou'], ['n.O.', 'nad Orlicí'], ['n.L.', 'nad Labem']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (41 licences; 620782 and 650604 are drawn here with 608 and 605 for Chrudimsko). Line number = the last three digits of the licence (the IREDO line number). Two IREDO lines are run by two operators under two licences each, and each is one line here: 200 (650200 CAR - TOUR, 661200 Transdev Čechy) and 607 (650607 UMBRELLA, 611607 BusLine KHK). The coach keeps its whole licence.',
  line_numbers={'000273': '000273', '000174': '000174', '655101': '655101'},
  prefer_inner={'650614': '9490.zip'}, prefer_inner_why='650614 has two versions valid 13 Dec 2026 - 11 Dec 2027; 9490.zip runs its afternoon trips every workday, 31.zip has the second round on Tuesdays only.',
  extra_lics={**{l: a for a, *_ in OPS for l in of(a)}, **{l: 'coach' for l in COACH}, '655101': 'mhdprelouc'}),
 line_labels={'655101': 'MHD Přelouč'},
 areas=[dict(id=a, name=f'Regional lines, {s}', prefix='NONE', kind='regional', ic=ic, operator=next(x['operator'] for l, x in lic.items() if x['operator'].startswith(p)),
             operator_short=s, branch=s, depot='', fleet=[], licences=('Licences ' if len(of(a)) > 1 else 'Licence ') + ', '.join(of(a))) for a, p, s, ic in OPS] +
  [dict(id='mhdprelouc', name='MHD Přelouč', prefix='NONE', kind='mhd', ic='25945408', town='Přelouč', operator='ARRIVA autobusy a.s.', operator_short='ARRIVA', branch='ARRIVA autobusy', depot='', fleet=[], licences='Licence 655101'),
   dict(id='coach', name='Coaches', prefix='NONE', kind='regional', ic='', operator='EASTTRANS s.r.o.; VOVA AD s.r.o.', operator_short='EASTTRANS, VOVA AD', branch='', depot='', fleet=[], licences='Licences 000174, 000273')],
 towns=[], towns_why='The Přelouč town line 655101 writes its stops with the town.',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(COACH + ['655101'] + [l for a in OPS for l in of(a[0])]) == sorted(lic), 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
