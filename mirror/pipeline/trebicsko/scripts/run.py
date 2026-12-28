"""Třebíčsko: timetable, reading and schedule.  python3 -X utf8 scripts/run.py [--audits]
02_timetable (local wrapper of the shared step, run with -I), then the shared odis-regional-hko steps with --base trebicsko:
03_read, 05_schedule; 05b_busy lists how busy each Simutrans line is. 04_roster and 06_render are not run here (buses and the page come later). --audits also runs the four
audits into audit-*.txt / audit-step4.md."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
HKO = os.path.join(PIPE, 'odis-regional-hko', 'scripts')
def run(cmd, **k):
    r = subprocess.run(cmd, **k)
    if r.returncode: sys.exit(r.returncode)
for name, cmd in (('00_config', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_config.py')]),
                  ('02_timetable', [sys.executable, '-I', '-X', 'utf8', os.path.join(HERE, '02_timetable.py')]),
                  ('set_lines', [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'authoring', 'set_lines.py')]),
                  ('03_read', [sys.executable, '-X', 'utf8', os.path.join(HKO, '03_read.py'), '--base', 'trebicsko']),
                  ('05_schedule', [sys.executable, '-X', 'utf8', os.path.join(HKO, '05_schedule.py'), '--base', 'trebicsko']),
                  ('05b_busy', [sys.executable, '-X', 'utf8', os.path.join(HERE, '05b_busy.py')])):
    if name == 'set_lines' and not os.path.exists(cmd[-1]): continue
    print('==', name, flush=True); run(cmd, cwd=HERE)
if '--audits' in sys.argv:
    A = os.path.join(PIPE, 'audit'); env = dict(os.environ, AUDIT_SHEETS='trebicsko')
    # the candidate search of step4_regional tries every set of up to 8 minutes: with the 21 trips of town line 4 it does not end, so rows with more than 13 real trips are listed without it
    S4 = "import sys; sys.path.insert(0, sys.argv[1]); import step4_regional as s, runpy; f = s.search; s.search = lambda D, W: None if sum(W[0] <= d < W[1] for d in D) > 13 else f(D, W); " \
         "sys.argv = ['x', 'trebicsko']; cnt, rows = s.audit('trebicsko'); import json; print(json.dumps([dict(cnt), rows], ensure_ascii=False))"
    r = subprocess.run([sys.executable, '-X', 'utf8', '-c', S4, A], cwd=HERE, stdout=subprocess.PIPE, encoding='utf-8')
    if r.returncode: sys.exit(r.returncode)
    import json; cnt, rows = json.loads(r.stdout); hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
    with open(os.path.join(ROOT, 'audit-step4.md'), 'w', encoding='utf-8') as f:
        f.write(f"# Step 4 audit, Třebíčsko\n\n{cnt}. (-) = a typed departure without a real one within 3 min.\n\n| Line | Every | Entry | Class | Typed in the window | Real in the window | Exact form |\n|---|---|---|---|---|---|---|\n")
        for r in rows:
            b = r['best']; f.write(f"| {r['sim']} | {r['P']} | {r['fr']} → {r['to']} | {r['c']} | {' '.join(hm(t) + ('(-)' if t in r['em'] else '') for t in r['sl'])} | {' '.join(hm(t) for t in r['dp'])} | " + (f"every {b['P']} {' '.join(b['slots'])}" if b else '-') + ' |\n')
    print('audit step4', cnt)
    for s in ('branch', 'path', 'passing'):
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(A, f'{s}_check.py')], cwd=HERE, env=env, stdout=subprocess.PIPE, encoding='utf-8')
        if r.returncode: sys.exit(r.returncode)
        for k in range(3):                               # a OneDrive write can time out and leave an empty file
            try:
                with open(os.path.join(ROOT, f'audit-{s}.txt'), 'w', encoding='utf-8') as f: f.write(r.stdout)
                break
            except TimeoutError: print('  write timed out, once more')
        print('audit', s, sum(1 for l in open(os.path.join(ROOT, f'audit-{s}.txt'), encoding='utf-8')), 'lines')
