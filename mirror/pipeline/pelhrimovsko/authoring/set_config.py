"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
OPS = {'ČSAD AUTOBUSY České Budějovice a.s.': ('csad', 'Regional lines, ČSAD AUTOBUSY České Budějovice', '26060451', 'ČSAD ČB'),
       'ICOM transport a.s.': ('icom', 'Town lines and coach 350410, ICOM transport', '46346040', 'ICOM'),
       'ČSAD Benešov s.r.o.': ('benesov', 'Regional line, ČSAD Benešov', '', 'ČSAD Benešov'),
       'AUTO - BEY, spol. s r.o.': ('bey', 'Coach, AUTO - BEY', '', 'AUTO - BEY')}
lics = {l: x for x in sc['lines'] for l in x['lic'] if not x.get('partner')}
partners = {l: x['partner'] for x in sc['lines'] for l in x['lic'] if x.get('partner')}
# line key = the last three digits (the public number, as on the other Vysočina sheets); two licences of one line share it
# (357260 + 764260, 764338 + 768338, 764409 + 795409). Where two operators or two routes share the digits, the second keeps its licence.
NUM = {l: l[-3:] for l in lics}
NUM.update({l: l for l in lics if l.startswith('355')})   # the town lines 355001-355004: labels 1-4 in line_labels
c.update(
 title='Pelhřimovsko', output_html='Pelhrimovsko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 # The Vysočina timetables write the okres after the village in some licences and not in others ("Jihlava [JI],aut.nádr." and
 # "Jihlava,aut.nádr." are one stop): the mark is dropped, except where two villages of one name meet (stop_name_fixed).
 stop_name_expansions=[
  # Pelhřimovsko: names the shared list leaves short or runs together
  ['n.Lipou', 'nad Lipou'], ['p.Blaníkem', 'pod Blaníkem'], ['n.Než.', 'nad Nežárkou'], ['p.Křemešníkem', 'pod Křemešníkem'], ['n.Rychnovem', 'nad Rychnovem'],
  ['hl.sil.', 'hlavní silnice'], ['záv.Červená', 'závod Červená'], ['záv.Kafilerie', 'závod Kafilerie'], ['háj.Ptáček', 'hájovna Ptáček'], ['rest.Na', 'restaurace Na'],
  ['zem.podnik', 'zemědělský podnik'], ['zem.závod', 'zemědělský závod'], [',nádr.', ',nádraží'], ['U nem.', 'U nemocnice'], ['nem.I', 'nemocnice I'], ['Jihlava, poliklinika', 'Jihlava, Poliklinika'],
  [' [JI]', ''], [' [TR]', ''], [' [ZR]', ''], [' [JH]', ''], [' [HB]', ''], [' [BM]', ''], [' [PE]', ''], [' [BO]', ''],
  ['n.Jihlavou', 'nad Jihlavou'], ['n.Sáz.', 'nad Sázavou'], ['n.Rok.', 'nad Rokytnou'], ['Mor.Budějovic', 'Moravských Budějovic'],
  ['Ul.5.května', 'ulice 5. května'], ['ul.1.máje aut.st.', 'ulice 1. máje, autobusová stanice'], ['Sv.Kateřiny', 'svaté Kateřiny'],
  ['M.Majerové', 'Marie Majerové'], ['u aut. nádr.', 'u autobusového nádraží'], ['háj.v', 'hájovna v'], ['Helenín zast.', 'Helenín, zastávka'],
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
  ['záv.', 'závod'], ['háj.', 'hájovna'], ['rest.', 'restaurace'], ['hor.', 'horní'], ['dol.', 'dolní'], [' ul.', ' ulice']],
 stop_name_fixed={'Humpolec,nem.': 'Humpolec, nemocnice', 'Pelhřimov,Vlásenice,nádr.': 'Pelhřimov, Vlásenice, nádraží'},
 jdf=dict(ended={},
shared_names='codes',      # registers/VYS/shared_names.json: the okres in brackets on every stop of a village that exists twice
  prefer_inner={'353250': '3339.zip', '358925': '6388.zip'}, zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  prefer_inner_why={'353250': 'the two versions differ only in the note that no bus runs on 31 Dec; 3339 has it, 656 lacks it. The two trips are the same.',
                    '358925': 'the two versions swap the numbers 68 and 70 (Pelhřimov 22:13 and the 6:25 from the railway station). In 6388 the numbers fit their day codes (no evening bus on 31 Dec, the school trip off in the Christmas holidays); in 7551 the evening bus has the holiday code of the school trip. On 12 Jan the same 52 trips run in both.'},
  why='Scope: scope.json.',
  line_numbers=NUM,
  extra_lics={**{l: OPS[x['operator']][0] for l, x in lics.items()}, **{l: 'partner' for l in partners}}),
 line_labels={'355001': 'MHD Pelhřimov 1', '355002': 'MHD Pelhřimov 2', '355003': 'MHD Pelhřimov 3', '355004': 'MHD Pelhřimov 4', '410': '350410', '430': '350430', '804': '350804'},
 areas=[dict(id=a, name=n, prefix='NONE', kind='regional', ic=ic, operator=op, operator_short=sh, branch=op, depot='', fleet=[],
             licences='Licences ' + ', '.join(sorted(l for l, x in lics.items() if x['operator'] == op)))
        for op, (a, n, ic, sh) in OPS.items()],
 towns=[], towns_why='',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets=dict(benesovsko=dict(label='Benešovsko', short='Benešovsko page', schedule='../pid-regional/oblasti/benesovsko/data/derived/schedule.json')), hubs=[])
c['terminus_alias'] = {'Pacov, Jetřichovská ulicekřižovatka': 'Pacov, Jetřichovská ul.křižovatka'}
c['terminus_alias_why'] = 'the name as the Benešovsko page prints it (865)'
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
