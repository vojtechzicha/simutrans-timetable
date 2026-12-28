"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py.
Brno-venkov: the IDS JMK regional lines of okres Brno-venkov (one line = all its licences, one per operator, the last three digits),
the coach 721330 and the long lines 721345 and 841314, and 726048 (BORS's two trips of Brno city line 48)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
# the operator of each licence's version valid on 15 Dec 2026 (JDF Linky + Dopravci): an IDS JMK line has one licence per operator
OPS = {'25302078': 'BDS-BUS', '46905952': 'ČSAD Tišnov', '49447009': 'ČSAD Kyjov Bus', '49448170': 'ADOSA', '25503316': 'TRADO-BUS',
       '49969242': 'BORS Břeclav', '60747536': 'ČSAD Hodonín', '60108851': 'ČSAD Ústí nad Orlicí', '63496283': 'Znojemská dopravní společnost - PSOTA',
       '46347151': 'ČSAD Brno holding', '25328492': 'Autoexpres CZ', '08813116': 'UNITED BUSES'}
LIC_IC = {
 '727151': '25302078', '724151': '49969242', '726151': '60108851', '725151': '49447009', '729311': '46905952', '721330': '25328492',
 '721345': '08813116', '726105': '60747536', '728105': '49447009', '729105': '46905952', '727105': '63496283', '723105': '25302078',
 '728504': '49447009', '729504': '63496283', '726504': '60747536', '727504': '49448170', '725504': '25302078', '726048': '49969242',
 '726153': '25302078', '729153': '46905952', '728153': '49448170', '727154': '49447009', '726154': '25302078', '729154': '49448170',
 '727431': '25302078', '728431': '49447009', '729431': '49448170', '726431': '46905952', '728511': '46347151', '726511': '25302078',
 '729511': None, '727511': '49447009', '727520': '49447009', '726520': '25302078', '729520': '60108851', '728530': '60747536',
 '726530': '25302078', '727530': '49447009', '728165': '49447009', '727165': '25302078', '729165': '49969242', '729332': '46905952',
 '727332': '25302078', '728405': '25503316', '729405': '49448170', '727405': '25302078', '727406': '25302078', '728406': '49448170',
 '729406': '25503316', '728420': '25302078', '727420': '25503316', '729422': '49448170', '727422': '25302078', '728422': '25503316',
 '729501': '25302078', '727501': '49447009', '728501': '25503316', '729502': '25302078', '727502': '25503316', '728502': '49448170',
 '728514': '49447009', '727514': '25302078', '729514': None, '727612': '49969242', '729612': '25302078', '728612': '60108851',
 '729161': '46905952', '728161': '25302078', '728163': '25302078', '729163': '46905952', '729304': '46905952', '728304': '60108851',
 '729336': '46905952', '728336': '25302078', '728350': '25302078', '729401': '25302078', '728401': '49448170', '729402': '25302078',
 '728402': '49448170', '728403': '25302078', '729411': '25302078', '728411': '46905952', '729421': '49448170', '728421': '25503316',
 '728423': '25302078', '729423': '49448170', '728430': '25302078', '729430': '49448170', '728505': '49447009', '729509': '49969242',
 '728509': '25302078', '729510': '25302078', '728510': '49448170', '728512': '49447009', '729512': '49448170', '728513': '49447009',
 '728528': '49447009', '728710': '25302078', '729210': '25302078', '729302': '46905952', '729303': '46905952', '729312': '46905952',
 '729314': '46905952', '729320': '46905952', '729321': '46905952', '729331': '46905952', '729333': '46905952', '729334': '46905952',
 '729335': '46905952', '729340': '46905952', '729404': '25302078', '729701': '25302078', '729702': '25302078', '841314': '25503316',
 '728610': '60108851'}
lics = [l for x in sc['lines'] for l in x['lic']]
assert set(lics) <= set(LIC_IC), set(lics) - set(LIC_IC)
WHOLE = {'721330': 'coach', '721345': 'coach', '841314': 'long', '726048': 'b48'}     # their own numbers (841314 would clash with 729314)
area_of = lambda l: WHOLE.get(l) or ('op' + (LIC_IC[l] or 'x'))
ics = sorted({LIC_IC[l] for l in lics if l not in WHOLE and LIC_IC[l]})
areas = [dict(id='op' + ic, name='IDS JMK regional lines, ' + OPS[ic], prefix='NONE', kind='regional', ic=ic, operator=OPS[ic], operator_short=OPS[ic],
              branch=OPS[ic], depot='', fleet=[], licences='Licences ' + ', '.join(sorted(l for l in lics if LIC_IC[l] == ic and l not in WHOLE))) for ic in ics]
areas += [dict(id='coach', name='Long-distance lines', prefix='NONE', kind='regional', ic='NONE', operator='Autoexpres CZ / UNITED BUSES', operator_short='coach',
               branch='', depot='', fleet=[], licences='Licences 721330, 721345'),
          dict(id='long', name='Kraj Vysočina line into Brno-venkov', prefix='NONE', kind='regional', ic='25503316', operator='TRADO-BUS', operator_short='TRADO-BUS',
               branch='TRADO-BUS', depot='', fleet=[], licences='Licence 841314'),
          dict(id='b48', name='Brno city line 48, BORS trips', prefix='NONE', kind='regional', ic='49969242', operator='BORS Břeclav', operator_short='BORS',
               branch='BORS Břeclav', depot='', fleet=[], licences='Licence 726048'),
          dict(id='opx', name='IDS JMK regional lines, licence with no version on the day', prefix='NONE', kind='regional', ic='NONE', operator='', operator_short='',
               branch='', depot='', fleet=[], licences='')]
c.update(
 title='Brno-venkov', output_html='Brno-venkov.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  # IDS JMK abbreviations, before the general ones below
  ['u zdrav.stř.', 'u zdravotního střediska'], ['obch.stř.', 'obchodní středisko'], ['nákup.stř.', 'nákupní středisko'], ['rekr.stř.', 'rekreační středisko'],
  ['čerp.st.', 'čerpací stanice'], ['sv.Jánem', 'sv. Jánem'], ['n.Pern.', 'nad Pernštejnem'], ['n.Dyjí', 'nad Dyjí'], ['host.u', 'hostinec u'],
  ['nám.Viléma', 'náměstí Viléma'], ['Tř.1.máje', 'třída 1. máje'], ['22.dubna', '22. dubna'], ['Mlýnská sil.', 'Mlýnská silnice'],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ObÚ', 'obecní úřad'], ['OÚ', 'obecní úřad'], ['T.G.Masaryka', 'T. G. Masaryka'],
  ['n.Svit.', 'nad Svitavou'], ['n.Osl.', 'nad Oslavou'], ['n.Rok.', 'nad Rokytnou'], ['n.Jihl.', 'nad Jihlavou'], ['u Br.', 'u Brna']],
 stop_name_fixed={'Otnice,děl.dům': 'Otnice,dělnický dům'},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why=('Scope: scope.json (114 licences, 58 lines, and 728610 of the Vyškovsko sheet, read because the 151 bus from Jírova 13:15 runs on as 610). Line number = the last three digits of the licence (IDS JMK numbers; a line has one licence per '
       'operator); the coaches 721330 and 721345, the Vysočina line 841314 (it would clash with 729314) and 726048 keep the whole licence. '
       'Every licence is in the bus export; the city export holds none of them.'),
  line_numbers={l: l for l in WHOLE},
  # 302 and 303 are run by ČSAD Tišnov (729302, 729303) and DPMB (738302, 738053). DPMB's licences have no version from 13 Dec 2026 in this
  # export (their last ends on 12 Dec): their trips are read from that version for Tue 8 Dec and kept only where the IDS JMK feed of
  # 18 Dec 2026 has the same trip number and departure (all 26 and 25 do). 02_timetable adds them to lines 303 and 302.
  dpmb=dict(day='2026-12-08', versions={'738053': ['11728.zip', '303', [1005, 1007, 1009, 1011, 1012, 1013, 1014, 1016, 1017, 1018, 1020, 1021, 1024, 1027, 1028, 1034, 1035, 1039, 1042, 1045, 1048, 1051, 1052, 1054, 1055, 1057]], '738302': ['11537.zip', '302', [1003, 1004, 1007, 1008, 1011, 1014, 1015, 1023, 1027, 1037, 1056, 1060, 1064, 1069, 1072, 1073, 1076, 1077, 1085, 1089, 1096, 1100, 1101, 1107, 1109]]}),
  # 1 and 2 January 2027: 330 runs from and to Oslavany; BDS-BUS takes over the trips of 511 that ČSAD Brno holding ran (728511, out of scope.json); three trips of 509 start or end at Modřice, železniční stanice
  later=dict(day='2027-01-12', zip='data/raw/2027-01-12/jdf_later.zip',
             versions={'721330': ['3927.zip', '2027-01-02', '2027-12-11'], '726511': ['7609.zip', '2027-01-01', '2027-12-11'], '727511': ['6066.zip', '2027-01-01', '2027-12-11'], '728509': ['2149.zip', '2027-01-01', '2027-12-11']}),
  extra_lics={l: area_of(l) for l in lics}),
 line_labels={'721330': 'Coach 330', '721345': 'Coach 721345', '841314': '841314', '726048': '726048 (city line 48)'},
 areas=areas,
 towns=[], towns_why='The regional JDFs write every stop with its town.',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 # the Vyškovsko sheet's Simutrans lines cover the stops of the partner licence 728610 (610) read here
 other_sheets={'vyskovsko': dict(schedule='../vyskovsko/data/derived/schedule.json', label='Vyškovsko', short='Vyškovsko sheet')}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
