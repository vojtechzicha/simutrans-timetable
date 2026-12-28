"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
OPS = [  # area id, operator name in scope.json starts with, short name
 ('umbrella', 'UMBRELLA', 'Umbrella City Lines'), ('akv', 'AKV', 'AKV bus'), ('dsuk', 'Dopravní společnost Ústeckého', 'Dopravní společnost Ústeckého kraje')]
of = lambda a: sorted(l for l, x in lic.items() if x['kind'] == 'reg' and x['operator'].startswith(next(o[1] for o in OPS if o[0] == a)))
CROSS = ['001588', '001590']                                  # regional lines of the Ústecký kraj that run on into Saxony
COACH = sorted(l for l, x in lic.items() if x['kind'] == 'long' and l not in CROSS)
# the town networks: licence prefix, id, town (put in front of a stop the town JDF writes without it), the word in the line's name, operator
MHD = [('526', 'mhdkadan', 'Kadaň', 'Kadaň', 'Technické služby Kadaň, s.r.o.', 'Technické služby Kadaň'),
       ('527', 'mhdklasterec', 'Klášterec n.Ohří', 'Klášterec', 'AKV bus a.s.', 'AKV bus'),
       ('565', 'mhdlouny', 'Louny', 'Louny', 'AKV bus a.s.', 'AKV bus'),
       ('566', 'mhdzatec', 'Žatec', 'Žatec', 'DPÚK a.s.', 'DPÚK')]
town = lambda p: sorted(l for l, x in lic.items() if x['kind'] == 'mhd' and l.startswith(p))
TOWN = [l for p, *_ in MHD for l in town(p)]
# stops the town JDFs spell differently from the regional ones (the same place: same name but for a comma, a capital or an abbreviation); the reader has already put the town in front
SAME = {'Kadaň,Chomutovská,sídl.B': 'Kadaň,Chomutovská sídl.B', 'Kadaň,Koupaliště': 'Kadaň,koupaliště', 'Kadaň,Nemocnice,poliklinika': 'Kadaň,nemocnice poliklinika',
        'Kadaň,U mostu': 'Kadaň,u mostu', 'Kadaň,Nemocnice,děts.odd.': 'Kadaň,nemocnice dětské oddělení'}
c.update(
 title='Lounsko · Chomutovsko', output_html='Lounsko - Chomutovsko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['Volyň.Čechů', 'Volyňských Čechů'], ['Sv.Čecha', 'Svatopluka Čecha'], ['Studentské.nám.', 'Studentské náměstí'], ['Šk.statku', 'Školního statku'], ['děts.odd.', 'dětské oddělení'],
  ['Hora Sv.Kateřiny', 'Hora Svaté Kateřiny'], ['Hora Sv.Šebestiána', 'Hora Svatého Šebestiána'], ['sv.kopečkem', 'svatým kopečkem'], ['Kpt.Jaroše', 'Kapitána Jaroše'],
  ['čs.kostela', 'československého kostela'], ['Čs.mládeže', 'Československé mládeže'], ['Čs.legií', 'Československých legií'], ['Důl J.Žižky', 'Důl Jana Žižky'],
  ['Prefa-dílny', 'Prefa, dílny'], ['p.Džbánem', 'pod Džbánem'], ['háj.park.', 'hájenka, parkoviště'], ['rozc.háj.', 'rozcestí hájenka'], ['háj.', 'hájenka'],
  ['nákup.stř.', 'nákupní středisko'], ['hl.vrát.', 'hlavní vrátnice'], ['prům.zóna', 'průmyslová zóna'], ['Prům.zóna', 'průmyslová zóna'], ['čerp.st.', 'čerpací stanice'],
  ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice '], ['žel.zast.', 'železniční zastávka '], ['nádr.rozc.', 'nádraží rozcestí'], ['nádr.', 'nádraží'],
  ['žel.přejezd', 'železniční přejezd'], ['Zdrav.stř.', 'zdravotní středisko'], ['zdrav.stř.', 'zdravotní středisko'], ['pož.zbroj.', 'požární zbrojnice'],
  ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['záv.', 'závod'], ['sídl.gen.', 'sídliště generála '], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['host.', 'hostinec'],
  ['nem.', 'nemocnice'], ['1.nám.', '1. náměstí '], ['nám.', 'náměstí '], ['5.května', '5. května'], ['28.října', '28. října'], ['P.Hrubého', 'Petra Hrubého'],
  ['ObÚ', 'obecní úřad'], ['MěÚ', 'městský úřad'], ['n.Ohří', 'nad Ohří'], ['Nákladní AN', 'Nákladní, autobusové nádraží']],
 stop_name_fixed=SAME,
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 21 Dec 2026', operator_ic='NONE',
  why=f'Scope: scope.json ({len(lic)} licences). Line number = the last three digits of the licence; the town lines and the coaches keep the whole licence.',
  # the versions of registers/ULK/2026-12-22/works.md (12 January 2027); 562734, 562739, 562744 and 562745 stand twice in the export, byte for byte the same
  prefer_inner={'001588': '5532.zip', '001590': '1008.zip', '562734': '1049.zip', '562739': '3550.zip', '562744': '1660.zip', '562745': '7640.zip'},
  line_numbers={l: l for l in TOWN + ['152101', '156100', '421530']},
  extra_lics={**{l: a for a, *_ in OPS for l in of(a)}, **{l: i for p, i, *_ in MHD for l in town(p)}, **{l: 'cross' for l in CROSS}, **{l: 'coach' for l in COACH}}),
 line_labels={**{l: f'MHD {w} ' + (l[-3:] if p == '527' else str(int(l[-3:]))) for p, i, t, w, *_ in MHD for l in town(p)}},
 areas=[dict(id=a, name=f'Regional lines, {s}', prefix='NONE', kind='regional', ic='', operator=next(x['operator'] for l, x in lic.items() if x['operator'].startswith(p)),
             operator_short=s, branch=s, depot='', fleet=[], licences=('Licences ' if len(of(a)) > 1 else 'Licence ') + ', '.join(of(a))) for a, p, s in OPS] +
  [dict(id=i, name=f'MHD {w}', prefix='NONE', kind='mhd', ic='', town=t, operator=op, operator_short=s, branch=s, depot='', fleet=[], licences='Licences ' + ', '.join(town(p))) for p, i, t, w, op, s in MHD] +
  [dict(id='cross', name='Lines to Saxony', prefix='NONE', kind='regional', ic='', operator='UMBRELLA CITY LINES s.r.o.; AKV bus a.s.', operator_short='lines to Saxony', branch='', depot='', fleet=[], licences='Licences ' + ', '.join(CROSS)),
   dict(id='coach', name='Coaches', prefix='NONE', kind='regional', ic='', operator='; '.join(sorted({lic[l]['operator'] for l in COACH})), operator_short='coaches', branch='', depot='', fleet=[],
        licences='Licences ' + ', '.join(COACH))],
 # a stop of a town JDF whose first part is one of these keeps its name; any other gets the town in front
 towns=['Prunéřov', 'Tušimice', 'Vršovice', 'Černčice', 'Obora', 'Postoloprty', 'Louny', 'Kadaň'],
 towns_why='The Kadaň town JDF writes its stops without the town; every one gets "Kadaň" in front.',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 # lines typed whole on the published pages of the Středočeský kraj: their stops count as covered (389 + 589, 708; 415, 711)
 other_sheets=dict(kladensko=dict(label='Kladensko', short='Kladensko page', schedule='../pid-regional/oblasti/kladensko/data/derived/schedule.json'),
                   rakovnicko=dict(label='Berounsko · Rakovnicko', short='Berounsko · Rakovnicko page', schedule='../pid-regional/oblasti/rakovnicko/data/derived/schedule.json')), hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(COACH + CROSS + TOWN + [l for a in OPS for l in of(a[0])]) == sorted(lic), 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
D = os.path.join(ROOT, 'data', 'raw', c['snapshot']); os.makedirs(D, exist_ok=True)
for f, o in ((os.path.join(D, 'live_compact.json'), {'plates': {}}), (os.path.join(ROOT, 'data/derived/fleet.json'), {})):
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
