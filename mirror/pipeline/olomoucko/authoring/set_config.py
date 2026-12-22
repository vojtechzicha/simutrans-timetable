"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
OPS = [  # area id, operator name, short name, IČ (JDF Dopravci.txt)
 ('arriva', 'ARRIVA autobusy a.s.', 'ARRIVA autobusy', '25945408'), ('vtb', 'VOJTILA TRANS BUS s.r.o.', 'VOJTILA TRANS BUS', '26274531'),
 ('vt', 'VOJTILA TRANS s.r.o.', 'VOJTILA TRANS', '26236699'), ('ftl', 'FTL - First Transport Lines, a.s.', 'FTL', '46345850')]
# the operator of each licence, from the JDF Dopravci of its version (scope.json names one operator per line; six lines are run by two
# operators under two licences: 341, 345, 364, 370, 372, 923)
OPOF = {'891341': 'arriva', '890341': 'vtb', '891345': 'arriva', '890345': 'vt', '891364': 'arriva', '890364': 'vtb',
        '891370': 'vt', '890370': 'arriva', '891372': 'vt', '890372': 'arriva', '890923': 'vtb', '891923': 'arriva'}
def opof(l):
    if l in OPOF: return OPOF[l]
    return next(o[0] for o in OPS if lic[l]['operator'] == o[1])
of = lambda a: sorted(l for l, x in lic.items() if x['kind'] == 'reg' and opof(l) == a)
COACH = sorted(l for l, x in lic.items() if x['kind'] == 'long')
c.update(
 title='Olomoucko', output_html='Olomoucko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['aut.nádr.podchod', 'autobusové nádraží, podchod'], ['hl.nádr.', 'hlavní nádraží'], ['u aut. nádr.', 'u autobusového nádraží'], ['ul.1.máje', 'ulice 1. máje'],
  ['nám.1.máje', 'náměstí 1. máje'], ['Nám.Hrdinů', 'náměstí Hrdinů'], ['křiž.U zádruhy', 'křižovatka U zádruhy'], ['Bělk.údolí', 'Bělkovické údolí'],
  ['Hoř.Kunčice', 'Hořejší Kunčice'], ['U Mor.Harty', 'U Moravské Harty'], ['Mor.Huzová', 'Moravská Huzová'], ['N.Valteřice', 'Nové Valteřice'], ['Valš.Důl', 'Valšův Důl'],
  ['chat.oblast', 'chatová oblast'], ['hor.kolonie', 'horní kolonie'], ['hor.konec', 'horní konec'], ['hor.záv.', 'horní závod'], ['hor.škola', 'horní škola'],
  ['n.Bečvou', 'nad Bečvou'], ['n.Bystř.', 'nad Bystřicí'], ['n.Mor.', 'nad Moravou'], ['nákup.stř.', 'nákupní středisko'], ['os.Familie', 'osada Familie'],
  ['p.Kosířem', 'pod Kosířem'], ['prům.zóna', 'průmyslová zóna'], ['rest.', 'restaurace '], ['spín.st.', 'spínací stanice'], ['stř.SÚS', 'středisko SÚS'],
  ['Červ.Lhota', 'Červená Lhota'], ['č.126', 'číslo 126'], ['čerp.st.', 'čerpací stanice'],
  ['žel.st.Dobřenice', 'železniční stanice Dobřenice'], ['nám.17.listopadu', 'náměstí 17. listopadu'], ['hl.brána', 'hlavní brána'], ['socha sv.Václava', 'socha svatého Václava'],
  ['Fakultní nem.', 'Fakultní nemocnice'], ['nem.', 'nemocnice'], ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka'], ['transf.', 'transformátor'],
  ['host.', 'hostinec'], ['nám.', 'náměstí'], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Svit.', 'nad Svitavou'], ['n.Loučnou', 'nad Loučnou'], ['n.Orl.', 'nad Orlicí'], ['n.Cidl.', 'nad Cidlinou'],
  ['n.Kněž.', 'nad Kněžnou'], ['n.O.', 'nad Orlicí'], ['n.L.', 'nad Labem']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (67 licences of 61 lines). Line number = the last three digits of the licence; IDSOK writes the whole licence (890302 for 302). Six lines are run by two operators under two licences each, and each is one line here: 341 (891341 ARRIVA, 890341 VOJTILA TRANS BUS), 345 (891345 ARRIVA, 890345 VOJTILA TRANS), 364 (891364 ARRIVA, 890364 VOJTILA TRANS BUS), 370 (891370 VOJTILA TRANS, 890370 ARRIVA), 372 (891372 VOJTILA TRANS, 890372 ARRIVA), 923 (890923 VOJTILA TRANS BUS, 891923 ARRIVA). The coaches keep their whole licence; of 721308 only the Olomouc – Zlín trips are read here (the rest is on the Brno buses page).',
  line_numbers={l: l for l in COACH},
  extra_lics={**{l: a for a, *_ in OPS for l in of(a)}, **{l: 'coach' for l in COACH}}),
 line_labels={'332001': '332001', '721308': '308 Zlín', '940831': '940831', '000015': '000015', '000277': '000277'},
 areas=[dict(id=a, name=f'Regional lines, {s}', prefix='NONE', kind='regional', ic=ic, operator=op,
             operator_short=s, branch=s, depot='', fleet=[], licences=('Licences ' if len(of(a)) > 1 else 'Licence ') + ', '.join(of(a))) for a, op, s, ic in OPS] +
  [dict(id='coach', name='Coaches', prefix='NONE', kind='regional', ic='19239360', operator='RETROBUS Line, s.r.o.; STUDENT AGENCY k.s. (RegioJet)', operator_short='RETROBUS, RegioJet', branch='Coaches', depot='', fleet=[],
        licences='Licences 332001, 332004, 940831 (RETROBUS Line), 721308 (STUDENT AGENCY, RegioJet)')],
 towns=[], towns_why='No town network on this sheet.',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={'bruntalsko': dict(label='Bruntálsko', short='Bruntálsko page', schedule='../bruntalsko/data/derived/schedule.json')}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(COACH + [l for a in OPS for l in of(a[0])]) == sorted(lic), 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
