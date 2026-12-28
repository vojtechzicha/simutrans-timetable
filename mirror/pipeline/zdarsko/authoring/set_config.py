"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
ZD, IC = 'ZDAR', 'ICOM transport'
lic = {x['lic'][0]: x for x in sc['lines']}
zdar = sorted(l for l, x in lic.items() if x['kind'] != 'mhd' and x['operator'].startswith('ZDAR') and not x.get('partner'))
part = {l: x['partner'] for l, x in lic.items() if x.get('partner')}
mzr = sorted(l for l in lic if l.startswith('8450')); mnm = sorted(l for l in lic if l.startswith('8451'))
PIN = {'845104': '2664.zip', '845105': '1209.zip'}                # the version read where two are valid (reasons below)
c.update(
 title='Žďársko', output_html='Zdarsko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['nám.Jana', 'náměstí Jana'], ['ryb.rozc.', 'rybník, rozc.'], ['Buchtův kopec sanat.', 'Buchtův kopec, sanatorium'], ['Helenín zast.', 'Helenín zastávka'], ['Polenská ul.', 'Polenská ulice'], ['Jihlava, městské nádraží', 'Jihlava, Městské nádraží'], ['u nádr.', 'u nádraží'],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'], ['Obecní úřad', 'obecní úřad'],
  ['sv.Prokopa', 'svatého Prokopa'], ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Sáz.', 'nad Sázavou'], ['n.S.', 'nad Sázavou'], ['n.Mor.', 'na Moravě'], ['na Mor.', 'na Moravě'],
  ['n.Osl.', 'nad Oslavou'], ['n.Pern.', 'nad Pernštejnem'], ['n.Doubr.', 'nad Doubravou'], ['n.Jihl.', 'nad Jihlavou'], ['Vel.Meziříčí', 'Velké Meziříčí'],
  ['N.Města', 'Nového Města'], ['N.Město', 'Nové Město'], ['dáln.cestmistrovství', 'dálniční cestmistrovství'], ['výzk.ústav', 'výzkumný ústav'], ['mech.stř.', 'mechanizační středisko'], ['rest.', 'restaurace'], ['háj.', 'hájovna'], [' [ZR]', ''],
  # the Žďár town lines write some stops of the regional lines with a comma or a capital letter: the same stops
  ['Žďár nad Sázavou, Autobusové nádraží', 'Žďár nad Sázavou, autobusové nádraží'], ['Žďár nad Sázavou, Zámek', 'Žďár nad Sázavou, zámek'],
  ['Jihlavská, HETTICH', 'Jihlavská HETTICH'], ['Jihlavská, ZDAR', 'Jihlavská ZDAR'], ['Strojírenská, u Hajčmanů', 'Strojírenská u Hajčmanů'],
  ['Strojírenská, ŽĎAS', 'Strojírenská ŽĎAS'], ['Žďár nad Sázavou, TOKOZ', 'Žďár nad Sázavou, Tokoz'], ['Bezručova, stadion', 'Bezručova stadion'], ['Bezručova, u pily', 'Bezručova u pily']],
 stop_name_fixed={},
 jdf=dict(shared_names='codes', ended={'845001': 'the file ends 31 Dec 2026; the timetable of 2027 (out on 22 Dec) has the same times', '845002': 'the file ends 31 Dec 2026; the timetable of 2027 (out on 22 Dec) has the same times', '845003': 'the file ends 31 Dec 2026; the timetable of 2027 (out on 22 Dec) has the same times', '845004': 'the file ends 31 Dec 2026; the timetable of 2027 (out on 22 Dec) has the same times', '845005': 'the file ends 31 Dec 2026; the timetable of 2027 (out on 22 Dec) has the same times', '845006': 'the file ends 31 Dec 2026; the timetable of 2027 (out on 22 Dec) has the same times', '845007': 'the file ends 31 Dec 2026; the timetable of 2027 (out on 22 Dec) has the same times', '845008': 'the file ends 31 Dec 2026; the timetable of 2027 (out on 22 Dec) has the same times', '845009': 'the file ends 31 Dec 2026; the timetable of 2027 (out on 22 Dec) has the same times', '845101': 'ends 31 Dec 2026, no newer timetable out', '845102': 'ends 31 Dec 2026, no newer timetable out', '845103': 'ends 31 Dec 2026, no newer timetable out', '845104': 'ends 31 Dec 2026, no newer timetable out', '845105': 'ends 31 Dec 2026, no newer timetable out'}, zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip',
  prefer_inner={'845104': PIN['845104'], '845105': PIN['845105']},
  prefer_inner_why='845105: the closure version of 1 Sep - 31 Dec 2026 (one round, 17:18) has run for four months, so it is modelled as it runs; the regular one of 1 Jan 2026 has 12:50 and 17:05. 845104: the closure version of 1 Oct - 31 Dec 2026, one morning trip in both (6:23, regular 6:34).', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json. Line number = the last three digits of the licence; the town lines and the coach keep the whole licence.',
  line_numbers={**{l: l for l in mzr + mnm}, '843168': '843168'},
  extra_lics={**{l: 'zdar' for l in zdar}, **{l: 'mhdzr' for l in mzr}, **{l: 'mhdnm' for l in mnm}, '843168': 'coach',
              **{l: 'partner_' + s for l, s in part.items()}}),
 line_labels={**{l: f'MHD Žďár {int(l[-1])}' for l in mzr}, **{l: f'MHD Nové Město {int(l[-1])}' for l in mnm}, '843168': 'Coach 843168'},
 areas=[
  dict(id='mhdzr', name='MHD Žďár nad Sázavou', prefix='NONE', kind='mhd', ic='46965815', town='Žďár nad Sázavou', operator=ZD, operator_short=ZD, branch=ZD, depot='', fleet=[], licences='Licences 845001–845009'),
  dict(id='mhdnm', name='MHD Nové Město na Moravě', prefix='NONE', kind='mhd', ic='46965815', town='Nové Město na Moravě', operator=ZD, operator_short=ZD, branch=ZD, depot='', fleet=[], licences='Licences 845101–845105'),
  dict(id='zdar', name='Regional lines, ZDAR', prefix='NONE', kind='regional', ic='46965815', operator=ZD, operator_short=ZD, branch=ZD, depot='', fleet=[], licences='Licences ' + ', '.join(zdar)),
  dict(id='coach', name='Coach', prefix='NONE', kind='regional', ic='NONE', operator=IC, operator_short='ICOM', branch=IC, depot='', fleet=[], licences='Licence 843168')]
  + [dict(id='partner_' + s, name=f'Line of the {s} sheet', prefix='NONE', kind='regional', ic='NONE', operator=lic[l]['operator'], operator_short=lic[l]['operator'], branch=lic[l]['operator'], depot='', fleet=[], licences='Licence ' + l)
     for l, s in part.items()],
 towns=['Nové Město na Mor.'], towns_why='the Nové Město town lines write their stops as "Nové Město na Mor.,centrum", the regional lines\' way; every other town-line stop gets its town in front unless it already starts with it',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c['terminus_alias'] = {}
c['terminus_alias_why'] = ''
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
