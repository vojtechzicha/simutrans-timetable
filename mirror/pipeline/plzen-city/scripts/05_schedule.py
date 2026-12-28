"""The shared schedule step (odis-regional-hko/scripts/05_schedule.py) on this sheet, with two differences the city needs:
 - intervals of 5, 6 and 8 minutes are allowed (the shared step starts at 10: no regional line is denser; trams 1, 2 and 4, trolleybuses 12 and 16 are);
 - another page's schedule.json is read only when it exists (the regional pages of the kraj are designed at the same time).
The shared file is read and run as it is; the run stops if the replaced line is no longer there.          python3 -X utf8 scripts/05_schedule.py"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]; sys.path.insert(0, HKO)
import lib
miss = [k for k, v in lib.CONFIG['other_sheets'].items() if v.get('schedule') and not os.path.exists(lib.rel(v['schedule']))]
for k in miss: del lib.CONFIG['other_sheets'][k]
if miss: print('no schedule yet:', ', '.join(miss))
F = os.path.join(HKO, '05_schedule.py'); src = open(F, encoding='utf-8').read(); old = 'ALLOWED = [d for d in range(10, 481) if 1440 % d == 0]'
assert src.count(old) == 1, 'the shared step changed: look at ALLOWED'
exec(compile(src.replace(old, old.replace('10, 481', '5, 481')), F, 'exec'), {'__name__': '__main__', '__file__': F})
