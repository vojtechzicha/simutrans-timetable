"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
lic = {l: x for x in sc['lines'] for l in x['lic']}
DC = sorted(l for l in lic if l.startswith('515')); VF = ['512191']
SAX = ['001401', '001452']                                         # regional lines of the Ústecký kraj that run through or into Saxony
TEP = ['593454', '593458']                                         # Doprava Teplice's part of 454 and 458
ELSE = ['100400', '104400']                                        # 400 Praha – Česká Lípa – Rumburk: on the Mělnicko page
DU = sorted(l for l in lic if l not in DC + VF + SAX + TEP + ELSE)
DSUK = 'Dopravní společnost Ústeckého kraje, příspěvková organizace'
c.update(
 title='Děčínsko · Ústecko', output_html='Decinsko - Ustecko.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='12 Jan 2027',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['Ferd.sout.', 'Ferdinandova soutěska'], ['U Slov.lípy', 'U Slovanské lípy'], ['hor.-Sv.Hubert', 'horní, Svatý Hubert'], ['dol.-SAS', 'dolní, SAS'], ['žel.st.dolní nádraží', 'železniční stanice dolní nádraží'],
  ['odstavné park.', 'odstavné parkoviště'], ['Masarykova nem.', 'Masarykova nemocnice'], ['sanat.', 'sanatorium'], ['nem.', 'nemocnice'], ['zámek-terminál', 'zámek, terminál'],
  ['aut.nádr.', 'autobusové nádraží'], ['hl.nádr.', 'hlavní nádraží'], ['nádr.', 'nádraží'], ['žel.st.', 'železniční stanice'], ['žel.zast.', 'železniční zastávka '], ['žel.přejezd', 'železniční přejezd'],
  ['čerp.st.', 'čerpací stanice'], ['pož.zbroj.', 'požární zbrojnice'], ['kult.dům', 'kulturní dům'], ['hl.sil.', 'hlavní silnice'],
  ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['křiž.', 'křižovatka'], ['sídl.', 'sídliště'], ['záv.', 'závod '], ['host.', 'hostinec'], ['koup.', 'koupaliště'], ['u háj.', 'u hájenky'], ['háj.', 'hájenka'], ['rest.', 'restaurace '],
  ['Nám.5.května', 'náměstí 5. května'], ['5.května', '5. května'], ['28.října', '28. října'], ['17.listopadu', '17. listopadu'], ['ul.', 'ulice '], ['nám.', 'náměstí'], ['nábř.', 'nábřeží'],
  ['ObÚ', 'obecní úřad'], ['MěÚ', 'městský úřad'], ['p.Pannou', 'pod Pannou'], ['p.Jedlovou', 'pod Jedlovou'], ['n.Pl.', 'nad Ploučnicí'], ['n.L.', 'nad Labem'], ['dol.', 'dolní '], ['hor.', 'horní ']],
 # the town JDF of Děčín writes the main station with a capital: the same place
 stop_name_fixed={'Děčín,Hlavní nádraží': 'Děčín,hl.nádr.'},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', export_label='CIS JŘ bus export of 22 Dec 2026', operator_ic='NONE',
  why=f'Scope: scope.json ({len(lic)} licences). Line number = the last three digits of the licence.',
  line_numbers={}, elsewhere=ELSE,
  # the versions of registers/ULK/2026-12-22/works.md for 12 January 2027: the diversion of Varnsdorf (to 30 June 2027) is followed, Děčín is back on its regular routes
  prefer_inner={'001401': '5033.zip', '001452': '7655.zip', '512191': '177.zip', '512403': '4117.zip', '512407': '4768.zip', '515201': '7182.zip', '515237': '1807.zip',
                '593454': '6011.zip', '593458': '3841.zip'},
  extra_lics={**{l: 'dsuk' for l in DU}, **{l: 'sax' for l in SAX}, **{l: 'teplice' for l in TEP}, **{l: 'mhddc' for l in DC}, **{l: 'mhdvf' for l in VF}}),
 line_labels={**{l[-3:]: 'MHD Děčín ' + l[-3:] for l in DC}, '191': 'MHD Varnsdorf 191'},          # the Simutrans lines keep the bare number: no other line of the kraj has it
 areas=[dict(id='dsuk', name='Regional lines, Dopravní společnost Ústeckého kraje', prefix='NONE', kind='regional', ic='', operator=DSUK, operator_short='Dopravní společnost Ústeckého kraje', branch='DSÚK', depot='', fleet=[], licences='Licences ' + ', '.join(DU)),
        dict(id='sax', name='Lines through Saxony', prefix='NONE', kind='regional', ic='', operator=DSUK, operator_short='Dopravní společnost Ústeckého kraje', branch='DSÚK', depot='', fleet=[], licences='Licences ' + ', '.join(SAX)),
        dict(id='teplice', name='Regional lines, Doprava Teplice', prefix='NONE', kind='regional', ic='', operator='Doprava Teplice s.r.o.', operator_short='Doprava Teplice', branch='Doprava Teplice', depot='', fleet=[], licences='Licences ' + ', '.join(TEP)),
        dict(id='mhddc', name='MHD Děčín', prefix='NONE', kind='mhd', ic='', town='Děčín', operator='Dopravní podnik města Děčína, a.s.', operator_short='DP města Děčína', branch='DPMD', depot='', fleet=[], licences='Licences ' + ', '.join(DC)),
        dict(id='mhdvf', name='MHD Varnsdorf', prefix='NONE', kind='mhd', ic='', town='Varnsdorf', operator=DSUK, operator_short='Dopravní společnost Ústeckého kraje', branch='DSÚK', depot='', fleet=[], licences='Licence 512191')],
 towns=[], towns_why='',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
assert sorted(DC + VF + SAX + TEP + ELSE + DU) == sorted(lic), 'every licence of scope.json has an area'
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
D = os.path.join(ROOT, 'data', 'raw', c['snapshot']); os.makedirs(D, exist_ok=True); os.makedirs(os.path.join(ROOT, 'data', 'derived'), exist_ok=True)
for f, o in ((os.path.join(D, 'live_compact.json'), {'plates': {}}), (os.path.join(ROOT, 'data/derived/fleet.json'), {})):
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
