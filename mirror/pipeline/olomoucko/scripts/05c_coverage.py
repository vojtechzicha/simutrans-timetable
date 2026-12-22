"""After 05_schedule: a stop that only left-out coaches serve (config.unmodelled, kind "long" in scope.json) is no stop of this page and leaves the coverage list; the coach itself has its entry
under Left out. Every other stop on no line must have a reason."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = os.path.join(ROOT, 'data', 'derived', 'schedule.json'); D = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding='utf-8'))
S = D('data', 'derived', 'schedule.json'); V = S['_coverage']; OUT = {l for x in D('scope.json')['lines'] if x['kind'] == 'long' for l in x['lic']} & set(D('config.json')['unmodelled'])
gone = [s for s, v in V['uncovered'].items() if set(v['lines']) <= OUT]
for s in gone: del V['uncovered'][s]; V['by'].pop(s, None); V['served_by'].pop(s, None)
V['served'] -= len(gone); assert all(v['why'] for v in V['uncovered'].values()), [s for s, v in V['uncovered'].items() if not v['why']]
json.dump(S, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('stops of left-out coaches taken off the coverage list:', gone, '| on no line', len(V['uncovered']))
