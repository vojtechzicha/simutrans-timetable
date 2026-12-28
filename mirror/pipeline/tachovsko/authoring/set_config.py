"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/PLK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions are below. Rerun scripts/run.py after an edit.
other_sheets keeps only the pages that already have a schedule.json: the shared 05_schedule.py stops at a missing file."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.path.insert(0, os.path.join(PIPE, 'registers', 'PLK'))
import config
# three villages with a namesake elsewhere in the kraj (Kladruby and Obora on Plzeň-sever, Stráž on Domažlicko): the okres in brackets after the village in every stop
VILLAGE = {'Kladruby': ['Brod', 'Brod,háj.', 'Brod,mlýn', 'Láz', 'Milevo', 'Milevo,lesní školka', 'Milevo,lom', 'Tuněchody', 'Vrbice', 'Vrbice,rozc.', 'Zadní', 'mlýn', 'rozc.', 'u školy', 'Žďár'],
           'Obora': ['', 'Dolní Výšina', 'Dolní Výšina,rozc.', 'Dolní Výšina,v.n.Lučina', 'mlýn', 'samoty', 'škola'],
           'Stráž': ['', 'Bernartice', 'Bonětice', 'Bonětičky', 'Borek', 'Dehetná', 'Olešná', 'Souměř', 'Strachovice', 'Valcha,rozc.']}
FIX = {v + (',' + x if x else ''): f'{v} (okres Tachov)' + (',' + x if x else '') for v, q in VILLAGE.items() for x in q}
config.write(ROOT, title='Tachovsko', terminus_alias={}, terminus_alias_why='', stop_name_fixed={**FIX, 'Konstantinovy Lázně,Okrouhlé Hrad.,r.': 'Konstantinovy Lázně, Okrouhlé Hradiště, rozcestí',
    'Tachov,Urbanity Campus rozc.': 'Tachov, Urbanity Campus, rozcestí'})
P = os.path.join(ROOT, 'config.json'); c = json.load(open(P, encoding='utf-8'))
c['line_labels'] = {'495712': 'MHD Tachov', '496711': 'MHD Stříbro'}          # each town has one line, so it needs no number
c['other_sheets'] = {k: v for k, v in c['other_sheets'].items() if os.path.exists(os.path.join(ROOT, v['schedule'])) and os.path.getsize(os.path.join(ROOT, v['schedule'])) > 2}
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import names_final; names_final.apply(ROOT)          # places of one name: registers/PLK/double_names.json
