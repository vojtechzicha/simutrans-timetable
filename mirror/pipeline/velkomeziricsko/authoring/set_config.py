"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
ZDAR = {'842116', '842133'}                              # the ZDAR halves of 116 and 133 (scope.json names TRADO-BUS for the line)
def area(l, x):
    if l == '841101': return 'mhdvm'
    if l == '846120': return 'mhdbp'
    if l in ZDAR: return 'zdar'
    if x.get('partner'): return 'partner'
    return 'trado'
AR = {l: area(l, x) for l, x in lic.items()}
# second licences of two lines here (the same line name, the same stops, one timetable in two licences):
# 842101 is ZDAR's part of the town line 101, 844109 ČSAD AUTOBUSY České Budějovice's part of 109.
TIES = {'842101': 'zdar', '844109': 'csadcb'}
AR.update(TIES)
by = lambda a: sorted(l for l, v in AR.items() if v == a)
c.update(
 title='Velkomeziříčsko · Bystřicko', output_html='Velkomeziricsko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  [' [ZR]', ''],                                        # 844109 tags its stops with the okres
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['ryb.rozc.', 'rybník, rozcestí '], ['záv.rozc.', 'závod, rozcestí '], ['u záv.', 'u závodu'], ['k záv.', 'k závodu '], ['záv.', 'závod'], ['u zdrav.stř.', 'u zdravotního střediska'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka'], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Svit.', 'nad Svitavou'], ['n.Osl.', 'nad Oslavou'], ['n.Svr.', 'nad Svratkou'], ['n.Pern.', 'nad Pernštejnem'], ['n.Sáz.', 'nad Sázavou'],
  ['n.Svratkou', 'nad Svratkou'], ['na Mor.', 'na Moravě'], ['Fr.Stránecké', 'Františky Stránecké'], ['Obecní úřad', 'obecní úřad'], ['dol.přehrada', 'dolní přehrada'], ['výzk.ústav', 'výzkumný ústav'], ['Sv.Václav', 'svatý Václav'], ['u nádr.', 'u nádraží']],
 stop_name_fixed={},
 jdf=dict(shared_names='codes', ended={}, zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (29 lines, 31 licences, and 849124 Prosetín - Olešnice of the Blanensko sheet, whose buses run on from 124), and 842101 and 844109 '
      '(halves of 101 and 109). Line number = the last three digits of the licence (116 = 841116 TRADO-BUS + 842116 ZDAR, '
      '133 = 841133 + 842133, 109 = 841109 + 844109, 124 = 841124 + 849124, one line each); the two town lines keep their whole licence (842101 is read into 841101).',
  line_numbers={'841101': '841101', '842101': '841101', '846120': '846120'},
  # two files each with the same dates. 841109: 1501 has the school trip 3 (7:11) that both files of 844109 have too, the same stops and minutes; 1791 leaves it to 844109,
  # so 1791 counts it once. 844109: 4701 and 7228 have the same trips, 4701 one more note on a connection. Nothing after 12:00 differs.
  prefer_inner={'841109': '1791.zip', '844109': '4701.zip'},
  extra_lics=AR),
 line_labels={'841101': 'MHD Velké Meziříčí', '846120': 'MHD Bystřice nad Pernštejnem'},
 areas=[
  dict(id='mhdvm', name='MHD Velké Meziříčí', prefix='NONE', kind='mhd', ic='25503316', town='Velké Meziříčí', operator='TRADO-BUS', operator_short='TRADO-BUS', branch='TRADO-BUS', depot='', fleet=[], licences='Licences 841101, 842101'),
  dict(id='mhdbp', name='MHD Bystřice nad Pernštejnem', prefix='NONE', kind='mhd', ic='46965815', town='Bystřice nad Pernštejnem', operator='ZDAR', operator_short='ZDAR', branch='ZDAR', depot='', fleet=[], licences='Licence 846120'),
  dict(id='trado', name='Regional lines, TRADO-BUS', prefix='NONE', kind='regional', ic='25503316', operator='TRADO-BUS', operator_short='TRADO-BUS', branch='TRADO-BUS', depot='', fleet=[], licences='Licences ' + ', '.join(by('trado'))),
  dict(id='csadcb', name='Regional lines, ČSAD AUTOBUSY České Budějovice', prefix='NONE', kind='regional', ic='26060451', operator='ČSAD AUTOBUSY České Budějovice', operator_short='ČSAD AUTOBUSY', branch='ČSAD AUTOBUSY České Budějovice', depot='', fleet=[], licences='Licence 844109'),
  dict(id='zdar', name='Regional lines, ZDAR', prefix='NONE', kind='regional', ic='46965815', operator='ZDAR', operator_short='ZDAR', branch='ZDAR', depot='', fleet=[], licences='Licences ' + ', '.join(by('zdar')))]
  + ([dict(id='partner', name='Lines of other sheets read for their through buses', prefix='NONE', kind='regional', ic='', operator='', operator_short='', branch='', depot='', fleet=[], licences='Licences ' + ', '.join(by('partner')))] if by('partner') else []),
 towns=['Bystřice n.Pern.'], towns_why='the Bystřice town line writes its stops as the regional lines do (Bystřice n.Pern.,...); the Velké Meziříčí town line writes the whole town name',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 # neighbouring sheets designed at the same time: their Simutrans lines cover stops of this sheet's lines (Rudíkov, škola: Třebíčsko 423;
 # Dobrá Voda and Velké Meziříčí, Mostiště: Žďársko 145 and 117). Named only once their schedule is there; rerun when they change.
 other_sheets={k: dict(label=n, short=n + ' sheet', schedule=f'../{k}/data/derived/schedule.json') for k, n in (('trebicsko', 'Třebíčsko'), ('zdarsko', 'Žďársko'), ('jihlavsko', 'Jihlavsko'))
               if os.path.exists(os.path.join(os.path.dirname(ROOT), k, 'data', 'derived', 'schedule.json'))}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
