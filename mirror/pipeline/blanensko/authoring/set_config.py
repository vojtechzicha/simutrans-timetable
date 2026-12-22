"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
# the operator of each licence's version valid on 15 Dec 2026 (Linky field 3 of that version)
OPS = {'cad': ('ČAD Blansko', 'ČAD Blansko a.s.', '49454641'), 'csaduo': ('ČSAD Ústí n. O.', 'ČSAD Ústí nad Orlicí, a.s.', '60108851'),
       'tisnov': ('ČSAD Tišnov', 'ČSAD Tišnov, spol. s r.o.', '46905952'), 'bds': ('BDS-BUS', 'BDS-BUS, s.r.o.', '25302078'),
       'dopaz': ('DOPAZ', 'DOPAZ s.r.o.', '60701200'), 'trado': ('TRADO-BUS', 'TRADO-BUS, s.r.o.', '25503316')}
BYNAME = {v[1]: k for k, v in OPS.items()}
LIC = {}
for x in sc['lines']:
    for l in x['lic']: LIC[l] = BYNAME[x['operator']]
MHD = {l: 'Adamov' if l == '715721' else 'Blansko' for l in ('715721', '716221', '729221', '716222', '728222', '716223', '729223', '716226', '727226', '729224')}
LIC.update(json.load(open(os.path.join(ROOT, 'authoring', 'operators.json'), encoding='utf-8')) if os.path.exists(os.path.join(ROOT, 'authoring', 'operators.json')) else {})
c.update(
 title='Blanensko · Boskovicko', output_html='Blanensko.html', snapshot='2026-12-15', vehicle_day='2026-12-15',
 vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 # order matters: the longer form first
 stop_name_expansions=[
  ['pod žel.zast.', 'pod železniční zastávkou'], ['MěÚ', 'městský úřad'], ['aut.nádr.', 'autobusové nádraží'], ['aut.st.', 'autobusové stanoviště'], ['žel.st.', 'železniční stanice '], ['žel.zast.', 'železniční zastávka '],
  ['žel.přejezd', 'železniční přejezd'], ['rozc.', 'rozcestí '], ['odb.', 'odbočka '], ['pož.zbroj.', 'požární zbrojnice'], ['has.zbroj.', 'hasičská zbrojnice'],
  ['dol.zast.', 'dolní zastávka'], ['hor.zast.', 'horní zastávka'], ['dol.konec', 'dolní konec'], ['hor.konec', 'horní konec'], ['kult.dům', 'kulturní dům'], ['zem.škola', 'zemědělská škola'],
  ['zdrav.stř.', 'zdravotní středisko'], ['st.statek', 'státní statek'], ['sídl.', 'sídliště '], ['křiž.', 'křižovatka '], ['transf.', 'transformátor'],
  ['host.', 'hostinec '], ['nám.', 'náměstí '], ['ul.17.listopadu', 'ulice 17. listopadu'], ['17.listopadu', '17. listopadu'], ['ObÚ', 'obecní úřad'],
  ['T.G.Masaryka', 'T. G. Masaryka'], ['n.Svit.', 'nad Svitavou'], ['sv.Prokopa', 'svatého Prokopa'], ['nový záv.', 'nový závod'], ['záv.', 'závod '], ['chat.obl.', 'chatová oblast'], ['horní zast.', 'horní zastávka'], ['dolní zast.', 'dolní zastávka'], ['Vyškov,nem.', 'Vyškov,nemocnice'],
  ['Mor.Chrastová', 'Moravská Chrastová'], ['n.Kunštátem', 'nad Kunštátem'], ['Svat.Čecha', 'Svatopluka Čecha'],
  ['háj.', 'hájovna'], ['rest.', 'restaurace']],
 stop_name_fixed={'Vyškov,nem.': 'Vyškov,nemocnice'},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus export of 9 Dec 2026', operator_ic='NONE',
  why='Scope: scope.json (47 licence groups). Line number = the IDS JMK number, the last three digits of the licence; a line run by two or three '
      'operators has a licence of each (221 = 716221 + 729221). No licence of this sheet is in the town-transport export (JDF_mestske.zip).',
  line_numbers={'715721': '215'}, extra_lics={l: ('mhd' + MHD[l][:3].lower() + o if l in MHD else o) for l, o in LIC.items()}),
 line_labels={},
 areas=[dict(id=k, name=f'Lines of {v[1]}', prefix='NONE', kind='regional', ic=v[2], operator=v[1], operator_short=v[0], branch=v[1], depot='', fleet=[],
             licences='Licences ' + ', '.join(sorted(l for l, o in LIC.items() if o == k))) for k, v in OPS.items()]
       + [dict(id='mhd' + town[:3].lower() + k, name=f'{town} town lines, {OPS[k][1]}', prefix='NONE', kind='mhd', ic=OPS[k][2], town=town, operator=OPS[k][1],
               operator_short=OPS[k][0], branch=OPS[k][1], depot='', fleet=[], licences='Licences ' + ', '.join(sorted(l for l in MHD if LIC[l] == k and MHD[l] == town)))
          for k, town in sorted({(LIC[l], t) for l, t in MHD.items()})],
 towns=[], towns_why='every licence writes its stops with the town in front',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c['terminus_alias'] = c.get('terminus_alias', {})
c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
os.makedirs(os.path.join(ROOT, 'data', 'raw', '2026-12-15'), exist_ok=True); os.makedirs(os.path.join(ROOT, 'data', 'derived'), exist_ok=True)
for f, o in (('data/raw/2026-12-15/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
