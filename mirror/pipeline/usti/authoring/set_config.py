"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
DP = 'Dopravní podnik města Ústí nad Labem a.s.'
lic = {x['lic'][0]: x for x in sc['lines']}
# traction T in the city export (74 and 75 since 1 June 2026); 595901 is the cable car (traction L)
TROLLEY = ['595043', '595046', '595070', '595071', '595072', '595073', '595074', '595075', '595076', '595080', '595084', '595087', '595088']
CABLE = ['595901']
num = lambda l: str(int(l[3:])); mode = lambda l: 'trolleybus' if l in TROLLEY else 'cable car' if l in CABLE else 'bus'
UL, TR, CH = 'Ústí nad Labem', 'Trmice', 'Chlumec'
# The town export writes its stops without the town (02_timetable puts 'Ústí nad Labem,' in front). Where the regional export names the same stop, its name is taken,
# so that a stop has one name on every page of the kraj.
FIXED = {f'{UL},{a}': b for a, b in {
 'Hlavní nádraží': f'{UL}, hlavní nádraží', 'Západní nádraží': f'{UL}, západní nádraží', 'Poliklinika': f'{UL}, poliklinika', 'Bukov sanatorium': f'{UL}, Bukov, sanatorium', 'Městský stadion': f'{UL}, Bukov, městský stadion',
 'Všebořice obchodní centrum': f'{UL}, Všebořice, obchodní centrum', 'Havířská': f'{UL}, Všebořice, Havířská', 'U Českého Újezdu': f'{UL}, Všebořice, U Českého Újezdu', 'OD Květ': f'{UL}, Neštěmice, Květ',
 'Neštěmice,sídl.': f'{UL}, Neštěmice, sídliště', 'Mojžíř sídliště': f'{UL}, Mojžíř, sídliště', 'K Loděnici': f'{UL}, Střekov, K Loděnici', 'ČOV': f'{UL}, Střekov, ČOV', 'Strážky obec': f'{UL}, Strážky, obec',
 'Brná,osada': f'{UL}, Brná, osada',
 # the regional export has these two under Svádov (same minutes from Olšinky)
 'Svádov osada': 'Svádov, osada', 'Svádov nádraží': 'Svádov, železniční stanice', 'Svádov obec': 'Svádov, obec',
 # the names of the owner's save (22 Dec 2026)
 'U Vodopádu': f'{UL}, U vodopádu', 'Sebuzín přívoz': f'{UL}, Sebuzín, přívoz', 'Sebuzín nádraží': f'{UL}, Sebuzín, nádraží', 'Sebuzín rozcestí': f'{UL}, Sebuzín, rozcestí',
 'Globus': f'{TR}, Globus', 'Bělský můstek': f'{TR}, Bělský můstek', 'Nová škola': f'{TR}, Nová škola', 'Stará škola': f'{TR}, stará škola', 'Václavské nám.': f'{TR}, Václavské náměstí', 'Za Humny': f'{TR}, Za Humny',
 # these six are on no regional line: put in Trmice because every trip has them between two Trmice stops (or Koštov and Trmice)
 'Edisonova': f'{TR}, Edisonova', 'Gogolova': f'{TR}, Gogolova', 'Nad zámkem': f'{TR}, Nad zámkem', 'Zámecká': f'{TR}, Zámecká', 'Metal': f'{TR}, Metal', 'Jezero Milada': f'{TR}, Jezero Milada',
 # Koštov konečná: line 457 has Koštov, Koštov obec and Koštov osada in the same minutes
 'Koštov': 'Koštov', 'Koštov obec': 'Koštov, obec', 'Koštov konečná': 'Koštov, osada', 'Ryjice': 'Ryjice', 'Ryjice sanatorium': 'Ryjice, sanatorium', 'Dolní Zálezly': 'Dolní Zálezly',
 'Chlumec': CH, 'Chlumec přejezd': f'{CH}, železniční přejezd', 'Stradov': f'{CH}, Stradov', 'Zalužanská': f'{CH}, Zalužanská', 'Přestanov': 'Přestanov', 'U Pomníku': 'Přestanov, U Pomníku'}.items()}
c.update(
 title='Ústí nad Labem', output_html='Usti nad Labem.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='2 Jan 2027',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 stop_name_expansions=[['náměstí', 'náměstí'], ['nám.', 'náměstí']],
 stop_name_fixed=FIXED,
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', extra_zips=['../cr-plan/data/raw/jdf/2026-12-22/JDF_mestske.zip'],
  export_label='CIS JŘ bus and city exports of 22 Dec 2026', operator_ic='25013891', every_workday=True,
  why='Scope: scope.json (28 licences of DPmÚL). The trolleybus licences and the cable car are in the city export, the bus licences in the bus export; 595074 and 595075 have their versions for 2027 only in the city export. '
      'Line key = the last three digits of the licence; the card shows the real number (595071 = 71).',
  line_numbers={}, extra_lics={}, elsewhere=['595010', '595200'], prefer_inner={}),
 line_labels={l[3:]: {'trolleybus': 'Trolleybus ', 'cable car': 'Cable car ', 'bus': 'Bus '}[mode(l)] + num(l) for l in lic},
 modes={l[3:]: mode(l) for l in lic},
 areas=[dict(id='usti', name='Ústí nad Labem city lines (DPmÚL)', prefix='595', kind='mhd', ic='25013891', town=UL, operator=DP, operator_short='DPmÚL', branch='DPmÚL', depot='', fleet=[],
             licences='Licences 595041–595092')],
 towns=[], towns_why='every stop of the town export is written without its town; the villages outside Ústí get their own name in stop_name_fixed',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No vehicles yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c['terminus_alias'] = {}
c['terminus_alias_why'] = ''
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
D = os.path.join(ROOT, 'data', 'raw', c['snapshot']); os.makedirs(D, exist_ok=True); os.makedirs(os.path.join(ROOT, 'data', 'derived'), exist_ok=True)
for f, o in ((os.path.join(D, 'live_compact.json'), {'plates': {}}), (os.path.join(ROOT, 'data/derived/fleet.json'), {})):
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
