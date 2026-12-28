"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
DP = 'Dopravní podnik měst Mostu a Litvínova'
lic = {x['lic'][0]: x for x in sc['lines']}
TRAM = ['575001', '575002', '575003', '575004', '575840']      # in the city export (traction E)
num = lambda l: str(int(l[3:])) if l != '575840' else '40'
label = lambda l: f'Tram {num(l)}' if l in TRAM else f"MHD {'Most' if l[:3] == '575' else 'Litvínov'} {num(l)}"
CEP = 'Most, Čepihory, '; KOM = 'Most, Komořany, '; ZAL = 'Litvínov, Záluží, '
# The names of the save of 22 Dec 2026 (registers/ULK/save-2026-12-22/ulk_stops.tsv) for every stop that is on the owner's map; the others are the timetable's own names in full.
# Four tram stops have a newer name in the timetable. They are matched by their place in the line: between Dopravní podnik and Velebudická, between Souš and rozcestí Kopisty,
# and the two between rozcestí Kopisty and the loop at the Chempark.
FIXED = {
 'Most,Okružní Shell': 'Most, Okružní SHELL', 'Most,Tesco': 'Most, TESCO', 'Most,Za Krematoriem': 'Most, Za krematoriem', 'Most,Vtelno,Benedikt': 'Most, Benedikt',
 'Most,Zahradní': 'Most, Severografia', 'Most,Železničářů': 'Most, sídliště ČD', 'Litvínov,Záluží,doprava': ZAL + 'Důl Julius IV', 'Litvínov,Záluží,čerpací stanice': ZAL + 'zdravotní středisko',
 'Litvínov,Záluží,Chempark': ZAL + 'CHEMOPETROL',
 'Velebudice,rozc.0.5': 'Most, Velebudice, rozcestí 0.5', 'Nemilkov,rozc.1.0': 'Malé Březno [MO], Nemilkov, rozcestí 1.0',
 'Čepirohy,ZK': CEP + 'ZK', 'Čepirohy,Hrabák': CEP + 'Hrabák', 'Čepirohy,areál ALTAMEX': CEP + 'areál ALTAMEX', 'Čepirohy,zahrádkářská kolonie': CEP + 'zahrádkářská kolonie',
 'Čepirohy,okály': 'Most, Čepirohy, okály',
 'Komořany': 'Most, Komořany', **{f'Komořany,{x}': KOM + x for x in ('DUK', 'KSK', 'Nejedlý I', 'Nejedlý II', 'Obránců míru', 'hradlo', 'tábor 7')},
 'Třebušice,MUS-DTS Vrbenský': 'Most, Třebušice, MUS-DTS Vrbenský', 'České Zlatníky': 'Obrnice, České Zlatníky',
 'Lom,Horní Lom rozc.': 'Lom, Horní Lom, rozcestí'}
c.update(
 title='Most · Litvínov (city)', output_html='Most Litvinov.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='4 Jan 2027',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['10.ZŠ', '10. základní škola'], ['14.ZŠ', '14. základní škola'], ['18.ZŠ', '18. základní škola'], ['1.ZŠ', '1. základní škola'], ['ZŠ ', 'základní škola '],
  ['1.nám.', '1. náměstí'], ['nám.Míru', 'náměstí Míru'], ['nám.', 'náměstí'], ['náměstí 1.máje', 'náměstí 1. máje'], ['8.května', '8. května'], ['9.května', '9. května'],
  ['Čs.mládeže', 'Československé mládeže'], ['Čs.armády', 'Československé armády'], ['J.Skupy', 'Josefa Skupy'], ['Zd.Štěpánka', 'Zdeňka Štěpánka'], ['Sv.Čecha', 'Svatopluka Čecha'],
  ['K.H.Máchy', 'Karla Hynka Máchy'], ['P.Holého', 'Prokopa Holého'], ['věž.domy', 'věžové domy'], ['pož.zbroj.', 'požární zbrojnice'], ['prům.zóna', 'průmyslová zóna'],
  ['odb.', 'odbočka '], ['rozc.', 'rozcestí '], ['MěÚ', 'městský úřad'], ['záv.ČSA', 'závod Československé armády']],
 stop_name_fixed=FIXED,
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', extra_zips=['../cr-plan/data/raw/jdf/2026-12-22/JDF_mestske.zip', '../cr-plan/data/raw/jdf/2026-12-25/JDF_bus.zip'],
  # one licence from a newer export: 576023 has a version of its own for 4 Jan - 26 Sep 2027 (to Litvínov, nádraží by 9. května), which the export of 22 Dec does not hold.
  # 02_timetable.py opens only this inner zip of it; the other 28 licences have the same trips on 12 January in both exports (reports/review_most.md, M1)
  only_inner={'../cr-plan/data/raw/jdf/2026-12-25/JDF_bus.zip': {'576023': '6585.zip'}},
  export_label='CIS JŘ bus and city exports of 22 Dec 2026; line 23 from the bus export of 25 Dec 2026', operator_ic='62242504', every_workday=True,
  why='Scope: scope.json (29 licences of DPmML, one version each, 13 Dec 2026 - 11 Dec 2027; 576023 in its version of 4 Jan - 26 Sep 2027). The tram licences are in the city export, the bus licences in the bus export. '
      'Line key = the last three digits of the licence (575005 = 5, 576013 = 13, 575840 = 40).',
  line_numbers={}, extra_lics={}, prefer_inner={}),
 # what the export does not know (registers/ULK/2026-12-22/works.md); 02_timetable.py changes the trips by it
 closure=dict(
  tram=dict(lines=['001', '003', '004', '840'], cut_at='Litvínov,nádraží', beyond='Citadela',
   why='Trams end at Litvínov, nádraží until summer 2027; the export types every trip through to Citadela with the note that buses run there.'),
  bus=dict(key='NAD', lines=['001', '003', '004'], label='Tram bus Litvínov', name='Litvínov,nádraží - Litvínov,Citadela (instead of the trams)', stop_instead={'Litvínov,9.května': 'Litvínov,nám.Míru'},
   why='The part nádraží - Citadela of the same trips, at the minutes of the trams. The buses stop at náměstí Míru instead of 9. května (operator\'s notice of 1 March 2026, stored by most-litvinov-bus).')),
 line_labels={**{l[3:]: label(l) for l in lic}, 'NAD': 'Tram bus Litvínov'},
 modes={**{l[3:]: 'tram' if l in TRAM else 'bus' for l in lic}, 'NAD': 'bus'},
 areas=[dict(id='most', name='Most city lines (DPmML)', prefix='575', kind='mhd', ic='62242504', operator=DP, operator_short='DPmML', branch=DP, depot='Most', fleet=[], licences='Licences 575001–575840'),
        dict(id='litvinov', name='Litvínov city lines (DPmML)', prefix='576', kind='mhd', ic='62242504', operator=DP, operator_short='DPmML', branch=DP, depot='Litvínov', fleet=[], licences='Licences 576008–576060')],
 towns=[], towns_why='every stop in both exports is written with its town',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No vehicles yet: they are assigned after the design. The city\'s live map showed no vehicle.'),
 other_sheets={}, hubs=[])
c['terminus_alias'] = {}
c['terminus_alias_why'] = ''
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert set(TRAM) <= set(lic) and len({l[3:] for l in lic}) == len(lic) == 29
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
D = os.path.join(ROOT, 'data', 'raw', c['snapshot']); os.makedirs(D, exist_ok=True); os.makedirs(os.path.join(ROOT, 'data', 'derived'), exist_ok=True)
for f, o in ((os.path.join(D, 'live_compact.json'), {'plates': {}}), (os.path.join(ROOT, 'data/derived/fleet.json'), {})):
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
