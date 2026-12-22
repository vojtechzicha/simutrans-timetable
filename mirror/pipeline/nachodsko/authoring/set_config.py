"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
OPS = {'CDS': ('cds', 'CDS Náchod', '60110244'), 'P-transport': ('ptr', 'P-transport', ''), 'Transdev': ('tdv', 'Transdev Čechy', '15040500'),
       'BusLine': ('blk', 'BusLine KHK', '')}
MHD = ['645381', '645383']
AR = {}
for x in sc['lines']:
    if x.get('partner'): continue
    for l in x['lic']:
        if l in MHD: AR[l] = 'mhdnac'
        else: AR[l] = next(v[0] for k, v in OPS.items() if x['operator'].startswith(k))
AR['641408'] = 'partner'          # 408 (Trutnovsko): its buses Adršpach – Trutnov run on as 371 to Broumov (371 + 408 is drawn here)
by = lambda a: sorted(l for l, v in AR.items() if v == a)
c.update(
 title='Náchodsko', output_html='Nachodsko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice '], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí '], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Met.', 'nad Metují'], ['n.M.', 'nad Metují'], ['v Podkr.', 'v Podkrkonoší'], ['n.Orl.', 'nad Orlicí'], ['n.L.', 'nad Labem'],
  ['p.Hořičkami', 'pod Hořičkami'], ['p.Hořič.', 'pod Hořičkami'], ['v Orl.h.', 'v Orlických horách'], ['n.Kněž.', 'nad Kněžnou'],
  ['zdrav.stř', 'zdravotní středisko'], ['Hor.Kostelec', 'Horní Kostelec'], ['n.Cidl.', 'nad Cidlinou'], ['n.Úpou', 'nad Úpou'], ['předm.', 'předměstí'], ['Sv.Čecha', 'Svatopluka Čecha'], ['prům.zóna', 'průmyslová zóna'], ['II.odboje', 'II. odboje'], ['F.L.Riegra', 'F. L. Riegra'], ['aut.nádr.', 'autobusové nádraží'], ['kult.dům', 'kulturní dům'], ['rest.', 'restaurace'], ['háj.', 'hájovna'], ['záv.', 'závod']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (42 entries and 408 as a partner). 641408 (408 Trutnov – Adršpach, Trutnovsko) is read because its buses run on as 371 to Broumov; its card is on the Trutnovsko sheet. Line number = the last three digits of the licence (305 = 641305 + 642305 + 643305 + 662305; 352 = 642352 + 001352 to Kudowa; '
      '382 = 001382); the town lines of Náchod are 381 and 383. The coaches 000219, 000303 and 000457 are not read: no bus is recorded on them within a year.',
  extra_lics=AR),
 line_labels={'645381': 'MHD Náchod 381', '645383': 'MHD Náchod 383'},
 areas=[
  dict(id='mhdnac', name='MHD Náchod', prefix='NONE', kind='mhd', ic='60110244', town='Náchod', operator='CDS Náchod', operator_short='CDS', branch='CDS Náchod', depot='', fleet=[], licences='Licences ' + ', '.join(MHD)),
  *[dict(id=v[0], name='Regional lines, ' + v[1], prefix='NONE', kind='regional', ic=v[2], operator=v[1], operator_short=v[1], branch=v[1], depot='', fleet=[], licences='Licences ' + ', '.join(by(v[0])))
    for v in OPS.values()],
  dict(id='partner', name='Line of the Trutnovsko sheet', prefix='NONE', kind='regional', ic='', operator='P-transport', operator_short='P-transport', branch='P-transport', depot='', fleet=[], licences='Licence 641408')],
 towns=['Náchod'], towns_why='the Náchod town lines write their stops as "Náchod,,aut.st.", the regional lines\' way',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={'trutnovsko': dict(label='Trutnovsko', short='Trutnovsko sheet', schedule='../trutnovsko/data/derived/schedule.json'),
               'rychnovsko': dict(label='Rychnovsko', short='Rychnovsko sheet', schedule='../rychnovsko/data/derived/schedule.json'),
               'hradecko-jicinsko': dict(label='Hradecko · Jičínsko', short='Hradecko · Jičínsko sheet', schedule='../hradecko-jicinsko/data/derived/schedule.json')}, hubs=[])
c.pop('regular_not_diversion', None)
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f); os.makedirs(os.path.dirname(f), exist_ok=True)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
