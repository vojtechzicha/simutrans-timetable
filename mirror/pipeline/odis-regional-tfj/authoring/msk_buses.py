"""post_roster step of the 15 Dec 2026 state: its own page shows the buses of the kraj-wide handout, registers/MSK/<date>/roster.json (registers/MSK/roster.py),
as the per-kraj pages do (kraj/tfj_buses.py). python3 -X utf8 authoring/msk_buses.py (run by run.py through config.post_roster, after 04_roster).
A line with no bus or too few in the handout stops the build with its name: run registers/MSK/roster.py after the schedule changed."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(HERE); ST = os.path.join(BASE, 'states', '2026-12-15'); PIPE = os.path.dirname(BASE)
sys.path.insert(0, os.path.join(PIPE, 'kraj'))
import tfj_buses
p = os.path.join(ST, 'data', 'derived', 'roster.json'); S = json.load(open(os.path.join(ST, 'data', 'derived', 'schedule.json'), encoding='utf-8')); R = json.load(open(p, encoding='utf-8'))
out = {}; tot = dict(need=0, seen=0, designed=0)
def v(b):
    d = dict(plate=b['plate'] or 'no plate', num=b['num'], type=b['type'], full=b['type'], len=b['len'], paint=b['paint'], year=b['year'], branch=' · '.join(x for x in (b['operator'], b['garage']) if x))
    return dict(d, seen=re.sub(r'^seen on ', '', b['why']), dist=0) if b['src'] == 'seen' else dict(d, why=b['why'])
for L, x in S.items():
    if L.startswith('_'): continue
    out[L] = []
    for s in x['sim']:
        bs = tfj_buses.of(s['name'], s['need']); se = [v(b) for b in bs if b['src'] == 'seen']; de = [v(b) for b in bs if b['src'] != 'seen']
        out[L].append(dict(name=s['name'], need=s['need'], seen=se, designed=de, not_needed=[])); tot['need'] += s['need']; tot['seen'] += len(se); tot['designed'] += len(de)
json.dump(dict(lines=out, other_sheet_plates=R.get('other_sheet_plates', {}), totals=tot), open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('buses', tot, 'from', tfj_buses.FILE)
