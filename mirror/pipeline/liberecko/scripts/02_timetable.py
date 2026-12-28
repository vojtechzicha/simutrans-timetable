"""The Liberecký timetable reader on this sheet (registers/LBK/reader.py has every rule).    python3 -I -X utf8 scripts/02_timetable.py
000350 (REGABUS) is a file of the old JDF 1.9 with 10 columns per call (kilometres in the 8th, times in the 9th and 10th); the reader looks for the kilometres in the 9th and drops both trips.
Its rows are turned into the 12-column form here, before the reader sees them. Not needed any more once the reader knows that form.
A customs point whose name goes on after CLO (Dolní Lutyně,Věřňovice,CLO D1 on 000383) gets a country of its own, so that the reader cuts it off like the others."""
import os, runpy, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.environ['LBK_SHEET'] = os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'odis-regional-hko', 'scripts')); sys.argv = sys.argv[:1]
import lib
_tables = lib.jdf_tables
def jdf_tables(*a, **k):
    t = _tables(*a, **k)
    if t.get('Zasspoje'): t['Zasspoje'] = [r[:7] + [''] + r[7:10] + [''] if len(r) == 10 else r for r in t['Zasspoje']]
    if t.get('Zastavky'): t['Zastavky'] = [r[:5] + ['CLO'] + r[6:] if len(r) > 5 and r[3].startswith('CLO') else r for r in t['Zastavky']]
    return t
lib.jdf_tables = jdf_tables
runpy.run_path(os.path.join(os.path.dirname(ROOT), 'registers', 'LBK', 'reader.py'), run_name='__main__')
