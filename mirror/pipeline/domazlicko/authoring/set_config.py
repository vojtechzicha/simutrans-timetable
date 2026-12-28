"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/PLK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.path.insert(0, os.path.join(PIPE, 'registers', 'PLK'))
import config
# only neighbours that have a schedule already: 05_schedule.py stops on a missing file
SEEN = {k: dict(label=v, short=v + ' page', schedule=f'../{k}/data/derived/schedule.json') for k, v in config.SHEETS.items() if k != 'domazlicko' and os.path.exists(os.path.join(PIPE, k, 'data', 'derived', 'schedule.json'))}
config.write(ROOT, title='Domažlicko', terminus_alias={}, terminus_alias_why='', other_sheets=SEEN, stop_name_fixed={})
# two villages of one name in the kraj: the okres in brackets at every stop of the village (Všeruby also on Plzeň-sever, Stráž also on Tachovsko, Bezděkov also on Rokycansko); the reader compares whole stop names and the okres
P = os.path.join(ROOT, 'config.json'); c = json.load(open(P, encoding='utf-8'))
DO = ['Stráž', 'Všeruby'] + ['Všeruby,' + x for x in ('Brůdek', 'Celnice', 'Hyršov', 'Hájek', 'Maxov', 'Pomezí', 'Pomezí,rozc.1.0', 'garáž', 'odb.celnice')]
c['jdf']['rename_stops'] = [[x, ok, x.replace(v, f'{v} (okres {o})', 1)] for ok, o, names in (('DO', 'Domažlice', DO), ('KT', 'Klatovy', ['Bezděkov,Koryta,rozc.0.2'])) for x in names for v in [x.split(',')[0]]]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import names_final; names_final.apply(ROOT)          # places of one name: registers/PLK/double_names.json
