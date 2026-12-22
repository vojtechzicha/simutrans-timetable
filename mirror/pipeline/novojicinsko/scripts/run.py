"""Novojičínsko on the timetable of Tue 15 Dec 2026:  python3 -X utf8 scripts/run.py [--audits]
authoring/new_state_2026_12_15.py (sources and scope from the 20 Oct sheet's config), 02_timetable (local wrapper, run with -I), authoring/set_lines.py
(the lines), then the shared odis-regional-hko steps with --base novojicinsko: 03_read, 05_schedule, and 06_slots (real trips against typed
departures). No 04_roster / 06_render: the buses are the kraj-wide handout's (authoring/vehicles.py), and the page is authoring/page_spec.py +
kraj/build.py novojicinsko (adapter kraj/adapters/novojicinsko.py), checked by 07_page_check.py. --audits writes audit-*.txt / audit-step4.md."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
def run(cmd, **k):
    r = subprocess.run(cmd, **k)
    if r.returncode: sys.exit(r.returncode)
for name, cmd in (('config', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'new_state_2026_12_15.py')]),
                  ('02_timetable', [sys.executable, '-I', '-X', 'utf8', os.path.join(HERE, '02_timetable.py')]),
                  ('set_lines', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_lines.py')]),
                  ('03_read', [sys.executable, '-X', 'utf8', os.path.join(HKO, '03_read.py'), '--base', 'novojicinsko']),
                  ('05_schedule', [sys.executable, '-X', 'utf8', os.path.join(HKO, '05_schedule.py'), '--base', 'novojicinsko'])):
    print('==', name, flush=True); run(cmd, cwd=HERE)
# stop lists from the slot trips, then the schedule again with them
print('== 05c_slot_stops', flush=True); run([sys.executable, '-X', 'utf8', os.path.join(HERE, '05c_slot_stops.py')], cwd=HERE)
print('== 05_schedule', flush=True); run([sys.executable, '-X', 'utf8', os.path.join(HKO, '05_schedule.py'), '--base', 'novojicinsko'], cwd=HERE, stdout=subprocess.DEVNULL)
print('== 06_slots', flush=True); run([sys.executable, '-X', 'utf8', os.path.join(HERE, '06_slots.py')], cwd=HERE)
if '--audits' in sys.argv:
    A = os.path.join(PIPE, 'audit'); env = dict(os.environ, AUDIT_SHEETS='novojicinsko')
    run([sys.executable, '-X', 'utf8', os.path.join(A, 'step4_regional.py'), 'novojicinsko', '--md', os.path.join(ROOT, 'audit-step4.md')], cwd=HERE)
    for s in ('branch', 'path', 'passing'):                       # the text first, then the file: writing through a pipe into OneDrive can time out
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(A, f'{s}_check.py')], cwd=HERE, env=env, capture_output=True, text=True, encoding='utf-8')
        if r.returncode: sys.exit(r.stderr)
        open(os.path.join(ROOT, f'audit-{s}.txt'), 'w', encoding='utf-8').write(r.stdout); print('audit', s, r.stdout.count('\n'), 'lines')
