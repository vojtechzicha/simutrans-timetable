"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
# IDS JMK lines are run by several operators, each under its own licence (line 750: five). The operator of each licence, read from the
# JDF Linky.txt (IČ) and Dopravci.txt of the export of 9 Dec 2026; scope.json names only one operator per line.
OPS = [  # area id, IČ, operator, short name
 ('sds', '47681390', 'Strojně dopravní služby Opava spol. s r.o.', 'SDS Opava'), ('tourbus', '48533076', 'Tourbus, a.s.', 'Tourbus'),
 ('bds', '25302078', 'BDS-BUS, s.r.o.', 'BDS-BUS'), ('bors', '49969242', 'BORS Břeclav a.s.', 'BORS Břeclav'),
 ('csaduo', '60108851', 'ČSAD Ústí nad Orlicí, a.s.', 'ČSAD Ústí nad Orlicí'), ('kyjov', '49447009', 'ČSAD Kyjov Bus a.s.', 'ČSAD Kyjov Bus'),
 ('zgroup', '45192120', 'Z-Group bus a.s.', 'Z-Group bus')]
IC = {'724750': '25302078', '725602': '47681390', '725630': '49969242', '725631': '47681390', '725730': '47681390', '725750': '47681390',
      '726107': '60108851', '726602': '60108851', '726620': '60108851', '726630': '60108851', '726631': '49969242', '726644': '25302078',
      '726730': '60108851', '726750': '49969242', '727107': '47681390', '727601': '49969242', '727602': '49969242', '727631': '48533076',
      '727632': '49969242', '727750': '48533076', '727751': '25302078', '728107': '48533076', '728156': '25302078', '728166': '25302078',
      '728167': '60108851', '728602': '48533076', '728610': '60108851', '728611': '60108851', '728620': '47681390', '728631': '60108851',
      '728632': '60108851', '728640': '49969242', '728641': '49969242', '728643': '25302078', '728644': '49447009', '728650': '25302078',
      '728651': '25302078', '728730': '48533076', '728731': '47681390', '728732': '47681390', '728750': '60108851', '728957': '47681390',
      '729601': '60108851', '729602': '25302078', '729610': '49969242', '729611': '49969242', '729620': '49969242', '729631': '25302078',
      '729720': '25302078', '729730': '25302078', '729751': '60108851', '729752': '25302078', '729753': '25302078', '729754': '25302078',
      '729756': '25302078', '729957': '25302078', '771983': '45192120'}
MHD = ['815741', '815742', '815743', '815744']
lics = sorted(l for x in sc['lines'] for l in x['lic'])
assert sorted(list(IC) + MHD) == lics, set(lics) ^ set(list(IC) + MHD)
aid = {ic: a for a, ic, *_ in OPS}
of = lambda a: sorted(l for l, ic in IC.items() if aid[ic] == a)
c.update(
 title='Vyškovsko', output_html='Vyskovsko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['rozc.k žel.st.', 'rozcestí k železniční stanici '], ['dol.žel.st.', 'dolní železniční stanice'], ['hor.žel.st.', 'horní železniční stanice'],
  ['nám.Svobody', 'náměstí Svobody'], ['nákup.stř.', 'nákupní středisko'], ['sídl.V.Nejedlého', 'sídliště V. Nejedlého'], ['Královopol.Vážany', 'Královopolské Vážany'],
  ['hor.konec', 'horní konec'], ['děl.dům', 'dělnický dům'], ['čerp.st.', 'čerpací stanice'], ['háj.', 'hájovna'], ['n.Litavou', 'nad Litavou'],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka'], ['transf.', 'transformátor'],
  ['host.', 'hostinec '], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka']],
 stop_name_fixed={'Vyškov,nem.': 'Vyškov,nemocnice', 'Milešovice,zast.': 'Milešovice,zastávka', 'Blansko,aut.st.': 'Blansko,autobusové stanoviště'},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (34 lines, 63 licences). Line number = the last three digits of the licence (the IDS JMK line number); a line run by several operators '
      'has one licence each (750: five), all read as one line. The Vyškov town lines 815741–815744 are IDS JMK lines 741–744. All of them are in the bus export.',
  line_numbers={l: l[-3:] for l in MHD},
  prefer_inner={}, prefer_inner_why='',
  extra_lics={**{l: aid[ic] for l, ic in IC.items()}, **{l: 'mhdvyskov' for l in MHD}}),
 line_labels={'741': 'MHD Vyškov 741', '742': 'MHD Vyškov 742', '743': 'MHD Vyškov 743', '744': 'MHD Vyškov 744'},
 areas=[dict(id=a, name=f'Regional lines, {s}', prefix='NONE', kind='regional', ic=ic, operator=o, operator_short=s, branch=s, depot='', fleet=[],
             licences=('Licences ' if len(of(a)) > 1 else 'Licence ') + ', '.join(of(a))) for a, ic, o, s in OPS] +
  [dict(id='mhdvyskov', name='MHD Vyškov', prefix='NONE', kind='mhd', ic='17377404', town='Vyškov', operator='ČD Bus a.s.', operator_short='ČD Bus', branch='ČD Bus',
        depot='', fleet=[], licences='Licences ' + ', '.join(MHD))],
 towns=[], towns_why='',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
