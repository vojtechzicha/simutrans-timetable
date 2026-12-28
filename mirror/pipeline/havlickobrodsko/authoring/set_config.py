"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
IC, CB = 'ICOM transport', 'ČSAD AUTOBUSY České Budějovice'
lic = {x['lic'][0]: x for x in sc['lines']}
icom = sorted(l for l, x in lic.items() if x['operator'].startswith('ICOM') and not x.get('partner'))
csad = sorted(l for l, x in lic.items() if x['operator'].startswith('ČSAD') and not x.get('partner'))
mhd = sorted(l for l, x in lic.items() if l.startswith('605'))
part = {l: x['partner'] for l, x in lic.items() if x.get('partner')}
c.update(
 title='Havlíčkobrodsko', output_html='Havlickobrodsko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['n.Sáz.', 'nad Sázavou'], ['n.Doubr.', 'nad Doubravou'], ['nám.TGM', 'náměstí TGM'], ['nám.Jana', 'náměstí Jana'], ['rozc.k nem.', 'rozcestí k nemocnici'],
  ['nem.Háj', 'nemocnice Háj'], ['Psych.nemocnice', 'Psychiatrická nemocnice'], ['drůb.závod', 'drůbežářský závod'], ['zem.závod', 'zemědělský závod'],
  ['záv.Mars', 'závod Mars'], ['Ul.5.května', 'ulice 5. května'], ['koup.', 'koupaliště'], ['rozc.k žel.st.', 'rozcestí k železniční stanici'],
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
  [' [HB]', ''], [' [JI]', ''], ['záv.', 'závod'], ['nádr.', 'nádraží'], ['zast.', 'zastávka'], ['nem.', 'nemocnice'], ['háj.', 'hájovna'], ['rest.', 'restaurace'], ['hor.', 'horní'], ['dol.', 'dolní']],
 stop_name_fixed={'Havlíčkův Brod,Letiště': 'Havlíčkův Brod,letiště', 'Havlíčkův Brod,Stavba': 'Havlíčkův Brod,stavba', 'Havlíčkův Brod,Baštínov': 'Havlíčkův Brod,Baštinov',
  'Jihlava,Na růžku': 'Jihlava,Na Růžku', 'Jihlava,městské nádraží': 'Jihlava,Městské nádraží', 'Jihlava,Ul.5.května': 'Jihlava,Ulice 5. května', 'Chotěboř,Rankov,před křiž.': 'Chotěboř,Rankov,před křižovatkou'},
 stop_name_fixed_why='The town lines write three stops differently from the regional lines (Letiště, Stavba, Baštínov); they are the same stops. The stops of Jihlava are spelled as on the page of the city lines.',
 jdf=dict(shared_names='codes', ended={}, zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  # 193 and 241 stand in the export twice with the same dates and the same trips, stops and minutes; only the train named in the waiting note of one Saturday bus (trips 103 and 105) differs. Read: the version of each that names R 1439.
  # R 1439 is the train that runs on those days, R 1421 runs on workdays (md-cr jr2027), so the first of each pair is the corrected one.
  # 221: the closure version, valid to 31 Jul 2027 (trips 16 and 18 skip four stops); a closure of more than about three months is modelled as it runs. The regular one is 6252.zip.
  prefer_inner={'603193': '4278.zip', '603241': '7337.zip', '603221': '3718.zip'},
  why='Scope: scope.json. Line number = the last three digits of the licence; the Havlíčkův Brod town lines keep their whole licence.',
  line_numbers={l: l for l in mhd},
  extra_lics={**{l: 'icom' for l in icom}, **{l: 'csad' for l in csad}, **{l: 'mhdhb' for l in mhd}, '609169': 'mhdcho', '620757': 'arriva', **{l: 'partner' for l in part}}),
 line_labels={'605001': 'MHD Havlíčkův Brod 1', '605002': 'MHD Havlíčkův Brod 2', '605003': 'MHD Havlíčkův Brod 3', '605004': 'MHD Havlíčkův Brod 4',
  '605005': 'MHD Havlíčkův Brod 5', '605006': 'MHD Havlíčkův Brod 6', '605012': 'MHD Havlíčkův Brod 12', '605022': 'MHD Havlíčkův Brod 22', '169': 'MHD Chotěboř 169'},
 areas=[
  dict(id='mhdhb', name='MHD Havlíčkův Brod', prefix='NONE', kind='mhd', ic='70188041', town='Havlíčkův Brod', operator='Technické služby Havlíčkův Brod', operator_short='TS Havlíčkův Brod', branch='Technické služby Havlíčkův Brod', depot='', fleet=[], licences='Licences ' + ', '.join(mhd)),
  dict(id='mhdcho', name='MHD Chotěboř', prefix='NONE', kind='mhd', ic='08356874', town='Chotěboř', operator='DOREZA', operator_short='DOREZA', branch='DOREZA', depot='', fleet=[], licences='Licence 609169'),
  dict(id='icom', name='Regional lines, ICOM transport', prefix='NONE', kind='regional', ic='46346040', operator=IC, operator_short='ICOM', branch=IC, depot='', fleet=[], licences='Licences ' + ', '.join(icom)),
  dict(id='csad', name='Regional lines, ČSAD AUTOBUSY České Budějovice', prefix='NONE', kind='regional', ic='26060451', operator=CB, operator_short='ČSAD České Budějovice', branch=CB, depot='', fleet=[], licences='Licences ' + ', '.join(csad)),
  dict(id='arriva', name='Regional line, ARRIVA autobusy', prefix='NONE', kind='regional', ic='25945408', operator='ARRIVA autobusy', operator_short='ARRIVA', branch='ARRIVA autobusy', depot='', fleet=[], licences='Licence 620757'),
  dict(id='partner', name='Lines of other sheets', prefix='NONE', kind='regional', ic='', operator='', operator_short='', branch='', depot='', fleet=[], licences='Licences ' + ', '.join(sorted(part)))],
 towns=['Havlíčkův Brod', 'Chotěboř'], towns_why='the town lines write their own stops without the town ("Dopravní terminál"); the town is put in front',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={'chrudimsko': dict(label='Chrudimsko', short='Chrudimsko sheet', schedule='../chrudimsko/data/derived/schedule.json')}, hubs=[])
c['terminus_alias'] = {}
c['terminus_alias_why'] = ''
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
