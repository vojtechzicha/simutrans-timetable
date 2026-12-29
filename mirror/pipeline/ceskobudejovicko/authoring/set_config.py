"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/JHC
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'registers', 'JHC'))
import config
config.write(ROOT, title='Českobudějovicko', terminus_alias={}, terminus_alias_why='', one_name=True, stop_name_fixed={'Chotýčany,k žel.st.rozc.1.0': 'Chotýčany, k železniční stanici, rozcestí 1.0'}, cross_trips={'353': '../jindrichohradecko/data/derived/trips.json'})
