"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
TD, CDS = 'Transdev Čechy', 'CDS Náchod'
lics = [l for x in sc['lines'] for l in x['lic']]
mhd = {'665021': 'mhdkos', '665271': 'mhdtyn', '665273': 'mhdtyn', '665275': 'mhdtyn', '665281': 'mhdry', '665282': 'mhdry', '665283': 'mhdry', '665285': 'mhdry'}
cds = ['641115', '641309', '642309']                     # CDS Náchod's licences (operator 60110244 in the export)
td = sorted(l for l in lics if l not in mhd and l not in cds)
c.update(
 title='Rychnovsko', output_html='Rychnovsko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['nám.Republiky', 'náměstí Republiky'], ['nám.17.listopadu', 'náměstí 17. listopadu'], ['Has.zbroj.', 'hasičská zbrojnice'], ['1.máje', '1. máje'], ['ch.Orlice', 'chata Orlice'],
  ['n.Děd.', 'nad Dědinou'], ['Neb.Rybná', 'Nebeská Rybná'], ['sv.Jana', 'svatého Jana'], ['Sv.Čecha', 'Svatopluka Čecha'],
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['J.Pernera', 'Jana Pernera'], ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Svit.', 'nad Svitavou'], ['n.Loučnou', 'nad Loučnou'], ['n.Orl.', 'nad Orlicí'],
  ['v Orl.h.', 'v Orlických horách'], ['n.Zdob.', 'nad Zdobnicí'], ['n.Kněž.', 'nad Kněžnou'], ['n.L.', 'nad Labem'], ['Mor.Třebové', 'Moravské Třebové'],
  ['Hor.Dobrouč', 'Horní Dobrouč'], ['Dol.Heřmanice', 'Dolní Heřmanice'], ['N.Hradů', 'Nových Hradů'], ['p.Oreb.', 'pod Orebem'], ['sv.Prokopa', 'svatého Prokopa'],
  ['rehab.ústav', 'rehabilitační ústav'], ['evang.kostel', 'evangelický kostel'], ['M.J.Husa', 'Mistra Jana Husa'], ['J.A.Komenského', 'J. A. Komenského'],
  ['Děl.dům', 'Dělnický dům'], ['Dom.důch.', 'Domov důchodců'], ['st.sil.', 'státní silnice '], ['dol.točna', 'dolní točna'], ['nový záv.', 'nový závod'],
  ['záv.', 'závod'], ['n.Met.', 'nad Metují'], ['n.Bělou', 'nad Bělou'], ['Kost.Lhota', 'Kostelecká Lhota'], ['Č.Meziříčí', 'České Meziříčí'], ['Hr.Králové', 'Hradec Králové'], ['háj.', 'hájovna'], ['rest.', 'restaurace'], ['hor.', 'horní'], ['dol.', 'dolní']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (45 lines; 662305, Transdev\'s trip of 305, is read by the page Náchodsko). Line number = the last three digits of the licence, so a line of several licences (309: 641309, 642309, 661309, 662309) is one line; '
      'the town lines keep their whole licence.',
  line_numbers={l: l for l in mhd},
  extra_lics={**{l: 'transdev' for l in td}, **{l: 'cds' for l in cds}, **mhd}),
 line_labels={'665021': 'MHD Kostelec nad Orlicí', '665271': 'MHD Týniště nad Orlicí 271', '665273': 'MHD Týniště nad Orlicí 273', '665275': 'MHD Týniště nad Orlicí 275',
              '665281': 'MHD Rychnov nad Kněžnou 665281', '665282': 'MHD Rychnov nad Kněžnou 665282', '665283': 'MHD Rychnov nad Kněžnou 665283', '665285': 'MHD Rychnov nad Kněžnou 665285'},
 areas=[
  dict(id='mhdry', name='MHD Rychnov nad Kněžnou', prefix='NONE', kind='mhd', ic='15040500', town='Rychnov n.Kněž.', operator=TD, operator_short='Transdev', branch=TD, depot='', fleet=[], licences='Licences 665281–665285'),
  dict(id='mhdkos', name='MHD Kostelec nad Orlicí', prefix='NONE', kind='mhd', ic='15040500', town='Kostelec n.Orl.', operator=TD, operator_short='Transdev', branch=TD, depot='', fleet=[], licences='Licence 665021'),
  dict(id='mhdtyn', name='MHD Týniště nad Orlicí', prefix='NONE', kind='mhd', ic='15040500', town='Týniště n.Orl.', operator=TD, operator_short='Transdev', branch=TD, depot='', fleet=[], licences='Licences 665271–665275'),
  dict(id='transdev', name='Regional lines, Transdev Čechy', prefix='NONE', kind='regional', ic='15040500', operator=TD, operator_short='Transdev', branch=TD, depot='', fleet=[], licences='Licences ' + ', '.join(td)),
  dict(id='cds', name='Regional lines, CDS Náchod', prefix='NONE', kind='regional', ic='60110244', operator=CDS, operator_short='CDS', branch=CDS, depot='', fleet=[], licences='Licences ' + ', '.join(cds))],
 towns=['Vamberk', 'Lukavice', 'Jahodov', 'Lípa n.Orl.', 'Albrechtice n.Orl.', 'Nová Ves'],
 towns_why='the town lines run out to these villages, which have their own names (as the regional lines write them); every other town-line stop gets its town in front',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={'orlickoustecko': dict(label='Orlickoústecko', short='Orlickoústecko sheet', schedule='../orlickoustecko/data/derived/schedule.json'),
               'svitavsko': dict(label='Svitavsko', short='Svitavsko sheet', schedule='../svitavsko/data/derived/schedule.json'),
               'nachodsko': dict(label='Náchodsko', short='Náchodsko sheet', schedule='../nachodsko/data/derived/schedule.json'),
               'hradecko-jicinsko': dict(label='Hradecko · Jičínsko', short='Hradecko · Jičínsko sheet', schedule='../hradecko-jicinsko/data/derived/schedule.json'),
               'pardubicko': dict(label='Pardubicko', short='Pardubicko sheet', schedule='../pardubicko/data/derived/schedule.json')}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f); os.makedirs(os.path.dirname(f), exist_ok=True)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
