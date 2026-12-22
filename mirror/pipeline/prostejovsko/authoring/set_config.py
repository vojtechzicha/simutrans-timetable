"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
ALL = sorted(l for x in sc['lines'] for l in x['lic'])
MHD = sorted(l for l in ALL if l.startswith('785'))
# operator of each licence: the JDF Dopravci.txt of its version (scope.json names one operator per line; 891400 and 781441 differ)
FTL = sorted(l for l in ALL if l.startswith('78') and l not in MHD and l != '780853' and next(x for x in sc['lines'] if l in x['lic'])['operator'].startswith('FTL') and l != '781441') + ['781441']
ARR = sorted(l for l in ALL if next(x for x in sc['lines'] if l in x['lic'])['operator'].startswith('ARRIVA') and l != '781441')
OPS = [('ftl', 'FTL - First Transport Lines, a.s.', 'FTL', '46345850', FTL), ('arriva', 'ARRIVA autobusy a.s.', 'ARRIVA autobusy', '25945408', ARR),
       ('vojtila', 'VOJTILA TRANS s.r.o.', 'VOJTILA TRANS', '26236699', ['891400']), ('ptení', 'Obec Ptení', 'Obec Ptení', '00288691', ['780449'])]
FTL.remove('780449') if '780449' in FTL else None
c.update(
 title='Prostějovsko', output_html='Prostejovsko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'], ['OÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['p.Kosířem', 'pod Kosířem'], ['hl.zast.', 'hlavní zastávka'], ['stř.SÚS', 'středisko SÚS'], ['čerp.st.', 'čerpací stanice'],
  ['u sv.Jana', 'u svatého Jana'], ['nákup.stř.', 'nákupní středisko'], ['Fakultní nem.', 'Fakultní nemocnice'], ['rekr.stř.', 'rekreační středisko'], ['rest.', 'restaurace'],
  ['háj.', 'hájovna'], ['horní zast.', 'horní zastávka'], ['n.Hanou', 'nad Hanou'], ['n.Svit.', 'nad Svitavou'], ['n.Orl.', 'nad Orlicí'], ['n.L.', 'nad Labem'], ['n.Zdob.', 'nad Zdobnicí'], ['J.Pernera', 'Jana Pernera'], ['sídliště E.Beneše', 'sídliště Edvarda Beneše']],
 stop_name_fixed={'Boskovice,aut.st.': 'Boskovice, autobusové stanoviště'},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (785103, the MB Tool works bus, has no timetable from 13 Dec 2026). Line number = the last three digits of the licence; the town lines and the coach keep the whole licence. '
      '780400 (FTL) and 891400 (VOJTILA TRANS) are one line, 400; 780441 (ARRIVA) and 781441 (FTL) are one line, 441. The coach 780853 is read from the export of 22 Dec 2026 '
      '(scripts/02_timetable.py: it has no timetable from 13 Dec in the export of 9 Dec); 449 is read on a Monday, the variant of three workdays.',
  line_numbers={**{l: l for l in MHD}, '780853': '780853'},
  prefer_inner={}, late={'780853': dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', inner='3450.zip', area='coach')}, other_day={'780449': '2026-12-14'},
  extra_lics={**{l: a for a, *_, ls in OPS for l in ls}, **{l: 'mhd' for l in MHD}, '780853': 'coach'}),
 line_labels={**{l: f'MHD Prostějov {int(l[3:])}' for l in MHD}},
 areas=[dict(id=a, name=f'Regional lines, {s}', prefix='NONE', kind='regional', ic=ic, operator=op, operator_short=s, branch=s, depot='', fleet=[],
             licences=('Licences ' if len(ls) > 1 else 'Licence ') + ', '.join(ls)) for a, op, s, ic, ls in OPS] +
  [dict(id='mhd', name='MHD Prostějov', prefix='NONE', kind='mhd', ic='46345850', town='Prostějov', operator='FTL - First Transport Lines, a.s.', operator_short='FTL', branch='FTL', depot='', fleet=[], licences='Licences ' + ', '.join(MHD)),
   dict(id='coach', name='Coach', prefix='NONE', kind='regional', ic='06429483', operator='HEXIBUS s.r.o.', operator_short='HEXIBUS', branch='HEXIBUS', depot='', fleet=[], licences='Licence 780853')],
 towns=['Prostějov', 'Držovice'], towns_why='the town lines write their stops with the town ("Prostějov,aut.st.", "Držovice,TESCO")',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(sum((ls for *_, ls in OPS), []) + MHD + ['780853']) == ALL, 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
