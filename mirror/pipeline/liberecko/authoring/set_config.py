"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/LBK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit (twice after a new export: names_final reads the trips of the last run)."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'registers', 'LBK'))
import config
config.write(ROOT, title='Liberecko · Frýdlantsko', terminus_alias={}, terminus_alias_why='', stop_name_fixed={'Bílý Potok,nad ObÚ': 'Bílý Potok, nad obecním úřadem', 'Mladá Boleslav,aut.st.': 'Mladá Boleslav, autobusové stanoviště'})
P = os.path.join(ROOT, 'config.json'); c = json.load(open(P, encoding='utf-8'))
COACH = {'000383': 'Coach 383', '000027': 'Coach 27', '000350': 'Coach 350'}      # foreign coaches keep the whole licence: 350 is a bus of Semilsko too
c['jdf']['line_numbers'].update({l: l for l in COACH}); c['line_labels'].update(COACH)
c['jdf']['day_specific_keep'] = ['540077']      # its 13:07 runs every workday, on Tuesday, Wednesday and Friday to Andělská Hora (trips 9 and 10), on Monday and Thursday on to Kryštofovo Údolí (11 and 12)
c['row_words'] = {'Coach 383': {'1': 'the real coach leaves at 2:00'}, 'Coach 350': {'1': 'the real coach leaves at 3:40'}}      # the page counts real departures from 5:00 on only
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import names_final; names_final.apply(ROOT)          # places of one name: registers/LBK/double_names.json
