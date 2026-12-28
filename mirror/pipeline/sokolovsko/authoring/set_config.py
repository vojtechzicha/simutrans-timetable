"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/KVK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit.
stop_name_fixed: {name as the timetable writes it: full name}, for names the shared expansions get wrong."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.path.insert(0, os.path.join(PIPE, 'registers', 'KVK'))
import config
config.write(ROOT, title='Sokolovsko', terminus_alias={'Sokolov, u Terminálu': 'Sokolov, Terminál'},
             terminus_alias_why='The town buses arrive at the street stop u Terminálu and leave from the terminal beside it (line 2 the other way round): one place where the bus turns and everyone changes, so one stop.', stop_name_fixed={})
P = os.path.join(ROOT, 'config.json'); c = json.load(open(P, encoding='utf-8'))          # the shared 05_schedule.py stops at a neighbour page without a schedule
c['other_sheets'] = {k: v for k, v in c['other_sheets'].items() if os.path.exists(os.path.join(ROOT, v['schedule'])) and os.path.getsize(os.path.join(ROOT, v['schedule'])) > 2}
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import names_final; names_final.apply(ROOT)          # one name for one stop on all four pages
