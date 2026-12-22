"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
MHD = sorted(l for l in lic if l.startswith('936')); REG = sorted(l for l in lic if l not in MHD)
assert all(x['operator'].startswith('ARRIVA autobusy') for x in lic.values()), 'one operator on this sheet'
c.update(
 title='Zábřežsko · Mohelnicko', output_html='Zabrezsko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['Zubní odd.', 'Zubní oddělení'], ['ul.B.Němcové', 'ulice B. Němcové'], ['ul.Dvořákova', 'ulice Dvořákova'], ['ul.Havlíčkova', 'ulice Havlíčkova'], ['ul.Třešňová', 'ulice Třešňová'], ['ul.Strejcova', 'ulice Strejcova'],
  ['nám.Osvobození', 'náměstí Osvobození'], ['rozc.k nem.', 'rozcestí k nemocnici'], ['rozc.k mysl.', 'rozcestí k myslivně'], ['rozc.Červ.Lhota', 'rozcestí Červená Lhota'],
  ['ul.1.máje', 'ulice 1. máje'], ['obch.akademie', 'obchodní akademie'], ['rekr.stř.', 'rekreační středisko'], ['hor.konec', 'horní konec'], ['IV.škola', 'IV. škola'],
  ['nový záv.', 'nový závod'], ['záv.', 'závod'], ['rest.', 'restaurace'], ['nem.', 'nemocnice'],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka'], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'], ['č.', 'č. '],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Svit.', 'nad Svitavou'], ['n.Orl.', 'nad Orlicí'], ['n.Mor.', 'nad Moravou'], ['Mor.Třebová', 'Moravská Třebová'],
  ['Mor.Třebové', 'Moravské Třebové'], ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['střední zast.', 'střední zastávka'], ['zast.', 'zastávka']],
 stop_name_fixed={'Mladeč,Sobáčov,rest.STOP': 'Mladeč, Sobáčov, restaurace STOP', 'Zábřeh,nám.Masarykovo': 'Zábřeh, náměstí Masarykovo'},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (38 licences, 33 lines). Line number = the last three digits of the licence; a line licensed in two or three of the okres Šumperk areas (930 Šumperk, 932 Zábřeh, 933 Mohelnice) is one line: 207 (930207 + 932207), 246 (930246 + 932246 + 933246), 280 (930280 + 932280 + 933280). MHD Zábřeh keeps its whole licences (936001, 936002).',
  line_numbers={l: l for l in MHD},
  prefer_inner={}, prefer_inner_why='',
  extra_lics={**{l: 'arriva' for l in REG}, **{l: 'mhdzabreh' for l in MHD}}),
 line_labels={l: 'MHD Zábřeh ' + l[-1] for l in MHD},
 areas=[dict(id='arriva', name='Regional lines, ARRIVA autobusy', prefix='NONE', kind='regional', ic='', operator='ARRIVA autobusy a.s.',
             operator_short='ARRIVA autobusy', branch='ARRIVA autobusy', depot='', fleet=[], licences='Licences ' + ', '.join(REG)),
        dict(id='mhdzabreh', name='MHD Zábřeh', prefix='NONE', kind='mhd', ic='25945408', town='Zábřeh', operator='ARRIVA autobusy a.s.', operator_short='ARRIVA autobusy',
             branch='ARRIVA autobusy', depot='', fleet=[], licences='Licences ' + ', '.join(MHD))],
 towns=['Zábřeh'], towns_why='The town lines write their stops without the town ("aut.st.", "Skalička,rozc."); the town is put in front, so they match the regional lines\' "Zábřeh,aut.st." and "Zábřeh,Skalička,rozc.".',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={'olomoucko': dict(label='Olomoucko', short='Olomoucko sheet', schedule='../olomoucko/data/derived/schedule.json')}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
