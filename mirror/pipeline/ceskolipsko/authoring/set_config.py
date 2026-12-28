"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/LBK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'registers', 'LBK'))
import config
# stop names (raw name of the timetable -> name on the page). Rule: kb/rules/bus-sheets.md "Places of one name". The owner's save of 28 Dec 2026 has the stops of the first block (its names are kept);
# the second block is a full name that stands for another place on another page (Tuhaň [ME], Velenice [NB], Markvartice JI); the third is one stop spelled two ways by the town lines and the regional ones.
SAVE = {'Chlum,hl.sil.': 'Chlum [CL], hlavní silnice', 'Chotovice,hl.sil.': 'Chotovice [CL], hlavní silnice', 'Doksy,Bílá Labuť': 'Doksy [CL], Bílá Labuť', 'Doksy,Břehyně,II': 'Doksy [CL], Břehyně, II',
        'Doksy,Břehyně,rybník': 'Doksy [CL], Břehyně, rybník', 'Doksy,Lipové nám.': 'Doksy [CL], Lipové náměstí', 'Doksy,Mimoňská': 'Doksy [CL], Mimoňská', 'Doksy,Obora': 'Doksy [CL], Obora',
        'Doksy,Staré Splavy,hl.sil.': 'Doksy [CL], Staré Splavy, hlavní silnice', 'Doksy,Zbyny,náves': 'Doksy [CL], Zbyny, náves', 'Doksy,aut.nádr.': 'Doksy [CL], autobusové stanoviště', 'Doksy,žel.st.': 'Doksy [CL], železniční stanice',
        'Dubá,Horecký Důl': 'Dubá, Horecký důl', 'Jestřebí,Podolec': 'Jestřebí [CL], Podolec', 'Jestřebí,křiž.': 'Jestřebí [CL], křižovatka', 'Jestřebí,Újezd': 'Jestřebí [CL], Újezd', 'Kosmonosy,Lidl': 'Kosmonosy, LIDL',
        'Mimoň,aut.st.': 'Mimoň, autobusové stanoviště', 'Mladá Boleslav,aut.st.': 'Mladá Boleslav, autobusové stanoviště', 'Mladá Boleslav,Zalužany ŠKODA': 'Mladá Boleslav, Zalužany, ŠKODA', 'Sosnová,Ramš': 'Sosnová [CL], Ramš', 'Sosnová,hl.sil.': 'Sosnová [CL], hlavní silnice', 'Tachov': 'Tachov [CL]',
        'Zahrádky,Borek,rozc.': 'Zahrádky [CL], Borek, rozcestí', 'Zahrádky,křiž.': 'Zahrádky [CL], křižovatka', 'Ždírec,náves': 'Ždírec [CL], náves', 'Ždírec,Ždírecký Důl': 'Ždírec [CL], Ždírecký důl'}
TWICE = {'Tuhaň': 'Tuhaň [CL]', 'Velenice': 'Velenice [CL]', 'Markvartice': 'Markvartice [DC]'}
TOWN = {'Česká Lípa,Horní Libchava, zámek': 'Horní Libchava, zámek', 'Česká Lípa,Manušice, rozc.': 'Česká Lípa, Manušice, rozcestí', 'Česká Lípa,Častolovice, rozc.': 'Česká Lípa, Častolovice, rozcestí',
        'Česká Lípa,Dobranov, střed': 'Česká Lípa, Dobranov, střed', 'Česká Lípa,Dobranov, jih': 'Česká Lípa, Dobranov, jih', 'Česká Lípa,Sosnová': 'Sosnová', 'Česká Lípa,U Hřbitova': 'Sosnová [CL], u hřbitova', 'Tuhaň,hor.': 'Tuhaň, horní'}
config.write(ROOT, title='Českolipsko', terminus_alias={}, terminus_alias_why='', stop_name_fixed={**SAVE, **TWICE, **TOWN})
import names_final; names_final.apply(ROOT)          # places of one name and the save's spelling, all pages: registers/LBK/double_names.json
