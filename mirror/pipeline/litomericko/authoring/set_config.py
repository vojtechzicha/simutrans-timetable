"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
LT = ['557540', '557550', '557560', '557570']; LO = ['558001']; TOWN = LT + LO; COACH = ['550385']
ELSE = ['552650', '553650']                                         # 650 Litoměřice – Kladno: the whole line is typed on Kladensko, so its trips are not read here
CD = ['550097']
PID = ['100423']                                                   # 423 Praha, Prosek – Mšené-lázně: runs on school days, was on no page and in no scope (its one stop outside Praha is here)
DU = sorted(l for l in lic if l not in TOWN + COACH + CD + ELSE)
c.update(
 title='Litoměřicko', output_html='Litomericko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='12 Jan 2027',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusová stanice'],
  ['žel.st.nákl.nádr.', 'železniční stanice nákladové nádraží'], ['žel.st.hor.', 'železniční stanice horní nádraží'], ['rozc.žel.st.', 'rozcestí železniční stanice'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['kult.dům', 'kulturní dům'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka'],
  ['host.', 'hostinec'], ['Purkyňovo nám.', 'Purkyňovo náměstí'], ['Vojtěšské nám.', 'Vojtěšské náměstí'], ['1.nám.', '1. náměstí'], ['nám.Svobody', 'náměstí Svobody'], ['nám.', 'náměstí'],
  ['nem.hl.vstup', 'nemocnice, hlavní vstup'], ['záv.1', 'závod 1'], ['záv.2', 'závod 2'], ['záv.', 'závod'], ['hl.sil.', 'hlavní silnice'], ['háj.', 'hájovna'], ['čerp.st.', 'čerpací stanice'],
  ['Špindlerova tř.', 'Špindlerova třída'], ['Sv.Čecha', 'Svatopluka Čecha'], ['28.října', '28. října'], ['9.května', '9. května'], ['5.května', '5. května'], ['6.ZŠ', '6. ZŠ'], ['Prům.zóna', 'průmyslová zóna'],
  ['p.Řípem', 'pod Řípem'], ['n.Lesy', 'nad Lesy'], ['ObÚ', 'obecní úřad'], ['OÚ', 'obecní úřad'], [' zast.', ' zastávka'], [',zast.', ', zastávka'],
  ['n.L.', 'nad Labem'], ['n. L.', 'nad Labem'], ['n.Labem', 'nad Labem'], ['n.Ohří', 'nad Ohří'], ['n.O.', 'nad Ohří'], ['dol.', 'dolní'], ['hor.', 'horní']],
 stop_name_fixed={},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  why=f'Scope: scope.json ({len(lic)} licences). Line number = the last three digits of the licence; the town lines of Litoměřice and Lovosice keep the whole licence.',
  line_numbers={l: l for l in TOWN}, elsewhere=ELSE,
  # two versions valid on the same days: the regular one (until 11 Dec 2027) is read, not the diversion of Roudnice until 28 Feb 2027
  prefer_inner={'552682': '1204.zip', '552683': '6369.zip', '552686': '7737.zip'},
  extra_lics={**{l: 'dsuk' for l in DU}, **{l: 'cdbus' for l in CD}, **{l: 'mhdlt' for l in LT}, **{l: 'mhdlo' for l in LO}, **{l: 'coach' for l in COACH}, **{l: 'csadsc' for l in PID}}),
 line_labels={'557540': 'MHD Litoměřice A', '557550': 'MHD Litoměřice B', '557560': 'MHD Litoměřice C', '557570': 'MHD Litoměřice D', '558001': 'MHD Lovosice',
              '686': 'MHD Roudnice nad Labem', '639': 'MHD Štětí'},
 regular_not_diversion={l: 'The diversion at Roudnice nad Labem, Bezděkov škola ends on 28 Feb 2027; the regular timetable of the year has the same minutes.' for l in ('552682', '552683', '552686')},
 areas=[dict(id='dsuk', name='Regional lines, Dopravní společnost Ústeckého kraje', prefix='NONE', kind='regional', ic='', operator='Dopravní společnost Ústeckého kraje, příspěvková organizace',
             operator_short='Dopravní společnost Ústeckého kraje', branch='DSÚK', depot='', fleet=[], licences='Licences ' + ', '.join(DU)),
        dict(id='cdbus', name='Regional line, ČD Bus', prefix='NONE', kind='regional', ic='', operator='ČD Bus a.s.', operator_short='ČD Bus', branch='ČD Bus', depot='', fleet=[], licences='Licence 550097'),
        dict(id='csadsc', name='Regional line, ČSAD Střední Čechy', prefix='NONE', kind='regional', ic='', operator='ČSAD Střední Čechy, a.s.', operator_short='ČSAD Střední Čechy', branch='ČSAD Střední Čechy', depot='', fleet=[], licences='Licence 100423'),
        dict(id='mhdlt', name='MHD Litoměřice', prefix='NONE', kind='mhd', ic='', town='Litoměřice', operator='AKV bus a.s.', operator_short='AKV bus', branch='AKV bus', depot='', fleet=[], licences='Licences 557540–557570'),
        dict(id='mhdlo', name='MHD Lovosice', prefix='NONE', kind='mhd', ic='', town='Lovosice', operator='AKV bus a.s.', operator_short='AKV bus', branch='AKV bus', depot='', fleet=[], licences='Licence 558001'),
        dict(id='coach', name='Coaches', prefix='NONE', kind='regional', ic='', operator='BUDOS - BUS s.r.o.', operator_short='coaches', branch='', depot='', fleet=[], licences='Licence 550385')],
 towns=[], towns_why='',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(TOWN + COACH + CD + DU + ELSE) == sorted(lic), 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
