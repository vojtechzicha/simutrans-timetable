"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
OPS = [  # area id, IČ, operator, short name
 ('psota', '63496283', 'Znojemská dopravní společnost - PSOTA, s.r.o.', 'PSOTA'),
 ('bds', '25302078', 'BDS-BUS, s.r.o.', 'BDS-BUS'),
 ('hodonin', '60747536', 'ČSAD Hodonín a.s.', 'ČSAD Hodonín'),
 ('kyjov', '49447009', 'ČSAD Kyjov Bus a.s.', 'ČSAD Kyjov Bus'),
 ('adosa', '49448170', 'ADOSA a.s.', 'ADOSA'),
 ('trado', '25503316', 'TRADO-BUS, s.r.o.', 'TRADO-BUS')]
IC = json.load(open(os.path.join(ROOT, 'authoring', 'licence_ic.json'), encoding='utf-8'))    # licence -> IČ (authoring/read_ic.py)
of = lambda a: sorted(l for l in lic if lic[l]['kind'] == 'reg' and IC[l] == next(o[1] for o in OPS if o[0] == a))
MHD = sorted(l for l in lic if lic[l]['kind'] == 'mhd'); COACH = sorted(l for l in lic if lic[l]['kind'] == 'long')
c.update(
 title='Znojemsko', output_html='Znojemsko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  # the Znojmo town lines write the neighbouring villages with Znojmo in front ("Znojmo,Dobšice,rest."); the regional lines without it
  ['Znojmo, Dobšice, ', 'Dobšice, '], ['Znojmo, Suchohrdly, ', 'Suchohrdly, '], ['Znojmo, Kuchařovice, ', 'Kuchařovice, '], ['Znojmo, Nový Šaldorf', 'Nový Šaldorf'],
  ['dolní zast.', 'dolní zastávka'], ['horní zast.', 'horní zastávka'], ['st.silnice', 'státní silnice'],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['u žel.přejezdu', 'u železničního přejezdu'], ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí '], ['ObÚ', 'obecní úřad'], ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Jev.', 'nad Jevišovkou'], ['n.Dyjí', 'nad Dyjí'],
  # the TRADO-BUS licence 795815 writes the okres after the town ("Znojmo [ZN]"); without it its stops are the other lines' stops
  [' [ZN]', ''], [' [TR]', ''], ['rest.', 'restaurace'], ['St.statek', 'Státní statek'], ['stř.ZD', 'středisko ZD'], ['odd.policie', 'oddělení policie'],
  ['odd.Hájenka', 'oddělení Hájenka'], ['obch.akademie', 'obchodní akademie'], ['Mor.Budějovic', 'Moravských Budějovic'], ['Měst.lesíku', 'Městskému lesíku'],
  ['ul.28.října', 'ulice 28. října'], ['sídl.', 'sídliště']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why=('Scope: scope.json (69 licences, 41 lines of the plan). Line number = the last three digits of the licence (the IDS JMK line number); '
       'most IDS JMK lines are run by two to four operators, each under its own licence, and each line is one line here. 728815 (PSOTA) and '
       '795815 (TRADO-BUS) are both IDS JMK line 815. The Znojmo town lines (AKV bus, 835801-835809) and the coach 183102 keep their whole licence. '
       'Every licence, the town lines included, is in the bus export; the city-transport export holds none of them.'),
  line_numbers={**{l: l for l in MHD}, **{l: l for l in COACH}},
  extra_lics={**{l: a for a, *_ in OPS for l in of(a)}, **{l: 'coach' for l in COACH}, **{l: 'mhdznojmo' for l in MHD}}),
 line_labels={**{l: f'MHD Znojmo {l[-3:]}' for l in MHD}, '183102': 'Coach Praha – Znojmo'},
 areas=[dict(id=a, name=f'Regional lines, {s}', prefix='NONE', kind='regional', ic=ic, operator=op, operator_short=s, branch=s, depot='', fleet=[],
             licences=('Licences ' if len(of(a)) > 1 else 'Licence ') + ', '.join(of(a))) for a, ic, op, s in OPS] +
  [dict(id='mhdznojmo', name='MHD Znojmo', prefix='NONE', kind='mhd', ic='25332473', town='Znojmo', operator='AKV bus a.s.', operator_short='AKV bus', branch='AKV bus', depot='', fleet=[], licences='Licences ' + ', '.join(MHD)),
   dict(id='coach', name='Coach', prefix='NONE', kind='regional', ic='25317075', operator='STUDENT AGENCY k.s.', operator_short='RegioJet', branch='STUDENT AGENCY', depot='', fleet=[], licences='Licence 183102')],
 towns=[], towns_why='',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(COACH + MHD + [l for a in OPS for l in of(a[0])]) == sorted(lic), ('every licence of scope.json has an area', set(lic) - set(COACH + MHD + [l for a in OPS for l in of(a[0])]))
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
