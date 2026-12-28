"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/JHC
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'registers', 'JHC'))
import config
# the shared name list writes this one stop of line 16 without its spaces ('Litvínovice,Mokré,Zastávka'); its neighbours are 'Litvínovice, Mokré' and 'Litvínovice, Mokré, Točna'
config.write(ROOT, title='České Budějovice', terminus_alias={}, terminus_alias_why='', one_name=True, stop_name_fixed={'Litvínovice,Mokré, Zastávka': 'Litvínovice, Mokré, Zastávka'})
