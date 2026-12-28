"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
MHDS = sorted(l for l in lic if l.startswith('935'))
COACH = sorted(l for l, x in lic.items() if x['kind'] == 'long')
PART = {l: x['partner'] for l, x in lic.items() if x.get('partner')}
REG = sorted(l for l, x in lic.items() if x['kind'] == 'reg' and l not in PART)
assert all(lic[l]['operator'].startswith('ARRIVA autobusy') for l in REG + MHDS), 'Arriva runs every regional and town line'
c.update(
 title='Šumpersko · Jesenicko', output_html='Sumpersko-Jesenicko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['rozc.k žel.st.', 'rozcestí k železniční stanici'], ['rozc.k nem.', 'rozcestí k nemocnici'], ['rozc.k rekr.stř.', 'rozcestí k rekreačnímu středisku'], ['u zdrav.stř.', 'u zdravotního střediska'],
  ['Horní Heřm.', 'Horní Heřmanice'], ['Vysoké Žibř.', 'Vysoké Žibřidovice'], ['Malé Heral.', 'Malé Heraltice'], ['Stará Červ.Voda', 'Stará Červená Voda'],
  ['Nová Červ.Voda', 'Nová Červená Voda'], ['n.Des.', 'nad Desnou'], ['n.Vidnavkou', 'nad Vidnavkou'], ['n.Opavou', 'nad Opavou'], ['aut.nádr.podchod', 'autobusové nádraží, podchod'], ['dopr.stř.', 'dopravní středisko'],
  ['rekr.stř.', 'rekreační středisko '], ['prům.zóna', 'průmyslová zóna'], ['P.Bezruč', 'P. Bezruč'], ['st.hr.', 'státní hranice'], ['hl.nádr.', 'hlavní nádraží'],
  ['Dl.Voda', 'Dlouhá Voda'], ['Dol.Skorošice', 'Dolní Skorošice'], ['hosp.družstvo', 'hospodářské družstvo'], ['IV.škola', 'IV. škola'],
  ['Zubní odd.', 'Zubní oddělení'], ['samoobsl.', 'samoobsluha'], ['8.května', '8. května'], ['3.ZŠ', '3. ZŠ'], ['gen.Krátkého', 'generála Krátkého'],
  ['uč.škola', 'učňovská škola'], ['stř.odb.škola', 'střední odborná škola'], ['pod žel.zast.', 'pod železniční zastávkou'], ['žel.zast.', 'železniční zastávka'], ['L.S.', 'lesní správa'], ['zast.', 'zastávka'], ['záv.', 'závod'], ['háj.', 'hájovna'], ['č.', 'č. '],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['obch.stř.', 'obchodní středisko'], ['Dom.důch.', 'Domov důchodců'], ['host.', 'hostinec'], ['nám.', 'náměstí '], ['ul.', 'ulice '], ['ObÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['K.H.Máchy', 'K. H. Máchy'], ['B.Němcové', 'B. Němcové'], ['n.Mor.', 'nad Moravou'], ['p.Prad.', 'pod Pradědem'],
  ['p.Sněž.', 'pod Sněžníkem'], ['nem.', 'nemocnice'], ['rest.', 'restaurace '], ['hor.', 'horní '], ['dol.', 'dolní ']],
 stop_name_fixed={'Žulová,nad žel.st.': 'Žulová, nad železniční stanicí'},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json. Line number = the last three digits of the licence; a line licensed in two areas is one line: 203 (930203 + 931203), '
      '122 (931122 + 950122). The town lines and the coaches keep their whole licence (935232 would clash with 931232).',
  line_numbers={**{l: l for l in MHDS + COACH}, **{l: l for l in PART}},
  prefer_inner={}, prefer_inner_why='',
  extra_lics={**{l: 'arriva' for l in REG}, **{l: 'mhdsumperk' for l in MHDS}, **{l: 'coach' for l in COACH},
              **{l: 'partner' for l in PART}}),
 line_labels={l: 'MHD Šumperk ' + l[-1] for l in MHDS},
 areas=[
  dict(id='arriva', name='Regional lines, ARRIVA autobusy', prefix='NONE', kind='regional', ic='25945408', operator='ARRIVA autobusy a.s.', operator_short='ARRIVA autobusy',
       branch='ARRIVA autobusy', depot='', fleet=[], licences='Licences ' + ', '.join(REG)),
  dict(id='mhdsumperk', name='MHD Šumperk', prefix='NONE', kind='mhd', ic='25945408', town='Šumperk', operator='ARRIVA autobusy a.s.', operator_short='ARRIVA autobusy',
       branch='ARRIVA autobusy', depot='', fleet=[], licences='Licences ' + ', '.join(MHDS)),
  dict(id='coach', name='Coaches', prefix='NONE', kind='regional', ic='', operator='; '.join(sorted({lic[l]['operator'] for l in COACH})),
       operator_short='ARRIVA autobusy', branch='', depot='', fleet=[], licences='Licences ' + ', '.join(COACH))]
  + ([dict(id='partner', name='Lines of other sheets', prefix='NONE', kind='regional', ic='', operator='; '.join(sorted({lic[l]['operator'] for l in PART})),
           operator_short='', branch='', depot='', fleet=[], licences='Licences ' + ', '.join(sorted(PART)))] if PART else []),
 towns=['Šumperk'], towns_why='The town lines write their stops without the town ("aut.st."); the town is put in front, so they match the regional lines\' "Šumperk,aut.st.".',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={k: dict(label=l, short=l + ' sheet', schedule=f'../{k}/data/derived/schedule.json') for k, l in (
  ('zabrezsko', 'Zábřežsko · Mohelnicko'), ('olomoucko', 'Olomoucko'), ('opavsko', 'Opavsko · Hlučínsko'), ('bruntalsko', 'Bruntálsko'),
  ('orlickoustecko', 'Orlickoústecko'), ('prerovsko', 'Přerovsko · Hranicko'))}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(REG + MHDS + COACH + list(PART)) == sorted(lic), 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
