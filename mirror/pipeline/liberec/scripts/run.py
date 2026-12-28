"""Liberec: timetable, reading and schedule.  python3 -X utf8 scripts/run.py [--audits]
02_timetable (local wrapper of the shared step, run with -I), 02b_term (bus 57 of a term day), then the shared odis-regional-hko steps with --base liberec:
03_read; 05_schedule (local wrapper of the shared step: intervals under 10 minutes allowed); 05b_busy lists how busy each Simutrans line is. 04_roster and 06_render are not run here (buses and the page come later). --audits also runs the four
audits into audit-*.txt / audit-step4.md."""
import os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
def run(cmd, **k):
    r = subprocess.run(cmd, **k)
    if r.returncode: sys.exit(r.returncode)
for name, cmd in (('00_config', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_config.py')]),
                  ('02_timetable', [sys.executable, '-I', '-X', 'utf8', os.path.join(HERE, '02_timetable.py')]),
                  ('02b_term', [sys.executable, '-I', '-X', 'utf8', os.path.join(HERE, '02b_term.py')]),
                  ('set_lines', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_lines.py')]),
                  ('03_read', [sys.executable, '-X', 'utf8', os.path.join(HKO, '03_read.py'), '--base', 'liberec']),
                  ('05_schedule', [sys.executable, '-X', 'utf8', os.path.join(HERE, '05_schedule.py')]),
                  ('05b_busy', [sys.executable, '-X', 'utf8', os.path.join(HERE, '05b_busy.py')])):
    if name == 'set_lines' and not os.path.exists(cmd[-1]): continue
    print('==', name, flush=True); run(cmd, cwd=HERE)
if '--audits' in sys.argv:
    A = os.path.join(PIPE, 'audit'); env = dict(os.environ, AUDIT_SHEETS='liberec')
    run([sys.executable, '-X', 'utf8', os.path.join(HERE, '09_step4.py')], cwd=HERE)      # the shared audit without its endless search on dense lines
    for s in ('branch', 'path', 'passing'):
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(A, f'{s}_check.py')], cwd=HERE, env=env, stdout=subprocess.PIPE)
        if r.returncode: sys.exit(r.returncode)
        F = os.path.join(ROOT, f'audit-{s}.txt')
        for _ in range(6):                        # a OneDrive write can time out and leave an empty file
            try:
                with open(F, 'wb') as f: f.write(r.stdout)
                if os.path.getsize(F) == len(r.stdout): break
            except OSError as e: print('again:', e); time.sleep(3)
        print('audit', s, sum(1 for l in open(os.path.join(ROOT, f'audit-{s}.txt'), encoding='utf-8')), 'lines')
