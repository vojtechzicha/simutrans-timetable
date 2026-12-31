"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
MHDP = sorted(l for l in lic if l.startswith('9251'))
MHDH = sorted(l for l in lic if l.startswith(('926', '927')) and lic[l]['operator'].startswith('Transdev'))
MHDHA = sorted(l for l in lic if l.startswith(('926', '927')) and lic[l]['operator'].startswith('ARRIVA'))
COACH = sorted(l for l in lic if lic[l]['kind'] == 'long')
VOJ = sorted(l for l in lic if lic[l]['kind'] == 'reg' and lic[l]['operator'].startswith('VOJTILA'))
ARR = sorted(l for l in lic if lic[l]['kind'] == 'reg' and lic[l]['operator'].startswith('ARRIVA') or l == '920403')
FTL = ['780403']
LN = {l: l for l in MHDP + MHDH + MHDHA + COACH}
LN.update({'780403': '403', '920403': '403'})
c.update(
 title='Přerovsko', output_html='Prerovsko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['žel.st.město', 'železniční stanice, město'], ['k žel.st.', 'k železniční stanici'], ['aut.nádr.podchod', 'autobusové nádraží, podchod'], ['hl.nádr.', 'hlavní nádraží'], ['křiž.u ', 'křižovatka u '], ['křiž.k ', 'křižovatka k '],
  ['n.Ludinou', 'nad Ludinou'], ['p.Strážnou', 'pod Strážnou'], ['n.Moravicí', 'nad Moravicí'], ['průmysl.areál', 'průmyslový areál'], ['sport.areál', 'sportovní areál'],
  ['Fuskova prom.', 'Fuskova promenáda'], ['lyž.vlek', 'lyžařský vlek'], ['os.Familie', 'osada Familie'], ['Nová ul.', 'Nová ulice'], ['Sv.Jan', 'svatý Jan'], ['Cement záv.', 'Cement závod'],
  ['nám.17.listopadu', 'náměstí 17. listopadu'], ['tř.Gen.Janouška', 'třída generála Janouška'], ['tř.1.máje', 'třída 1. máje'], ['Tř.1.máje', 'třída 1. máje'],
  ['Masaryk.nám.', 'Masarykovo náměstí'], ['sídl.kpt.Jaroše', 'sídliště kapitána Jaroše'], ['Čsl.armády', 'Československé armády'], ['Čs.armády', 'Československé armády'],
  ['nemoc.', 'nemocnice'], ['nem.', 'nemocnice'], ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'],
  ['aut.stanoviště', 'autobusové stanoviště'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['rest.', 'restaurace '], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Bečvou', 'nad Bečvou'], ['n.Mor.', 'nad Moravou'], ['n.Hanou', 'nad Hanou'], ['nákup.stř.', 'nákupní středisko'], ['p.Host.', 'pod Hostýnem'], ['u Přer.', 'u Přerova'], ['nábř.', 'nábřeží ']],
 # one stop written two ways by two operators (the town JDF and the regional JDFs): one name
 stop_name_fixed={'Hranice,předměstí': 'Hranice,Předměstí', 'Hranice,sady': 'Hranice,Sady', 'Přerov,Předmostí,Dům služeb': 'Přerov,Předmostí,dům služeb',
                  'Přerov,Drůbežárny': 'Přerov,drůbežárny', 'Lhotka,most': 'Přerov,Lhotka,most'},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why=f'Scope: scope.json ({len(lic)} licences). Line number = the last three digits of the licence; 403 is one line under two licences (780403 FTL, 920403 ARRIVA). '
      'The town lines of Přerov and Hranice and the long-distance line 920930 keep the whole licence.',
  line_numbers=LN, prefer_inner={},
  extra_zips=['data/raw/2027-01-12/jdf_later.zip'], later=dict(day='2027-01-12', lics=MHDH, why='The town lines of Hranice have a new timetable from 1 January 2027 (export of 30 Dec 2026): its regular version, valid to 11 Dec 2027. The version with the detour runs until 30 April 2027. ARRIVA no longer runs lines 6 and 7 (926006, 927007).',
   names={'926001': 'Hranice,Kaufland-aut.stanoviště-Cement záv.-Struhlovsko-Masarykovo nám.-sportovní areál', '926002': 'Hranice, Lhotka-Hranice, aut.st.-Hranice, pošta-Teplice n.Bečvou-Hranice, Valšovice', '926003': 'Hranice,Schäfer-Hranice,aut.st.-Drahotuše-Slavíč', '926004': 'Hranice,Schäfer-Hranice,aut.st.-Hranice,Struhlovsko-Hranice,Masarykovo nám.-Hranice,domov seniorů', '926005': 'Hranice,aut.st.-Lhotka,náves', '926007': 'Hranice,Schäfer-pošta-Hranice,nemocnice-Hranice,Cement záv.-Hranice,aut.st.-Schäfer', '926008': 'Hranice,Schäfer-Máchova-Masaryk.nám.-domov seniorů-Hranice,nemocnice-Schäfer', '926013': 'Hranice,Kaufland-Hranice,aut.st.-Drahotuše-Slavíč'}),
  extra_lics={**{l: 'arriva' for l in ARR}, **{l: 'vojtila' for l in VOJ}, **{l: 'ftl' for l in FTL}, **{l: 'mhdprerov' for l in MHDP},
              **{l: 'mhdhranice' for l in MHDH}, **{l: 'mhdhranicearriva' for l in MHDHA}, **{l: 'coach' for l in COACH}}),
 line_labels={**{l: f'MHD Přerov {int(l[3:])}' for l in MHDP}, **{l: f'MHD Hranice {int(l[3:])}' for l in MHDH + MHDHA}, '920930': '920930'},
 areas=[
  dict(id='arriva', name='Regional lines, ARRIVA autobusy', prefix='NONE', kind='regional', ic='25945408', operator='ARRIVA autobusy a.s.', operator_short='ARRIVA', branch='ARRIVA autobusy', depot='', fleet=[], licences='Licences ' + ', '.join(ARR)),
  dict(id='vojtila', name='Regional lines, VOJTILA TRANS', prefix='NONE', kind='regional', ic='26236699', operator='VOJTILA TRANS s.r.o.', operator_short='VOJTILA TRANS', branch='VOJTILA TRANS', depot='', fleet=[], licences='Licences ' + ', '.join(VOJ)),
  dict(id='ftl', name='Regional lines, FTL - First Transport Lines', prefix='NONE', kind='regional', ic='46345850', operator='FTL - First Transport Lines, a.s.', operator_short='FTL', branch='FTL', depot='', fleet=[], licences='Licence 780403'),
  dict(id='mhdprerov', name='MHD Přerov', prefix='NONE', kind='mhd', ic='25945408', town='Přerov', operator='ARRIVA autobusy a.s.', operator_short='ARRIVA', branch='ARRIVA autobusy', depot='', fleet=[], licences='Licences ' + ', '.join(MHDP)),
  dict(id='mhdhranice', name='MHD Hranice, Transdev Slezsko', prefix='NONE', kind='mhd', ic='45192081', town='Hranice', operator='Transdev Slezsko a.s.', operator_short='Transdev Slezsko', branch='Transdev Slezsko', depot='', fleet=[], licences='Licences ' + ', '.join(MHDH)),
  dict(id='coach', name='Long-distance line', prefix='NONE', kind='regional', ic='25945408', operator='ARRIVA autobusy a.s.', operator_short='ARRIVA', branch='ARRIVA autobusy', depot='', fleet=[], licences='Licence ' + ', '.join(COACH))],
 towns=['Teplice nad Bečvou', 'Teplice n.Bečvou', 'Přerov', 'Hranice'],
 towns_why='The town JDFs of Přerov and Hranice write most stops without the town; a stop whose first part is another municipality keeps it.',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
# the centre of Hranice (třída 1. máje, Slávie, pošta) is closed for a short time: diversion versions valid to 18 Dec, then to 30 April 2027 (920531 and the
# town lines, whose regular versions run to 11 Dec 2027); the closure ends, so the regular timetables are read
_why = 'Short diversion through the centre of Hranice (třída 1. máje, Slávie and pošta skipped, by Máchova and Studentská instead), valid {}; the regular timetable is read.'
c['regular_not_diversion'] = {'920531': _why.format('13 Dec 2026 - 30 Apr 2027'), **{l: _why.format('1 Jan - 30 Apr 2027') for l in
                              ('926002', '926003', '926005', '926007', '926008')}}
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(ARR + VOJ + FTL + MHDP + MHDH + MHDHA + COACH) == sorted(lic), 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
