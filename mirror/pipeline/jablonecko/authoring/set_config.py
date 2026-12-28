"""Writes everything of config.json except the line designs (authoring/set_lines.py writes those). The parts all pages share (stop names, timetable versions, operators) are in registers/LBK/config.py
(the coordinator's file: ask there for a change); this sheet's own additions go into the call below. Rerun scripts/run.py after an edit."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'registers', 'LBK'))
import config
# the town lines also stop in the villages round Jablonec: these names already begin with their own place, so the reader puts no "Jablonec nad Nisou" in front
TOWNS = ['Jablonec nad Nisou', 'Jablonec n.Nisou', 'Bedřichov', 'Janov n.Nisou', 'Liberec', 'Lučany n.Nisou', 'Nová Ves n.Nisou', 'Pulečný', 'Rychnov u Jablonce n.N.']
J = 'Jablonec nad Nisou,'
# one stop, one name: the form of the regional timetables, which the other pages read too
FIXED = {J + 'Autobusové nádraží': J + 'autobusové nádraží', J + 'U Gymnázia': J + 'u gymnázia', J + 'Pod Stadionem': J + 'pod stadionem', J + 'Nemocnice': J + 'nemocnice', J + 'Nemocnice hl. vchod': J + 'nemocnice,hlavní vchod',
         J + 'Lázně': J + 'lázně', J + 'Host.U lípy': J + 'hostinec U lípy', J + 'Sídl.Janovská': J + 'sídliště Janovská', J + 'Sídl.Šumava': J + 'sídliště Šumava', J + 'Nádraží Jabl. Paseky': J + 'Jablonecké Paseky,nádraží',
         J + 'Pasecké nám.': J + 'Jablonecké Paseky,Pasecké náměstí'}
config.write(ROOT, title='Jablonecko', terminus_alias={}, terminus_alias_why='', stop_name_fixed=FIXED, towns=TOWNS)
import names_final; names_final.apply(ROOT)          # places of one name: registers/LBK/double_names.json
