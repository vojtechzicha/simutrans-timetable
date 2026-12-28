"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/PLK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'registers', 'PLK'))
import config
# written without the town or with 'Nám.' in PMDP's feed (city_gtfs.py leaves out the town where a name begins with 'Plzeň')
FIX = {'Plzeňka': 'Plzeň,Plzeňka', 'Plzeň,Nám. Generála Píky': 'Plzeň,Náměstí Generála Píky', 'Plzeň,Nám. Českých bratří': 'Plzeň,Náměstí Českých bratří',
       'Město Touškov': 'Město Touškov,centrum'}        # the stop's name from 4 January 2027 (registers/PLK/2026-12-22/works_2027.md, part 2); the feed still has the old one
config.write(ROOT, title='Plzeň', terminus_alias={}, terminus_alias_why='', stop_name_fixed=FIX)
import names_final; names_final.apply(ROOT)          # places of one name: registers/PLK/double_names.json
