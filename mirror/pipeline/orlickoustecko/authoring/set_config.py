"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
BL, TD, CS = 'BusLine Pardubicko', 'Transdev Čechy', 'ČSAD Ústí nad Orlicí'
lic = {x['lic'][0]: x for x in sc['lines'] if x['day'] == sc['service_day']}       # 700917 and 700968 have no timetable after 12 Dec 2026
bus = sorted(l for l, x in lic.items() if x['operator'].startswith('BusLine') and not x.get('partner'))
td = sorted(l for l, x in lic.items() if x['operator'].startswith('Transdev'))
c.update(
 title='Orlickoústecko', output_html='Orlickoustecko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=2, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['nám.Jablonského', 'náměstí Jablonského'], ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['J.Pernera', 'Jana Pernera'], ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Svit.', 'nad Svitavou'], ['n.Loučnou', 'nad Loučnou'], ['n.Orl.', 'nad Orlicí'],
  ['v Orl.h.', 'v Orlických horách'], ['n.Zdob.', 'nad Zdobnicí'], ['n.Kněž.', 'nad Kněžnou'], ['n.L.', 'nad Labem'], ['Mor.Třebové', 'Moravské Třebové'],
  ['Hor.Dobrouč', 'Horní Dobrouč'], ['Dol.Heřmanice', 'Dolní Heřmanice'], ['N.Hradů', 'Nových Hradů'], ['p.Oreb.', 'pod Orebem'], ['sv.Prokopa', 'svatého Prokopa'],
  ['rehab.ústav', 'rehabilitační ústav'], ['evang.kostel', 'evangelický kostel'], ['M.J.Husa', 'Mistra Jana Husa'], ['J.A.Komenského', 'J. A. Komenského'],
  ['Děl.dům', 'Dělnický dům'], ['Dom.důch.', 'Domov důchodců'], ['st.sil.', 'státní silnice '], ['dol.točna', 'dolní točna'], ['nový záv.', 'nový závod'],
  ['záv.', 'závod'], ['háj.', 'hájovna'], ['rest.', 'restaurace'], ['hor.', 'horní'], ['dol.', 'dolní']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json. Line number = the last three digits of the licence; the town line keeps its whole licence. 680910 (Svitavy – Lanškroun) is '
      'read for its fast buses by Rudoltice, which run on as 870; its buses by Luková are on the Svitavsko sheet.',
  line_numbers={'705100': '705100'},
  extra_lics={**{l: 'busline' for l in bus}, **{l: 'transdev' for l in td}, '705100': 'mhduo', '680910': 'partner'}),
 line_labels={'705100': 'MHD Ústí nad Orlicí'},
 areas=[
  dict(id='mhduo', name='MHD Ústí nad Orlicí', prefix='NONE', kind='mhd', ic='60108851', town='Ústí nad Orlicí', operator=CS, operator_short='ČSAD Ústí n. O.', branch=CS, depot='', fleet=[], licences='Licence 705100'),
  dict(id='busline', name='Regional lines, BusLine Pardubicko', prefix='NONE', kind='regional', ic='07783051', operator=BL, operator_short='BusLine', branch=BL, depot='', fleet=[], licences='Licences ' + ', '.join(bus)),
  dict(id='transdev', name='Regional lines, Transdev Čechy', prefix='NONE', kind='regional', ic='15040500', operator=TD, operator_short='Transdev', branch=TD, depot='', fleet=[], licences='Licences ' + ', '.join(td)),
  dict(id='partner', name='Line shared with the Svitavsko sheet', prefix='NONE', kind='regional', ic='07783051', operator=BL, operator_short='BusLine', branch=BL, depot='', fleet=[], licences='Licence 680910')],
 towns=['Ústí n.Orl.'], towns_why='the town line writes its stops as "Ústí n.Orl.,Hylváty,Dukla", the regional lines\' way, so they need no town in front',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={'svitavsko': dict(label='Svitavsko', short='Svitavsko sheet', schedule='../svitavsko/data/derived/schedule.json')}, hubs=[])
c['terminus_alias'] = {}
c['terminus_alias_why'] = ''
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
