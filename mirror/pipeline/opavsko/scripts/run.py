"""Opavsko · Hlučínsko and Opava, timetable of Tue 15 Dec 2026, rules of 22 Dec:  python3 -X utf8 scripts/run.py [--audits] [--page]   or   scripts/run.py --vehicles
authoring/new_state.py --bare (licences) -> 02_timetable (local wrapper, -I) -> new_state.py (every line of lines_1222.py with its roads) -> shared
odis-regional-hko 03_read and 05_schedule with --base opava / opavsko (opava twice, so each sees the other's stops) -> authoring/finish_1222.py (bus
counts, real trips against typed departures). --audits: the four audits of pipeline/audit and simplify_check into <base>/audit-*. --page: the two sheet
specs with the vehicles of the kraj-wide handout (../registers/MSK, authoring/vehicles.py), the pages and the checks.
--vehicles: only that last part, after a new ../registers/MSK/<date>/roster.json (the lines stay)."""
import os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts'); PY = [sys.executable, '-X', 'utf8']; AU = os.path.join(ROOT, 'authoring')
def run(cmd, **k):
    r = subprocess.run(cmd, **k)
    if r.returncode: sys.exit(r.returncode)
def quiet(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, **k)
    if r.returncode: print(r.stdout[-3000:], r.stderr[-3000:]); sys.exit(r.returncode)
    return r.stdout
def put(f, t):
    """one write, tried again: writes into the OneDrive folder time out now and then"""
    for k in range(5):
        try:
            with open(f, 'w', encoding='utf-8') as h: h.write(t)
            if open(f, encoding='utf-8').read() == t: return
        except OSError: time.sleep(3)
    sys.exit(f'could not write {f}')
VEH = '--vehicles' in sys.argv
if not VEH:
  run(PY + [os.path.join(AU, 'new_state.py'), '--bare'], cwd=ROOT)
  for b in ('opava', 'opavsko'): quiet([sys.executable, '-I', '-X', 'utf8', os.path.join(HERE, '02_timetable.py'), b], cwd=ROOT)
  run(PY + [os.path.join(AU, 'new_state.py')], cwd=ROOT)
  for b in ('opava', 'opavsko'): quiet(PY + [os.path.join(HKO, '03_read.py'), '--base', b], cwd=HKO)
  for b in ('opava', 'opavsko', 'opava'): print(quiet(PY + [os.path.join(HKO, '05_schedule.py'), '--base', b], cwd=HKO).splitlines()[-1][:1500], flush=True)
  run(PY + [os.path.join(AU, 'finish_1222.py')], cwd=ROOT)
if '--audits' in sys.argv:
    A = os.path.join(PIPE, 'audit')
    for b in ('opava', 'opavsko'):
        B = os.path.join(PIPE, b); env = dict(os.environ, AUDIT_SHEETS=b)
        quiet(PY + [os.path.join(A, 'step4_regional.py'), b, '--md', os.path.join(B, 'audit-step4.md')], cwd=A)
        for s in ('branch', 'path', 'passing'):
            put(os.path.join(B, f'audit-{s}.txt'), quiet(PY + [os.path.join(A, f'{s}_check.py')], cwd=A, env=env))
        quiet(PY + [os.path.join(A, 'simplify_check.py'), b, '--before', os.path.join(B, 'data', 'before_1222'), '--md', os.path.join(B, 'audit-simplify.txt')], cwd=PIPE)
        print('audits', b, 'done')
if '--page' in sys.argv or VEH:
    run(PY + [os.path.join(AU, 'spec_1222.py')], cwd=ROOT)
    K = os.path.join(PIPE, 'kraj')
    run([sys.executable, os.path.join(K, 'build.py'), 'opava', 'opavsko'], cwd=K)
    run([sys.executable, os.path.join(K, 'check.py'), 'opava', 'opavsko'], cwd=K)
    run(PY + [os.path.join(AU, 'check_1222.py')], cwd=ROOT)
