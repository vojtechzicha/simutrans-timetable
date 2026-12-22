"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
OPS = [  # area id, operator name in scope.json starts with, short name, IČ (JDF Linky.txt)
 ('buslinekhk', 'BusLine KHK', 'BusLine KHK', '05666449'), ('buslinelk', 'BusLine LK', 'BusLine LK', '05666384'),
 ('transdev', 'Transdev', 'Transdev Čechy', '15040500'), ('cds', 'CDS', 'CDS Náchod', '60110244'), ('cartour', 'CAR - TOUR', 'CAR - TOUR', '49286871')]
# a licence goes to the area of its own operator; scope.json names one operator per line, the JDF one per licence
OWN = {'642112': 'CDS s.r.o. Náchod', '662107': 'Transdev Čechy', '662315': 'Transdev Čechy', '691530': 'Transdev Čechy',
       '611315': 'BusLine KHK', '611107': 'BusLine KHK', '671370': 'BusLine KHK'}
op = lambda l: OWN.get(l, lic[l]['operator'])
TOWN = {'635001': 'mhdnp', '635007': 'mhdjc'}
area = {l: TOWN.get(l) or next(o[0] for o in OPS if op(l).startswith(o[1])) for l in lic}
LS = lambda a: ', '.join(sorted(l for l in lic if area[l] == a))
c.update(
 title='Hradecko · Jičínsko', output_html='Hradecko-Jicinsko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  # the same spelling as on the other pages of the kraj
  ['nám.T.G.Masaryka', 'náměstí T. G. Masaryka'], ['nám.TGM', 'náměstí T. G. Masaryka'], ['5.května', '5. května'], ['St.Paky', 'Staré Paky'], ['Sv.Čecha', 'Svatopluka Čecha'], ['sv.Václava', 'svatého Václava'], ['sv.Vojtěcha', 'svatého Vojtěcha'],
  ['n.Děd.', 'nad Dědinou'], ['n.Cidl.', 'nad Cidlinou'], ['n.Bystř.', 'nad Bystřicí'], ['n.Lesy', 'nad Lesy'], ['n.Mohelkou', 'nad Mohelkou'], ['n.Lipou', 'nad Lipou'], ['n.Pop.', 'nad Popelkou'], ['n.Trotinou', 'nad Trotinou'], ['n.Než.', 'nad Nežárkou'],
  ['n.Doubr.', 'nad Doubravou'], ['p.Libčany', 'pod Libčany'], ['p.Tr.', 'pod Troskami'], ['N.Ves', 'Nová Ves'], ['prům.zóna', 'průmyslová zóna'], ['hl.brána', 'hlavní brána'], ['k žel.st.', 'k železniční stanici'], ['nad žel.st.', 'nad železniční stanicí'],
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
  ['záv.', 'závod'], ['háj.', 'hájovna'], ['rest.', 'restaurace'], ['hor.', 'horní'], ['dol.', 'dolní']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json. Line number = the last three digits of the licence (the IREDO line number); a line run under two or three licences '
      '(two operators, or one line crossing okres borders) is one line. The two town lines and the coach 610001 keep the whole licence '
      '(635001 and 610001 would both be 001).',
  # two versions valid on the same dates (13 Dec 2026 - 11 Dec 2027), one marked as a diversion: the diversion is read, as for 611155
  # and 631514, whose regular versions are not what runs (631514's regular version has one trip, on 14 Dec only); the four lines share
  # the detour round Ostroměř and Konecchlumí (long diversions are modelled as they run)
  prefer_inner={'631515': '2761.zip', '631523': '245.zip', '611155': '3214.zip', '631514': '5891.zip', '610001': '1350.zip'},
  # MHD Nová Paka runs one bus all morning on every workday, with other variants of the same runs on other weekdays: its Tuesday
  # trips are kept (the local reader would leave out its runs that change by weekday)
  day_specific_keep=['635001'],
  line_numbers={'635001': '635001', '635007': '635007', '610001': '610001'},
  extra_lics=dict(area)),
 line_labels={'635001': 'MHD Nová Paka', '635007': 'MHD Jičín'},
 areas=[dict(id='mhdnp', name='MHD Nová Paka', prefix='NONE', kind='mhd', ic='07827865', town='Nová Paka', operator='L&Z Line', operator_short='L&Z Line', branch='L&Z Line', depot='', fleet=[], licences='Licence 635001'),
        dict(id='mhdjc', name='MHD Jičín', prefix='NONE', kind='mhd', ic='08765421', town='Jičín', operator='Fejfar Bus', operator_short='Fejfar Bus', branch='Fejfar Bus', depot='', fleet=[], licences='Licence 635007')]
      + [dict(id=a, name=('Coach, ' if a in ('arriva', 'cartour') else 'Regional lines, ') + s, prefix='NONE', kind='regional', ic=ic, operator=s, operator_short=s, branch=s, depot='', fleet=[],
              licences='Licences ' + LS(a)) for a, _, s, ic in OPS if LS(a)],
 towns=[], towns_why='',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
# 611106: the newest file (21 Dec 2026 - 19 Mar 2027, marked as a diversion) is the regular timetable plus trip 901 (7:18 to Všestary); it is read
c['regular_not_diversion'] = {}
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f); os.makedirs(os.path.dirname(f), exist_ok=True)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
