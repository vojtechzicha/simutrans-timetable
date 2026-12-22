"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
OPS = [  # area id, operator name in scope.json starts with, short name, IČ (JDF Dopravci.txt)
 ('transdev', 'Transdev', 'Transdev Čechy', '15040500'), ('buslinekhk', 'BusLine KHK', 'BusLine KHK', '05666449'),
 ('cds', 'CDS', 'CDS Náchod', '60110244'), ('ptransport', 'P-transport', 'P-transport', '25947249'), ('buslinelk', 'BusLine LK', 'BusLine LK', '05666384')]
of = lambda a: sorted(l for l, x in lic.items() if x['kind'] == 'reg' and x['operator'].startswith(next(o[1] for o in OPS if o[0] == a)))
COACH = sorted(l for l, x in lic.items() if x['kind'] == 'long')
# town networks: id, name, town, licences, operator, short, IČ
TOWN = [('mhdtu', 'MHD Trutnov', 'Trutnov', ['695211', '695212', '695213', '695214', '695215', '695216', '695217'], 'ARRIVA autobusy a.s.', 'ARRIVA', '25945408'),
        ('mhddk', 'MHD Dvůr Králové nad Labem', 'Dvůr Králové nad Labem', ['695481', '695482'], 'KAD, spol. s r.o. Krkonošská automobilová doprava Vrchlabí', 'KAD Vrchlabí', '49812947'),
        ('mhdvr', 'MHD Vrchlabí', 'Vrchlabí', ['696480'], 'KAD, spol. s r.o. Krkonošská automobilová doprava Vrchlabí', 'KAD Vrchlabí', '49812947'),
        ('mhdsm', 'MHD and ski buses Špindlerův Mlýn', 'Špindlerův Mlýn', ['696001', '696002', '696003'], 'Služby města Špindlerův Mlýn s.r.o.', 'Služby města Špindlerův Mlýn', '27487865'),
        ('skibus', 'Ski buses Špindlerův Mlýn (Renobus)', 'Špindlerův Mlýn', ['695901', '695902'], 'Renobus s.r.o.', 'Renobus', '13987968')]
TL = [l for t in TOWN for l in t[3]]
LABEL = {'695211': 'MHD Trutnov 1', '695212': 'MHD Trutnov 2', '695213': 'MHD Trutnov 3', '695214': 'MHD Trutnov 4', '695215': 'MHD Trutnov 5',
         '695216': 'MHD Trutnov 6', '695217': 'MHD Trutnov 7', '695481': 'MHD Dvůr Králové 1', '695482': 'MHD Dvůr Králové 2', '696480': 'MHD Vrchlabí',
         '696001': 'Špindlerův Mlýn – Špindlerova bouda', '696002': 'MHD Špindlerův Mlýn', '696003': 'Skibus 1', '695901': 'Skibus 2', '695902': 'Skibus 3'}
c.update(
 title='Trutnovsko', output_html='Trutnovsko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['nám.T.G.Masaryka', 'náměstí T. G. Masaryka'], ['pod žel.zast.', 'pod železniční zastávkou'], ['nad žel.st.', 'nad železniční stanicí'], ['dolní zast.', 'dolní zastávka'], ['horní zast.', 'horní zastávka'], ['has.zbroj.', 'hasičská zbrojnice'], ['has.zbroj', 'hasičská zbrojnice'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice '], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zdrav.stř.', 'zdravotní středisko'],
  ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ObÚ', 'obecní úřad'], ['OÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['n.L.', 'nad Labem'], ['n.Úpou', 'nad Úpou'], ['p.Sněžkou', 'pod Sněžkou'], ['n.Metují', 'nad Metují'], ['n.Met.', 'nad Metují'], ['n.Cidl.', 'nad Cidlinou'],
  ['u St.Paky', 'u Staré Paky'], ['Hor.Staré Město', 'Horní Staré Město'], ['Hor.', 'Horní '], ['Dol.', 'Dolní '],
  ['v Krk.', 'v Krkonoších'], ['v Podkr.', 'v Podkrkonoší'], ['Prostř.', 'Prostřední '], ['F.L.Riegra', 'F. L. Riegra'], ['p.Hořičkami', 'pod Hořičkami'], ['J.Masaryka', 'J. Masaryka'], ['E.Krásnohorské', 'E. Krásnohorské'], ['M.Gorkého', 'M. Gorkého'], ['R.A.Dvorského', 'R. A. Dvorského'], ['R.Frimla', 'R. Frimla'], ['Sv.Petr', 'Svatý Petr'], ['prům.zóna', 'průmyslová zóna'], ['Čs.armády', 'Československé armády'],
  ['dol.část', 'dolní část'], ['hor.část', 'horní část'], ['záv.', 'závod '], ['Kult.dům', 'kulturní dům'], ['17.listopadu', '17. listopadu'], ['5.května', '5. května'], ['II.odboje', 'II. odboje']],
 stop_name_fixed={'Trutnov,Hřbitov': 'Trutnov,hřbitov', 'Vrchlabí,Autobusové stanoviště': 'Vrchlabí,aut.st.', 'Vrchlabí,Nemocnice': 'Vrchlabí,nemocnice',
                  'Vrchlabí,Náměstí T.G.Masaryka': 'Vrchlabí,nám.T.G.Masaryka'},
 stop_name_fixed_why='The town JDFs of Trutnov and Vrchlabí spell four stops differently from the regional JDFs (capitals, "Autobusové stanoviště" for the Vrchlabí bus station); they are the same stops.',
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (49 lines of this page, and 421 for its trips to Maršov). Line number = the last three digits of the licence (the IREDO line number); a line run under two or three licences (406, 408, 410, 451, 460 …) is one line here. The coaches and the town lines keep their whole licence.',
  line_numbers={l: l for l in COACH + TL},
  extra_lics={**{l: a for a, *_ in OPS for l in of(a)}, **{l: 'coach' for l in COACH}, **{l: t[0] for t in TOWN for l in t[3]}}),
 line_labels=LABEL,
 areas=[dict(id=a, name=f'Regional lines, {s}', prefix='NONE', kind='regional', ic=ic, operator=next(x['operator'] for l, x in lic.items() if x['operator'].startswith(p)),
             operator_short=s, branch=s, depot='', fleet=[], licences=('Licences ' if len(of(a)) > 1 else 'Licence ') + ', '.join(of(a))) for a, p, s, ic in OPS] +
  [dict(id=i, name=n, prefix='NONE', kind='mhd', ic=ic, town=tw, operator=op, operator_short=sh, branch=sh, depot='', fleet=[],
        licences=('Licences ' if len(ls) > 1 else 'Licence ') + ', '.join(ls)) for i, n, tw, ls, op, sh, ic in TOWN] +
  [dict(id='coach', name='Coaches', prefix='NONE', kind='regional', ic='', operator='; '.join(sorted({lic[l]['operator'] for l in COACH})), operator_short='coaches', branch='', depot='', fleet=[],
        licences='Licences ' + ', '.join(COACH))],
 towns=['Dvůr Králové n.L.'],
 towns_why='The Dvůr Králové town JDFs write their stops with "Dvůr Králové n.L." in front, as the regional ones do; the other town JDFs write the town.',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={'nachodsko': dict(label='Náchodsko', short='Náchodsko sheet', lines=['421', '408'],
   why='421 (Úpice – Česká Skalice) is a Náchodsko line, read here for its trips Úpice – Maršov u Úpice, garáž, which run on from and to 301 (301 + 421). The 408 trips to and from Adršpach run on as 371 and are on Náchodsko (371 + 408).')}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(COACH + TL + [l for a in OPS for l in of(a[0])]) == sorted(lic), sorted(set(lic) ^ set(COACH + TL + [l for a in OPS for l in of(a[0])]))
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f); os.makedirs(os.path.dirname(f), exist_ok=True)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
