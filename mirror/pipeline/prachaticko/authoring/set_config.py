"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/JHC
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'registers', 'JHC'))
import config
# the town timetable of Vimperk writes three stops of the regional lines with a capital letter: one stop, one name; Stachy, Chalupy as on the published Klatovsko page (975)
FIX = {'Stachy,Chalupy rozc.0.4': 'Stachy, Chalupy, rozcestí 0.4', 'Vimperk,Autobusové nádraží': 'Vimperk, autobusové nádraží', 'Vimperk,Sídliště': 'Vimperk, sídliště', 'Vimperk,Park': 'Vimperk, park'}
config.write(ROOT, title='Prachaticko', terminus_alias={}, terminus_alias_why='', one_name=True, stop_name_fixed=FIX)
