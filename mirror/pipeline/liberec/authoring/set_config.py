"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/LBK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'registers', 'LBK'))
import config
# DPMLJ also stops in these municipalities: their stops keep their own town or village in front, as on the regional pages (else the reader puts 'Liberec' before it)
TOWNS = ['Liberec', 'Jablonec n.Nisou', 'Stráž n.Nisou', 'Bedřichov', 'Šimonovice', 'Kryštofovo Údolí']
config.write(ROOT, title='Liberec', terminus_alias={}, terminus_alias_why='', stop_name_fixed={}, towns=TOWNS)
import names_final; names_final.apply(ROOT)          # places of one name: registers/LBK/double_names.json
