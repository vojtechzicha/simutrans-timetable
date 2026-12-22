"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). Edit here and rerun scripts/run.py."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(ROOT, 'config.json')
c = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
sc = json.load(open(os.path.join(ROOT, 'scope.json'), encoding='utf-8'))
LICS = sorted(l for x in sc['lines'] for l in x['lic'])
def num(l):
    """the DPMHK line number of a licence: 615001 -> 1, 615205 -> 5Š (school), 615311 -> 11R (extra)"""
    n = int(l[3:])
    if 200 < n < 300: return f'{n - 200}Š'
    if 300 < n < 400: return f'{n - 300}R'
    return str(n)
# DPMHK's own JDFs write each stop as one name, without the town; termini in capitals. The town is put in front by the shared reader
# (area town); capitals and abbreviations are written out here, and a stop that the regional pages have too gets their spelling
# (Hradecko - Jičínsko, Rychnovsko, Pardubicko: "Stěžery, kostel", "Hradec Králové, Svinary, Škvárovka", "Vysoká nad Labem, hostinec"), so one stop has
# one name on every page. 'Třebeš odbočka' has no comma on Pardubicko (601) either. Three stops have another name there but are the same place (same
# neighbours at the same kilometres and minutes in both timetables, same position on the two live maps, 22 Dec 2026; method check, "Stop names"): Divec křižovatka = Divec, odbočka; Rusek - Jednota = Rusek, prodejna; STĚŽERY = Stěžery, na růžku.
# Left as the city writes them, not the same or not shown: PILETICE (in the village; the regional Pouchov, odbočka Piletice is on the main road), ČKD - Plotiště, Běleč, PLAČICE.
FIX = {'TERMINÁL HD': 'Terminál HD', 'HLAVNÍ NÁDRAŽÍ': 'Hlavní nádraží', 'POD STRÁNÍ': 'Pod Strání', 'SLEZSKÉ PŘ.- CIHELNA': 'Slezské Předměstí,Cihelna',
       'Slezské Př.- nádraží': 'Slezské Předměstí,nádraží', 'NOVÝ HRADEC KRÁLOVÉ': 'Nový Hradec Králové', 'PODZÁMČÍ': 'Podzámčí', 'PARLAMENT': 'Parlament',
       'TERNO': 'Terno', 'MALŠOVICE - U ČECHŮ': 'Malšovice,U Čechů', 'KINGSPAN': 'Kingspan', 'MALŠ. - U STŘELNICE': 'Malšovice,U Střelnice', 'Malšovice - zahrádky': 'Malšovice,zahrádky',
       'JUNGMANNOVA': 'Jungmannova', 'ČKD - PLOTIŠTĚ': 'ČKD - Plotiště', 'KUKLENY náměstí': 'Kukleny,náměstí', 'KUKLENY ALBERT': 'Kukleny,Albert', 'Kluky planetárium': 'Kluky,planetárium',
       'PLAČICE': 'Plačice', 'KOZLOVKA': 'Kozlovka', 'SVINARY': 'Svinary', 'ROUDNIČKA': 'Roudnička', 'Roudnička U rybníka': 'Roudnička,U rybníka',
       'BŘEZHRAD': 'Březhrad', 'Březhrad bytovky': 'Březhrad,bytovky', 'Březhrad WLC': 'Březhrad,WLC', 'MAKRO Březhrad': 'Březhrad,Makro', 'LESNÍ HŘBITOV': 'Lesní hřbitov',
       'RUSECKÁ': 'Rusecká', 'RUSEK ŠKOLA': 'Rusek,škola', 'Rusek - Jednota': 'Rusek,prodejna', 'PILETICE': 'Piletice', 'TRUHLÁŘSKÁ': 'Truhlářská',
       'SLATINA': 'Slatina', 'Slatina zastávka': 'Slatina,zastávka', 'Slatina zahrádky': 'Slatina,zahrádky', 'Pouchov kostel': 'Pouchov,kostel', 'Pouchov Sokolovna': 'Pouchov,Sokolovna', 'U Lupínků': 'Pouchov,U Lupínků',
       'Malšova Lhota náves': 'Malšova Lhota,náves', 'Malšova Lhota škola': 'Malšova Lhota,škola', 'Křižovatka Běleč': 'Svinary,Křižovatka Běleč', 'Svinary Škvárovka': 'Svinary,Škvárovka',
       'Svobodné Dvory škola': 'Svobodné Dvory,škola', 'Svobodné Dvory Spojovací': 'Svobodné Dvory,Spojovací', 'Chaloupky U křížku': 'Chaloupky,U křížku', 'Charbuzice křižovatka': 'Charbuzice,křižovatka',
       'Plácky Maxe Malého': 'Plácky,Maxe Malého', 'Plácky U Valtrů': 'Plácky,U Valtrů', 'Třebeš školka': 'Třebeš,školka', 'Věkoše - Slávie': 'Věkoše,Slávie', 'Nadjezd': 'nadjezd',
       'Plachta - U Parku': 'Plachta,U Parku', 'PLACHTA - U PARKU': 'Plachta,U Parku', 'Labská k. Obří akvárium': 'Labská kotlina Obří akvárium', 'Fakultní nem. UK': 'Fakultní nemocnice UK', 'Fakultní nem.': 'Fakultní nemocnice',
       **{f'Plotiště {x}': f'Plotiště nad Labem,{x}' for x in ('kostel', 'pošta', 'škola', 'Říčařova', 'U Brandů', 'U Doležalů', 'U Žídků')}}
# stops outside the town, with their own town in front
OUT = {'STĚŽERY': 'Stěžery,na růžku', 'Stěžery kostel': 'Stěžery,kostel', 'Stěžery CIS': 'Stěžery,CIS', 'Stěžery zastávka': 'Stěžery,zastávka', 'STĚŽÍRKY': 'Stěžery,Stěžírky', 'Charbuzice': 'Stěžery,Charbuzice', 'Charbuzice křižovatka': 'Stěžery,Charbuzice,křižovatka',
       'LOCHENICE': 'Lochenice', 'Lochenice': 'Lochenice', 'Lochenice kostel': 'Lochenice,kostel', 'Lochenice Konzum': 'Lochenice,Konzum', 'Lochenice zastávka': 'Lochenice,zastávka',
       'Předměřice PANELÁRNA': 'Předměřice nad Labem,Panelárna', 'Předměřice Cukrovar': 'Předměřice nad Labem,cukrovar', 'Předměřice Na Staré': 'Předměřice nad Labem,Na Staré',
       'Předměřice U Mikšů': 'Předměřice nad Labem,U Mikšů', 'Předměřice pošta': 'Předměřice nad Labem,pošta',
       'VYSOKÁ': 'Vysoká nad Labem', 'Vysoká Obecní úřad': 'Vysoká nad Labem,obecní úřad', 'Vysoká hostinec': 'Vysoká nad Labem,hostinec',
       'Divec': 'Divec', 'DIVEC': 'Divec', 'Divec Obecní úřad': 'Divec,obecní úřad', 'Divec křižovatka': 'Divec,odbočka', 'Běleč': 'Běleč nad Orlicí'}
TOWN = 'Hradec Králové'
c.update(
 title='Hradec Králové', output_html='Hradec Králové.html', snapshot='2027-01-12', vehicle_day='2027-01-12',
 vehicle_day_label_en='Tuesday 12 Jan 2027', network_state_label='13 Dec 2026',
 fitwin=[300, 1380], cycle_lay=3, all_termini_are_loops=True,
 stop_name_expansions=[['  ', ' ']],
 stop_name_fixed={**{f'{TOWN},{a}': f'{TOWN},{b}' for a, b in FIX.items()}, **{f'{TOWN},{a}': b for a, b in OUT.items()}},
 jdf=dict(zip='../cr-plan/data/raw/jdf/2026-12-22/JDF_bus.zip', extra_zips=['../cr-plan/data/raw/jdf/2026-12-22/JDF_mestske.zip'],
  export_label='CIS JŘ bus and city-transport exports of 22 Dec 2026', operator_ic='25267213',
  why='Scope: every DPMHK licence 615xxx with a trip on the day (40 in scope.json). The trolleybus lines 2, 3, 4, 6, 7, 21 and 27 are only in the city-transport export; '
      'line 1 is in both, and its newest version (from 27 Apr 2026, city-transport export) is read: traction T. Line number = the DPMHK number '
      '(615001 -> 1, 615205 -> 5Š school line, 615311 -> 11R).',
  # 16: the closure of Klacovská ended on 18 Dec 2026, but its file (7046.zip, to 31 Mar 2027) is still in the export: the regular timetable is read
  prefer_inner={'615016': '3113.zip'},
  line_numbers={l: num(l) for l in LICS + ['615022', '615033', '615053', '615054']}),
 line_labels={**{num(l): num(l) for l in LICS}},
 areas=[dict(id='dpmhk', name='MHD Hradec Králové', prefix='615', kind='mhd', ic='25267213', town=TOWN,
             operator='Dopravní podnik města Hradce Králové, a.s.', operator_short='DPMHK', branch='DPMHK', depot='', fleet=[], licences='Licences 615001–615327')],
 towns=[], towns_why='Every stop of the DPMHK timetables gets the town in front; the stops outside the town (Stěžery, Lochenice, Předměřice nad Labem, Vysoká nad Labem, Divec, Běleč nad Orlicí) get their own (stop_name_fixed).',
 live=dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='', note='No buses yet: they are assigned after the design.'),
 other_sheets={}, hubs=[])
c.setdefault('terminus_alias', {}); c.setdefault('terminus_alias_why', '')
for k, v in dict(lines={}, unmodelled={}, coverage_exceptions={}, owner_checks=[], network_state=[]).items(): c.setdefault(k, v)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f, o in (('data/raw/2027-01-12/live_compact.json', {'plates': {}}), ('data/derived/fleet.json', {})):
    f = os.path.join(ROOT, f); os.makedirs(os.path.dirname(f), exist_ok=True)
    if not os.path.exists(f): json.dump(o, open(f, 'w'))
