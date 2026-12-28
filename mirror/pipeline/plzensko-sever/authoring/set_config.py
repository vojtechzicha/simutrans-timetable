"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/PLK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit.
other_sheets keeps only the pages that already have a schedule.json: the shared 05_schedule.py stops at a missing file."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.path.insert(0, os.path.join(PIPE, 'registers', 'PLK'))
import config
config.write(ROOT, title='Plzeň-sever · Rokycansko', terminus_alias={}, terminus_alias_why='', stop_name_fixed={
    'Město Touškov': 'Město Touškov, centrum',        # the stop's name from 4 January 2027
    'Rokycany,žel.zast.Předměstí': 'Rokycany, železniční zastávka Předměstí', 'Rokycany,nem.rozc.': 'Rokycany, nemocnice, rozcestí', 'Medový Újezd,hor.': 'Medový Újezd, horní', 'Raková,dol.': 'Raková, dolní',
    'Žihle,st.statek': 'Žihle, státní statek'})
P = os.path.join(ROOT, 'config.json'); c = json.load(open(P, encoding='utf-8'))
# villages with a namesake elsewhere in the kraj (both Kladruby are on this page): the okres in brackets after the village, {village as the timetable writes it, before the comma: okres}
OKRES = {'Všeruby': 'Plzeň-sever', 'Obora': 'Plzeň-sever', 'Dolany': 'Plzeň-sever', 'Slatina': 'Plzeň-sever', 'Jarov': 'Plzeň-sever', 'Hrádek': 'Rokycany', 'Hradiště': 'Rokycany', 'Bezděkov': 'Rokycany', 'Chlum': 'Rokycany', 'Podmokly': 'Rokycany', 'Kladruby': 'Rokycany'}
TACHOV = {'Kladruby,' + x for x in ('Vrbice', 'Vrbice,rozc.', 'Zadní', 'mlýn', 'u školy', 'Žďár')}
T = os.path.join(ROOT, 'data', 'derived', 'trips.json')
if os.path.exists(T):          # the stops of the last read timetable: run scripts/run.py twice after a new export
    for s in sorted({s for tr in json.load(open(T, encoding='utf-8')).values() for t in tr for s in t['stops']}):
        v = s.split(',')[0]
        if v in OKRES: c['stop_name_fixed'][s] = f"{v} (okres {'Tachov' if s in TACHOV else OKRES[v]})" + s[len(v):]
c['other_sheets'] = {k: v for k, v in c['other_sheets'].items() if os.path.exists(os.path.join(ROOT, v['schedule'])) and os.path.getsize(os.path.join(ROOT, v['schedule'])) > 2}
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import names_final; names_final.apply(ROOT)          # places of one name: registers/PLK/double_names.json
