"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
OPS = [  # area id, operator name in scope.json starts with, short name
 ('csaduh', 'ČSAD BUS Uherské Hradiště', 'ČSAD BUS Uherské Hradiště'), ('arriva', 'ARRIVA', 'ARRIVA autobusy'), ('zgroup', 'Z-Group', 'Z-Group bus')]
of = lambda a: sorted(l for l, x in lic.items() if x['kind'] == 'reg' and x['operator'].startswith(next(o[1] for o in OPS if o[0] == a)))
COACH = sorted(l for l, x in lic.items() if x['kind'] == 'long')
c.update(
 title='Zlínsko', output_html='Zlinsko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['rozc.k žel.st.', 'rozcestí k železniční stanici '], ['nám.Velké Moravy', 'náměstí Velké Moravy'], ['Benešova tř.hotel', 'Benešova třída, hotel'], ['Mor.Ostrava', 'Moravská Ostrava'],
  ['rod.dům Fr.Palackého', 'rodný dům Františka Palackého'], ['rekr.stř.', 'rekreační středisko '], ['Zel.údolí', 'Zelené údolí'], ['hosp.škola', 'hospodářská škola'], ['záv.', 'závod '], ['dr.Beneše', 'doktora Beneše'],
  ['čerp.st.', 'čerpací stanice'], ['hor.konec', 'horní konec'], ['dol.konec', 'dolní konec'], ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['rest.', 'restaurace '],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka'], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'], [' zast.', ' zastávka'], [',zast.', ', zastávka'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Dřev.', 'nad Dřevnicí'], ['n.Vláří', 'nad Vláří'], ['p.Lop.', 'pod Lopeníkem'], ['p.Host.', 'pod Hostýnem'], ['n.Mor.', 'nad Moravou']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why=f'Scope: scope.json ({len(lic)} licences). Line number = the last three digits of the licence; the coaches keep the whole licence (822955, 823955 and 824955 would clash).',
  line_numbers={l: l for l in COACH},
  extra_lics={**{l: a for a, *_ in OPS for l in of(a)}, **{l: 'coach' for l in COACH}}),
 line_labels={'820811': '811', '721380': '380'},      # one through coach, card 380 + 811
 regular_not_diversion={l: 'The diversion by Fryšták, Dolní Ves (13 Dec 2026 – 28 Feb 2027) ends within the timetable year, so the regular timetable of the same year is modelled.' for l in ('823442', '823443')},
 areas=[dict(id=a, name=f'Regional lines, {s}', prefix='NONE', kind='regional', ic='', operator=next(x['operator'] for l, x in lic.items() if x['operator'].startswith(p)),
             operator_short=s, branch=s, depot='', fleet=[], licences=('Licences ' if len(of(a)) > 1 else 'Licence ') + ', '.join(of(a))) for a, p, s in OPS] +
  [dict(id='coach', name='Coaches', prefix='NONE', kind='regional', ic='', operator='; '.join(sorted({lic[l]['operator'] for l in COACH})), operator_short='coaches', branch='', depot='', fleet=[],
        licences='Licences ' + ', '.join(COACH))],
 towns=[], towns_why='',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(COACH + [l for a in OPS for l in of(a[0])]) == sorted(lic), 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
