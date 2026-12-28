"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/PLK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit.
stop_name_fixed: whole raw names the shared expansions glue together ("nám.Míru" -> "náměstíMíru") or put into a wrong case; key = the name of the timetable, value = the full name (one space after a comma)."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.path.insert(0, os.path.join(PIPE, 'registers', 'PLK'))
import config
FIX = {'Sušice,nem.rozc.0.3': 'Sušice, nemocnice, rozcestí 0.3', 'Železná Ruda,Hojsova Stráž,žel.st.rozc.': 'Železná Ruda, Hojsova Stráž, rozcestí k železniční stanici', 'Hrádek (okres Klatovy),u ObÚ': 'Hrádek (okres Klatovy), u obecního úřadu',
       'Horažďovice,Třebomyslice,u háj.': 'Horažďovice, Třebomyslice, u hájovny', 'Horažďovice,předměstí u háj.': 'Horažďovice, předměstí u hájovny',
       'Dražovice,Podhrází rozc.0.5': 'Dražovice, Podhrází, rozcestí 0.5', 'Stachy,Chalupy rozc.0.4': 'Stachy, Chalupy, rozcestí 0.4'}
config.write(ROOT, title='Klatovsko', terminus_alias={}, terminus_alias_why='', stop_name_fixed=FIX)
# a neighbour page without a design yet cannot be read by the shared coverage step
P = os.path.join(ROOT, 'config.json'); c = json.load(open(P, encoding='utf-8'))
c['other_sheets'] = {k: v for k, v in c['other_sheets'].items() if os.path.exists(os.path.join(ROOT, v['schedule']))}
# two villages of one name in the kraj: the okres in brackets, at every stop of the village (as on Plzeň-jih, Domažlicko and Tachovsko); the reader renames only the stops of that okres
RAW = json.load(open(os.path.join(PIPE, 'registers', 'PLK', '2026-12-22', 'raw_names.json'), encoding='utf-8'))
c['jdf']['rename_stops'] = [[r, k, r.replace(v, f'{v} (okres {o})', 1)] for v, k, o in [(v, 'KT', 'Klatovy') for v in ('Dolany', 'Slatina', 'Bezděkov', 'Podmokly', 'Hrádek', 'Břežany')] + [('Hradiště', 'PJ', 'Plzeň-jih')] for r in RAW if r.split(',')[0] == v]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import names_final; names_final.apply(ROOT)          # places of one name: registers/PLK/double_names.json
