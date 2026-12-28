"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/PLK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.path.insert(0, os.path.join(PIPE, 'registers', 'PLK'))
import config
config.write(ROOT, title='Plzeň-jih', terminus_alias={}, terminus_alias_why='', stop_name_fixed={'Hrádek (okres Klatovy),u ObÚ': 'Hrádek (okres Klatovy), u obecního úřadu', 'Polánka,Dol.': 'Polánka, dolní'})
# two villages of one name in the kraj: the okres in brackets (Jarov, Hradiště, Chlum and Hrádek also on Plzeň-sever · Rokycansko); the reader compares whole stop names
P = os.path.join(ROOT, 'config.json'); c = json.load(open(P, encoding='utf-8')); PJ, KT = '(okres Plzeň-jih)', '(okres Klatovy)'
c['jdf']['rename_stops'] = [[x, ok, ','.join([x.split(',')[0] + ' ' + br] + x.split(',')[1:])] for ok, br, names in (
    ('PJ', PJ, ('Jarov', 'Jarov,cihelna', 'Hradiště', 'Hradiště,Záhořčičky', 'Hradiště,Bezděkov', 'Chlum', 'Chlum,MŠ', 'Chlum,dům peč.služby')), ('KT', KT, ('Hrádek,Kašovice', 'Hrádek,Puchverk', 'Hrádek,u ObÚ'))) for x in names]
c['other_sheets'] = {k: v for k, v in c['other_sheets'].items() if os.path.exists(os.path.join(ROOT, v['schedule'])) and os.path.getsize(os.path.join(ROOT, v['schedule'])) > 2}      # the shared 05_schedule.py stops at a missing file
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import names_final; names_final.apply(ROOT)          # places of one name: registers/PLK/double_names.json
