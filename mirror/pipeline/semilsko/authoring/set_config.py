"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/LBK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'registers', 'LBK'))
import config
# stops that are in the save keep the name they have there; the other places of one name (Olešnice, Záhoří, Karlovice, Žernov, Lažany) come from registers/LBK/double_names.json at the end
SAVE = {'Přepeře': 'Přepeře [SM]', 'Loukov,škola': 'Loukov [MB], škola', 'Loukov,žel.st.': 'Loukov [MB], železniční stanice', **{f'Žďár,{z}': f'Žďár [MB], {z.replace(",", ", ")}' for z in ('Břehy,obecní úřad', 'Doubrava', 'Příhrazská', 'u kostela', 'Žehrov')}}
config.write(ROOT, title='Semilsko', terminus_alias={}, terminus_alias_why='', stop_name_fixed={'Martinice v Krk.,Kult.dům': 'Martinice v Krkonoších, kulturní dům', **SAVE})     # as on Trutnovsko
import names_final; names_final.apply(ROOT)          # places of one name: registers/LBK/double_names.json
