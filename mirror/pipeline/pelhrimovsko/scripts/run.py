"""Pelhřimovsko: timetable, reading and schedule.  python3 -X utf8 scripts/run.py [--audits]
02_timetable (local wrapper of the shared step, run with -I), then the shared odis-regional-hko steps with --base pelhrimovsko:
03_read, 05_schedule; 05b_busy lists how busy each Simutrans line is; set_station gives every departure at Pelhřimov bus station its stand. 04_roster and 06_render are not run here (buses and the page come later). --audits also runs the four
audits into audit-*.txt / audit-step4.md."""
import os, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
def run(cmd, **k):
    r = subprocess.run(cmd, **k)
    if r.returncode: sys.exit(r.returncode)
for name, cmd in (('00_config', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_config.py')]),
                  ('02_timetable', [sys.executable, '-I', '-X', 'utf8', os.path.join(HERE, '02_timetable.py')]),
                  ('set_lines', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_lines.py')]),
                  ('03_read', [sys.executable, '-X', 'utf8', os.path.join(HKO, '03_read.py'), '--base', 'pelhrimovsko']),
                  ('05_schedule', [sys.executable, '-X', 'utf8', os.path.join(HKO, '05_schedule.py'), '--base', 'pelhrimovsko']),
                  ('05b_busy', [sys.executable, '-X', 'utf8', os.path.join(HERE, '05b_busy.py')]),
                  ('set_station', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_station.py')])):
    if name == 'set_lines' and not os.path.exists(cmd[-1]): continue
    print('==', name, flush=True); run(cmd, cwd=HERE)
def keep(name, text):
    """the audit files are written with a few tries: a OneDrive write can time out and leave an empty file"""
    p = os.path.join(ROOT, name)
    for k in range(6):
        try:
            with open(p, 'w', encoding='utf-8') as f: f.write(text)
            if open(p, encoding='utf-8').read() == text: return
        except OSError as e: print('  write again:', name, e)
        time.sleep(2 + k)
    sys.exit(f'{name}: could not be written')
if '--audits' in sys.argv:
    A = os.path.join(PIPE, 'audit'); env = dict(os.environ, AUDIT_SHEETS='pelhrimovsko')
    with tempfile.TemporaryDirectory() as tmp:
        md = os.path.join(tmp, 'step4.md'); r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(A, 'step4_regional.py'), 'pelhrimovsko', '--md', md], cwd=HERE, capture_output=True, text=True)
        if r.returncode: sys.exit(r.stderr or r.returncode)
        keep('audit-step4.md', open(md, encoding='utf-8').read())
    for s in ('branch', 'path', 'passing'):
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(A, f'{s}_check.py')], cwd=HERE, env=env, capture_output=True, text=True)
        if r.returncode: sys.exit(r.stderr or r.returncode)
        keep(f'audit-{s}.txt', r.stdout); print('audit', s, len(r.stdout.splitlines()), 'lines')
