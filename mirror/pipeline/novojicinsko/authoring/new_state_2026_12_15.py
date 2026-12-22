"""odis-regional-novojicinsko/config.json (the sheet of 20 Oct 2026) -> novojicinsko/config.json: sources, versions and scope of the page
Novojičínsko on the timetable of Tue 15 Dec 2026.   python3 -X utf8 authoring/new_state_2026_12_15.py
Run by scripts/run.py before the shared steps; the lines themselves are written into the config by authoring/set_lines.py. The old sheet's
folder is not touched: it still rebuilds the 20 Oct sheet as it was.

Timetable: CIS JŘ exports of 11 Dec 2026 (cr-plan/data/raw/jdf/2026-12-11), every licence in a version valid from 13 Dec 2026. Where a regular
and a diversion version are both valid on 15 Dec, the diversion is taken: the works last the whole timetable year or for months.
- D48 works round Nový Jičín, the whole timetable year (KODIS 6274): the lines from the west stop at the temporary stop Šenov u N.Jičína,
  Jeremenkova; 621 from Příbor skips Suvorovova Správa silnic and Autopal and takes Příbor, Šibeňák.
- 927 and 929: Hranice bridge works to 30 Apr 2027 (KODIS 4595); 621 to 15 Apr 2027 (5881); 673 via Březová, škola to 28 Feb 2027; 679 to 30 Apr 2027.
- 883351 and 883355 have no version any more; 883663 is new (the Kopřivnice town loop, line 663, until 12 Dec inside 883653).
- Ten lines have a second operator on a licence with another kraj prefix, read with the line: 863331, 863379, 863655, 863662, 863670, 863690 and 863698 (Transdev Slezsko,
  Frýdek-Místek), 902692, 902693 and 903691 (Z-Group bus, Opava).
Vehicles: the handout for the whole kraj, ../registers/MSK (authoring/vehicles.py)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
c = json.load(open(os.path.join(PIPE, 'odis-regional-novojicinsko', 'config.json'), encoding='utf-8'))
c.update(snapshot='2026-12-15', vehicle_day='2026-12-15', vehicle_day_label_en='Tuesday 15 Dec 2026', network_state_label='15 Dec 2026',
         title='Novojičínsko', output_html='novojicinsko-state.html', regular_not_diversion={}, lines={}, owner_checks=[])
for k in ('artifact_url', 'keep_roster', 'keep_roster_why', 'texts', 'area_home'): c.pop(k, None)
c['jdf'].update(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', extra_zips=['../cr-plan/data/raw/jdf/2026-12-11/JDF_mestske.zip'],
                export_label='CIS JŘ bus and town JDF exports of 11 Dec 2026', prefer_diversion=True,
                pick={'882665': '6885.zip', '882695': '16894.zip', '882696': '13488.zip', '883696': '15758.zip'},
                extra_lics={**{'863' + n: 'nj-vychod' for n in ('331', '379', '655', '662', '670', '690', '698')}, '902692': 'bilovecko', '902693': 'bilovecko', '903691': 'bilovecko'})
c['live'] = dict(dir='data/raw/live', fleet='data/derived/fleet.json', label='Tue 20 Oct 2026',
                 note='Not used for the page: its buses are the handout for the whole kraj, ../registers/MSK.')
# lines read only for the coverage check: their cards are on other pages of the kraj (coordinator, 22 Dec 2026)
c['lines_elsewhere'] = {'261': 'Opavsko', '263': 'Opavsko', '270': 'Opavsko', '285': 'Opavsko', '678': 'Opavsko', '980': 'Frýdecko · Těšínsko', '985': 'Frýdecko · Těšínsko'}
c['on_card'] = {'674': '288', '602': '601', '603': '601', '604': '601', '372': '371', '636': '637'}
c['unmodelled'] = {
 '639': 'one morning trip (Hukvaldy, Rychaltice 7:00 – Kopřivnice). 638 runs the same road.',
 '666': 'three trips a day, none between 4:00 and 21:00 (Heřmanice 3:55 and 21:05, Nový Jičín 23:00). 667 serves Heřmanice.',
 '695': 'two morning trips between Nový Jičín and Kopřivnice (6:35, 6:46), none in the afternoon. 699 serves the towns.'}
c['coverage_exceptions'] = {}
# the neighbouring pages as they are now, for the coverage check
c['other_sheets']['tfj'].update(schedule='../odis-regional-tfj/states/2026-12-15/data/derived/schedule.json', label='Frýdecko · Těšínsko', short='Frýdecko · Těšínsko page')
c['other_sheets']['opavsko'].update(schedule='../opavsko/data/derived/schedule.json', label='Opavsko · Hlučínsko', short='Opavsko · Hlučínsko page')
c['network_state'] = [
 ['in', 'D48 works round Nový Jičín, all timetable year', 'The lines from the west stop at the temporary stop Šenov u N.Jičína, Jeremenkova, and 621 from Příbor runs past Příbor, Šibeňák.'],
 ['in', 'Long works', '621 to 15 Apr 2027, 673 to 28 Feb 2027, 679, 927 and 929 to 30 Apr 2027.'],
 ['out', '355, 980 and 985', 'on the Frýdecko · Těšínsko page.'],
 ['out', '232, 235, 238, 261, 262, 263, 270, 285 and 678', 'on the Opavsko · Hlučínsko page.'],
 ['out', '929 (920929)', 'Hranice – Bělotín – Odry, a line of Olomoucký kraj.'],
 ['out', '971 (823971, 827971)', 'Zlín – Nový Jičín – Ostrava, a line of Zlínský kraj.'],
 ['out', '975 (823975)', 'Ostrava – Nový Jičín – Luhačovice, a line of Zlínský kraj.'],
 ['out', '308 (721308)', 'Brno – Nový Jičín – Ostrava, one of the Brno buses.']]
json.dump(c, open(os.path.join(ROOT, 'config.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('config.json: sources and scope')
