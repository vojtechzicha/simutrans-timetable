"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
TB, BO, CB, HF, AB = 'TRADO-BUS', 'BORS Břeclav', 'ČSAD AUTOBUSY České Budějovice', 'H.F. TOUR', 'AUTO-BEY'
trado = sorted(l for l, x in lic.items() if x['operator'].startswith('TRADO') and x['kind'] == 'reg')
mhd = sorted(l for l, x in lic.items() if x['kind'] == 'mhd')
coach = sorted(l for l, x in lic.items() if x['kind'] == 'long')
# the line number: the last three digits of the licence, as on the Pelhřimov sheet (VDV 250); the whole licence for the town lines (their own
# numbers 1, 4, 5 ... are in line_labels) and the coaches. 795421 + 796421 are one line 421 and 791483 + 795483 one line 483: TRADO-BUS splits
# each line over two licences whose trip numbers complement each other (421: 3, 4, 13, 14, 51, 52 and the rest; 483: 1, 4 and 2, 3, 5, 6), and
# the Navaznosti rows of 795370 and 796455 call both "linka 421"
WHOLE = mhd + coach
# villages that exist twice in the kraj get the okres in brackets by jdf.shared_names (registers/VYS/shared_names.json); these five have a namesake on a page of the Jihomoravský kraj. The fixed names are
# made from the raw names of the last reading, so a first run on a new export is followed by a second one
TWIN = {}      # 28 Dec 2026: registers/VYS/double_names.json writes the codes now ('Mikulovice [TR]')
TF = os.path.join(ROOT, 'data', 'derived', 'trips.json'); FIXED = {}
for s in sorted({s for tr in (json.load(open(TF, encoding='utf-8')).values() if os.path.exists(TF) else []) for t in tr for s in t['stops']}):
    v = re.sub(r' \[[A-Z]{2}\]$', '', s.split(',')[0])
    if v in TWIN: FIXED[s] = ', '.join([TWIN[v]] + [x.strip() for x in s.split(',')[1:] if x.strip()])
c.update(
 title='Třebíčsko', output_html='Trebicsko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=2, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  # CIS JŘ writes the okres in brackets in some licences' files only ("Třebíč [TR], Hrotovická" and "Třebíč, Hrotovická" are one stop): dropped
  [' [TR]', ''], [' [ZN]', ''], [' [JI]', ''], [' [JH]', ''], [' [AB]', ''], [' [PE]', ''], [' [BN]', ''], [' [ZR]', ''],
  # the town lines write a few stops differently from the regional lines (the same stops)
  ['Třebíč, Železniční stanice', 'Třebíč, železniční stanice'], ['Třebíč, U Lípy', 'Třebíč, U lípy'], ['Třebíč, Demlova školka', 'Třebíč, Demlova, školka'],
  ['u aut. nádr.', 'u autobusového nádraží'], ['M.Majerové', 'Marie Majerové'], ['Gen.Svobody', 'Generála Svobody'], ['Kpt.Jaroše', 'Kapitána Jaroše'],
  ['Sv.Václav', 'svatý Václav'], ['Mor.Budějovic', 'Moravských Budějovic'], ['horní zast.', 'horní zastávka'], ['stř.ZD', 'středisko ZD'],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ObÚ', 'obecní úřad'], ['OÚ', 'obecní úřad'], ['n.Osl.', 'nad Oslavou'], ['n.Rok.', 'nad Rokytnou'],
  ['n.R.', 'nad Rokytnou'], ['n.Jihl.', 'nad Jihlavou'], ['J.E.', 'jaderná elektrárna'], ['EDU', 'EDU'], ['ZŠ', 'ZŠ'], ['nem.', 'nemocnice'],
  ['A.Kratochvíla', 'A. Kratochvíla'], ['sv.', 'svatého '], ['T.G.Masaryka', 'T. G. Masaryka']],
 stop_name_fixed=FIXED,
 jdf=dict(shared_names='codes', ended={}, zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  prefer_inner={'796422': '4119.zip'},      # the two versions with the same dates have the same four trips (registers/VYS/2026-12-22/versions.txt: 0 trips differ)
  day_specific_keep=['790802'],             # the coach runs on Mon, Thu, Fri and Sat: read on Thu 14 Jan 2027 (scope.json `day`, scripts/02_timetable.py)
  why='Scope: scope.json (49 licences). Line number = the last three digits of the licence; the town lines and the coaches keep the whole licence. '
      '421 (795421 + 796421) and 483 (791483 + 795483) are each one line run under two licences.',
  line_numbers={l: l for l in WHOLE},
  extra_lics={**{l: 'trado' for l in trado}, **{l: 'mhdtr' for l in mhd}, '764471': 'csadcb', '790200': 'coach', '790802': 'coachhf', '172101': 'coachab'}),
 line_labels={l: 'MHD Třebíč ' + str(int(l[-3:])) for l in mhd},
 areas=[
  dict(id='mhdtr', name='MHD Třebíč', prefix='NONE', kind='mhd', ic='49969242', town='Třebíč', operator='BORS Břeclav', operator_short='BORS', branch='BORS Břeclav', depot='', fleet=[], licences='Licences ' + ', '.join(mhd)),
  dict(id='trado', name='Regional lines, TRADO-BUS', prefix='NONE', kind='regional', ic='25503316', operator='TRADO-BUS', operator_short='TRADO-BUS', branch='TRADO-BUS', depot='', fleet=[], licences='Licences ' + ', '.join(trado)),
  dict(id='csadcb', name='Regional line, ČSAD AUTOBUSY České Budějovice', prefix='NONE', kind='regional', ic='26060451', operator=CB, operator_short='ČSAD AUTOBUSY ČB', branch=CB, depot='', fleet=[], licences='Licence 764471'),
  dict(id='coach', name='Coach, TRADO-BUS', prefix='NONE', kind='regional', ic='25503316', operator='TRADO-BUS', operator_short='TRADO-BUS', branch='TRADO-BUS', depot='', fleet=[], licences='Licence 790200'),
  dict(id='coachab', name='Coach, AUTO-BEY', prefix='NONE', kind='regional', ic='61506524', operator=AB, operator_short=AB, branch=AB, depot='', fleet=[], licences='Licence 172101'),
  dict(id='coachhf', name='Coach, H.F. TOUR', prefix='NONE', kind='regional', ic='27452140', operator=HF, operator_short=HF, branch=HF, depot='', fleet=[], licences='Licence 790802')],
 towns=['Třebíč', 'Kožichovice'], towns_why='MHD Třebíč writes its stops without the town; they get "Třebíč" in front, except the Kožichovice stops of line 13',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets=dict(jihlavsko=dict(label='Jihlavsko', short='Jihlavsko page', schedule='../jihlavsko/data/derived/schedule.json')), hubs=[])      # 471 is typed there, with 470 and 472
c['terminus_alias'] = {}
c['terminus_alias_why'] = ''
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
