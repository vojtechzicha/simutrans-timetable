"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
COACH = sorted(l for x in sc['lines'] for l in x['lic'] if x['kind'] == 'long')      # the Friday coach 144 + 380: its trips of 380 only (scope.json `only`)
LIC = sorted(l for x in sc['lines'] for l in x['lic'] if not x.get('partner') and l not in COACH)
PARTNER = {l: x['partner'] for x in sc['lines'] if x.get('partner') for l in x['lic']}
# the operator of each licence, from the JDF export's Dopravci.txt (several licences of one line are its operators' shares of it)
OPS = [  # area id, licence prefixes, operator, short name, IČ
 ('zgroup', ('771', '821', '941'), 'Z-Group bus a.s.', 'Z-Group bus', '45192120'),
 ('arriva', ('773', '823', '943'), 'ARRIVA autobusy a.s.', 'ARRIVA autobusy', '25945408'),
 ('transdev', ('777', '947'), 'Transdev Morava s.r.o.', 'Transdev Morava', '06738346'),
 ('tqm', ('948',), 'TQM - holding s.r.o.', 'TQM - holding', '49606395')]
MHD = [l for l in LIC if l.startswith('775')]
of = lambda a: sorted(l for l in LIC if l not in MHD and l.startswith(next(o[1] for o in OPS if o[0] == a)))
c.update(
 title='Kroměřížsko', output_html='Kromerizsko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['rod.dům Fr.Palackého', 'rodný dům Františka Palackého'],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka'], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'], ['OÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['p.Host.', 'pod Hostýnem'], ['p. Host.', 'pod Hostýnem'], ['n.Mor.', 'nad Moravou'], ['n.Bečvou', 'nad Bečvou']],
 # the town JDFs spell three stops of the regional JDFs differently (the same stops: same place, same name but for a comma or a capital)
 stop_name_fixed={'Kroměříž,Havlíčkova,točna': 'Kroměříž,Havlíčkova točna', 'Kroměříž,Hulínská,Magneton': 'Kroměříž,Hulínská Magneton',
                  'Kroměříž,Vážany,Hotel Hvězda': 'Kroměříž,Vážany,hotel Hvězda'},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why=f'Scope: scope.json ({len(LIC) + len(COACH)} licences). Line number = the last three digits of the licence. Several lines are run by two to four operators, '
      'each under its own licence with its own trips (250, 251, 125, 141, 150, 941, 942): each is one line here. The Kroměříž town lines and the coach keep their whole licence.',
  line_numbers={l: l for l in MHD + COACH},
  extra_lics={**{l: a for a, *_ in OPS for l in of(a)}, **{l: 'mhdkm' for l in MHD}, **{l: 'coach' for l in COACH}}),
 line_labels={**{l: f'MHD Kroměříž {int(l[-3:])}' for l in MHD}, '910144': '144', '721380': '380'},      # one through coach, card 144 + 380
 areas=[dict(id=a, name=f'Regional lines, {s}', prefix='NONE', kind='regional', ic=ic, operator=op, operator_short=s, branch=s, depot='', fleet=[],
             licences=('Licences ' if len(of(a)) > 1 else 'Licence ') + ', '.join(of(a))) for a, p, op, s, ic in OPS] +
  [dict(id='mhdkm', name='MHD Kroměříž', prefix='NONE', kind='mhd', ic='26276437', town='Kroměříž', operator='Kroměřížské technické služby, s.r.o.',
        operator_short='Kroměřížské technické služby', branch='Kroměřížské technické služby', depot='', fleet=[], licences='Licences 775001–775008'),
   dict(id='coach', name='Coaches', prefix='NONE', kind='regional', ic='', operator='Z-Group bus a.s.', operator_short='coaches', branch='', depot='', fleet=[], licences='Licences ' + ', '.join(COACH))],
 towns=[], towns_why='The Kroměříž town JDFs write their stops without the town; every one gets "Kroměříž" in front.',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(MHD + [l for a in OPS for l in of(a[0])]) == LIC, 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
